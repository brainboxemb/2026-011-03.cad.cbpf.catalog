"""Native length-driven rail edits and persistence."""
from __future__ import annotations

from typing import TYPE_CHECKING

from pathlib import Path
from runpy import run_path

if TYPE_CHECKING:
    from cad_model_build.verification import Body, NativeModelProbe

exercise = run_path(str(Path(__file__).resolve().parents[1] / "length_driven_checks.py"))["exercise"]


def test_length_driven_rail(model: NativeModelProbe) -> None:
    """Verify the short rail through growth and restoration with reopen."""
    exercise(model, 50, (100, 50), (100, 50))
