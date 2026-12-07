"""Resolve verification sidecars outside the CAD modeling source tree."""
from pathlib import Path


def verification_path(source: Path, suffix: str) -> Path:
    """Map an owner-local cbpf entrypoint to its matching verify sidecar."""
    if suffix not in (".expected.json", ".verify.py"):
        raise ValueError(f"Unknown verification sidecar suffix: {suffix}")
    source = source.resolve()
    model_dir = next((parent for parent in source.parents
                      if parent.name == "cbpf" and (parent.parent / "ci.yml").is_file()), None)
    if model_dir is None:
        raise RuntimeError(f"CBPF source has no model owner: {source}")
    old = source.with_suffix(suffix)
    if old.exists():
        raise RuntimeError(f"Move obsolete source-adjacent verification file to verify/: {old}")
    return (model_dir.parent / "verify" / source.relative_to(model_dir)).with_suffix(suffix)
