"""Small, testable workflow adapters. No CAD or publication policy here."""
from __future__ import annotations

import argparse
import json
import os
from pathlib import Path
import re

from .config import load_build


def test_output(repo: Path, branch: str) -> dict[str, str]:
    selection = load_build(repo, branch)
    plan = repo / "build/test/build-plan.json"
    exists = plan.is_file() and plan.stat().st_size > 0
    if branch not in {"main", "dev"} and selection and selection.output_scope == "test" and not exists:
        raise ValueError("Requested rolling test candidate was not built")
    return {"enabled": str(exists).lower()}


def pages_route(repo: Path, branch: str, base: str, same_repo: bool) -> dict[str, str]:
    selection = load_build(repo, branch)
    rolling = (branch not in {"main", "dev"} and same_repo
               and selection is not None and selection.output_scope == "test")
    return {"scope": "dev" if "dev" in (base, branch) else "main",
            "rolling": str(rolling).lower()}


def rolling_source(plan: Path) -> dict[str, str]:
    if not plan.is_file() or not plan.stat().st_size:
        return {"exists": "false"}
    data = json.loads(plan.read_text(encoding="utf-8"))
    sha, ref = data.get("source_sha"), data.get("source_ref")
    if not isinstance(sha, str) or not re.fullmatch(r"[0-9a-f]{40}", sha):
        raise ValueError("test build plan has no exact source_sha")
    if not isinstance(ref, str) or not ref or "\n" in ref or "\r" in ref:
        raise ValueError("test build plan has no valid source_ref")
    return {"exists": "true", "source_sha": sha, "source_ref": ref}


def qualification_summary(path: Path) -> str:
    if not path.is_file():
        return ""
    data = json.loads(path.read_text(encoding="utf-8"))
    models, modules = data.get("models", []), data.get("modules", [])
    return ("\n### Qualification selection\n\n"
            f"- Source: `{data.get('source_sha')}`\n"
            f"- Baseline: `{data.get('baseline_sha') or 'none'}`\n"
            f"- Scope: {data.get('requested_scope')} ({data.get('reason')})\n"
            f"- Verification: {data.get('verification', 'full')}\n"
            f"- Full-test overrides: {', '.join(data.get('full_models', [])) or 'none'}\n"
            f"- Modules: {', '.join(modules) or 'none'}\n"
            f"- Model owners ({len(models)}): {', '.join(models) or 'none'}\n")


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", choices=("test-output", "pages-route",
                                            "rolling-source", "qualification-summary"))
    args = parser.parse_args(argv)
    repo = Path.cwd()
    branch = os.environ.get("GITHUB_HEAD_REF", "")
    if args.command == "test-output":
        outputs = test_output(repo, branch)
    elif args.command == "pages-route":
        outputs = pages_route(repo, branch, os.environ.get("GITHUB_BASE_REF", ""),
                              os.environ["PR_HEAD_REPO"] == os.environ["GITHUB_REPOSITORY"])
    elif args.command == "rolling-source":
        outputs = rolling_source(repo / "prepared-build/test/build-plan.json")
    else:
        print(qualification_summary(repo / "build/qualification-selection.json"), end="")
        return
    for key, value in outputs.items():
        print(f"{key}={value}")


if __name__ == "__main__":
    main()
