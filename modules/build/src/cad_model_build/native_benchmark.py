"""Temporary host repeated A/B/B/A diagnostic adapted from the S85 and #159 benchmarks.

No production entrypoint or acceptance rule is changed by a diagnostic result.
The read-only candidate overlay changes exactly one source file per B trial.
"""
from collections import Counter
import hashlib
import json
from pathlib import Path
import subprocess
from time import perf_counter

def _json(path):
    return json.loads(path.read_text(encoding="utf-8"))

def _write(path, value):
    path.write_text(json.dumps(value, indent=2) + "\n", encoding="utf-8")

def signature(root: Path, container_root: Path, plan: dict, performance: dict, sessions: dict) -> dict:
    """Compare exact model, verification, ray and observed command inventory."""
    expected = [r["id"] for r in plan["models"]]
    if (performance["status"] != "passed" or sessions["status"] != "passed"
            or performance.get("verification") != plan["verification"]
            or performance["source_sha"] != plan["source_sha"]
            or performance["forge"] != plan["forge"]
            or performance["solidcraft"] != plan["solidcraft"]
            or [m["id"] for m in performance["models"]] != expected
            or sessions["version_probe_invocations"] != 1):
        raise RuntimeError("benchmark qualification inventory mismatch")
    profiles = {m["id"]: m for m in performance["models"]}
    result = {}
    for row in plan["models"]:
        variant = row["id"]
        commands = root / row["commands"]
        directory = commands.parent
        native = _json(commands)
        geometry = _json(directory / "measurements.json")
        observed = {
            "commands": [c["command"] for c in native["commands"]],
            "body_count": len(geometry),
            "closed": [body["closed"] for body in geometry],
            "rpc": {name: {"count": v["count"], "items": v.get("items", 0)}
                    for name, v in profiles[variant]["direct_rpc"].items()},
        }
        if profiles[variant]["status"] != "passed":
            raise RuntimeError(f"unqualified model {variant}")
        params_path = directory / "parameter-verification.json"
        if params_path.is_file():
            params = _json(params_path)
            if params["status"] != "passed":
                raise RuntimeError(f"unqualified parameter verification {variant}")
            observed["parameter_edits"] = len(params["edits"])
            observed["edited_reopens"] = sum(row.get("after_persistence") == "passed"
                                               for row in params["edits"])
            if variant == "hub75-panel":
                reports = [_json(directory / "assembly-verification.json"),
                           params["before_assembly"]]
                for edit in params["edits"]:
                    reports.append(edit["after_assembly"])
                    if "after_assembly_reopened" in edit:
                        reports.append(edit["after_assembly_reopened"])
                floor_counts = [sum("floor_hit_mm" in wall
                                   for row in report.get("cylindrical_walls", [])
                                   for wall in row["walls"]) for report in reports]
                if floor_counts != [6] * 11:
                    raise RuntimeError(f"incomplete finite bore evidence: {floor_counts}")
                observed["floor_counts"] = floor_counts
        ref_path = directory / "reference-comparison.json"
        if ref_path.is_file():
            ref = _json(ref_path)
            if ref["status"] != "passed":
                raise RuntimeError(f"unqualified reference comparison {variant}")
            observed["reference_git_blob"] = ref["reference_git_blob"]
            observed["reference_proof"] = {k: ref[k] for k in ("passed_pairs", "direct_comparisons", "profile_comparisons", "linked_comparisons") if k in ref}
        scope = _json(directory / "verification-scope.json")
        if scope["profile"] != "full" or scope["qualification"] != "performed":
            raise RuntimeError(f"incomplete benchmark qualification {variant}")
        observed["scope"] = scope
        checks_path = directory / "model-checks.json"
        if checks_path.is_file():
            checks = _json(checks_path)
            if checks["status"] != "passed":
                raise RuntimeError(f"unqualified model checks {variant}")
            observed["model_checks"] = [(t["name"], t["status"], len(t["edits"]))
                                        for t in checks["tests"]]
        artifacts = [p for p in row["native"].values() if p]
        artifacts += [s["path"] for s in row.get("snapshots", [])]
        for path in artifacts:
            target = root / path
            if not target.is_file() or target.stat().st_size == 0:
                raise RuntimeError(f"missing benchmark artifact: {path}")
        observed["artifacts"] = artifacts
        result[variant] = observed
    snapshots = sorted(str(Path(s["path"]).relative_to(container_root)) for s in sessions["native_snapshots"])
    return {"variants": result, "snapshots": snapshots,
            "snapshot_cli_invocations": len(sessions["snapshot_cli_invocations"])}



