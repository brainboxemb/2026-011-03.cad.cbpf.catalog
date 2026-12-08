from pathlib import Path
from tempfile import TemporaryDirectory
import json
import unittest
from types import SimpleNamespace
from unittest.mock import patch

from cad_model_ci.workflow import pages_route, rolling_source, test_output, qualification_summary


class WorkflowAdapterTests(unittest.TestCase):
    project = SimpleNamespace(stable_branch="main", development_branch="dev",
                              experimental_branch="exp", output_root=Path("build"))

    def setUp(self):
        loader = patch("cad_model_ci.workflow.load_project", return_value=self.project)
        loader.start()
        self.addCleanup(loader.stop)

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
            good = {"schema": 1, "namespace": "test", "source_sha": "a" * 40,
                    "source_ref": "topic"}
            plan.write_text(json.dumps(good))
            with patch("cad_model_ci.workflow.source_sha", return_value="a" * 40):
                self.assertEqual(test_output(repo, "topic"), {"enabled": "true"})
                self.assertEqual(test_output(repo, "other"), {"enabled": "false"})
                self.assertEqual(test_output(repo, "exp"), {"enabled": "false"})
                self.assertEqual(test_output(repo, "dev"), {"enabled": "false"})
                self.assertEqual(pages_route(repo, "topic", "exp", True),
                                 {"scope": "exp", "rolling": "false"})
                plan.write_text(json.dumps({**good, "source_sha": "b" * 40}))
                with self.assertRaisesRegex(ValueError, "checked-out source"):
                    test_output(repo, "topic")
                plan.write_text(json.dumps({**good, "source_ref": "other"}))
                with self.assertRaisesRegex(ValueError, "checked-out source"):
                    test_output(repo, "topic")

    def test_rolling_source_must_be_exact_and_single_line(self):
        with TemporaryDirectory() as tmp:
            path = Path(tmp) / "build-plan.json"
            self.assertEqual(rolling_source(path, self.project), {"exists": "false"})
            good = {"schema": 1, "namespace": "test", "source_sha": "a"*40, "source_ref": "topic"}
            path.write_text(json.dumps(good))
            self.assertEqual(rolling_source(path, self.project),
                             {"exists": "true", "source_sha": "a"*40, "source_ref": "topic"})
            for bad in ({"source_sha": "z"*40}, {"source_ref": "bad\nnext=evil"},
                        {"source_ref": ""}, {"source_ref": "exp"}, {"source_ref": "dev"},
                        {"namespace": "exp"}, {"publication_previews": False}):
                path.write_text(json.dumps({**good, **bad}))
                with self.assertRaises(ValueError):
                    rolling_source(path, self.project)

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
