"""Rehearse the reviewed build/CI transfer on a disposable DEV checkout."""

import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
from time import perf_counter
import unittest

from cad_model_build.plan import require_completed_build
from cad_model_ci.config import load_project
from cad_model_ci.items import discover_models, select
from cad_model_ci.promotion import _copy_bundle, receipt, validate_bundle

BASE = "fb2324e27af00de5ee7b84dfe3324ea4589514b3"
DEV = "80e12538171c9c90ad7b3f987cef6bb63ef186f4"
EXCLUDED = {"modules/ci/tests/test_workflows.py"}


class DevTransferIntegration(unittest.TestCase):
    def git(self, repo, *args):
        return subprocess.check_output(
            ["git", "-C", str(repo), *args], text=True).strip()

    def run_module(self, repo, module, args, *, env):
        subprocess.run([sys.executable, "-m", module, *args],
                       cwd=repo, env=env, check=True)

    def test_build_ci_transfer_preserves_dev_and_qualifies_one_model(self):
        exp = Path.cwd().resolve()
        source = Path(os.environ["CAD_CI_SOURCE_CHECKOUT"]).resolve()
        self.assertEqual(self.git(source, "rev-parse", "HEAD"), DEV)
        self.assertEqual(self.git(source, "status", "--porcelain"), "")
        sha = self.git(exp, "rev-parse", "HEAD")
        changed = self.git(exp, "diff", "--name-only", BASE, sha, "--",
                           "modules/build", "modules/ci").splitlines()
        transfer = [path for path in changed if path not in EXCLUDED
                    and "/tests/integration/" not in path]
        self.assertTrue(transfer)
        start = perf_counter()
        evidence = exp / "build/compatibility/transfer-evidence"
        evidence.mkdir(parents=True, exist_ok=True)
        result = {"status": "failed", "exp": sha, "dev": DEV, "base": BASE,
                  "transferred": transfer, "excluded": sorted(EXCLUDED), "stages": {}}
        try:
            with tempfile.TemporaryDirectory(prefix="cad-dev-transfer-") as tmp:
                repo = Path(tmp) / "source"
                self.git(source, "clone", "--shared", "--no-checkout", str(source), str(repo))
                self.git(repo, "checkout", "--detach", DEV)
                self.git(repo, "config", "user.name", "Local Transfer Test")
                self.git(repo, "config", "user.email", "test@example.invalid")
                # No push is performed. The origin is a disposable local input.
                self.assertEqual(self.git(repo, "remote", "get-url", "origin"), str(source))
                for path in transfer:
                    target = repo / path
                    if (exp / path).is_file():
                        target.parent.mkdir(parents=True, exist_ok=True)
                        shutil.copy2(exp / path, target)
                    elif target.is_file():
                        target.unlink()
                workflow = repo / ".github/workflows/ci.yml"
                original = workflow.read_text(encoding="utf-8")
                # These existing CLI adapters now use the single build inventory.
                self.assertEqual(original.count("PYTHONPATH: modules/ci/src\n"), 2)
                workflow.write_text(original.replace("PYTHONPATH: modules/ci/src\n",
                                    "PYTHONPATH: modules/ci/src:modules/build/src\n"),
                                    encoding="utf-8")
                self.git(repo, "add", "-A")
                self.git(repo, "commit", "-m", "Local build and CI transfer rehearsal")
                fixture = self.git(repo, "rev-parse", "HEAD")
                result["fixture"] = fixture
                self.assertEqual(self.git(repo, "diff", "--name-only", DEV, fixture, "--",
                                         "models", "ci.yml", "build.yml", "docs", "site",
                                         ".github/workflows/pages.yml"), "")
                self.assertEqual(self.git(repo, "diff", "--name-only", DEV, fixture, "--",
                                         "modules/ci/tests/test_workflows.py"), "")
                env = {**os.environ, "PYTHONPATH": os.pathsep.join(
                       str(repo / p) for p in ("modules/ci/src", "modules/build/src")),
                       "GITHUB_HEAD_REF": "dev"}
                for module in ("ci", "build"):
                    tick = perf_counter()
                    self.run_module(repo, "unittest", ["discover", "-s",
                                    f"modules/{module}/tests", "-v"], env=env)
                    result["stages"][module + "_tests_s"] = perf_counter() - tick
                for command in ("test-output", "qualification-summary"):
                    self.run_module(repo, "cad_model_ci.workflow", [command], env=env)
                project = load_project(repo)
                self.assertEqual(project.forge.snapshot, "step0128")
                models = select(discover_models(repo, project), None)
                self.assertEqual([m.id for m in models], ["bolted-flange"])
                tick = perf_counter()
                self.run_module(repo, "cad_model_build", ["--namespace", "dev",
                                "--source-ref", "dev", "--model", "bolted-flange",
                                "--verification", "full"], env=env)
                result["stages"]["build_s"] = perf_counter() - tick
                scope = repo / "build/dev"
                plan = json.loads((scope / "build-plan.json").read_text())
                self.assertEqual(plan["source_sha"], fixture)
                self.assertEqual(plan["forge"]["version"], project.forge.version)
                self.assertEqual([row["id"] for row in plan["models"]], ["bolted-flange"])
                require_completed_build(scope, plan)
                expected = receipt(project, fixture, self.git(repo, "rev-parse", "HEAD^{tree}"),
                                   None, (), models)
                bundle = Path(tmp) / "fixture-evidence"
                _copy_bundle(repo, project, expected, bundle, namespace="dev")
                validate_bundle(repo, bundle, expected, project, namespace="dev")
                for name in ("build-plan.json", "host-performance.json", "performance.json",
                             "native-batch-sessions.json"):
                    shutil.copy2(scope / name, evidence / name)
                shutil.copy2(scope / "models/bolted-flange/model-checks.json",
                             evidence / "model-checks.json")
                result["status"] = "passed"
        finally:
            result["elapsed_seconds"] = perf_counter() - start
            (evidence / "transfer.json").write_text(json.dumps(result, indent=2) + "\n")
        self.assertEqual(self.git(source, "rev-parse", "HEAD"), DEV)
        self.assertEqual(self.git(source, "status", "--porcelain"), "")
        print(f"DEV transfer: {len(transfer)} module files; preserved DEV models/pins/workflows; "
              "production CI tests and S128 Bolted Flange full evidence passed", flush=True)


if __name__ == "__main__":
    unittest.main()
