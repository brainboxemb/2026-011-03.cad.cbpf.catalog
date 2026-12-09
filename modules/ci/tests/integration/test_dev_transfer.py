"""Rehearse the combined proposed transfer on a disposable DEV checkout."""

import json
import os
from pathlib import Path
import shutil
import subprocess
from statistics import median
import sys
import tempfile
from time import perf_counter
import unittest

import yaml

from cad_model_build.plan import require_completed_build
from cad_model_ci.config import load_project
from cad_model_ci.items import discover_models, discover_modules, select
from cad_model_ci.promotion import receipt, validate_bundle

BASE = "fb2324e27af00de5ee7b84dfe3324ea4589514b3"
DEV = "41d850f0a32b5fb0a3006fbd186673ed7c092c8e"
BENCHMARK_DEV = "cf7fd7694074147c6ec4749c6289e6832bd66332"
GENERATED = "5f554ef8d68e93474c6663d71ea52815833115d1"
REPOSITORY = "brainboxemb/2026-011-04.cad.cbpf.catalog"
EXCLUDED = {"modules/ci/tests/test_workflows.py"}
# Reviewed DEV and EXP blobs for the files changed on both branches.
# This is a fixed experiment record, not an automatic merge policy.
REVIEWED_OVERLAP = {
    "modules/build/src/cad_model_build/config.py":
        ("c20563fba87697a30ccda7f57981728f5f437e25", "c06146981982cbe31e8950429e87ad019ffdadb6"),
    "modules/build/src/cad_model_build/model_probe.py":
        ("5db0190e3ee767bd09f5e8809ebb2a63b1aba783", "45a91b1023c01b435906226229533d6155ce5e58"),
    "modules/build/src/cad_model_build/plan.py":
        ("cb6df4444ca2bb174783375eed53c7ebf17e5204", "5433961ab15fa4035cf8ccd2a00a65ad37df216f"),
    "modules/build/src/cad_model_build/runtime.py":
        ("8b5480ab59ec92e512886180abf129c07aaa3a51", "387c36c643f64407da4408d5058a252a51c260c7"),
    "modules/build/src/cad_model_build/snapshot.py":
        ("e631f1713bc1072a739ab94e23afd59dae8aebd1", "febb34d9a0fee09f0719424cd0959b6b8bad96ce"),
    "modules/build/tests/test_config.py":
        ("639123f9af572ab6821b335ad4ad581f31c70ecb", "700c2f4616041841e2a19833ab3eb7da5257d8d2"),
    "modules/build/tests/test_model_probe.py":
        ("8d4962737aec737fedbf30ed14022e24448f4813", "17deb84f84a910705dfccf9ef048cdc023dfedc1"),
    "modules/build/tests/test_plan.py":
        ("c72bf77110730d93411c702fc0019bf71833f434", "a608caeeb9824c5f6cb76404ba36acfab8112005"),
    "modules/build/tests/test_snapshot.py":
        ("83df78668d12814be1b9bae1d9bcb7ebdf0eaf44", "f75336558de5435d8cabfce3339389ed21765cb3"),
    "modules/ci/tests/test_selection.py":
        ("8273965ef3d6a8a10b551ae864398bf91968391e", "1c315d4b21c7221b411d953cda1e7a4de120b369"),
}


