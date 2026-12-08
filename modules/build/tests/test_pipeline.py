import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from cad_model_build.config import BuildConfigError, ForgePin, ProjectConfig, SolidCraftPin
from cad_model_build.pipeline import execute


class PipelineTests(unittest.TestCase):
    def project(self):
        return ProjectConfig(
            stable_branch="main",
            development_branch="dev",
            build_branch="build",
            forge=ForgePin("brainboxemb/lib.py.cad.cbpf", "a" * 40, "step0121"),
            solidcraft=SolidCraftPin(
                "ghcr.io/brainboxemb/cad-solidcraft:v0.3.5",
                "0.48.1",
            ),
            models_root=Path("models"),
            output_root=Path("build"),
        )

    def test_invalid_forge_qualification_ref_is_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            with self.assertRaisesRegex(
                BuildConfigError,
                "exact 40-character lowercase commit SHA",
            ):
                execute(
                    repo=Path(tmp),
                    namespace="dev",
                    selected_ids=(),
                    forge_ref="exp",
                )

    @patch("cad_model_build.pipeline.discover_models")
    @patch("cad_model_build.pipeline.load_project")
    @patch("cad_model_build.plan.source_sha", return_value="b" * 40)
    def test_supplied_inventory_does_not_read_configuration_again(self, _sha, load, discover):
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp)
            path = execute(repo=repo, namespace="dev", selected_ids=(),
                           project=self.project(), models=())
            self.assertEqual(json.loads(path.read_text())["models"], [])
            load.assert_not_called()
            discover.assert_not_called()

    @patch("cad_model_build.pipeline.run_native_batch")
    @patch("cad_model_build.pipeline.build_wheel")
    @patch("cad_model_build.pipeline.write_plan")
    @patch("cad_model_build.pipeline.resolve_plan")
    @patch("cad_model_build.pipeline.discover_models", return_value=())
    @patch("cad_model_build.pipeline.load_project")
    def test_empty_selection_writes_plan_without_forge_or_docker(
        self,
        load_project,
        _discover,
        resolve_plan,
        write_plan,
        build_wheel,
        run_native,
    ):
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp)
            load_project.return_value = self.project()
            resolve_plan.return_value = {"models": []}
            expected = repo / "build/dev/build-plan.json"
            write_plan.return_value = expected

            actual = execute(repo=repo, namespace="dev", selected_ids=())

            self.assertEqual(actual, expected)
            build_wheel.assert_not_called()
            run_native.assert_not_called()

    @patch("cad_model_build.pipeline.attach_drawing_artifacts")
    @patch("cad_model_build.pipeline.run_native_batch")
    @patch("cad_model_build.pipeline.build_wheel")
    @patch("cad_model_build.pipeline.write_plan")
    @patch("cad_model_build.pipeline.resolve_plan")
    @patch("cad_model_build.pipeline.discover_models", return_value=())
    @patch("cad_model_build.pipeline.load_project")
    def test_non_empty_selection_runs_one_native_batch_and_attaches_drawings(
        self,
        load_project,
        _discover,
        resolve_plan,
        write_plan,
        build_wheel,
        run_native,
        attach,
    ):
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp)
            project = self.project()
            load_project.return_value = project
            resolve_plan.return_value = {"models": [{"id": "box"}]}
            expected = repo / "build/dev/build-plan.json"
            write_plan.return_value = expected
            wheel = repo / "cbpf.whl"
            build_wheel.return_value = wheel

            actual = execute(
                repo=repo,
                namespace="dev",
                source_ref="issue/review",
                selected_ids=("box",),
            )

            self.assertEqual(actual, expected)
            self.assertEqual(
                resolve_plan.call_args.kwargs["source_ref"],
                "issue/review",
            )
            self.assertIsNone(resolve_plan.call_args.kwargs["forge_ref"])
            self.assertEqual(build_wheel.call_args.args[0], project.forge)
            run_native.assert_called_once()
            attach.assert_called_once_with(repo / "build/dev", resolve_plan.return_value)
            profile = json.loads((repo / "build/dev/host-performance.json").read_text())
            self.assertEqual(profile["status"], "passed")
            self.assertEqual(profile["variant_count"], 1)
            self.assertIn("forge_wheel", profile["phases"])
            self.assertNotIn("forge_compile", profile["phases"])


if __name__ == "__main__":
    unittest.main()
