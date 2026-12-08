"""Adapter for the independently rebuilt Forge engine.

Native identifiers are observed during execution, not assumed replayable.
"""
from __future__ import annotations

import json
from dataclasses import asdict
from pathlib import Path

from .measurements import verify_measurements
from .verification_paths import load_expectations, verification_path
from .drawing_artifacts import export_declared_drawings
from .model_probe import load_shared_assembly_checks, verify_model_checks
from .assembly_verification import observe_assembly
from .performance import phase
from .parameter_verification import verify_current_parameters, verify_saved_parameters
from .snapshot_batch import SnapshotBatch, reset_document, research_edit_profile
from .reference_verification import verify_saved_reference
from .joint_verification import verify_current_joint, verify_saved_joint


def execute_model(*, source: Path, saved: Path, commands: Path,
                  batch: SnapshotBatch, verification: str = "full") -> None:
    """Compile and execute once; persist per-document neutral and wire evidence."""
    if verification not in ("baseline", "focused", "full"):
        raise ValueError("invalid native verification mode")
    engine, backend = batch.session("build")
    trace_start = len(backend.trace)
    with phase("build_document_reset"):
        document_id = reset_document(engine, backend)
    batch.models.append({"source": str(source), "document_id": document_id})
    authored_start = len(backend.trace)
    with phase("load_model"):
        model = engine.load_file_model(source)
        _write(commands.with_name("ir.json"), model.to_dict())
    try:
        with phase("execute_model"):
            result = engine.execute(model)
            if result.simulated:
                raise RuntimeError("Native model execution must not be simulated")
        if getattr(model, "drawings", ()):
            with phase("drawing_artifacts"):
                export_declared_drawings(engine, model, saved.parent)
        with phase("measure_save"):
            measurements = engine.measure()
            engine.save(saved)
    finally:
        _write(commands.with_name("session.json"), list(backend.trace[trace_start:]))
    measured = [asdict(body) for body in measurements]
    _write(commands.with_name("measurements.json"), measured)
    print(f"Measured {len(measured)} bodies: {source.name} (measurements.json)", flush=True)
    expectation = verification_path(source, ".expected.yml")
    has_model_checks = verification_path(source, ".verify.py").is_file()
    run_model_checks = verification == "focused" or (verification == "full" and has_model_checks)
    if (run_model_checks or has_model_checks) and not expectation.is_file():
        raise RuntimeError("Focused verification needs a model contract")
    shared_checks = None
    if expectation.is_file():
        contract = load_expectations(expectation)
        required_checks = contract.get("model_checks", False)
        if type(required_checks) is not bool:
            raise RuntimeError("model_checks must be a boolean")
        if required_checks and not has_model_checks:
            raise RuntimeError("Model contract requires its model-owned Python tests")
        verify_measurements(measured, contract)
        print(f"Native geometry verified: {expectation}", flush=True)
        if "joint_motion" in contract:
            with phase("joint_baseline"):
                joint_baseline = verify_current_joint(backend, measured, contract)
                _write(commands.with_name("joint-baseline.json"), joint_baseline)
            if verification == "full":
                with phase("joint_motion"):
                    verify_saved_joint(saved=saved, batch=batch, contract=contract,
                                       baseline=joint_baseline,
                                       evidence=commands.with_name("joint-verification.json"))
        assembly_before = None
        if "assembly" in contract:
            assembly_before = observe_assembly(
                backend, measured, contract["assembly"],
                tolerance_mm=contract["tolerance_mm"],
                tolerance_mm3=contract["tolerance_mm3"],
            )
            _write(commands.with_name("assembly-verification.json"), assembly_before)
            if "parameters" not in contract:
                raise RuntimeError("Assembly contract requires explicit parameters (empty for fixed models)")
        # Paired full checks on fresh documents from the same saved model.
        # Alternate pass order for V2, retain both raw reports separately.
        study = verification == "full" and any(
            owner in source.parts for owner in ("wood_leddisplay_V1", "wood_leddisplay_V2", "simple_mft_assembly"))
        if study:
            model_id = source.parent.parent.name
            modes = ("profile", "direct") if model_id == "wood_leddisplay_V2" else ("direct", "profile")
            rows = {mode: [] for mode in modes}
            for mode in modes:
                output = commands if mode == "direct" else commands.parent / "research-profile" / commands.name
                output.parent.mkdir(parents=True, exist_ok=True)
                # Separate fresh native processes for both paired passes.
                with SnapshotBatch(batch.workspace, import_paths=batch.import_paths,
                                   allowed_paths=batch.allowed_paths) as fresh:
                    with research_edit_profile(model_id, mode, rows[mode]):
                        checks = _verify_parameters_and_model(
                            source, saved, output, fresh, verification, contract, assembly_before,
                            has_model_checks, run_model_checks)
                if mode == "direct":
                    shared_checks = checks
            if not rows["direct"] or [r["request"] for r in rows["direct"]] != [r["request"] for r in rows["profile"]]:
                raise RuntimeError("Research replay did not use identical ordered parameter edits")
            _write(commands.with_name("research-edit-profile.json"), rows)
            print(f"EDIT_PROFILE_PAIRED {model_id}: {len(rows['direct'])} identical edits", flush=True)
        else:
            shared_checks = _verify_parameters_and_model(
                source, saved, commands, batch, verification, contract, assembly_before,
                has_model_checks, run_model_checks)
        if verification == "full" and "reference_step" in contract:
            with phase("reference_verification"):
                verify_saved_reference(saved=saved, source=source, batch=batch,
                                       contract=contract["reference_step"],
                                       evidence=commands.with_name("reference-comparison.json"))
    evidence = list(backend.trace[authored_start:])
    observed = [
        entry["request"]["params"]["arguments"]
        for entry in evidence
        if entry.get("request", {}).get("method") == "tools/call"
        and entry["request"]["params"].get("name") == "execute"
    ]
    if expectation.is_file() and "native_commands" in contract:
        from collections import Counter

        counts = Counter(entry["command"] for entry in observed)
        for name, count in contract["native_commands"].items():
            if counts[name] != count:
                raise RuntimeError(f"Expected {count} native {name}, got {counts[name]}")
        print(f"Native command counts verified: {len(contract['native_commands'])} assertions", flush=True)
    _write(commands.with_name("verification-scope.json"), {
        "profile": verification,
        "model_contract": expectation.is_file(),
        "model_checks": run_model_checks,
        "model_checks_execution": ("shared-assembly-edits" if shared_checks else
                                   "independent" if run_model_checks else "not_requested"),
        "qualification": ("deferred" if verification != "full" else
                          "performed" if expectation.is_file() else "no-contract"),
    })
    _write(commands, {
        "format": "forge-dev-observed-native-commands",
        "replayable": False,
        "commands": observed,
    })


