"""Publish one complete generated site to the configured Pages branch."""

from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import re
import shutil
import subprocess
import tempfile

import yaml

from .build import build_checkout_commit, require_clean_input
from .history import git_head
from .verify import PUBLIC_SCOPES, PagesVerificationError, read_durable_scopes


class PagesPublishError(RuntimeError):
    """Pages publication failed."""


def _run(
    command: list[str],
    *,
    cwd: Path,
    check: bool = True,
) -> subprocess.CompletedProcess:
    return subprocess.run(
        command,
        cwd=cwd,
        check=check,
        capture_output=True,
        text=True,
    )


def _publication_branches(repo: Path) -> tuple[str, str, str]:
    data = yaml.safe_load((repo / "ci.yml").read_text(encoding="utf-8"))
    if not isinstance(data, dict):
        raise PagesPublishError("ci.yml must be a mapping")
    generated, branches = data.get("generated"), data.get("branches")
    if not isinstance(generated, dict) or not isinstance(branches, dict):
        raise PagesPublishError("ci.yml requires generated and branch settings")
    stable, build, pages = branches.get("stable"), generated.get("build_branch"), generated.get("pages_branch")
    if (not all(isinstance(value, str) and re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._-]*", value)
                for value in (stable, build, pages))
            or build == pages or {build, pages} & (set(PUBLIC_SCOPES) | {stable, branches.get("development"), branches.get("experimental")})):
        raise PagesPublishError("generated branch names must be distinct from source and review scopes")
    return stable, build, pages


def _remote_sha(repo: Path, ref: str) -> str | None:
    result = _run(
        ["git", "ls-remote", "--heads", "origin", f"refs/heads/{ref}"],
        cwd=repo,
    )
    line = result.stdout.strip()
    return line.split()[0] if line else None


def _require_fresh_source(repo: Path, source_ref: str, source_sha: str) -> None:
    actual = _remote_sha(repo, source_ref)
    if actual != source_sha:
        raise PagesPublishError(
            f"source ref moved: {source_ref} expected {source_sha}, found {actual}"
        )


def _prepare_worktree(repo: Path, branch: str, target: Path) -> bool:
    fetch = _run(
        [
            "git",
            "fetch",
            "--no-tags",
            "origin",
            f"refs/heads/{branch}:refs/remotes/origin/{branch}",
        ],
        cwd=repo,
        check=False,
    )
    exists = fetch.returncode == 0
    if exists:
        _run(
            [
                "git",
                "worktree",
                "add",
                "--detach",
                str(target),
                f"refs/remotes/origin/{branch}",
            ],
            cwd=repo,
        )
    else:
        _run(["git", "worktree", "add", "--detach", str(target), "HEAD"], cwd=repo)
        _run(["git", "switch", "--orphan", branch], cwd=target)
        _run(["git", "rm", "-rf", "."], cwd=target, check=False)

    _run(["git", "config", "user.name", "github-actions[bot]"], cwd=target)
    _run(
        [
            "git",
            "config",
            "user.email",
            "41898282+github-actions[bot]@users.noreply.github.com",
        ],
        cwd=target,
    )
    return exists


def _replace_site(source: Path, target: Path) -> None:
    if not source.is_dir():
        raise PagesPublishError(f"generated site does not exist: {source}")

    for child in tuple(target.iterdir()):
        if child.name == ".git":
            continue
        if child.is_dir():
            shutil.rmtree(child)
        else:
            child.unlink()

    for child in source.iterdir():
        destination = target / child.name
        if child.is_dir():
            shutil.copytree(child, destination)
        else:
            shutil.copy2(child, destination)

    (target / ".nojekyll").write_text("", encoding="utf-8")


