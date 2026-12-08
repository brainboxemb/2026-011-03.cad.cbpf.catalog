from pathlib import Path
from tempfile import TemporaryDirectory
import json
import unittest

from cad_model_ci.workflow import pages_route, rolling_source, test_output, qualification_summary


class WorkflowAdapterTests(unittest.TestCase):
    def test_rolling_candidate_routes_and_missing_build(self):
        with TemporaryDirectory() as tmp:
            repo = Path(tmp)
            self.assertEqual(pages_route(repo, "dev", "main", True),
                             {"scope": "dev", "rolling": "false"})
            self.assertEqual(pages_route(repo, "topic", "main", True)["scope"], "main")
            (repo / "build.yml").write_text(
                "schema: 1\nbranch: topic\nmodules: []\nmodels: all\ntasks: [build]\noutput: {scope: test}\n")
            self.assertEqual(pages_route(repo, "topic", "dev", True)["rolling"], "true")
            self.assertEqual(pages_route(repo, "topic", "dev", False)["rolling"], "false")
            with self.assertRaisesRegex(ValueError, "was not built"):
                test_output(repo, "topic")
            plan = repo / "build/test/build-plan.json"
            plan.parent.mkdir(parents=True)
            plan.write_text("{}")
            self.assertEqual(test_output(repo, "topic"), {"enabled": "true"})

    def test_rolling_source_must_be_exact_and_single_line(self):
        with TemporaryDirectory() as tmp:
            path = Path(tmp) / "build-plan.json"
            self.assertEqual(rolling_source(path), {"exists": "false"})
            good = {"source_sha": "a"*40, "source_ref": "topic"}
            path.write_text(json.dumps(good))
            self.assertEqual(rolling_source(path), {"exists": "true", **good})
            for bad in ({"source_sha": "z"*40}, {"source_ref": "bad\nnext=evil"},
                        {"source_ref": ""}):
                path.write_text(json.dumps({**good, **bad}))
                with self.assertRaises(ValueError):
                    rolling_source(path)

    def test_summary_is_readable(self):
        with TemporaryDirectory() as tmp:
            path = Path(tmp) / "selection.json"
            self.assertEqual(qualification_summary(path), "")
            path.write_text(json.dumps({"source_sha": "a"*40, "baseline_sha": None,
                "requested_scope": "full", "reason": "explicit", "modules": ["build"],
                "models": ["box", "latch"], "verification": "regression",
                "full_models": ["box"]}))
            summary = qualification_summary(path)
            self.assertIn("Model owners (2): box, latch", summary)
            self.assertIn("Baseline: `none`", summary)
            self.assertIn("Verification: regression", summary)
            self.assertIn("Full-test overrides: box", summary)
            self.assertNotIn("```json", summary)