def _verify_parameters_and_model(source, saved, commands, batch, verification, contract,
                                 assembly_before, has_model_checks, run_model_checks):
    shared_checks = None
    if "parameters" in contract:
        if verification == "full":
            if has_model_checks and assembly_before is not None:
                shared_checks = load_shared_assembly_checks(
                    source, contract, assembly_before, commands.with_name("model-checks.json"))
            extra = {"on_assembly_edit": shared_checks.observe} if shared_checks else {}
            try:
                with phase("parameter_verification"):
                    verify_saved_parameters(saved=saved, batch=batch, contract=contract,
                                            evidence=commands.with_name("parameter-verification.json"),
                                            assembly_before=assembly_before, **extra)
                if shared_checks:
                    shared_checks.finish()
            finally:
                if shared_checks:
                    shared_checks.write()
        else:
            with phase("baseline_parameter_verification"):
                _write(commands.with_name("parameter-baseline.json"),
                       verify_current_parameters(backend, measured, contract))
    if run_model_checks and shared_checks is None:
        with phase("focused_model_checks"):
            verify_model_checks(saved=saved, source=source, batch=batch,
                                contract=contract, assembly_before=assembly_before,
                                evidence=commands.with_name("model-checks.json"))
    return shared_checks


def _write(path: Path, value: object) -> None:
    path.write_text(json.dumps(value, indent=2, default=str) + "\n", encoding="utf-8")
