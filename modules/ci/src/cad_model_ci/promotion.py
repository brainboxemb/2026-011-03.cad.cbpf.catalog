"""Reuse only successful full promotion evidence for an identical stable tree."""
from __future__ import annotations

import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import tempfile

from .history import _json


RECEIPT = "promotion-qualification.json"
BUNDLE = "promotion-evidence"
EVIDENCE_FILES = ("verification-scope.json", "measurements.json",
                  "assembly-verification.json", "parameter-verification.json",
                  "model-checks.json", "reference-comparison.json")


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
    stage_bundle(repo, project, data)


def _read_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def validate_bundle(repo, bundle, expected, stable_branch):
    """Check that the receipt is accompanied by its full model evidence."""
    if _read_json(bundle / RECEIPT) != expected:
        raise ValueError("Promotion receipt mismatch")
    plan = _read_json(bundle / "build-plan.json")
    if (plan.get("namespace") != stable_branch
            or plan.get("source_sha") != expected["source_sha"]
            or plan.get("verification") != "full"
            or plan.get("forge", {}).get("version") != expected["cbpf_pin"]
            or plan.get("forge", {}).get("snapshot") != expected["cbpf_snapshot"]):
        raise ValueError("Promotion build plan mismatch")
    rows = plan["models"]
    ids = [row["id"] for row in rows]
    if (not rows or len(set(ids)) != len(ids)
            or {row["owner"] for row in rows} != set(expected["models"])):
        raise ValueError("Promotion model inventory mismatch")
    for row in rows:
        model_id = row["id"]
        if (not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._-]*", model_id)
                or row.get("verification") != "full"
                or row.get("built_source_sha") != expected["source_sha"]):
            raise ValueError("Invalid promotion model evidence identity")
        source = (repo / row["source"]).resolve()
        if not source.is_relative_to(repo.resolve()) or not source.is_file():
            raise ValueError("Promotion model source mismatch")
        expectation = source.with_suffix(".expected.json")
        contract = _read_json(expectation) if expectation.is_file() else {}
        model_dir = bundle / "models" / model_id
        scope = _read_json(model_dir / "verification-scope.json")
        if (scope.get("profile") != "full"
                or scope.get("model_contract") != expectation.is_file()
                or scope.get("qualification") != ("performed" if expectation.is_file() else "no-contract")):
            raise ValueError("Promotion model verification scope mismatch")
        _read_json(model_dir / "measurements.json")
        if "assembly" in contract:
            _read_json(model_dir / "assembly-verification.json")
        required = []
        if "parameters" in contract:
            required.append("parameter-verification.json")
        if source.with_suffix(".verify.py").is_file():
            if scope.get("model_checks") is not True:
                raise ValueError("Promotion model checks missing")
            required.append("model-checks.json")
        if "reference_step" in contract:
            required.append("reference-comparison.json")
        for filename in required:
            if _read_json(model_dir / filename).get("status") != "passed":
                raise ValueError(f"Unsuccessful promotion evidence: {model_id}/{filename}")


def stage_bundle(repo, project, expected):
    """Copy the successful full evidence into one attempt-scoped artifact."""
    output = repo / project.output_root
    scope = output / project.stable_branch
    bundle = output / BUNDLE
    bundle.mkdir(parents=True, exist_ok=False)
    shutil.copy2(output / RECEIPT, bundle / RECEIPT)
    shutil.copy2(scope / "build-plan.json", bundle / "build-plan.json")
    for model_dir in (scope / "models").iterdir():
        if not model_dir.is_dir():
            continue
        dest = bundle / "models" / model_dir.name
        dest.mkdir(parents=True, exist_ok=False)
        for filename in EVIDENCE_FILES:
            source = model_dir / filename
            if source.is_file():
                shutil.copy2(source, dest / filename)
    for filename in ("performance.json", "host-performance.json", "native-batch-sessions.json"):
        if (scope / filename).is_file():
            shutil.copy2(scope / filename, bundle / filename)
    validate_bundle(repo, bundle, expected, project.stable_branch)


def _download_receipt(repository, run_id, run_attempt, source_sha, repo, project, expected):
    artifact = f"stable-promotion-{source_sha}-{run_id}-{run_attempt}"
    with tempfile.TemporaryDirectory() as directory:
        subprocess.run(["gh", "run", "download", str(run_id), "--repo", repository,
                        "--name", artifact, "--dir", directory], check=True,
                       capture_output=True, text=True)
        bundle = Path(directory)
        validate_bundle(repo, bundle, expected, project.stable_branch)
        # Preserve evidence separately from the publication build's actual
        # baseline verification-scope.json; never relabel that build as full.
        destination = repo / project.output_root / project.stable_branch / "qualification"
        shutil.copytree(bundle, destination)
        return _read_json(bundle / RECEIPT)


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
                observed = _download_receipt(repository, run["id"], run["run_attempt"], source,
                                             repo, project, expected)
            except (OSError, ValueError, KeyError, TypeError, AttributeError, subprocess.SubprocessError):
                continue
            if observed == expected:
                return {"receipt": observed, "run_id": run["id"],
                        "run_attempt": run["run_attempt"], "stable_source_sha": target}, "exact-promotion-receipt"
        return None, "no-successful-matching-receipt"
    except (OSError, ValueError, KeyError, TypeError, AttributeError, subprocess.SubprocessError):
        return None, "promotion-evidence-unavailable"