def git_blob(path):
    raw = path.read_bytes()
    return hashlib.sha1(f"blob {len(raw)}\0".encode() + raw).hexdigest()


def benchmark(repo, output_root, plan_path, command):
    plan = _json(plan_path)
    root = plan_path.parent
    original = repo / "models/components/hub75_panel/cbpf/HubPanel.py"
    grouped = repo / "docs/changes/diagnostics/hub75-grouped.py"
    sources = {"A": git_blob(original), "B": git_blob(grouped)}
    if sources != {"A": "d1fce26a5c947bc369a7b8c7f539e1035e0fcbeb",
                   "B": "646fcf54399d992c86e3357b86cf9c3d1f1c01f0"}:
        raise RuntimeError(f"Unexpected benchmark source blobs: {sources}")
    sequence = ["A", "B", "B", "A", "A", "B", "B", "A"]
    summary = {"schema": 1, "source_sha": plan["source_sha"],
               "forge": plan["forge"], "solidcraft": plan["solidcraft"],
               "sources": sources, "sequence": sequence, "runs": [],
               "status": "failed", "note": "diagnostic only; B uses one read-only source overlay"}
    report_root = root / "hub75-benchmark"
    report_root.mkdir()
    semantic_baseline = None
    commands_by_mode = {}
    environment = None
    try:
        for index, mode in enumerate(sequence, 1):
            # The final A runs at the ordinary output path. Other runs remain
            # isolated, so the existing host pipeline reads its normal outputs.
            work = root if index == len(sequence) else report_root / f"trial-{index}-{mode}"
            work.mkdir(parents=True, exist_ok=True)
            local_plan = work / plan_path.name
            _write(local_plan, plan)
            container_path = Path("/output") / local_plan.relative_to(output_root)
            args = list(command)
            args[-1] = str(container_path)
            if mode == "B":
                at = args.index("-w")
                args[at:at] = ["-v", f"{grouped.resolve()}:/workspace/{original.relative_to(repo)}:ro"]
            row = {"index": index, "mode": mode, "model_blob": sources[mode],
                   "status": "failed"}
            summary["runs"].append(row)
            print(f"HUB75 A/B starting {index} {mode} {sources[mode]}", flush=True)
            started = perf_counter()
            try:
                subprocess.run(args, cwd=repo, check=True)
            finally:
                row["host_run_seconds"] = perf_counter() - started
                _write(root / "hub75-benchmark.json", summary)
            profile = _json(work / "performance.json")
            sessions = _json(work / "native-batch-sessions.json")
            raw_signature = signature(work, container_path.parent, plan, profile, sessions)
            # Authored commands are the intentional change, not the oracle.
            # Keep their counts as evidence, compare everything else exactly.
            counters = {}
            for variant, data in raw_signature["variants"].items():
                counters[variant] = dict(Counter(data.pop("commands")))
            if semantic_baseline is None:
                semantic_baseline = raw_signature
                environment = profile["environment"]
            elif semantic_baseline != raw_signature or environment != profile["environment"]:
                raise RuntimeError("HUB75 A/B independent verification inventory or environment differs")
            if mode in commands_by_mode and counters != commands_by_mode[mode]:
                raise RuntimeError("Repeated source did not retain the same command inventory")
            commands_by_mode[mode] = counters
            row.update(status="passed", native_seconds=profile["elapsed_seconds"],
                       environment=profile["environment"], workers=profile["actual_workers"],
                       signature_sha256=hashlib.sha256(json.dumps(raw_signature, sort_keys=True).encode()).hexdigest(),
                       variants=[{"id": m["id"], "elapsed_seconds": m["elapsed_seconds"],
                                  "execute_model_seconds": m["phases"]["execute_model"]["elapsed_seconds"],
                                  "parameter_edit_seconds": m["phases"].get("parameter_edit", {}).get("elapsed_seconds", 0),
                                  "commands": counters[m["id"]]} for m in profile["models"]])
            _write(report_root / f"trial-{index}-signature.json", raw_signature)
            _write(report_root / f"trial-{index}-performance.json", profile)
            _write(root / "hub75-benchmark.json", summary)
            print(f"HUB75 A/B result: {json.dumps(row)}", flush=True)
        summary["status"] = "passed"
    finally:
        _write(root / "hub75-benchmark.json", summary)
        print(f"HUB75 A/B summary: {json.dumps(summary)}", flush=True)
