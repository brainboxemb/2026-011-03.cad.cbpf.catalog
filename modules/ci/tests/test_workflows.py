from pathlib import Path
import unittest

import yaml

from cad_model_ci.config import load_build, load_project
from cad_model_ci.items import discover_models, select


class WorkflowBoundaryTests(unittest.TestCase):
    def setUp(self):
        self.path = Path(".github/workflows/ci.yml")
        self.workflow = yaml.safe_load(self.path.read_text(encoding="utf-8"))

    def test_experiment_has_one_read_only_job(self):
        self.assertEqual(self.workflow[True]["push"]["branches"], ["exp"])
        self.assertEqual(set(self.workflow[True]), {"push", "workflow_dispatch"})
        self.assertEqual(self.workflow["permissions"], {"contents": "read"})
        self.assertEqual(set(self.workflow["jobs"]), {"verify"})
        job = self.workflow["jobs"]["verify"]
        self.assertEqual(job["if"], "github.ref == 'refs/heads/exp'")
        self.assertNotIn("permissions", job)
        self.assertEqual(job["name"], "ci")
        self.assertEqual(self.workflow["concurrency"]["cancel-in-progress"], True)

    def test_experiment_never_publishes_or_dispatches(self):
        self.assertFalse(Path(".github/workflows/pages.yml").exists())
        text = self.path.read_text(encoding="utf-8")
        for forbidden in ("cad_model_build.publish", "cad_model_pages.publish",
                          "gh workflow run", "contents: write", "actions: write",
                          "deploy-pages", "promotion-evidence"):
            self.assertNotIn(forbidden, text)

    def test_exact_checkout_and_existing_runner(self):
        steps = self.workflow["jobs"]["verify"]["steps"]
        checkout = next(s for s in steps if s.get("uses") == "actions/checkout@v7")
        self.assertEqual(checkout["with"]["ref"], "${{ github.sha }}")
        self.assertFalse(checkout["with"]["persist-credentials"])
        run = next(s for s in steps if s.get("name") == "Test and build selected model")
        self.assertEqual(run["run"], "python -m cad_model_ci")
        self.assertEqual(run["env"]["PYTHONPATH"], "modules/ci/src:modules/build/src")

    def test_only_bolted_flange_is_active_and_selected(self):
        repo = Path(__file__).resolve().parents[3]
        project = load_project(repo)
        self.assertEqual(project.experimental_branch, "exp")
        models = discover_models(repo, project)
        self.assertEqual([m.id for m in select(models, None)], ["bolted-flange"])
        selection = load_build(repo, "exp")
        self.assertIsNone(selection.output_scope)
        self.assertIsNotNone(selection.modules)
        if "build" in selection.tasks:
            self.assertEqual(selection.models, ("bolted-flange",))
            self.assertIn(selection.verification, ("full", "regression"))
        else:
            self.assertEqual(selection.models, ())
            self.assertIsNone(selection.verification)

    def test_retains_experiment_evidence_even_after_failure(self):
        steps = self.workflow["jobs"]["verify"]["steps"]
        step = next(s for s in steps if s.get("name") == "Retain experiment evidence")
        self.assertEqual(step["if"], "always() && hashFiles('build/exp/build-plan.json') != ''")
        self.assertIn("${{ github.sha }}", step["with"]["name"])
        for path in ("build/exp/build-plan.json",
                     "build/exp/models/*/measurements.json",
                     "build/exp/models/*/solidcraft.json",
                     "build/exp/models/*/parameter-baseline.json",
                     "build/exp/models/*/joint-baseline.json",
                     "build/exp/models/*/reference-comparison.json",
                     "build/exp/models/*/*verification*.json",
                     "build/exp/models/*/model-checks.json"):
            self.assertIn(path, step["with"]["path"])

    def test_exp_uses_existing_performance_summary(self):
        steps = self.workflow["jobs"]["verify"]["steps"]
        step = next(s for s in steps if s.get("name") == "Summarize native performance")
        self.assertEqual(step["if"], "always() && hashFiles('build/exp/build-plan.json') != ''")
        self.assertEqual(step["env"]["PYTHONPATH"], "modules/build/src")
        self.assertIn("python -m cad_model_build.performance_summary", step["run"])
        self.assertIn("$GITHUB_STEP_SUMMARY", step["run"])

    def test_workflow_actions_use_readable_release_tags(self):
        for path in Path(".github/workflows").glob("*.yml"):
            text = path.read_text(encoding="utf-8")
            self.assertNotRegex(text, r"uses: [^\s]+@[0-9a-f]{40}")

    def test_merge_workflow_runs_merge_policy_from_source(self):
        text = Path(".github/workflows/merge-policy.yml").read_text(
            encoding="utf-8"
        )
        self.assertIn("PYTHONPATH: modules/merge-policy/src", text)
        self.assertIn("python -m cad_model_merge_policy", text)
        self.assertNotIn("pip install -e modules/merge-policy", text)
        self.assertNotIn("tool.cad.ci", text)


if __name__ == "__main__":
    unittest.main()
