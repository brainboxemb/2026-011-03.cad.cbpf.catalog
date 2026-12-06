"""Reuse only successful full promotion evidence for an identical stable tree."""
from __future__ import annotations

import json
import os
from pathlib import Path
import re
import subprocess
import tempfile

from .history import _json


RECEIPT = "promotion-qualification.json"


def git(repo, *args):
    return subprocess.check_output(["git", "-C", str(repo), *args], text=True).strip()


def receipt(project, source_sha, tree_sha, pr_number, modules, models):
    return {
        "schema": 1,
        "source_sha": source_sha,
        "source_tree": tree_sha,
        "pull_request": pr_number,
        "verification": "full",
        "cbpf_pin": project.forge.version,
        "cbpf_snapshot": project.forge.snapshot,
        "modules": sorted(item.id for item in modules),
        "models": sorted(item.id for item in models),
    }


def write_receipt(repo, project, branch, selection, modules, models):
    """Emit a receipt only after the complete stable promotion PR succeeded."""
    if (os.environ.get("GITHUB_EVENT_NAME") != "pull_request"
            or branch != project.development_branch
            or os.environ.get("GITHUB_BASE_REF") != project.stable_branch):
        return
    if (selection.verification != "full" or selection.modules is not None
            or selection.models is not None or set(selection.tasks) != {"test", "build"}):
        raise RuntimeError("Stable promotion requires full catalog qualification")
    match = re.fullmatch(r"refs/pull/([0-9]+)/merge", os.environ.get("GITHUB_REF", ""))
    if not match:
        raise RuntimeError("Stable promotion requires an identifiable pull request")
    data = receipt(project, git(repo, "rev-parse", "HEAD"),
                   git(repo, "rev-parse", "HEAD^{tree}"), int(match[1]), modules, models)
    path = repo / project.output_root / RECEIPT
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")


def _download_receipt(repository, run_id, run_attempt, source_sha):
    artifact = f"stable-promotion-{source_sha}-{run_id}-{run_attempt}"
    with tempfile.TemporaryDirectory() as directory:
        subprocess.run(["gh", "run", "download", str(run_id), "--repo", repository,
                        "--name", artifact, "--dir", directory], check=True,
                       capture_output=True, text=True)
        return json.loads((Path(directory) / RECEIPT).read_text(encoding="utf-8"))


def reusable_promotion(repo, project, modules, models):
    """Return exact promotion provenance, or a conservative full-run reason."""
    token = os.environ.get("GH_TOKEN", "")
    repository = os.environ.get("GITHUB_REPOSITORY", "")
    if not token or not repository:
        return None, "missing-history-context"
    try:
        target = git(repo, "rev-parse", "HEAD")
        parents = git(repo, "show", "-s", "--format=%P", target).split()
        if len(parents) != 2:
            return None, "not-a-two-parent-promotion"
        source = parents[1]
        tree = git(repo, "rev-parse", "HEAD^{tree}")
        if git(repo, "rev-parse", f"{source}^{{tree}}") != tree:
            return None, "merged-tree-differs-from-qualified-source"
        api = f"https://api.github.com/repos/{repository}"
        prs = _json(f"{api}/commits/{target}/pulls", token)
        matching = [
            pr for pr in prs
            if (pr.get("merged_at") and pr.get("merge_commit_sha") == target
                and pr.get("base", {}).get("ref") == project.stable_branch
                and pr.get("base", {}).get("repo", {}).get("full_name") == repository
                and pr.get("head", {}).get("ref") == project.development_branch
                and pr.get("head", {}).get("sha") == source
                and pr.get("head", {}).get("repo", {}).get("full_name") == repository)
        ]
        if len(matching) != 1:
            return None, "no-exact-merged-promotion"
        pr_number = matching[0]["number"]
        expected = receipt(project, source, tree, pr_number, modules, models)
        url = (f"{api}/actions/workflows/ci.yml/runs?event=pull_request"
               f"&head_sha={source}&status=success&per_page=100")
        for run in _json(url, token).get("workflow_runs", []):
            if (run.get("event") != "pull_request"
                    or run.get("head_sha") != source
                    or run.get("head_branch") != project.development_branch
                    or run.get("head_repository", {}).get("full_name") != repository
                    or run.get("path") != ".github/workflows/ci.yml"
                    or run.get("display_title") != f"CI {pr_number}/merge"
                    or run.get("status") != "completed"
                    or run.get("conclusion") != "success"):
                continue
            try:
                observed = _download_receipt(repository, run["id"], run["run_attempt"], source)
            except (OSError, ValueError, subprocess.SubprocessError):
                continue
            if observed == expected:
                return {"receipt": observed, "run_id": run["id"],
                        "run_attempt": run["run_attempt"], "stable_source_sha": target}, "exact-promotion-receipt"
        return None, "no-successful-matching-receipt"
    except (OSError, ValueError, KeyError, TypeError, AttributeError, subprocess.SubprocessError):
        return None, "promotion-evidence-unavailable"
