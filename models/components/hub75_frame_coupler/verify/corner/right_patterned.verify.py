"""One-time corrected-design qualification of the historical patterned member."""
from pathlib import Path
import runpy


def test_corrected_radius_design(model):
    verify = Path(__file__).resolve().parents[1]
    oracle = runpy.run_path(str(verify / "rounded-profile-reference.py"))
    oracle["verify_corrected_size_edits"](model, "corner-right", patterned=True)
