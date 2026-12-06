import json
from pathlib import Path
import tempfile
import unittest

from cad_model_ci.config import ForgeDependency, ProjectConfig
from cad_model_ci.promotion import BUNDLE, RECEIPT, stage_bundle, validate_bundle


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
        self.source = self.root / "models/box/model.py"
        self.source.parent.mkdir(parents=True)
        self.source.write_text("# geometry")
        self.write(self.source.parent / "ci.yml", {"schema": 1, "id": "box",
                                                   "builder": "forge", "source": "model.py"})
        self.write(self.source.with_suffix(".expected.json"),
                   {"parameters": {}, "reference_step": {}, "assembly": {}})
        self.source.with_suffix(".verify.py").write_text("# tests")
        self.write(self.output / RECEIPT, self.expected)
        self.write(self.scope / "build-plan.json", {
            "namespace": "main", "source_sha": "source", "verification": "full",
            "forge": {"version": "pin", "snapshot": "step0107"},
            "models": [{"id": "box", "owner": "box", "verification": "full",
                        "built_source_sha": "source", "source": "models/box/model.py"}],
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
                    config[field] = [{"id": "box", "source": "model.py"},
                                     {"id": "box-extra", "source": "model.py"}]
                else:
                    config["source"] = "model.py"
                    config[field] = [{"id": "box-extra", "source": "model.py"}]
                self.write(self.source.parent / "ci.yml", config)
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
        plan["models"][0]["source"] = "models/box/other.py"
        self.write(plan_path, plan)
        with self.assertRaises(ValueError):
            validate_bundle(self.root, bundle, self.expected, self.project)


if __name__ == "__main__":
    unittest.main()
