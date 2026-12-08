"""Launch the released SolidCraft runtime once for a complete batch."""

from __future__ import annotations

from pathlib import Path
import subprocess

from .performance import phase


def run_native_batch(
    *,
    repo: Path,
    output_root: Path,
    plan_path: Path,
    forge_wheel: Path,
    image: str,
    solidcraft_version: str,
    allowed_paths: tuple[str, ...] = (),
) -> None:
    if allowed_paths not in ((), ("/usr/share/fonts",)):
        raise ValueError("unapproved SolidCraft allowed_paths")
    with phase("docker_pull"):
        subprocess.run(["docker", "pull", image], cwd=repo, check=True)

    container_plan = "/output/" + plan_path.relative_to(output_root).as_posix()
    pythonpath = (
        f"/forge/{forge_wheel.name}:"
        "/workspace/modules/build/src"
    )
    command = [
        "docker",
        "run",
        "--rm",
        "--pull=never",
        "-e",
        f"PYTHONPATH={pythonpath}",
        "-e",
        f"EXPECTED_SOLIDCRAFT_VERSION={solidcraft_version}",
        "-e",
        "SOLIDCRAFT_GPU=cpu",
        "-e",
        "CBPF_SOLIDCRAFT_ALLOWED_PATHS=" + ":".join(allowed_paths),
        "-v",
        f"{repo.resolve()}:/workspace:ro",
        "-v",
        f"{output_root.resolve()}:/output",
        "-v",
        f"{forge_wheel.parent.resolve()}:/forge:ro",
        "-w",
        "/workspace",
        image,
        "python",
        "-m",
        "cad_model_build.runtime",
        "--plan",
        container_plan,
    ]
    with phase("docker_run"):
        subprocess.run(command, cwd=repo, check=True)
        # Non-production diagnostic: reuse the existing independent numeric
        # retained-source replay with two additional discrete mount positions.
        oracle = """
import importlib.util
from pathlib import Path
source = Path('/workspace/models/components/hub75_panel/detailed/cbpf/reference-replay.py')
spec = importlib.util.spec_from_file_location('retained_hub75', source)
replay = importlib.util.module_from_spec(spec)
spec.loader.exec_module(replay)
replay.STATES = {'default': {}, 'mount_x_71': {'mount_x': 71.0},
                 'mount_y_151': {'mount_y': 151.0}}
replay.generate(Path('/output/mount-position-oracle'))
"""
        diagnostic = command[:-4] + ["-c", oracle]
        subprocess.run(diagnostic, cwd=repo, check=True)
