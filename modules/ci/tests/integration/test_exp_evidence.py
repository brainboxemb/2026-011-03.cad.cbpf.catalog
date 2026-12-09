"""Inspect the actual full EXP result without running any additional CAD."""

import json
from pathlib import Path
import tempfile
import unittest

from cad_model_build.plan import require_completed_build, source_sha
from cad_model_build.verification_paths import load_expectations
from cad_model_ci.config import load_project
from cad_model_ci.items import discover_models, select
from cad_model_ci.promotion import _copy_bundle, git, receipt, validate_bundle


class ExpEvidenceIntegration(unittest.TestCase):
    def read(self, path):
        return json.loads(path.read_text(encoding="utf-8"))

    def check_wall_records(self, walls):
        self.assertTrue(walls)
        for wall in walls:
            faces = wall["faces"]
            self.assertTrue(faces)
            area = sum(face["area_mm2"] for face in faces)
            self.assertAlmostEqual(wall["area_mm2"], area)
            self.assertAlmostEqual(wall["radius_mm"], sum(
                face["area_mm2"] * face["radius_mm"] for face in faces) / area)
            for i, center in enumerate(wall["center_mm"]):
                self.assertAlmostEqual(center, sum(
                    face["area_mm2"] * face["center_mm"][i] for face in faces) / area)
            self.assertTrue(all(len(face["axis_vector"]) == 3 for face in faces))
            self.assertIn("radius_mm", wall["expected"])
            self.assertIn("expected_area_mm2", wall)
            self.assertTrue({"radius_mm", "center_mm", "axis_component", "area_absolute_mm2",
                             "area_relative", "axial_centroid_mm"} <= wall["limits"].keys())
            if wall["expected"].get("through"):
                rays = wall["bore_rays"]
                self.assertEqual(len(rays), 2)
                self.assertTrue(all(ray["hit"] is None for ray in rays))

    def test_actual_full_model_evidence_and_completion_guard(self):
        repo = Path.cwd().resolve()
        sha = source_sha(repo)
        project = load_project(repo)
        scope = repo / "build/exp"
        plan = self.read(scope / "build-plan.json")
        self.assertEqual(plan["source_sha"], sha)
        self.assertEqual(plan["namespace"], "exp")
        self.assertEqual(plan["verification"], "full")
        require_completed_build(scope, plan)
        host = self.read(scope / "host-performance.json")
        self.assertRegex(host["runtime_image"]["id"], r"^sha256:[0-9a-f]{64}$")
        self.assertIn("prepare_runtime", host["phases"])
        self.assertEqual([row["id"] for row in plan["models"]], ["bolted-flange"])

        models = select(discover_models(repo, project), None)
        self.assertEqual([model.id for model in models], ["bolted-flange"])
        model = scope / "models/bolted-flange"
        checks = self.read(model / "model-checks.json")
        self.assertEqual(checks["selected_tests"], list(models[0].verification["model"]))
        self.assertEqual(len(checks["tests"]), 9)
        edits = [edit for test in checks["tests"] for edit in test["edits"]]
        self.assertEqual(len(edits), 16)
        for edit in edits:
            cylinders = [check["observed"] for check in edit["checks"]
                         if check["kind"] == "cylindrical_walls"]
            self.assertEqual(len(cylinders), 1)
            self.check_wall_records(cylinders[0])
        nominal = self.read(model / "parameter-verification.json")
        self.check_wall_records(nominal["before_cylindrical_walls"])
        contract = load_expectations(models[0].root / "verify/model.expected.yml")
        commands = self.read(model / "solidcraft.json")["commands"]
        for name, count in contract["native_commands"].items():
            self.assertEqual(sum(row["command"] == name for row in commands), count)

        # The real build data is copied into a temporary experimental bundle.
        # This receipt is not a permanent source-lane acceptance or release.
        expected = receipt(project, sha, git(repo, "rev-parse", "HEAD^{tree}"),
                           None, (), models)
        with tempfile.TemporaryDirectory() as tmp:
            bundle = Path(tmp) / "exp-fixture"
            _copy_bundle(repo, project, expected, bundle, namespace="exp")
            validate_bundle(repo, bundle, expected, project, namespace="exp")
            path = bundle / "host-performance.json"
            altered = self.read(path)
            altered["plan_sha256"] = "0" * 64
            path.write_text(json.dumps(altered), encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "completion report"):
                validate_bundle(repo, bundle, expected, project, namespace="exp")
        self.assertEqual(source_sha(repo), sha)
        print("Actual EXP evidence: 9 test functions, 16 edits, measured cylinder faces, "
              "limits, rays and commands checked; complete temporary bundle validated; "
              "altered digest rejected; no additional CAD", flush=True)


if __name__ == "__main__":
    unittest.main()
