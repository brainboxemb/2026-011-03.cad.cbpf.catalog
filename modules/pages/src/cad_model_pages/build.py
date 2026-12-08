"""Build and verify one Hugo Pages scope from a source checkout."""

from __future__ import annotations

import argparse
import os
from pathlib import Path
import shutil
import subprocess

from .history import build_manifest, git_head, write_manifest
from .verify import PagesVerificationError, read_build_plan, verify


_HEXTRA = "github.com/imfing/hextra@v0.13.0"


def _stage_build_scope(source_root: Path, build_scope: Path, plan: dict) -> Path:
    """Stage only the JSON files Hugo reads; native files stay in the build scope."""
    target = source_root.resolve() / "prepared-build" / "main"
    build_scope = build_scope.resolve()
    if target.is_symlink() or target.parent.is_symlink():
        raise PagesVerificationError("Pages input mount must not be a symlink")
    if build_scope == target:
        return target
    if build_scope.is_relative_to(target):
        raise PagesVerificationError("build scope overlaps the Pages input mount")

    paths = [Path("build-plan.json")]
    for row in plan["models"]:
        variant = row.get("id")
        command = row.get("commands")
        if (not isinstance(variant, str) or not variant or Path(variant).name != variant
                or variant in (".", "..") or not isinstance(command, str)
                or Path(command) != Path("models") / variant / "solidcraft.json"):
            raise PagesVerificationError("invalid Pages command path")
        paths.append(Path(command))
    if len(set(paths)) != len(paths):
        raise PagesVerificationError("duplicate Pages input path")
    for path in paths:
        source = build_scope / path
        if not source.is_file() or source.resolve() != source:
            raise PagesVerificationError(f"missing or external Pages input: {source}")

    if target.exists():
        shutil.rmtree(target)
    target.mkdir(parents=True)
    total_bytes = 0
    for path in paths:
        destination = target / path
        destination.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(build_scope / path, destination)
        total_bytes += destination.stat().st_size
    print(f"Pages input: {len(paths)} JSON files, {total_bytes} bytes", flush=True)
    return target


def build(
    *,
    source_root: Path,
    build_scope: Path,
    destination: Path,
    base_url: str,
    source_ref: str,
    source_repository: str | None = None,
) -> None:
    source_root = source_root.resolve()
    build_scope = build_scope.resolve()
    plan = read_build_plan(build_scope)
    build_namespace = plan["namespace"]
    if build_scope.name != build_namespace:
        raise PagesVerificationError("build scope directory does not match its plan")
    if build_namespace == "exp":
        if plan.get("source_ref") != "exp" or plan.get("source_sha") != git_head(source_root):
            raise PagesVerificationError("EXP Pages require the exact experimental build source")
        if source_ref not in ("exp", plan["source_sha"]):
            raise PagesVerificationError("EXP Pages source link does not match the experimental build")
    destination = destination.resolve()

    site_root = source_root / "site"
    if not site_root.is_dir():
        raise PagesVerificationError(f"missing site root: {site_root}")

    _stage_build_scope(source_root, build_scope, plan)
    write_manifest(source_root, build_manifest(source_root))

    if destination.exists():
        shutil.rmtree(destination)
    destination.parent.mkdir(parents=True, exist_ok=True)

    env = dict(os.environ)
    env["HUGO_BASEURL"] = base_url
    env["HUGO_PARAMS_SOURCEREF"] = source_ref
    env["HUGO_PARAMS_BUILDSCOPE"] = build_namespace
    if source_repository:
        env["HUGO_PARAMS_CADSOURCEREPOSITORY"] = source_repository

    graph = subprocess.run(
        ["hugo", "mod", "graph"],
        cwd=site_root,
        env=env,
        check=True,
        capture_output=True,
        text=True,
    )
    if _HEXTRA not in graph.stdout:
        raise PagesVerificationError(
            f"site does not resolve accepted Hextra version {_HEXTRA}"
        )

    subprocess.run(
        [
            "hugo",
            "--minify",
            "--printPathWarnings",
            "--destination",
            str(destination),
        ],
        cwd=site_root,
        env=env,
        check=True,
    )

    verify(
        repo=source_root,
        site=destination,
        build_scope=build_scope,
        source_repository=source_repository,
    )


def main(argv=None) -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--source-root", type=Path, required=True)
    parser.add_argument("--build-scope", type=Path, required=True)
    parser.add_argument("--destination", type=Path, required=True)
    parser.add_argument("--base-url", required=True)
    parser.add_argument("--source-ref", required=True)
    parser.add_argument("--source-repository")
    args = parser.parse_args(argv)

    build(
        source_root=args.source_root,
        build_scope=args.build_scope,
        destination=args.destination,
        base_url=args.base_url,
        source_ref=args.source_ref,
        source_repository=args.source_repository,
    )
    print(f"Built verified Pages scope: {args.destination}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
