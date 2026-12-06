"""Independent pinned production STEP comparison in the verification session."""

from __future__ import annotations

import hashlib
import json
import math
from dataclasses import asdict
from pathlib import Path
from tempfile import TemporaryDirectory

from .snapshot_batch import SnapshotBatch, query, reset_document
from .performance import phase
from .reference_occurrence_audit import ROT_TOL, audit_occurrences


def reference_bytes(source: Path, contract: dict) -> bytes:
    """Load only a model-local STEP reference and verify its pinned Git blob."""
    name = contract["file"]
    path = Path(name)
    if path.name != name or path.suffix.lower() not in (".step", ".stp"):
        raise RuntimeError("Reference STEP must be a model-local filename")
    data = source.with_name(name).read_bytes()
    blob = hashlib.sha1(f"blob {len(data)}\0".encode() + data).hexdigest()
    if blob != contract["git_blob"]:
        raise RuntimeError("Reference STEP Git blob mismatch")
    return data


def reference_translation(contract: dict) -> tuple[float, float, float]:
    """Return an explicit, finite reference-only translation in millimetres."""
    value = contract.get("translation_mm", [0, 0, 0])
    if (not isinstance(value, list) or len(value) != 3
            or any(type(axis) not in (int, float) or not math.isfinite(axis)
                   for axis in value)):
        raise RuntimeError("Reference STEP translation must be three finite numbers")
    return tuple(value)


def verify_comparison(comparison: dict, contract: dict) -> None:
    """Reject mismatched geometry, invalid comparison or excessive difference."""
    if (comparison.get("identical") is not True
            or not 0 <= comparison["deviation"]["max_mm"] <= contract["tolerance_mm"]
            or not abs(comparison["difference"]["volume_mm3"])
            <= contract["volume_tolerance_mm3"]):
        raise RuntimeError(f"Production STEP comparison failed: {comparison}")


def match_reference_bodies(candidates, references, contract):
    """Match closed world-space solids without relying on names or import order."""
    count = contract["body_count"]
    if type(count) is not int or count < 2:
        raise RuntimeError("Multi-body reference count must be an integer >= 2")
    if len(candidates) != count or len(references) != count:
        raise RuntimeError("Production STEP body count mismatch")
    if any(not body.closed for body in (*candidates, *references)):
        raise RuntimeError("Expected closed candidate and reference bodies")
    remaining = list(references)
    pairs = []
    for candidate in candidates:
        matches = [
            reference for reference in remaining
            if math.isclose(candidate.volume_mm3, reference.volume_mm3,
                            rel_tol=0, abs_tol=contract["volume_tolerance_mm3"])
            and all(len(getattr(candidate, limit)) == len(getattr(reference, limit)) == 3
                    and all(math.isclose(a, b, rel_tol=0,
                                         abs_tol=contract["tolerance_mm"])
                            for a, b in zip(getattr(candidate, limit),
                                            getattr(reference, limit), strict=True))
                    for limit in ("minimum", "maximum"))
        ]
        if len(matches) != 1:
            raise RuntimeError(
                f"Expected one world-space STEP match for {candidate.name}, got {len(matches)}"
            )
        reference = matches[0]
        remaining.remove(reference)
        pairs.append((candidate, reference))
    return pairs


def _pose_error_bound(group, candidates):
    """Conservative bound for observed relative transform roundoff (mm)."""
    radius = 0.0
    for member in group["members"]:
        body = candidates[member["candidate"]]
        origin = member["candidate_frame"]["origin"]
        radius = max(radius, math.sqrt(sum(
            max(abs(low - o), abs(high - o)) ** 2
            for low, high, o in zip(body.minimum, body.maximum, origin, strict=True))))
    return (math.sqrt(3) * group["max_position_delta_mm"]
            + 3 * group["max_rotation_delta"] * radius
            + 12 * ROT_TOL * radius)


