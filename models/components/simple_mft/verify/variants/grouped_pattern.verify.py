"""Use the same independent verification for each trial construction."""
from pathlib import Path
from runpy import run_path

test_feature_pattern_edits = run_path(
    str(Path(__file__).resolve().parents[1] / "feature_pattern_checks.py")
)["test_feature_pattern_edits"]
