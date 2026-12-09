"""Launch the released SolidCraft runtime once for a complete batch."""

from __future__ import annotations

from pathlib import Path
import os
import subprocess

from .performance import phase


def pull_runtime(repo: Path, image: str) -> None:
    """Acquire the configured runtime before launching a native batch."""
    with phase("docker_pull"):
        subprocess.run(["docker", "pull", image], cwd=repo, check=True)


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
    container_plan = "/output/" + plan_path.relative_to(output_root).as_posix()
    pythonpath = (
        f"/forge/{forge_wheel.name}:"
        "/workspace/modules/build/src"
    )
    # Bind-mounted output must remain writable by the invoking host user.
    identity = (
        ["--user", f"{os.getuid()}:{os.getgid()}", "-e", "HOME=/tmp"]
        if os.name == "posix" else []
    )
    command = [
        "docker",
        "run",
        "--rm",
        "--pull=never",
        *identity,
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
