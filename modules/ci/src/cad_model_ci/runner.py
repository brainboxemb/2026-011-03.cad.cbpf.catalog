"""Execute selected internal module tests and the CAD model batch."""

from __future__ import annotations

import os
from pathlib import Path
import subprocess
import sys

from .config import BuildSelection, ProjectConfig
from cad_model_build.config import ModelConfig

from .items import PythonModule


def _run(command: list[str], *, env: dict[str, str] | None = None) -> None:
    subprocess.run(command, check=True, env=env)


def _source_env(module_root: Path) -> dict[str, str]:
    env = dict(os.environ)
    source = str((module_root / "src").resolve())
    previous = env.get("PYTHONPATH", "")
    env["PYTHONPATH"] = source + (os.pathsep + previous if previous else "")
    return env


def test_module(module: PythonModule) -> None:
    _run(
        [
            sys.executable,
            "-m",
            "unittest",
            "discover",
            "-s",
            str(module.root / "tests"),
            "-v",
        ],
        env=_source_env(module.root),
    )


def build_models(
    *,
    repo: Path,
    build_module_root: Path,
    namespace: str,
    models: tuple[ModelConfig, ...],
    source_ref: str = "dev",
    forge_ref: str | None = None,
    verification: str = "full",
    qualification: bool = False,
    full_models: tuple[str, ...] = (),
) -> None:
    if not models:
        return

    command = [
        sys.executable,
        "-m",
        "cad_model_build",
        "--repo",
        str(repo),
        "--namespace",
        namespace,
        "--source-ref",
        source_ref,
    ]
    command.extend(["--verification", verification])
    if qualification:
        command.append("--qualification")
    if forge_ref is not None:
        command.extend(["--forge-ref", forge_ref])

    for model in models:
        command.extend(["--model", model.id])
    for owner in full_models:
        command.extend(["--full-model", owner])

    _run(command, env=_source_env(build_module_root))


def execute(
    *,
    repo: Path,
    project: ProjectConfig,
    selection: BuildSelection,
    namespace: str,
    modules: tuple[PythonModule, ...],
    models: tuple[ModelConfig, ...],
    qualification: bool = False,
) -> None:
    if "test" in selection.tasks:
        for module in modules:
            test_module(module)

    if "build" in selection.tasks:
        build_models(
            repo=repo,
            build_module_root=repo / project.modules_root / "build",
            namespace=namespace,
            models=models,
            source_ref=selection.branch,
            forge_ref=selection.forge_ref,
            verification=selection.verification or "full",
            qualification=qualification,
            **({"full_models": selection.full_models} if selection.full_models else {}),
        )