class DevTransferIntegration(unittest.TestCase):
    def git(self, repo, *args):
        return subprocess.check_output(
            ["git", "-C", str(repo), *args], text=True).strip()

    def run_module(self, repo, module, args, *, env):
        subprocess.run([sys.executable, "-m", module, *args],
                       cwd=repo, env=env, check=True)

    def verify_frozen_workflows(self, repo):
        ci = yaml.safe_load((repo / ".github/workflows/ci.yml").read_text())["jobs"]
        pages = yaml.safe_load((repo / ".github/workflows/pages.yml").read_text())["jobs"]
        self.assertIn("false &&", ci["publish-test"]["if"])
        self.assertIn("github.event_name == 'workflow_dispatch'", ci["publish-test"]["if"])
        self.assertIn("github.ref == 'refs/heads/main'", ci["publish-test"]["if"])
        self.assertIn("inputs.mode == 'publish-test'", ci["publish-test"]["if"])
        self.assertNotIn("needs", ci["publish-test"])
        self.assertNotIn("outputs", ci["verify"])
        detect = next(s for s in ci["verify"]["steps"]
                      if s.get("name") == "Detect rolling test output")
        self.assertEqual(detect["if"],
                         "github.base_ref == 'dev' && github.event.pull_request.head.repo.full_name == github.repository")
        for job in ("build", "schedule-qualification"):
            self.assertIn("inputs.mode != 'publish-test'", ci[job]["if"])
        self.assertFalse(ci["publish-test"]["concurrency"]["cancel-in-progress"])
        self.assertIn("&& false", pages["verify"]["if"])
        self.assertIn("&& false", pages["assemble"]["if"])
        self.assertIn("github.ref == 'refs/heads/main'", pages["assemble"]["if"])
        steps = ci["publish-test"]["steps"]
        checkouts = [s["with"] for s in steps if s.get("uses") == "actions/checkout@v7"]
        self.assertEqual(len(checkouts), 2)
        self.assertEqual(checkouts[0]["ref"], "${{ github.sha }}")
        self.assertEqual(checkouts[0]["path"], "source-main")
        self.assertTrue(checkouts[0]["persist-credentials"])
        self.assertEqual(checkouts[1]["ref"], "${{ steps.review.outputs.source_sha }}")
        self.assertEqual(checkouts[1]["path"], "source-pr")
        self.assertFalse(checkouts[1]["persist-credentials"])
        upload = next(s for s in ci["verify"]["steps"]
                      if s.get("name") == "Upload rolling test candidate")
        download = next(s for s in steps if s.get("uses") == "actions/download-artifact@v7")
        self.assertEqual(upload["with"]["name"], "cad-test-output-pr-${{ github.event.pull_request.number }}-${{ github.run_id }}-${{ github.run_attempt }}")
        self.assertEqual(download["with"]["artifact-ids"], "${{ steps.review.outputs.artifact_id }}")
        self.assertEqual(download["with"]["run-id"], "${{ steps.review.outputs.run_id }}")
        self.assertEqual(download["with"]["path"], "review-artifact")
        request = next(s for s in steps if s.get("id") == "review")
        self.assertEqual(request["working-directory"], "source-main")
        self.assertIn("cad_model_ci.workflow review-request", request["run"])
        stage = next(s for s in steps if s.get("name") == "Validate and stage the candidate")
        self.assertEqual(stage["working-directory"], "source-main")
        self.assertIn("cad_model_ci.workflow stage-review-candidate", stage["run"])
        publish = next(s for s in steps if s.get("name") == "Publish rolling test scope")
        self.assertEqual(publish["working-directory"], "source-main")
        self.assertEqual(publish["env"]["PYTHONPATH"], "modules/build/src")
        for flag, value in (("--repo", "../source-pr"), ("--publisher-repo", "."),
                            ("--review-run-id", '"${{ steps.review.outputs.run_id }}"'),
                            ("--review-run-number", '"${{ steps.review.outputs.run_number }}"'),
                            ("--review-run-attempt", '"${{ steps.review.outputs.run_attempt }}"')):
            self.assertIn(f"{flag} {value}", publish["run"])
        dispatch = next(s for s in steps if s.get("name") == "Dispatch Pages")
        self.assertEqual(dispatch["if"], "${{ false }}")
        self.assertEqual(dispatch["run"], "gh workflow run pages.yml --ref main")

    def reviewed_paths(self, exp, source, dev):
        """Return the reviewed transfer paths at the exact source revisions."""
        self.assertEqual(self.git(source, "rev-parse", "HEAD"), dev)
        self.assertEqual(self.git(source, "status", "--porcelain"), "")
        sha = self.git(exp, "rev-parse", "HEAD")
        changed = self.git(exp, "diff", "--no-renames", "--name-only", BASE, sha, "--",
                           "modules/build", "modules/ci", "modules/pages", "site").splitlines()
        transfer = [path for path in changed if path not in EXCLUDED
                    and "/tests/integration/" not in path]
        dev_changed = set(self.git(source, "diff", "--no-renames", "--name-only",
                                   BASE, dev).splitlines())
        self.assertEqual(set(transfer) & dev_changed, set(REVIEWED_OVERLAP),
                         "Review new or removed overlapping changes before transfer")
        for path, (dev_blob, exp_blob) in REVIEWED_OVERLAP.items():
            self.assertEqual(self.git(source, "rev-parse", f"{dev}:{path}"), dev_blob, path)
            self.assertEqual(self.git(exp, "rev-parse", f"{sha}:{path}"), exp_blob, path)
        return transfer

    def copy_reviewed_paths(self, exp, repo, transfer):
        for path in transfer:
            target = repo / path
            if (exp / path).is_file():
                target.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(exp / path, target)
            elif target.is_file():
                target.unlink()

    def test_compare_build_pipeline(self):
        """Measure two paired full builds on the same runner, not a release gate."""
        exp = Path.cwd().resolve()
        source = Path(os.environ["CAD_CI_SOURCE_CHECKOUT"]).resolve()
        transfer = self.reviewed_paths(exp, source, BENCHMARK_DEV)
        build_paths = [path for path in transfer if path.startswith("modules/build/src/")]
        evidence = exp / "build/compatibility/benchmark-evidence"
        evidence.mkdir(parents=True, exist_ok=True)
        project = load_project(source)
        self.assertEqual(project.forge.snapshot, "step0128")
        groups = yaml.safe_load(
            (source / "models/basic/bolted_flange/ci.yml").read_text())["verification"]
        self.assertEqual(len(groups["model"]), 9)
        result = {"status": "failed", "dev": BENCHMARK_DEV, "exp": self.git(exp, "rev-parse", "HEAD"),
                  "mode": "full", "variant": "bolted-flange", "order": ["dev", "exp", "exp", "dev"],
                  "transferred_build_source_paths": build_paths, "runs": []}

        def image_id():
            return subprocess.check_output(
                ["docker", "image", "inspect", "--format", "{{.Id}}", project.solidcraft.image],
                text=True).strip()

        try:
            with tempfile.TemporaryDirectory(prefix="cad-paired-build-") as tmp:
                root = Path(tmp)
                repos = {}
                for label in ("dev", "exp"):
                    repo = root / label
                    self.git(source, "clone", "--shared", "--no-checkout", str(source), str(repo))
                    self.git(repo, "checkout", "--detach", BENCHMARK_DEV)
                    self.git(repo, "config", "user.name", "Local Timing Test")
                    self.git(repo, "config", "user.email", "test@example.invalid")
                    if label == "exp":
                        self.copy_reviewed_paths(exp, repo, build_paths)
                        self.git(repo, "add", "-A")
                        self.git(repo, "commit", "-m", "Local reviewed build source")
                        changed = self.git(repo, "diff", "--no-renames", "--name-only",
                                           BENCHMARK_DEV, "HEAD").splitlines()
                        self.assertEqual(set(changed), set(build_paths))
                    for path in ("models", "ci.yml", "build.yml"):
                        self.assertEqual(self.git(repo, "rev-parse", f"HEAD:{path}"),
                                         self.git(source, "rev-parse", f"{BENCHMARK_DEV}:{path}"))
                    repos[label] = repo
                # Both implementations still pull the image in each timed build.
                # Start with its layers available so the first sample does not
                # pay a cold download that the other implementation avoids.
                subprocess.run(["docker", "pull", project.solidcraft.image], check=True)
                runtime = image_id()
                self.assertRegex(runtime, r"^sha256:[0-9a-f]{64}$")
                result["image_id"] = runtime
                for index, label in enumerate(result["order"], 1):
                    repo = repos[label]
                    output = repo / "build/dev"
                    if output.exists():
                        shutil.rmtree(output)
                    self.assertEqual(image_id(), runtime)
                    env = {**os.environ, "PYTHONPATH": str(repo / "modules/build/src")}
                    started = perf_counter()
                    try:
                        self.run_module(repo, "cad_model_build",
                                        ["--namespace", "dev", "--source-ref", "dev",
                                         "--model", "bolted-flange", "--verification", "full"],
                                        env=env)
                    finally:
                        cli_seconds = perf_counter() - started
                        # Old DEV writes root-owned files from its container.
                        # Record the observed ownership before normalizing this
                        # disposable output only, outside the timed interval.
                        uid, gid = os.getuid(), os.getgid()
                        foreign = ([path for path in (output, *output.rglob("*"))
                                    if (path.stat().st_uid, path.stat().st_gid) != (uid, gid)]
                                   if output.exists() else [])
                        if foreign:
                            subprocess.run(
                                ["docker", "run", "--rm", "--network", "none", "--pull=never",
                                 "--user", "0:0", "--mount",
                                 f"type=bind,source={output},target=/output",
                                 "--entrypoint", "/bin/chown", runtime,
                                 "-R", f"{uid}:{gid}", "/output"], check=True)
                        print(f"Output ownership: {label}, {len(foreign)} foreign-owned entries",
                              flush=True)
                    if label == "exp":
                        self.assertFalse(foreign, "New build must leave host-owned output")
                    self.assertEqual(image_id(), runtime)
                    plan = json.loads((output / "build-plan.json").read_text())
                    host = json.loads((output / "host-performance.json").read_text())
                    cad = json.loads((output / "performance.json").read_text())
                    model = output / "models/bolted-flange"
                    checks = json.loads((model / "model-checks.json").read_text())
                    self.assertEqual(plan["source_sha"], self.git(repo, "rev-parse", "HEAD"))
                    self.assertEqual(plan["forge"]["version"], project.forge.version)
                    self.assertEqual(plan["solidcraft"]["version"], project.solidcraft.version)
                    self.assertEqual(plan["verification"], "full")
                    self.assertEqual([row["id"] for row in plan["models"]], ["bolted-flange"])
                    self.assertEqual(plan["models"][0]["model_tests"], groups)
                    self.assertEqual([row["name"] for row in checks["tests"]], groups["model"])
                    self.assertTrue(all(row["status"] == "passed" for row in checks["tests"]))
                    edits = sum(len(row["edits"]) for row in checks["tests"])
                    self.assertEqual(edits, 16)
                    for report in (host, cad, checks):
                        self.assertEqual(report["status"], "passed")
                    if label == "exp":
                        self.assertEqual(host["runtime_image"]["id"], runtime)
                        require_completed_build(output, plan)
                    for path in ("model.sc", "model.step", "model.png", "solidcraft.json"):
                        self.assertGreater((model / path).stat().st_size, 0)
                    destination = evidence / f"{index}-{label}"
                    destination.mkdir()
                    for name in ("build-plan.json", "host-performance.json", "performance.json",
                                 "native-batch-sessions.json"):
                        shutil.copy2(output / name, destination / name)
                    for name in ("measurements.json", "model-checks.json", "verification-scope.json"):
                        shutil.copy2(model / name, destination / name)
                    phases = host["phases"]
                    wheel = phases["forge_wheel"]["elapsed_seconds"]
                    pull = phases["docker_pull"]["elapsed_seconds"]
                    prepare = (phases["prepare_runtime"]["elapsed_seconds"]
                               if "prepare_runtime" in phases else wheel + pull)
                    sample = {"label": label, "source": plan["source_sha"],
                              "cli_seconds": cli_seconds, "pipeline_seconds": host["elapsed_seconds"],
                              "cad_seconds": cad["elapsed_seconds"], "prepare_seconds": prepare,
                              "wheel_seconds": wheel, "pull_seconds": pull,
                              "edits": edits, "test_count": len(checks["tests"]),
                              "foreign_owned_entries": len(foreign)}
                    result["runs"].append(sample)
                    print("Paired build: " + json.dumps(sample), flush=True)
                result["medians"] = {
                    label: {metric: median(row[metric] for row in result["runs"]
                                           if row["label"] == label)
                            for metric in ("cli_seconds", "pipeline_seconds", "cad_seconds",
                                           "prepare_seconds", "wheel_seconds", "pull_seconds")}
                    for label in repos}
                result["status"] = "passed"
        finally:
            (evidence / "benchmark.json").write_text(json.dumps(result, indent=2) + "\n")
        self.assertEqual(self.git(source, "status", "--porcelain"), "")
        print("Paired build medians: " + json.dumps(result["medians"]), flush=True)

    def test_combined_transfer_preserves_dev_and_qualifies_one_model(self):
        exp = Path.cwd().resolve()
        source = Path(os.environ["CAD_CI_SOURCE_CHECKOUT"]).resolve()
        durable = Path(os.environ["CAD_PAGES_DURABLE_CHECKOUT"]).resolve()
        self.assertEqual(self.git(source, "rev-parse", "HEAD"), DEV)
        self.assertEqual(self.git(durable, "rev-parse", "HEAD"), GENERATED)
        self.assertEqual(self.git(source, "status", "--porcelain"), "")
        sha = self.git(exp, "rev-parse", "HEAD")
        transfer = self.reviewed_paths(exp, source, DEV)
        evidence = exp / "build/compatibility/transfer-evidence"
        evidence.mkdir(parents=True, exist_ok=True)
        started = perf_counter()
        result = {"status": "failed", "exp": sha, "dev": DEV, "generated": GENERATED,
                  "base": BASE, "transferred": transfer, "excluded": sorted(EXCLUDED),
                  "reviewed_overlap": {path: {"dev_blob": pair[0], "exp_blob": pair[1]}
                                       for path, pair in REVIEWED_OVERLAP.items()},
                  "stages": {}}
        try:
            with tempfile.TemporaryDirectory(prefix="cad-dev-transfer-") as tmp:
                root = Path(tmp)
                repo = root / "source-main"
                self.git(source, "clone", "--shared", "--no-checkout", str(source), str(repo))
                self.git(repo, "checkout", "--detach", DEV)
                self.git(repo, "config", "user.name", "Local Transfer Test")
                self.git(repo, "config", "user.email", "test@example.invalid")
                self.assertEqual(self.git(repo, "remote", "get-url", "origin"), str(source))
                self.copy_reviewed_paths(exp, repo, transfer)
                for name in ("ci", "pages"):
                    proposal = exp / f"docs/dhf/architecture/i004-{name}-workflow.yml"
                    shutil.copy2(proposal, repo / f".github/workflows/{name}.yml")
                self.verify_frozen_workflows(repo)
                self.git(repo, "add", "-A")
                self.git(repo, "commit", "-m", "Local combined frozen production transfer")
                fixture = self.git(repo, "rev-parse", "HEAD")
                result["fixture"] = fixture
                changed = set(self.git(repo, "diff", "--no-renames", "--name-only",
                                       DEV, fixture).splitlines())
                self.assertEqual(changed, set(transfer) |
                                 {".github/workflows/ci.yml", ".github/workflows/pages.yml"})
                for path in ("models", "ci.yml", "build.yml", "docs"):
                    self.assertEqual(self.git(repo, "rev-parse", f"{DEV}:{path}"),
                                     self.git(repo, "rev-parse", f"{fixture}:{path}"), path)
                result["actual_changed_paths"] = sorted(changed)
                self.assertEqual(self.git(repo, "diff", "--name-only", DEV, fixture, "--",
                                         "modules/ci/tests/test_workflows.py"), "")
                env = {**os.environ, "PYTHONPATH": os.pathsep.join(
                       str(repo / p) for p in ("modules/ci/src", "modules/build/src",
                                             "modules/pages/src")),
                       "GITHUB_HEAD_REF": "dev", "GITHUB_REF_NAME": "dev",
                       "GITHUB_EVENT_NAME": "workflow_dispatch", "GITHUB_BASE_REF": ""}
                project = load_project(repo)
                self.assertEqual(project.forge.snapshot, "step0128")
                modules = discover_modules(repo, project)
                inventory = discover_models(repo, project)
                declared = {}
                for model in inventory:
                    groups = yaml.safe_load((model.root / "ci.yml").read_text()).get("verification")
                    expected_groups = ({key: tuple(value) for key, value in groups.items()}
                                       if groups is not None else None)
                    self.assertEqual(model.verification, expected_groups, model.id)
                    if groups is not None:
                        declared[model.id] = groups
                result["declared_model_test_groups"] = declared
                models = select(inventory, None)
                self.assertEqual([m.id for m in models], ["bolted-flange"])
                # Use the actual permanent qualification CLI. It runs the
                # selected software suites and the one active S128 model.
                tick = perf_counter()
                self.run_module(repo, "cad_model_ci", ["--qualification",
                                "--qualification-scope", "full"], env=env)
                result["stages"]["qualification_s"] = perf_counter() - tick
                scope = repo / "build/dev"
                plan = json.loads((scope / "build-plan.json").read_text())
                self.assertEqual(plan["source_sha"], fixture)
                self.assertEqual(plan["forge"]["version"], project.forge.version)
                self.assertEqual([row["id"] for row in plan["models"]], ["bolted-flange"])
                self.assertFalse(plan["publication_previews"])
                self.assertEqual(plan["models"][0]["model_tests"], declared["bolted-flange"])
                checks = json.loads((scope / "models/bolted-flange/model-checks.json").read_text())
                self.assertEqual(checks["selected_tests"], declared["bolted-flange"]["model"])
                self.assertEqual({row["name"] for row in checks["tests"]},
                                 set(declared["bolted-flange"]["model"]))
                self.assertTrue(all(row["status"] == "passed" for row in checks["tests"]))
                require_completed_build(scope, plan)
                expected = receipt(project, fixture, self.git(repo, "rev-parse", "HEAD^{tree}"),
                                   None, modules, models)
                bundle = repo / "build/dev-qualification-evidence"
                validate_bundle(repo, bundle, expected, project, namespace="dev")
                for name in ("build-plan.json", "host-performance.json", "performance.json",
                             "native-batch-sessions.json"):
                    shutil.copy2(scope / name, evidence / name)
                shutil.copy2(scope / "models/bolted-flange/model-checks.json",
                             evidence / "model-checks.json")
                shutil.copy2(bundle / "promotion-qualification.json", evidence / "receipt.json")
                shutil.copy2(repo / "build/qualification-selection.json",
                             evidence / "qualification-selection.json")
                for command in ("test-output", "qualification-summary"):
                    self.run_module(repo, "cad_model_ci.workflow", [command], env=env)
                original_origin = self.git(source, "remote", "get-url", "origin")
                fetched = []
                for lane in ("main", "dev", "test"):
                    revision = json.loads((durable / lane / "build-plan.json").read_text())["source_sha"]
                    self.assertRegex(revision, r"^[0-9a-f]{40}$")
                    probe = subprocess.run(["git", "-C", str(repo), "cat-file",
                                            "-e", revision + "^{commit}"],
                                           capture_output=True)
                    if probe.returncode:
                        self.git(repo, "fetch", "--no-tags", original_origin, revision)
                        fetched.append(revision)
                result["historical_sources_fetched"] = fetched
                destination = root / "build/pages/site"
                tick = perf_counter()
                self.run_module(root, "cad_model_pages.assemble",
                                ["--repo", str(repo), "--build-root", str(durable),
                                 "--destination", str(destination),
                                 "--base-url", "https://example.test/catalog/",
                                 "--source-repository", REPOSITORY], env=env)
                result["stages"]["assembly_s"] = perf_counter() - tick
                counts = {}
                for lane in ("main", "dev", "test"):
                    plan = json.loads((durable / lane / "build-plan.json").read_text())
                    site = destination if lane == "main" else destination / lane
                    observed = json.loads((site / "pages-build.json").read_text())
                    self.assertEqual(observed["renderer_commit"], fixture)
                    self.assertEqual(observed["build_commit"], GENERATED)
                    self.assertEqual(observed["source_commit"], plan["source_sha"])
                    for row in plan["models"]:
                        self.assertTrue((site / "models" / row["id"] / "index.html").is_file())
                    counts[lane] = len(plan["models"])
                    shutil.copy2(site / "pages-build.json", evidence / (lane + "-pages.json"))
                self.assertEqual(counts, {"main": 49, "dev": 49, "test": 48})
                result["model_pages"] = counts
                preview_env = {**env, "GITHUB_HEAD_REF": "issue/i004-pages-transfer",
                               "GITHUB_BASE_REF": "dev", "PR_HEAD_REPO": REPOSITORY,
                               "GITHUB_REPOSITORY": REPOSITORY}
                route = subprocess.check_output(
                    [sys.executable, "-m", "cad_model_ci.workflow", "pages-route"],
                    cwd=repo, env=preview_env, text=True)
                self.assertEqual(route.splitlines(), ["scope=dev", "rolling=false"])
                preview = repo / "build/pages/preview"
                tick = perf_counter()
                self.run_module(repo, "cad_model_pages.assemble",
                                ["--repo", ".", "--build-root", str(durable),
                                 "--destination", str(preview), "--scope", "dev",
                                 "--base-url", "https://example.test/catalog/",
                                 "--source-repository", REPOSITORY], env=preview_env)
                result["stages"]["preview_s"] = perf_counter() - tick
                preview_record = json.loads((preview / "pages-build.json").read_text())
                self.assertEqual(preview_record["namespace"], "dev")
                self.assertEqual(preview_record["renderer_commit"], fixture)
                self.assertEqual(preview_record["build_commit"], GENERATED)
                self.assertFalse((preview / "dev").exists())
                shutil.copy2(preview / "pages-build.json", evidence / "preview.json")
                self.assertEqual(self.git(repo, "status", "--porcelain",
                                         "--", "site", "models", "ci.yml", "build.yml"), "")
                result["status"] = "passed"
        finally:
            result["elapsed_seconds"] = perf_counter() - started
            (evidence / "transfer.json").write_text(json.dumps(result, indent=2) + "\n")
        self.assertEqual(self.git(source, "rev-parse", "HEAD"), DEV)
        self.assertEqual(self.git(source, "status", "--porcelain"), "")
        self.assertEqual(self.git(durable, "rev-parse", "HEAD"), GENERATED)
        print(f"Combined DEV transfer: {len(transfer)} module/site files, one S128 full "
              "qualification and 146 historical model pages; all publication frozen", flush=True)


if __name__ == "__main__":
    unittest.main()
