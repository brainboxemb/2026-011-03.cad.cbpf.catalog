"""Independent length-driven rail geometry; no imported model formulas."""
from __future__ import annotations

from typing import TYPE_CHECKING

from dataclasses import asdict
from math import isclose, pi
from pathlib import Path
from tempfile import TemporaryDirectory

from cad_model_build.snapshot_batch import query, reset_document

if TYPE_CHECKING:
    from cad_model_build.verification import Body, NativeModelProbe

SECTION = 55 * 1.25 + pi * (2.5**2 - 1.25**2)
FLAT_WIDTH = 55 + 4 * pi / 2 * (1.25 + 0.4 * 1.25)


def exercise(model: NativeModelProbe, initial: float, lengths: tuple[float, ...], checkpoints: tuple[float, ...]) -> None:
    """Verify every edited length and selected native save/reopen states."""
    (body,) = model.engine.measure()
    switch, _ = check_state(model, asdict(body), initial)
    states = model.edit_sequence(tuple(("length_mm", value) for value in lengths))
    for length, state in zip(lengths, states, strict=True):
        # NativeModelProbe measured the body after this exact edit.
        _, report = check_state(model, state.body, length, switch)
        model.edits[-1]["checks"].append(report)
        if length in checkpoints:
            with TemporaryDirectory(prefix="rail-edit-", dir=model.saved.parent) as tmp:
                path = Path(tmp) / "edited.sc"
                model.engine.save(path)
                reset_document(model.engine, model.backend)
                query(model.backend, "doc.open", {"path": str(path.resolve())})
                (reopened_body,) = model.engine.measure()
                assert reopened_body.name == state.body["name"]
                _, reopened = check_state(model, asdict(reopened_body), length, switch)
                model.edits[-1]["checks"].append({**reopened, "kind": "edited_reopen"})


def check_state(model: NativeModelProbe, body: dict, length: float, switch=None) -> tuple:
    """Use the measurement of this exact native state; never remeasure it here."""
    body_name = body["name"]
    assert body["closed"]
    for actual, expected in ((body["minimum"], (-13.5, 0, 0)),
                             (body["maximum"], (13.5, length, 18))):
        assert all(isclose(a, e, rel_tol=0, abs_tol=0.0001)
                   for a, e in zip(actual, expected, strict=True))
    rounds, longitudinal, transverse = openings(length)
    area = (len(rounds) * pi * 6.25**2
            + len(longitudinal) * (3.6 * 6.4 + pi * 3.2**2)
            + len(transverse) * (6.6 * 8.4 + pi * 4.2**2))
    assert isclose(body["volume_mm3"], SECTION * length - 1.25 * area,
                   rel_tol=0, abs_tol=0.05)
    flat = query(model.backend, "sheet.flat_pattern", {"body": body_name})
    assert flat["rule"] == "Mounting Rail M8 Rule"
    assert isclose(flat["thickness"], 1.25, rel_tol=0, abs_tol=0.0001)
    assert isclose(flat["k_factor"], 0.4, rel_tol=0, abs_tol=0.0001)
    assert len(flat["bends"]) == 4
    for bend in flat["bends"]:
        assert isclose(abs(bend["angle_deg"]), 90, rel_tol=0, abs_tol=0.0001)
        assert isclose(bend["radius"], 1.25, rel_tol=0, abs_tol=0.0001)
        assert isclose(bend["length"], length, rel_tol=0, abs_tol=0.0001)
    assert all(isclose(a, b, rel_tol=0, abs_tol=0.0001)
               for a, b in zip(sorted(flat["flat_size_mm"][:2]),
                               sorted((FLAT_WIDTH, length)), strict=True))
    faces = query(model.backend, "model.faces", {"body": body_name})["faces"]
    observed = {(round(c["origin"][0], 5), round(c["origin"][1], 5),
                 round(c["radius"], 5))
                for face in faces if (c := face.get("cylinder"))
                and any(isclose(c["radius"], r, rel_tol=0, abs_tol=0.0001)
                        for r in (6.25, 3.2, 4.2))}
    expected = ({(0, round(y, 5), 6.25) for y in rounds}
                | {(0, round(y + dy, 5), 3.2)
                   for y in longitudinal for dy in (-1.8, 1.8)}
                | {(x, round(y, 5), 4.2)
                   for y in transverse for x in (-3.3, 3.3)})
    assert observed == expected, (observed, expected)
    table = query(model.backend, "config.table", {})
    (identity,) = [row["target"]["suppress"] for row in table["targets"]
                   if "suppress" in row["target"]]
    if switch is not None:
        assert identity == switch
    feature = query(model.backend, "timeline.inspect", {"feature": identity})
    assert feature["error"] is None
    assert feature["suppressed"] == (not transverse)
    return identity, {"kind": "length_driven_rail", "length_mm": length,
                      "rounds": len(rounds), "longitudinal": len(longitudinal),
                      "transverse": len(transverse), "volume_mm3": body["volume_mm3"]}


def openings(length: float) -> tuple[list[float], list[float], list[float]]:
    """Derive physical opening stations that fit the requested length."""
    # Enumerate physical stations independently of the CAD pattern counts.
    rounds = [12.5 + 50 * i for i in range(41)
              if 12.5 + 50 * i + 6.25 <= length]
    longitudinal = [37.5 + 100 * i for i in range(21)
                    if 37.5 + 100 * i + 1.8 + 3.2 <= length]
    transverse = [87.5 + 100 * i for i in range(21)
                  if 87.5 + 100 * i + 4.2 <= length]
    return rounds, longitudinal, transverse
