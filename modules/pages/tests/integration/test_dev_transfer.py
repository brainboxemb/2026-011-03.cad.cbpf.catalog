"""Verify the proposed Pages transfer with real DEV and generated inputs."""

import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
from time import perf_counter
import unittest

import yaml

BASE = "fb2324e27af00de5ee7b84dfe3324ea4589514b3"
DEV = "80e12538171c9c90ad7b3f987cef6bb63ef186f4"
GENERATED = "5f554ef8d68e93474c6663d71ea52815833115d1"
REPOSITORY = "brainboxemb/2026-011-04.cad.cbpf.catalog"


class DevPagesTransferIntegration(unittest.TestCase):
    def git(self, repo, *args):
        return subprocess.check_output(
            ["git", "-C", str(repo), *args], text=True).strip()

    def test_pages_transfer_uses_one_renderer_and_preserves_cad(self):
        exp = Path.cwd().resolve()
        source = Path(os.environ["CAD_CI_SOURCE_CHECKOUT"]).resolve()
        durable = Path(os.environ["CAD_PAGES_DURABLE_CHECKOUT"]).resolve()
        self.assertEqual(self.git(source, "rev-parse", "HEAD"), DEV)
        self.assertEqual(self.git(durable, "rev-parse", "HEAD"), GENERATED)
        self.assertEqual(self.git(source, "status", "--porcelain"), "")
        sha = self.git(exp, "rev-parse", "HEAD")
        # Transfer Pages and the already reviewed read-only route dependencies.
        changed = self.git(exp, "diff", "--name-only", BASE, sha, "--",
                           "modules/pages", "site", "modules/ci/src",
                           "modules/build/src").splitlines()
        transfer = [path for path in changed if "/tests/integration/" not in path]
        evidence = exp / "build/compatibility/pages-transfer"
        evidence.mkdir(parents=True, exist_ok=True)
        started = perf_counter()
        result = {"status": "failed", "exp": sha, "dev": DEV, "generated": GENERATED,
                  "transferred": transfer, "stages": {}}
        try:
            with tempfile.TemporaryDirectory(prefix="cad-pages-transfer-") as tmp:
                root = Path(tmp)
                repo = root / "source-main"
                self.git(source, "clone", "--shared", "--no-checkout", str(source), str(repo))
                self.git(repo, "checkout", "--detach", DEV)
                self.git(repo, "config", "user.name", "Local Pages Transfer Test")
                self.git(repo, "config", "user.email", "test@example.invalid")
                for path in transfer:
                    target = repo / path
                    if (exp / path).is_file():
                        target.parent.mkdir(parents=True, exist_ok=True)
                        shutil.copy2(exp / path, target)
                    elif target.is_file():
                        target.unlink()
                proposed = exp / "docs/dhf/architecture/i004-pages-workflow.yml"
                shutil.copy2(proposed, repo / ".github/workflows/pages.yml")
                self.git(repo, "add", "-A")
                self.git(repo, "commit", "-m", "Local Pages transfer rehearsal")
                fixture = self.git(repo, "rev-parse", "HEAD")
                result["fixture"] = fixture
                self.assertEqual(self.git(repo, "diff", "--name-only", DEV, fixture, "--",
                                         "models", "ci.yml", "build.yml", "docs",
                                         ".github/workflows/ci.yml"), "")
                # Deleted historical PR refs need not be present in a full
                # DEV checkout. Fetch missing exact source objects into this
                # disposable clone from the original read-only remote.
                original_origin = self.git(source, "remote", "get-url", "origin")
                fetched = []
                for scope in ("main", "dev", "test"):
                    plan = json.loads((durable / scope / "build-plan.json").read_text())
                    revision = plan["source_sha"]
                    self.assertRegex(revision, r"^[0-9a-f]{40}$")
                    probe = subprocess.run(["git", "-C", str(repo), "cat-file",
                                            "-e", revision + "^{commit}"],
                                           capture_output=True)
                    if probe.returncode:
                        self.git(repo, "fetch", "--no-tags", original_origin, revision)
                        fetched.append(revision)
                    self.git(repo, "cat-file", "-e", revision + "^{commit}")
                result["historical_sources_fetched"] = fetched
                self.assertEqual(self.git(repo, "remote", "get-url", "origin"), str(source))
                env = {**os.environ, "PYTHONPATH": os.pathsep.join(
                       str(repo / p) for p in ("modules/pages/src", "modules/ci/src",
                                             "modules/build/src")),
                       "GITHUB_HEAD_REF": "issue/i004-pages-transfer",
                       "GITHUB_BASE_REF": "dev", "PR_HEAD_REPO": REPOSITORY,
                       "GITHUB_REPOSITORY": REPOSITORY}
                tick = perf_counter()
                subprocess.run([sys.executable, "-m", "unittest", "discover",
                                "-s", "modules/pages/tests", "-v"],
                               cwd=repo, env=env, check=True)
                result["stages"]["software_tests_s"] = perf_counter() - tick
                route = subprocess.check_output(
                    [sys.executable, "-m", "cad_model_ci.workflow", "pages-route"],
                    cwd=repo, env=env, text=True)
                self.assertEqual(route.splitlines(), ["scope=dev", "rolling=false"])
                workflow = yaml.safe_load(proposed.read_text())
                self.assertIn("&& false", workflow["jobs"]["assemble"]["if"])
                # Use the same CLI and path shape as the proposed production
                # workflow; all outputs stay in the disposable local workspace.
                generated = root / "build/generated"
                generated.parent.mkdir()
                self.git(root, "clone", "--shared", "--no-checkout", str(durable), str(generated))
                self.git(generated, "checkout", "--detach", GENERATED)
                destination = root / "build/pages/site"
                args = ["--repo", str(repo), "--build-root", str(generated),
                        "--destination", str(destination),
                        "--base-url", "https://example.test/catalog/",
                        "--source-repository", REPOSITORY]
                tick = perf_counter()
                subprocess.run([sys.executable, "-m", "cad_model_pages.assemble", *args],
                               cwd=root, env=env, check=True)
                result["stages"]["assembly_s"] = perf_counter() - tick
                counts = {}
                for scope in ("main", "dev", "test"):
                    plan = json.loads((generated / scope / "build-plan.json").read_text())
                    site = destination if scope == "main" else destination / scope
                    record = json.loads((site / "pages-build.json").read_text())
                    self.assertEqual(record["renderer_commit"], fixture)
                    self.assertEqual(record["build_commit"], GENERATED)
                    self.assertEqual(record["source_commit"], plan["source_sha"])
                    for row in plan["models"]:
                        self.assertTrue((site / "models" / row["id"] / "index.html").is_file())
                    counts[scope] = len(plan["models"])
                    shutil.copy2(site / "pages-build.json", evidence / (scope + ".json"))
                self.assertEqual(counts, {"main": 49, "dev": 49, "test": 48})
                result["model_pages"] = counts
                # A PR renderer lives at the source root, unlike the stable
                # source-main checkout. Preview must stay below its build/.
                preview = repo / "build/pages/preview"
                tick = perf_counter()
                subprocess.run([sys.executable, "-m", "cad_model_pages.assemble",
                                "--repo", ".", "--build-root", str(generated),
                                "--destination", str(preview), "--scope", "dev",
                                "--base-url", "https://example.test/catalog/",
                                "--source-repository", REPOSITORY],
                               cwd=repo, env=env, check=True)
                result["stages"]["preview_s"] = perf_counter() - tick
                record = json.loads((preview / "pages-build.json").read_text())
                self.assertEqual(record["namespace"], "dev")
                self.assertEqual(record["renderer_commit"], fixture)
                self.assertFalse((preview / "dev").exists())
                shutil.copy2(preview / "pages-build.json", evidence / "preview.json")
                self.assertEqual(self.git(repo, "status", "--porcelain",
                                         "--", "site", "models", "ci.yml"), "")
                self.assertEqual(self.git(generated, "rev-parse", "HEAD"), GENERATED)
                result["status"] = "passed"
        finally:
            result["elapsed_seconds"] = perf_counter() - started
            (evidence / "transfer.json").write_text(json.dumps(result, indent=2) + "\n")
        self.assertEqual(self.git(source, "rev-parse", "HEAD"), DEV)
        self.assertEqual(self.git(source, "status", "--porcelain"), "")
        self.assertEqual(self.git(durable, "rev-parse", "HEAD"), GENERATED)
        print("Pages transfer: production workflow tests, 146 model pages across "
              "three historical scopes and one DEV preview; no CAD or publication",
              flush=True)


if __name__ == "__main__":
    unittest.main()
