"""One-off same-host HUB75 timing diagnostic. Never merge this module."""

from collections import Counter
import hashlib
import json
from pathlib import Path
import subprocess


def _read(path):
    return json.loads(path.read_text(encoding="utf-8"))


def _blob(path):
    raw = path.read_bytes()
    return hashlib.sha1(f"blob {len(raw)}\0".encode() + raw).hexdigest()


def _floors(report):
    return sum("floor_hit_mm" in wall
               for body in report.get("cylindrical_walls", [])
               for wall in body["walls"])


def _observe(root, plan, mode):
    profile = _read(root / "performance.json")
    sessions = _read(root / "native-batch-sessions.json")
    rows = {row["id"]: row for row in plan["models"]}
    models = {row["id"]: row for row in profile["models"]}
    if (profile["status"] != "passed" or sessions["status"] != "passed"
            or profile["source_sha"] != plan["source_sha"]
            or profile["forge"] != plan["forge"]
            or profile["solidcraft"] != plan["solidcraft"]
            or profile["verification"] != "full"
            or set(rows) != {"hub75-panel", "hub75-panel-basic"}
            or set(rows) != set(models)):
        raise RuntimeError("paired diagnostic qualification inventory mismatch")

    signature = {}
    metrics = {}
    for variant, row in rows.items():
        model = models[variant]
        directory = (root / row["commands"]).parent
        params = _read(directory / "parameter-verification.json")
        scope = _read(directory / "verification-scope.json")
        measurements = _read(directory / "measurements.json")
        commands = Counter(c["command"] for c in _read(root / row["commands"])["commands"])
        edits = params["edits"]
        reopens = sum(e.get("after_persistence") == "passed" for e in edits)
        detailed = variant == "hub75-panel"
        if (model["status"] != "passed" or params["status"] != "passed"
                or scope["profile"] != "full" or scope["qualification"] != "performed"
                or len(edits) != (10 if detailed else 0)
                or reopens != (4 if detailed else 0)
                or len(measurements) != (8 if detailed else 1)
                or not all(body["closed"] for body in measurements)):
            raise RuntimeError(f"incomplete independent qualification: {variant}")
        floors = []
        if detailed:
            reports = [_read(directory / "assembly-verification.json"), params["before_assembly"]]
            for edit in edits:
                reports.append(edit["after_assembly"])
                if edit.get("after_persistence") == "passed":
                    reports.append(edit["after_assembly_reopened"])
            floors = [_floors(report) for report in reports]
            if floors != [6] * 16 or commands["solid.hole"] != (24 if mode == "A" else 18):
                raise RuntimeError(f"incomplete bore-floor or construction evidence: {floors}, {commands}")
        signature[variant] = {
            "scope": scope, "body_count": len(measurements),
            "edits": [e["requested_changes"] for e in edits],
            "reopens": reopens, "floors": floors,
            "inspection_calls": {name: model["direct_rpc"].get(name, {}).get("count", 0)
                                 for name in ("model.faces", "view.pick",
                                              "inspect.interference", "assembly.mass_properties")},
        }
        metrics[variant] = {
            "elapsed_seconds": model["elapsed_seconds"],
            "model_creation_seconds": model["phases"]["execute_model"]["elapsed_seconds"],
            "parameter_change_seconds": model["phases"].get("parameter_edit", {}).get("elapsed_seconds", 0),
            "recomputed": sum(e["change"]["recomputed"] for e in edits),
            "restored": sum(e["change"].get("restored", 0) for e in edits),
            "commands": dict(commands),
        }
    return signature, {
        "cad_seconds": profile["elapsed_seconds"],
        "workers": profile["actual_workers"],
        "environment": profile["environment"],
        "models": metrics,
    }


def run_paired(repo, output_root, plan_path, command):
    """Run four exact full checks on one host; final B is ordinary branch output."""
    plan = _read(plan_path)
    source = repo / "models/components/hub75_panel/cbpf/HubPanel.py"
    original = repo / "docs/dhf/diagnostics/hub75-original.py"
    blobs = {"A": _blob(original), "B": _blob(source)}
    if blobs != {"A": "d1fce26a5c947bc369a7b8c7f539e1035e0fcbeb",
                 "B": "646fcf54399d992c86e3357b86cf9c3d1f1c01f0"}:
        raise RuntimeError(f"unexpected diagnostic source blobs: {blobs}")
    baseline = None
    environment = None
    rows = []
    for index, mode in enumerate(("B", "A", "A", "B"), 1):
        root = output_root if index == 4 else output_root / "paired" / f"trial-{index}-{mode}"
        root.mkdir(parents=True, exist_ok=True)
        local_plan = root / plan_path.name
        if local_plan != plan_path:
            local_plan.write_bytes(plan_path.read_bytes())
        args = list(command)
        args[-1] = "/output/" + local_plan.relative_to(output_root).as_posix()
        if mode == "A":
            at = args.index("-w")
            args[at:at] = ["-v", f"{original.resolve()}:/workspace/{source.relative_to(repo)}:ro"]
        print(f"HUB75 paired trial {index} {mode} {blobs[mode]}", flush=True)
        subprocess.run(args, cwd=repo, check=True)
        signature, metrics = _observe(root, plan, mode)
        current_environment = (metrics["environment"], metrics["workers"])
        if baseline is None:
            baseline, environment = signature, current_environment
        elif signature != baseline or current_environment != environment:
            raise RuntimeError("paired diagnostic inspection scope or environment changed")
        row = {"index": index, "mode": mode, "model_blob": blobs[mode],
               "signature_sha256": hashlib.sha256(json.dumps(signature, sort_keys=True).encode()).hexdigest(),
               **metrics}
        rows.append(row)
        print("HUB75 paired result: " + json.dumps(row), flush=True)
    (output_root / "paired-summary.json").write_text(json.dumps(rows, indent=2) + "\n", encoding="utf-8")
    print("HUB75 paired summary: " + json.dumps(rows), flush=True)