def _verify_multi_reference(engine, backend, candidates, contract, report):
    """Check all physical pairs; optionally reuse a proved linked definition."""
    count = contract["body_count"]
    if type(count) is not int or count < 2 or len(candidates) != count:
        raise RuntimeError("Unexpected candidate body count")
    names = {body.name for body in candidates}
    if len(names) != count:
        raise RuntimeError("Candidate body names are not unique")
    bodies = engine.measure()
    if len(bodies) != 2 * count or len({body.name for body in bodies}) != len(bodies):
        raise RuntimeError("Unexpected imported STEP body inventory")
    current = {body.name: body for body in bodies}
    if any(current.get(body.name) != body for body in candidates):
        raise RuntimeError("STEP import changed a candidate body")
    references = [body for body in bodies if body.name not in names]
    pairs = match_reference_bodies(candidates, references, contract)
    report["body_count"] = count
    report["pairs"] = [{"candidate": asdict(c), "reference": asdict(r)}
                       for c, r in pairs]
    rows = {(c.name, r.name): row for (c, r), row in zip(pairs, report["pairs"], strict=True)}
    candidate_by_name = {c.name: c for c in candidates}
    reuse = contract.get("reuse_linked_definitions", False)
    if type(reuse) is not bool:
        raise RuntimeError("reuse_linked_definitions must be a boolean")
    groups = []
    if reuse:
        try:
            audit = audit_occurrences(
                list(rows), query(backend, "component.list", {}),
                query(backend, "assembly.mass_properties", {"every_placement": True}),
            )
            report["occurrence_audit"] = audit
            if audit["all_groups_eligible_for_review"]:
                groups = audit["groups"]
        except (ValueError, KeyError, TypeError, RuntimeError) as exc:
            report["occurrence_audit"] = {"status": "unsupported",
                                          "error": f"{type(exc).__name__}: {exc}"}

    def compare(key):
        row = rows[key]
        with phase("reference_compare"):
            comparison = query(backend, "inspect.compare", {
                "a": key[0], "b": key[1],
                "tolerance": contract["tolerance_mm"], "spacing": contract["spacing_mm"],
                "measure_regions": False,
            })
        row["comparison"] = comparison
        row["verification"] = "direct"
        verify_comparison(comparison, contract)
        return comparison

    # Grouping is all-or-nothing unless the representative is close to the
    # tolerance boundary; in that case compare each member directly.
    if not groups:
        for key in rows:
            compare(key)
    else:
        for group in groups:
            keys = [(m["candidate"], m["reference"]) for m in group["members"]]
            first = keys[0]
            comparison = compare(first)
            bound = _pose_error_bound(group, candidate_by_name)
            if comparison["deviation"]["max_mm"] + bound > contract["tolerance_mm"]:
                for key in keys[1:]:
                    compare(key)
                continue
            for key in keys[1:]:
                # All physical pairs were independently matched for world
                # bounds, closed inventory and volume before grouping. The
                # underlying linked bodies and relative rigid transform are
                # proved by the native occurrence audit, not by their names.
                rows[key]["verification"] = "linked-definition"
                rows[key]["comparison_reused_from"] = {
                    "candidate": first[0], "reference": first[1],
                    "candidate_definition": group["candidate_definition"],
                    "reference_definition": group["reference_definition"],
                    "representative_max_deviation_mm": comparison["deviation"]["max_mm"],
                    "pose_error_bound_mm": bound,
                }
    if any(row.get("verification") not in {"direct", "linked-definition"} for row in rows.values()):
        raise RuntimeError("Unverified physical reference pair")
    report["direct_comparisons"] = sum(row["verification"] == "direct" for row in rows.values())
    report["linked_occurrences"] = count - report["direct_comparisons"]
    report["comparison_mode"] = ("linked-definitions" if report["linked_occurrences"]
                                 else "physical-bodies")
    report["status"] = "passed"


def verify_saved_reference(*, saved: Path, source: Path, batch: SnapshotBatch,
                           contract: dict, evidence: Path) -> None:
    """Compare the default saved body in an isolated reopened native document."""
    data = reference_bytes(source, contract)
    translation = reference_translation(contract)
    engine, backend = batch.session("verify")
    trace_start = len(backend.trace)
    report = {"status": "failed", "reference_git_blob": contract["git_blob"],
              "reference_translation_mm": translation}
    try:
        with phase("reference_document_reset_open"):
            reset_document(engine, backend)
            query(backend, "doc.open", {"path": str(saved.resolve())})
        candidates = engine.measure()
        multi = "body_count" in contract
        if multi and any(translation):
            raise RuntimeError("Multi-body STEP comparison requires original world coordinates")
        if not multi:
            (candidate,) = candidates
            if not candidate.closed:
                raise RuntimeError("Expected a closed candidate")
        with TemporaryDirectory(prefix="reference-", dir=batch.workspace) as tmp:
            target = Path(tmp) / "production-reference.step"
            target.write_bytes(data)
            with phase("reference_import"):
                imported = query(backend, "file.insert_step", {
                    "path": str(target.resolve()), "name": "ProductionReference", "link": False,
                })
            if imported["content_sha256"] != hashlib.sha256(data).hexdigest():
                raise RuntimeError("Native reference import digest mismatch")
            if multi:
                _verify_multi_reference(engine, backend, candidates, contract, report)
            else:
                bodies = engine.measure()
                if len(bodies) != 2:
                    raise RuntimeError("Expected one candidate and one reference body")
                (reference,) = [body for body in bodies if body.name != candidate.name]
                if not reference.closed:
                    raise RuntimeError("Expected a closed reference")
                if not abs(candidate.volume_mm3 - reference.volume_mm3) <= contract["volume_tolerance_mm3"]:
                    raise RuntimeError("Production STEP volume mismatch")
                if any(translation):
                    query(backend, "solid.move", {
                        "bodies": [reference.name], "translate": list(translation),
                    })
                    moved = engine.measure()
                    if len(moved) != 2 or candidate not in moved:
                        raise RuntimeError("Reference translation changed the candidate")
                    (reference,) = [body for body in moved if body.name != candidate.name]
                    if not reference.closed or not abs(candidate.volume_mm3 - reference.volume_mm3) <= contract["volume_tolerance_mm3"]:
                        raise RuntimeError("Translated reference volume mismatch")
                report.update(candidate=asdict(candidate), reference=asdict(reference))
                with phase("reference_compare"):
                    comparison = query(backend, "inspect.compare", {
                        "a": candidate.name, "b": reference.name,
                        "tolerance": contract["tolerance_mm"], "spacing": contract["spacing_mm"],
                        "measure_regions": False,
                    })
                report["comparison"] = comparison
                verify_comparison(comparison, contract)
                report["status"] = "passed"
    finally:
        evidence.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
        evidence.with_name("reference-comparison-session.json").write_text(
            json.dumps(list(backend.trace[trace_start:]), indent=2, default=str) + "\n",
            encoding="utf-8")
    print(f"Native production STEP comparison: {json.dumps(report)}", flush=True)
