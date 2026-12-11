"""Temporary same-runner ABBA diagnostic; never integrate into DEV."""
from __future__ import annotations

import argparse
import json
import os
from pathlib import Path
import shutil
import statistics
import sys

REVISIONS = {
    "A": "1caaad5881e5144b4efd624364a9a91fc9bfdd66",
    "B": "f69a94dde2a9c514afbc59cf4aac2e678507a4ed",
}
ORDER = ("A", "B", "B", "A")
OWNERS = ("hub75-frame-coupler", "hub75-display-frame-2panel")
RECEIPTS = ("build-plan.json", "performance.json", "host-performance.json",
            "native-batch-sessions.json")


def read(path):
    return json.loads(path.read_text(encoding="utf-8"))


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


def observe(output, revision):
    """Check exact full evidence and collect timing without overlapping sums."""
    plan, perf, host, sessions = [read(output / name) for name in RECEIPTS]
    for receipt in (plan, perf, host):
        require(receipt["source_sha"] == revision and receipt["verification"] == "full",
                "unexpected source/profile")
        require(receipt["forge"] == plan["forge"] and receipt["solidcraft"] == plan["solidcraft"],
                "toolchain mismatch")
    require(all(x["status"] == "passed" for x in (perf, host, sessions)), "failed CAD evidence")
    rows = {x["id"]: x for x in perf["models"]}
    planned = {x["id"]: x for x in plan["models"]}
    require(len(rows) == len(planned) == len(plan["models"]) == 25
            and set(rows) == set(planned)
            and all(x["status"] == "passed" for x in rows.values()), "incomplete inventory")
    require(perf["actual_workers"] == 3 and len(sessions["process_starts"]) == 6,
            "unexpected worker/session configuration")
    edits, refs = 0, 0
    for variant, row in planned.items():
        directory = (output / row["commands"]).parent
        params = read(directory / "parameter-verification.json")
        require(params["status"] == "passed", f"parameter proof failed: {variant}")
        edits += len(params.get("edits", []))
        ref = directory / "reference-comparison.json"
        if ref.is_file():
            require(read(ref)["status"] == "passed", f"STEP comparison failed: {variant}")
            refs += 1
    require(edits == 42 and refs == 19, f"incomplete independent checks: {edits} edits, {refs} references")
    phases = {}
    for name in ("execute_model", "parameter_edit", "snapshot", "measure_save", "export_stl"):
        phases[name] = sum(x["phases"].get(name, {}).get("elapsed_seconds", 0)
                           for x in rows.values())
    return {
        "source": revision,
        "ids": sorted(rows),
        "forge": plan["forge"],
        "solidcraft": plan["solidcraft"],
        "runtime_image": host["runtime_image"]["id"],
        "environment": host["environment"],
        "cad_seconds": perf["elapsed_seconds"],
        "pipeline_seconds": host["elapsed_seconds"],
        "phases": phases,
        "models": {k: v["elapsed_seconds"] for k, v in rows.items()},
        "edits": edits,
        "references": refs,
    }


def run_trial(root, mode, index):
    require(ORDER[index - 1] == mode, "unexpected trial order")
    repo = root / mode.lower()
    # Use the exact source revision's existing build pipeline, not an overlay.
    sys.path.insert(0, str(repo / "modules/build/src"))
    from cad_model_build.plan import source_sha
    from cad_model_build.pipeline import execute

    revision = REVISIONS[mode]
    require(source_sha(repo) == revision, "incorrect checkout")
    execute(repo=repo, namespace="dev", selected_ids=OWNERS,
            source_ref="dev", verification="full")
    output = repo / "build/dev"
    result = observe(output, revision)
    result.update(mode=mode, trial=index)
    retained = root / "results" / f"trial-{index}-{mode}"
    retained.mkdir(parents=True, exist_ok=True)
    for name in RECEIPTS:
        shutil.copy2(output / name, retained / name)
    (retained / "result.json").write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print("Paired locator trial: " + json.dumps(result), flush=True)


def compare(root):
    trials = [read(root / "results" / f"trial-{i}-{mode}" / "result.json")
              for i, mode in enumerate(ORDER, 1)]
    for trial in trials:
        for field in ("ids", "forge", "solidcraft", "runtime_image", "environment",
                      "edits", "references"):
            require(trial[field] == trials[0][field], f"trial {field} changed")
    groups = {mode: [x for x in trials if x["mode"] == mode] for mode in REVISIONS}
    lines = ["# Paired locator timing", "",
             "A: two-cylinder locator. B: revolved locator. ABBA, same runner.",
             "All four trials: 25 full cases, 19 STEP comparisons, 42 parameter edits.", "",
             "| Trial | CAD build and verification (s) | Pipeline (s) |", "|---|---:|---:|"]
    for row in trials:
        lines.append(f"| {row['trial']} {row['mode']} | {row['cad_seconds']:.2f} | {row['pipeline_seconds']:.2f} |")
    lines += ["", "| Quantity | A mean (s) | B mean (s) | Delta |", "|---|---:|---:|---:|"]
    def append(label, getter):
        a, b = [statistics.mean(getter(x) for x in groups[m]) for m in ("A", "B")]
        lines.append(f"| {label} | {a:.2f} | {b:.2f} | {b-a:+.2f} |")
    append("CAD build and verification", lambda x: x["cad_seconds"])
    append("Total build pipeline", lambda x: x["pipeline_seconds"])
    for name in trials[0]["phases"]:
        append(name + " (worker sum)", lambda x, n=name: x["phases"][n])
    lines += ["", "Worker sums overlap, so they are not wall time.", "",
              "| Model | A mean (s) | B mean (s) | Delta |", "|---|---:|---:|---:|"]
    for name in trials[0]["ids"]:
        append(name, lambda x, n=name: x["models"][n])
    report = "\n".join(lines) + "\n"
    (root / "results/comparison.md").write_text(report, encoding="utf-8")
    print(report, flush=True)
    if os.environ.get("GITHUB_STEP_SUMMARY"):
        with open(os.environ["GITHUB_STEP_SUMMARY"], "a", encoding="utf-8") as handle:
            handle.write(report)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("command", choices=("run", "compare"))
    parser.add_argument("root", type=Path)
    parser.add_argument("mode", choices=("A", "B"), nargs="?")
    parser.add_argument("index", type=int, choices=range(1, 5), nargs="?")
    args = parser.parse_args()
    if args.command == "run":
        require(args.mode is not None and args.index is not None, "trial arguments missing")
        run_trial(args.root.resolve(), args.mode, args.index)
    else:
        compare(args.root.resolve())


if __name__ == "__main__":
    main()
