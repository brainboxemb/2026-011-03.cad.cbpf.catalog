"""Diagnostic-only comparison of exact full native reports from one runner."""
from __future__ import annotations

import argparse
import json
from pathlib import Path


def run_checkout(repo: Path, expected_sha: str, expected_count: int):
    # Import the checked-out revision's own pipeline; do not overlay newer code.
    import sys
    sys.path.insert(0, str(repo / "modules/build/src"))
    from cad_model_build.config import discover_models, load_project
    from cad_model_build.pipeline import execute
    from cad_model_build.plan import source_sha

    if source_sha(repo) != expected_sha:
        raise ValueError("unexpected source SHA")
    project = load_project(repo)
    models = discover_models(repo, project)
    if sum(len(m.variants) for m in models) != expected_count:
        raise ValueError("unexpected active variant inventory")
    execute(repo=repo, namespace="dev", selected_ids=tuple(m.id for m in models),
            source_ref="dev", verification="full")


def read_evidence(root: Path, sha: str, count: int):
    report = json.loads((root / "performance.json").read_text())
    plan = json.loads((root / "build-plan.json").read_text())
    host = json.loads((root / "host-performance.json").read_text())
    sessions = json.loads((root / "native-batch-sessions.json").read_text())
    for item in (report, plan, host):
        if item["source_sha"] != sha or item["verification"] != "full":
            raise ValueError("incorrect source or profile")
    if any(item["status"] != "passed" for item in (report, host, sessions)):
        raise ValueError("failed evidence")
    if report["forge"] != plan["forge"] or report["solidcraft"] != plan["solidcraft"]:
        raise ValueError("toolchain mismatch")
    rows = {m["id"]: m for m in report["models"]}
    if (len(rows) != count or len(report["models"]) != count
            or len(plan["models"]) != count
            or set(rows) != {m["id"] for m in plan["models"]}
            or any(m["status"] != "passed" for m in rows.values())):
        raise ValueError("incomplete or failed model inventory")
    if report["actual_workers"] != 3 or len(sessions["process_starts"]) != 6:
        raise ValueError("unexpected worker/session configuration")
    return report, rows


def compare(before, after):
    a, left = before
    b, right = after
    if a["environment"] != b["environment"] or a["solidcraft"] != b["solidcraft"]:
        raise ValueError("runner constraints or SolidCraft changed")
    common = left.keys() & right.keys()
    added = right.keys() - left.keys()
    removed = left.keys() - right.keys()
    def total(rows, ids):
        return sum(rows[k]["elapsed_seconds"] for k in ids)
    lines = ["# Paired native benchmark (diagnostic, not release evidence)", "",
             f"CPU: {a['environment']}", "",
             "| Scope | S115 s | S119 s | Delta s |", "|---|---:|---:|---:|"]
    def row(label, x, y):
        lines.append(f"| {label} | {x:.2f} | {y:.2f} | {y-x:+.2f} |")
    row("Native wall time", a["elapsed_seconds"], b["elapsed_seconds"])
    row(f"Common cases ({len(common)}), summed", total(left, common), total(right, common))
    row("Added/removed cases, summed", total(left, removed), total(right, added))
    lines += ["", "Added: " + ", ".join(sorted(added)), "Removed: " + ", ".join(sorted(removed)),
              "", "Common-case times overlap across workers; sums are not wall time.",
              "Shared IDs are not necessarily identical source/tests across revisions.", "",
              "| Common model | S115 s | S119 s | Delta s |", "|---|---:|---:|---:|"]
    for k in sorted(common, key=lambda k: right[k]["elapsed_seconds"]-left[k]["elapsed_seconds"], reverse=True):
        row(k, left[k]["elapsed_seconds"], right[k]["elapsed_seconds"])
    lines += ["", "| RPC (common cases) | S115 calls | S119 calls | S115 s | S119 s |",
              "|---|---:|---:|---:|---:|"]
    def rpc(rows):
        totals = {}
        for k in common:
            for name, val in rows[k]["direct_rpc"].items():
                n, t = totals.get(name, (0, 0.0))
                totals[name] = (n+val["count"], t+val["elapsed_seconds"])
        return totals
    x, y = rpc(left), rpc(right)
    for name in sorted(x.keys() | y.keys(), key=lambda k: y.get(k, (0, 0))[1], reverse=True):
        n1, t1 = x.get(name, (0, 0))
        n2, t2 = y.get(name, (0, 0))
        lines.append(f"| {name} | {n1} | {n2} | {t1:.2f} | {t2:.2f} |")
    return "\n".join(lines)+"\n"


S115 = "ad1447f9227647cded4d15a9e06a75c9a86b3d9b"
S119 = "6c5a1ac65bd488d9c74fe17684fabe6f83d27e4a"


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("mode", choices=("s115", "s119", "compare"))
    parser.add_argument("root", type=Path)
    args = parser.parse_args()
    root = args.root.resolve()
    if args.mode == "compare":
        print(compare(read_evidence(root / "s115/build/dev", S115, 59),
                      read_evidence(root / "s119/build/dev", S119, 63)))
    else:
        sha, count = (S115, 59) if args.mode == "s115" else (S119, 63)
        run_checkout(root / args.mode, sha, count)


if __name__ == "__main__":
    main()
