import json
import os
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from cad_model_ci.config import BuildSelection, ForgeDependency, ProjectConfig
from cad_model_ci.items import discover_models
from cad_model_ci.promotion import (BUNDLE, RECEIPT, retain_full_publication,
                                    stage_bundle, validate_bundle)


class PromotionBundleTests(unittest.TestCase):
    def write(self, path, value):
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps(value), encoding="utf-8")

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.project = ProjectConfig("main", "dev", ForgeDependency("owner/repo", "pin", "step0107"),
                                     Path("modules"), Path("models"), Path("build"))
        self.output = self.root / "build"
        self.scope = self.output / "main"
        self.expected = {"source_sha": "source", "cbpf_pin": "pin",
                         "cbpf_snapshot": "step0107", "models": ["box"]}
        self.owner = self.root / "models/box"
        self.source = self.owner / "cbpf/model.py"
        self.verify_source = self.owner / "verify/model.py"
        self.source.parent.mkdir(parents=True)
        self.verify_source.parent.mkdir(parents=True)
        self.runtime = {"image": "example/runtime:v1", "version": "0.57.0",
                        "allowed_paths": ["/usr/share/fonts"]}
        self.write(self.root / "ci.yml", {"dependencies": {"solidcraft": self.runtime}})
        self.source.write_text("# geometry")
        self.write(self.owner / "ci.yml", {"schema": 1, "id": "box",
                                                   "builder": "forge", "source": "cbpf/model.py"})
        self.write(self.verify_source.with_suffix(".expected.json"),
                   {"parameters": {}, "reference_step": {}, "assembly": {}})
        self.verify_source.with_suffix(".verify.py").write_text("# tests")
        self.write(self.output / RECEIPT, self.expected)
        self.write(self.scope / "build-plan.json", {
            "namespace": "main", "source_sha": "source", "verification": "full",
            "forge": {"repository": "owner/repo", "version": "pin", "snapshot": "step0107"},
            "solidcraft": self.runtime,
            "models": [{"id": "box", "owner": "box", "verification": "full",
                        "built_source_sha": "source", "source": "models/box/cbpf/model.py",
                        "root": "models/box"}],
        })
        self.model = self.scope / "models/box"
        self.write(self.model / "verification-scope.json", {
            "profile": "full", "model_contract": True, "qualification": "performed",
            "model_checks": True,
        })
        self.write(self.model / "measurements.json", [])
        self.write(self.model / "assembly-verification.json", {})
        for name in ("parameter-verification.json", "reference-comparison.json", "model-checks.json"):
            self.write(self.model / name, {"status": "passed"})

    def test_stage_and_validate_full_evidence(self):
        stage_bundle(self.root, self.project, self.expected)
        bundle = self.output / BUNDLE
        validate_bundle(self.root, bundle, self.expected, self.project)
        self.assertTrue((bundle / "models/box/reference-comparison.json").is_file())

    def test_missing_or_failed_model_evidence_rejected(self):
        self.write(self.model / "reference-comparison.json", {"status": "failed"})
        with self.assertRaises(ValueError):
            stage_bundle(self.root, self.project, self.expected)

    def test_migrated_contract_and_model_checks_cannot_be_omitted(self):
        stage_bundle(self.root, self.project, self.expected)
        bundle = self.output / BUNDLE
        (bundle / "models/box/model-checks.json").unlink()
        with self.assertRaises(FileNotFoundError):
            validate_bundle(self.root, bundle, self.expected, self.project)

    def test_obsolete_adjacent_contract_is_rejected(self):
        stage_bundle(self.root, self.project, self.expected)
        self.write(self.source.with_suffix(".expected.json"), {})
        with self.assertRaisesRegex(ValueError, "Obsolete"):
            validate_bundle(self.root, self.output / BUNDLE, self.expected, self.project)

    def test_wrong_runtime_pin_or_font_scope_is_rejected(self):
        stage_bundle(self.root, self.project, self.expected)
        bundle = self.output / BUNDLE
        plan_path = bundle / "build-plan.json"
        plan = json.loads(plan_path.read_text())
        for override in ({"version": "0.54.1"}, {"allowed_paths": ["/"]}):
            self.write(plan_path, {**plan, "solidcraft": {**self.runtime, **override}})
            with self.assertRaisesRegex(ValueError, "runtime configuration"):
                validate_bundle(self.root, bundle, self.expected, self.project)

    def test_receipt_only_cannot_be_reused(self):
        bundle = self.output / BUNDLE
        self.write(bundle / RECEIPT, self.expected)
        with self.assertRaises(FileNotFoundError):
            validate_bundle(self.root, bundle, self.expected, self.project)

    def test_wrong_source_and_wrong_profile_rejected(self):
        stage_bundle(self.root, self.project, self.expected)
        bundle = self.output / BUNDLE
        self.write(bundle / "models/box/verification-scope.json", {
            "profile": "baseline", "qualification": "deferred", "model_contract": True})
        with self.assertRaises(ValueError):
            validate_bundle(self.root, bundle, self.expected, self.project)

    def test_missing_variant_or_qualification_case_rejected(self):
        for field in ("variants", "qualifications"):
            with self.subTest(field=field):
                config = {"schema": 1, "id": "box", "builder": "forge"}
                if field == "variants":
                    config[field] = [{"id": "box", "source": "cbpf/model.py"},
                                     {"id": "box-extra", "source": "cbpf/model.py"}]
                else:
                    config["source"] = "model.py"
                    config[field] = [{"id": "box-extra", "source": "cbpf/model.py"}]
                self.write(self.owner / "ci.yml", config)
                bundle = self.output / BUNDLE
                if not bundle.exists():
                    with self.assertRaises(ValueError):
                        stage_bundle(self.root, self.project, self.expected)
                else:
                    with self.assertRaises(ValueError):
                        validate_bundle(self.root, bundle, self.expected, self.project)

    def test_variant_source_must_match_declared_source(self):
        stage_bundle(self.root, self.project, self.expected)
        bundle = self.output / BUNDLE
        plan_path = bundle / "build-plan.json"
        plan = json.loads(plan_path.read_text())
        other = self.source.parent / "other.py"
        other.write_text("# another source")
        plan["models"][0]["source"] = "models/box/cbpf/other.py"
        self.write(plan_path, plan)
        with self.assertRaises(ValueError):
            validate_bundle(self.root, bundle, self.expected, self.project)

    def test_full_main_archives_private_cases_without_promotion_claim(self):
        config = {"schema": 1, "id": "box", "builder": "forge", "source": "cbpf/model.py",
                  "qualifications": [{"id": "box-private", "source": "cbpf/model.py"}]}
        self.write(self.owner / "ci.yml", config)
        plan_path = self.scope / "build-plan.json"
        plan = json.loads(plan_path.read_text())
        plan["models"].append({**plan["models"][0], "id": "box-private",
                               "qualification_only": True})
        self.write(plan_path, plan)
        for file in self.model.iterdir():
            self.write(self.scope / "models/box-private" / file.name,
                       json.loads(file.read_text()))
        selection = BuildSelection("main", None, None, ("test", "build"), verification="full")
        with patch.dict(os.environ, {"GITHUB_EVENT_NAME": "push"}, clear=True), \
             patch("cad_model_ci.promotion.git", side_effect=["source", "tree"]):
            retain_full_publication(self.root, self.project, "main", selection, (),
                                    discover_models(self.root, self.project))
        archive = self.scope / "qualification"
        data = json.loads((archive / RECEIPT).read_text())
        self.assertIsNone(data["pull_request"])
        self.assertEqual(data["source_sha"], "source")
        self.assertTrue((archive / "models/box-private/reference-comparison.json").is_file())
        validate_bundle(self.root, archive, data, self.project)


if __name__ == "__main__":
    unittest.main()
