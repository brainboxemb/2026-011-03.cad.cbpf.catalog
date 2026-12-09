import json
import os
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from cad_model_build.config import ForgePin, ProjectConfig, SolidCraftPin
from cad_model_ci.config import BuildSelection
from cad_model_ci.promotion import RECEIPT, receipt, reusable_promotion, write_receipt
from test_selection import MODULES, MODELS


class PromotionEvidenceTests(unittest.TestCase):
    project = ProjectConfig("main", "dev", "build", ForgePin("owner/repo", "pin", "step0107"),
                            SolidCraftPin("example/runtime:v1", "0.57.0"), Path("models"), Path("build"))
    context = {"GH_TOKEN": "token", "GITHUB_REPOSITORY": "owner/repo"}
    pr = {"number": 17, "merged_at": "date", "merge_commit_sha": "target",
          "head": {"ref": "dev", "sha": "source", "repo": {"full_name": "owner/repo"}},
          "base": {"ref": "main", "repo": {"full_name": "owner/repo"}}}
    workflow_run = {"id": 123, "run_attempt": 2, "event": "pull_request", "head_sha": "source",
           "head_branch": "dev", "head_repository": {"full_name": "owner/repo"},
           "path": ".github/workflows/ci.yml", "display_title": "CI 17/merge",
           "status": "completed", "conclusion": "success"}
    models = tuple(model for model in MODELS if model.process)

    def expected(self):
        return receipt(self.project, "source", "tree", 17, MODULES, self.models)

    def reuse(self, *, git_values=None, prs=None, runs=None, observed=None):
        with patch.dict(os.environ, self.context, clear=True), \
             patch("cad_model_ci.promotion.git",
                   side_effect=git_values or ["target", "parent source", "tree", "tree"]), \
             patch("cad_model_ci.promotion._json",
                   side_effect=[prs if prs is not None else [self.pr],
                                {"workflow_runs": runs if runs is not None else [self.workflow_run]}]), \
             patch("cad_model_ci.promotion._download_receipt",
                   return_value=self.expected() if observed is None else observed) as download:
            result = reusable_promotion(Path("."), self.project, MODULES, self.models)
            return result, download.call_count

    def test_exact_promotion_reuses_full_evidence(self):
        (evidence, reason), downloads = self.reuse()
        self.assertEqual(reason, "exact-promotion-receipt")
        self.assertEqual(evidence["receipt"], self.expected())
        self.assertEqual(evidence["run_id"], 123)
        self.assertEqual(evidence["run_attempt"], 2)
        self.assertEqual(downloads, 1)

    def test_conflicting_main_tree_never_reuses(self):
        (evidence, reason), downloads = self.reuse(
            git_values=["target", "parent source", "merged-tree", "other-tree"])
        self.assertIsNone(evidence)
        self.assertEqual(reason, "merged-tree-differs-from-qualified-source")
        self.assertEqual(downloads, 0)

    def test_direct_push_never_reuses(self):
        (evidence, reason), _ = self.reuse(git_values=["target", "parent"])
        self.assertIsNone(evidence)
        self.assertEqual(reason, "not-a-two-parent-promotion")

    def test_unrelated_pr_or_run_cannot_reuse(self):
        (evidence, reason), downloads = self.reuse(prs=[{**self.pr, "merge_commit_sha": "other"}])
        self.assertIsNone(evidence)
        self.assertEqual(reason, "no-exact-merged-promotion")
        self.assertEqual(downloads, 0)
        for run in ({**self.workflow_run, "display_title": "CI 18/merge"},
                    {**self.workflow_run, "conclusion": "failure"},
                    {**self.workflow_run, "head_sha": "other"},
                    {**self.workflow_run, "path": ".github/workflows/pages.yml"}):
            (evidence, reason), downloads = self.reuse(runs=[run])
            self.assertIsNone(evidence)
            self.assertEqual(downloads, 0)

    @patch.dict(os.environ, context, clear=True)
    @patch("cad_model_ci.promotion.git", side_effect=["target", "parent source", "tree", "tree"])
    @patch("cad_model_ci.promotion._json")
    @patch("cad_model_ci.promotion._download_receipt", side_effect=FileNotFoundError("expired"))
    def test_missing_receipt_falls_back_to_full(self, download, api, git):
        api.side_effect = [[self.pr], {"workflow_runs": [self.workflow_run]}]
        evidence, reason = reusable_promotion(Path("."), self.project, MODULES, self.models)
        self.assertIsNone(evidence)
        self.assertEqual(reason, "no-successful-matching-receipt")
        download.assert_called_once_with("owner/repo", 123, 2, "source",
                                         Path("."), self.project, self.expected())

    @patch.dict(os.environ, context, clear=True)
    @patch("cad_model_ci.promotion.git", side_effect=["target", "parent source", "tree", "tree"])
    @patch("cad_model_ci.promotion._json", side_effect=OSError("unavailable"))
    def test_api_unavailable_falls_back_to_full(self, api, git):
        evidence, reason = reusable_promotion(Path("."), self.project, MODULES, self.models)
        self.assertIsNone(evidence)
        self.assertEqual(reason, "promotion-evidence-unavailable")

    def test_receipt_must_match_every_field(self):
        for key in ("source_sha", "source_tree", "pull_request", "verification",
                    "cbpf_pin", "cbpf_snapshot", "modules", "models"):
            with self.subTest(key=key):
                (evidence, reason), _ = self.reuse(observed={**self.expected(), key: "wrong"})
                self.assertIsNone(evidence)
                self.assertEqual(reason, "no-successful-matching-receipt")

    @patch.dict(os.environ, {"GITHUB_EVENT_NAME": "pull_request", "GITHUB_BASE_REF": "main",
                             "GITHUB_REF": "refs/pull/17/merge"}, clear=True)
    @patch("cad_model_ci.promotion.git", side_effect=["source", "tree"])
    @patch("cad_model_ci.promotion.stage_bundle")
    def test_receipt_written_only_for_complete_promotion(self, stage, git):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            path = root / "build" / RECEIPT
            incomplete = BuildSelection("dev", (), (), ("test", "build"), verification="full")
            with self.assertRaises(RuntimeError):
                write_receipt(root, self.project, "dev", incomplete, MODULES, self.models)
            self.assertFalse(path.exists())
            full = BuildSelection("dev", None, None, ("test", "build"), verification="full")
            write_receipt(root, self.project, "dev", full, MODULES, self.models)
            self.assertEqual(json.loads(path.read_text()), self.expected())
            stage.assert_called_once_with(root, self.project, self.expected())


if __name__ == "__main__":
    unittest.main()
