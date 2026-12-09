"""End-to-end rolling TEST review using one native model and local Git refs only."""

from dataclasses import replace
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

import yaml

from cad_model_build.config import active_variant_ids
from cad_model_build.plan import plan_digest, source_sha
from cad_model_ci.__main__ import (
    _output_namespace, _selection, model_selection, verification_mode,
)
from cad_model_ci.config import load_project
from cad_model_ci.items import discover_models, discover_modules, select
from cad_model_ci.runner import execute
from cad_model_ci.workflow import test_output
from cad_model_pages.assemble import assemble


class RollingReviewIntegration(unittest.TestCase):
    def git(self, repo, *args):
        return subprocess.run(["git", "-C", str(repo), *args], check=True,
                              capture_output=True, text=True).stdout.strip()

    def test_one_native_candidate_overlays_actual_dev_without_rebuilding_siblings(self):
        repo = Path.cwd().resolve()
        durable = Path(os.environ["CAD_PAGES_DURABLE_CHECKOUT"]).resolve()
        renderer, original = source_sha(repo), source_sha(durable)
        baseline = json.loads((durable / "dev/build-plan.json").read_text())
        baseline_rows = {row["id"]: row for row in baseline["models"]}
        owners = {row["owner"] for row in baseline_rows.values()}
        self.assertEqual(len(baseline_rows), 49)
        branch = "issue/i004-local-review"
        review = {"id": 1, "number": 1, "attempt": 1}

        with tempfile.TemporaryDirectory(prefix="cad-review-integration-") as tmp:
            root = Path(tmp)
            remote, source = root / "origin.git", root / "source"
            self.git(root, "clone", "--bare", "--shared", str(repo), str(remote))
            self.git(remote, "fetch", "--no-tags", "--depth=1", "--update-shallow",
                     str(durable), original + ":refs/heads/build")
            # The disposable stable ref identifies the trusted publisher code.
            self.git(remote, "update-ref", "refs/heads/main", renderer)
            publisher = root / "publisher"
            self.git(root, "clone", "--shared", "--branch", "main", str(remote), str(publisher))
            self.git(root, "clone", "--shared", "--no-checkout", str(remote), str(source))
            self.git(source, "checkout", "-b", branch, renderer)
            self.git(source, "config", "user.name", "Local Review Test")
            self.git(source, "config", "user.email", "test@example.invalid")
            self.assertEqual(self.git(source, "remote", "get-url", "origin"), str(remote))

            # Restore the historical public inventory in this disposable
            # fixture only. EXP and the independent DEV branch stay parked.
            for path in (source / "models").rglob("ci.yml"):
                data = yaml.safe_load(path.read_text())
                if data.get("kind") == "group":
                    continue
                enabled = data["id"] in owners
                if data.get("process", True) != enabled:
                    data["process"] = enabled
                    path.write_text(yaml.safe_dump(data, sort_keys=False))
            (source / "build.yml").write_text(
                "schema: 1\nbranch: " + branch + "\nmodules: []\n"
                "models: [bolted-flange]\ntasks: [build]\nverification: full\n"
                "output: {scope: test}\n")
            self.git(source, "add", "models", "build.yml")
            self.git(source, "commit", "-m", "Local review fixture")
            candidate_sha = source_sha(source)
            self.git(source, "push", "origin", branch)

            project = load_project(source)
            modules = discover_modules(source, project)
            models = discover_models(source, project)
            self.assertEqual(active_variant_ids(select(models, None)), set(baseline_rows))
            context = {"GITHUB_EVENT_NAME": "pull_request",
                       "GITHUB_HEAD_REF": branch, "GITHUB_BASE_REF": "dev"}
            with patch.dict(os.environ, context):
                selection = _selection(source, project, branch, modules, models)
                selection = model_selection(project, branch, selection, models)
                namespace = _output_namespace(project, branch, selection)
                selection = replace(selection, verification=verification_mode(project, branch, selection))
                self.assertEqual(namespace, "test")
                self.assertEqual(selection.models, ("bolted-flange",))
                self.assertEqual(selection.verification, "full")
                execute(repo=source, project=project, selection=selection, namespace=namespace,
                        modules=select(modules, selection.modules),
                        models=select(models, selection.models))
            self.assertEqual(test_output(source, branch), {"enabled": "true"})
            candidate_dir = source / "build/test"
            candidate = json.loads((candidate_dir / "build-plan.json").read_text())
            self.assertEqual([row["id"] for row in candidate["models"]], ["bolted-flange"])
            report = json.loads((candidate_dir / "host-performance.json").read_text())
            self.assertEqual(report["status"], "passed")
            self.assertEqual(report["source_sha"], candidate_sha)
            self.assertEqual(report["plan_sha256"], plan_digest(candidate))

            self.assertRegex(report["runtime_image"]["id"], r"^sha256:[0-9a-f]{64}$")
            self.assertIn("prepare_runtime", report["phases"])

            # Match the proposed production layout: a fresh read-only candidate
            # checkout, a separately downloaded artifact, and stable commands.
            review_source = root / "source-pr"
            self.git(root, "clone", "--shared", "--no-checkout", str(remote), str(review_source))
            self.git(review_source, "checkout", "--detach", candidate_sha)
            artifact = root / "review-artifact"
            shutil.copytree(candidate_dir, artifact)
            stable_env = {**os.environ,
                          "PYTHONPATH": "modules/ci/src:modules/build/src",
                          "PYTHONDONTWRITEBYTECODE": "1"}
            stage_args = [sys.executable, "-m", "cad_model_ci.workflow", "stage-review-candidate",
                          "--candidate-repo", "../source-pr", "--artifact", "../review-artifact",
                          "--branch", branch, "--sha", candidate_sha]
            relative = "models/bolted-flange/model.step"
            (artifact / relative).unlink()
            failed = subprocess.run(stage_args, cwd=publisher, env=stable_env,
                                    capture_output=True, text=True)
            self.assertNotEqual(failed.returncode, 0)
            self.assertIn("missing or empty model output", failed.stderr)
            self.assertFalse((review_source / "build").exists())
            self.assertEqual(self.git(remote, "rev-parse", "refs/heads/build"), original)
            shutil.copy2(candidate_dir / relative, artifact / relative)
            subprocess.run(stage_args, cwd=publisher, env=stable_env, check=True)
            self.assertFalse(artifact.exists())
            staged = review_source / "build/test"
            self.assertEqual((staged / "build-plan.json").read_bytes(),
                             (candidate_dir / "build-plan.json").read_bytes())
            args = [sys.executable, "-m", "cad_model_build.publish",
                    "--repo", "../source-pr", "--publisher-repo", ".",
                    "--namespace", "test", "--source-ref", branch,
                    "--source-sha", candidate_sha, "--full",
                    "--review-run-id", str(review["id"]),
                    "--review-run-number", str(review["number"]),
                    "--review-run-attempt", str(review["attempt"])]

            # A corrupted completion report must not change even the disposable
            # build ref. Restore the exact report before the successful attempt.
            report_path = staged / "host-performance.json"
            original_report = report_path.read_bytes()
            try:
                report_path.write_text(json.dumps({**report, "plan_sha256": "0" * 64}))
                failed = subprocess.run(args, cwd=publisher, env=stable_env,
                                        capture_output=True, text=True)
                self.assertNotEqual(failed.returncode, 0)
                self.assertIn("completion report", failed.stderr)
                self.assertEqual(self.git(remote, "rev-parse", "refs/heads/build"), original)
            finally:
                report_path.write_bytes(original_report)

            # Only the local disposable remote is writable in this test.
            published = subprocess.run(args, cwd=publisher, env=stable_env,
                                       check=True, capture_output=True, text=True)
            commit = self.git(remote, "rev-parse", "refs/heads/build")
            self.assertIn(f"Build commit: {commit}", published.stdout)
            self.assertEqual(self.git(remote, "rev-parse", "refs/heads/build"), commit)
            for scope in ("main", "dev"):
                self.assertEqual(self.git(remote, "rev-parse", commit + ":" + scope),
                                 self.git(remote, "rev-parse", original + ":" + scope))
            merged = json.loads(self.git(remote, "show", commit + ":test/build-plan.json"))
            rows = {row["id"]: row for row in merged["models"]}
            self.assertEqual(set(rows), set(baseline_rows))
            self.assertEqual(merged["source_sha"], candidate_sha)
            self.assertEqual(merged["review_run"], {**review, "candidate_plan_sha256": plan_digest(candidate)})
            self.assertEqual(rows["bolted-flange"]["built_source_sha"], candidate_sha)
            for model_id in set(rows) - {"bolted-flange"}:
                self.assertEqual(rows[model_id]["built_source_sha"], baseline_rows[model_id]["built_source_sha"])
                self.assertEqual(self.git(remote, "rev-parse", commit + ":test/models/" + model_id),
                                 self.git(remote, "rev-parse", original + ":dev/models/" + model_id))
            for filename in ("model.sc", "model.step", "model.png", "solidcraft.json"):
                blob = self.git(remote, "rev-parse", commit + ":test/models/bolted-flange/" + filename)
                self.assertEqual(blob, self.git(source, "hash-object", str(
                    candidate_dir / "models/bolted-flange" / filename)))
            repeated = subprocess.run(args, cwd=publisher, env=stable_env,
                                      check=True, capture_output=True, text=True)
            self.assertIn(f"Build commit: {commit}", repeated.stdout)
            self.assertEqual(self.git(remote, "rev-parse", "refs/heads/build"), commit)
            self.assertEqual(self.git(remote, "rev-parse", "refs/heads/" + branch), candidate_sha)

            generated, site = root / "published", root / "site"
            self.git(root, "clone", "--shared", "--branch", "build", str(remote), str(generated))
            assemble(repo=publisher, build_root=generated, destination=site,
                     base_url="https://example.test/catalog/", scope="test",
                     expected_source_sha=candidate_sha,
                     source_repository="brainboxemb/2026-011-04.cad.cbpf.catalog")
            for model_id in rows:
                self.assertTrue((site / "models" / model_id / "index.html").is_file())
            pages = json.loads((site / "pages-build.json").read_text())
            self.assertEqual(pages["source_commit"], candidate_sha)
            self.assertEqual(pages["build_commit"], commit)
            self.assertEqual(pages["renderer_commit"], renderer)

            evidence = repo / "build/compatibility/review-evidence"
            evidence.mkdir(parents=True, exist_ok=True)
            for name in ("build-plan.json", "host-performance.json", "performance.json"):
                shutil.copy2(candidate_dir / name, evidence / name)
            shutil.copy2(candidate_dir / "models/bolted-flange/model-checks.json",
                         evidence / "model-checks.json")
            (evidence / "published-test-plan.json").write_text(json.dumps(merged, indent=2) + "\n")
            (evidence / "pages-build.json").write_text(json.dumps(pages, indent=2) + "\n")
            (evidence / "local-review.json").write_text(json.dumps({
                "fixture_source": candidate_sha, "original_generated": original,
                "local_generated": commit, "built_variants": 1,
                "inherited_variants": len(rows) - 1, "public_variants": len(rows),
                "unchanged_sibling_scopes": ["main", "dev"], "remote": "disposable local Git",
                "corrupt_completion_rejected_without_ref_change": True,
                "missing_export_rejected_before_staging": True,
                "stable_staging_and_publisher_cli": True,
                "stable_renderer": renderer,
            }, indent=2) + "\n")
            print(f"Rolling review: 1 native build, {len(rows) - 1} unchanged inherited "
                  f"variants, {len(rows)} verified pages; MAIN and DEV tree hashes unchanged",
                  flush=True)

        self.assertEqual(source_sha(repo), renderer)
        self.assertEqual(source_sha(durable), original)


if __name__ == "__main__":
    unittest.main()