def _verified_site_inputs(repo: Path, site: Path, build_root: Path, source_sha: str) -> str:
    """Require one trusted stable renderer and exact accepted CAD inputs."""

    if not (build_root / ".git").exists():
        raise PagesPublishError("publication requires a separate generated Git checkout")
    build_sha = git_head(build_root)
    try:
        scopes = read_durable_scopes(build_root)
    except PagesVerificationError as exc:
        raise PagesPublishError(f"invalid generated scopes: {exc}") from exc
    for scope in PUBLIC_SCOPES:
        build_scope = build_root / scope
        site_scope = site if scope == "main" else site / scope
        if scope not in scopes:
            if site_scope.exists():
                raise PagesPublishError(f"unexpected Pages scope: {scope}")
            continue
        try:
            if build_checkout_commit(build_scope) != build_sha:
                raise PagesPublishError("generated build checkout moved")
        except PagesVerificationError as exc:
            raise PagesPublishError(f"invalid generated scope {scope}: {exc}") from exc
        plan_source = scopes[scope]["source_sha"]
        if scope == "main":
            # The accepted stable CAD may predate a website update. Never
            # accept an unrelated source as the stable build.
            if _run(["git", "merge-base", "--is-ancestor", plan_source, source_sha],
                    cwd=repo, check=False).returncode:
                raise PagesPublishError("stable CAD source is not an ancestor of the renderer")
        path = site_scope / "pages-build.json"
        try:
            observed = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, ValueError) as exc:
            raise PagesPublishError(f"missing or invalid Pages evidence: {scope}") from exc
        expected = {
            "schema": 1,
            "namespace": scope,
            "source_commit": plan_source,
            "renderer_commit": source_sha,
            "build_commit": build_sha,
            "plan_source_sha": plan_source,
            "plan_sha256": hashlib.sha256((build_scope / "build-plan.json").read_bytes()).hexdigest(),
        }
        if observed != expected:
            raise PagesPublishError(f"Pages evidence does not match the generated scope: {scope}")
        index = site_scope / "index.html"
        if not index.is_file() or not index.stat().st_size:
            raise PagesPublishError(f"missing generated Pages index: {scope}")
    return build_sha


def publish(
    *,
    repo: Path,
    site: Path,
    build_root: Path,
    source_ref: str,
    source_sha: str,
) -> str:
    repo = repo.resolve()
    site = site.resolve()
    build_root = build_root.resolve()
    stable, build_branch, branch = _publication_branches(repo)
    if source_ref != stable or git_head(repo) != source_sha:
        raise PagesPublishError("Pages publication requires the exact stable source checkout")
    if build_root == repo or (site / ".git").exists():
        raise PagesPublishError("source, generated checkout and site must be separate")
    build_sha = _verified_site_inputs(repo, site, build_root, source_sha)

    def require_fresh_inputs():
        try:
            require_clean_input(repo, source_sha, "ci.yml", "site", "modules/pages")
        except PagesVerificationError as exc:
            raise PagesPublishError(str(exc)) from exc
        _require_fresh_source(repo, source_ref, source_sha)
        _require_fresh_source(repo, build_branch, build_sha)

    require_fresh_inputs()

    with tempfile.TemporaryDirectory(prefix="cad-pages-publish-") as tmp:
        worktree = Path(tmp) / "gh-pages"
        try:
            _prepare_worktree(repo, branch, worktree)
            _replace_site(site, worktree)
            _run(["git", "add", "-A"], cwd=worktree)

            diff = _run(
                ["git", "diff", "--cached", "--quiet"],
                cwd=worktree,
                check=False,
            )
            if diff.returncode == 0:
                require_fresh_inputs()
                return _run(["git", "rev-parse", "HEAD"], cwd=worktree).stdout.strip()

            _run(
                ["git", "commit", "-m", f"pages: {source_ref} {source_sha} build {build_sha}"],
                cwd=worktree,
            )
            commit = _run(["git", "rev-parse", "HEAD"], cwd=worktree).stdout.strip()
            require_fresh_inputs()
            _run(
                ["git", "push", "origin", f"HEAD:refs/heads/{branch}"],
                cwd=worktree,
            )
            return commit
        finally:
            _run(
                ["git", "worktree", "remove", "--force", str(worktree)],
                cwd=repo,
                check=False,
            )
            _run(["git", "worktree", "prune"], cwd=repo, check=False)


def main(argv=None) -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--repo", type=Path, default=Path.cwd())
    parser.add_argument("--site", type=Path, required=True)
    parser.add_argument("--build-root", type=Path, required=True)
    parser.add_argument("--source-ref", required=True)
    parser.add_argument("--source-sha", required=True)
    args = parser.parse_args(argv)

    commit = publish(
        repo=args.repo,
        site=args.site,
        build_root=args.build_root,
        source_ref=args.source_ref,
        source_sha=args.source_sha,
    )
    print(f"Pages commit: {commit}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
