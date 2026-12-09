"""Read-only replay of EXP planning against a real, independent DEV catalog."""

import os
import json
import sys
from pathlib import Path
import subprocess
import runpy
from time import perf_counter
import unittest
from unittest.mock import patch

import yaml

from cad_model_build.plan import resolve_plan, source_sha
from cad_model_build.model_probe import SharedAssemblyEditChecks, select_model_tests
from cad_model_build.reference_verification import reference_bytes, reference_translation
from cad_model_build.verification_paths import load_expectations, verification_path
from cad_model_ci.__main__ import (
    _output_namespace, _selection, model_selection, qualification_selection,
    verification_mode,
)
from cad_model_ci.config import load_build, load_project
from cad_model_ci.items import discover_models, discover_modules, select
from cad_model_ci.selection import changed_selection


class DevReplayTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.repo = Path(os.environ["CAD_CI_SOURCE_CHECKOUT"]).resolve()
        cls.sha = source_sha(cls.repo)
        cls.before = cls.status()
        started = perf_counter()
        cls.project = load_project(cls.repo)
        cls.models = discover_models(cls.repo, cls.project)
        cls.modules = discover_modules(cls.repo, cls.project)
        cls.raw = {}
        for path in sorted((cls.repo / "models").rglob("ci.yml")):
            data = yaml.safe_load(path.read_text())
            if data.get("kind") != "group":
                cls.raw[data["id"]] = (path, data)
        cls.active = {owner for owner, (_, data) in cls.raw.items()
                      if data.get("process", True)}
        print(f"DEV replay: source {cls.sha}; pin {cls.project.forge.snapshot}; "
              f"{len(cls.models)} owners, {len(cls.active)} active; "
              f"inventory {perf_counter() - started:.3f} s", flush=True)

    @classmethod
    def status(cls):
        return subprocess.check_output(
            ["git", "-C", str(cls.repo), "status", "--porcelain",
             "--untracked-files=all"], text=True)

    @classmethod
    def tearDownClass(cls):
        if cls.status() != cls.before or source_sha(cls.repo) != cls.sha:
            raise AssertionError("DEV replay changed its source checkout")

    def plan(self, owners, *, namespace="dev", source_ref="dev",
             verification="full", qualification=False):
        return resolve_plan(repo=self.repo, project=self.project, models=self.models,
                            selected_ids=tuple(owners), namespace=namespace,
                            source_ref=source_ref, verification=verification,
                            qualification=qualification)

    def test_inventory_and_all_variant_plans_match_authored_configs(self):
        raw_project = yaml.safe_load((self.repo / "ci.yml").read_text())
        self.assertEqual(self.project.forge.snapshot, raw_project["dependencies"]["forge"]["snapshot"])
        self.assertEqual(self.project.forge.version, raw_project["dependencies"]["forge"]["version"])
        self.assertEqual({m.id for m in self.models}, set(self.raw))
        self.assertEqual({m.id for m in select(self.models, None)}, self.active)
        expected = {}
        for owner, (path, data) in self.raw.items():
            public = ([{"id": owner, "source": data["source"]}]
                      if "source" in data else data["variants"])
            for row in public + data.get("qualifications", []):
                expected[row["id"]] = (owner, (path.parent / row["source"]).relative_to(self.repo).as_posix(),
                                       row in data.get("qualifications", []), data.get("verification"))
        # This is plan-only inventory coverage, not permanent model selection.
        # No model program or native runtime is invoked.
        plan = self.plan(self.raw)
        observed = {row["id"]: (row["owner"], row["source"],
                               row.get("qualification_only", False), row.get("model_tests"))
                    for row in plan["models"]}
        self.assertEqual(observed, expected)
        self.assertEqual(plan["source_sha"], self.sha)
        self.assertEqual(plan["forge"]["version"], self.project.forge.version)
        self.assertEqual(plan["solidcraft"]["version"], self.project.solidcraft.version)
        self.assertTrue(all(row["built_source_sha"] == self.sha for row in plan["models"]))
        print(f"DEV plan inventory: {len(expected)} variants; "
              f"{sum(not row[2] for row in expected.values())} public; "
              f"{sum(row[2] for row in expected.values())} internal", flush=True)

    def test_explicit_groups_discover_real_model_test_functions(self):
        checked = []
        for model in self.models:
            if model.verification is None:
                continue
            with self.subTest(owner=model.id):
                plan = self.plan((model.id,))
                self.assertEqual(len(plan["models"]), 1)
                row = plan["models"][0]
                source = self.repo / row["source"]
                contract = load_expectations(verification_path(source, ".expected.yml"))
                self.assertIn("parameters", contract)
                self.assertNotIn("assembly", contract)
                namespace = runpy.run_path(str(verification_path(source, ".verify.py")))
                for regression, group in ((False, "model"), (True, "regression")):
                    selected = select_model_tests(namespace, regression=regression,
                                                  model_tests=row["model_tests"])
                    self.assertEqual([name for name, _ in selected],
                                     list(model.verification[group]))
                checked.append(model.id)
        self.assertIn("bolted-flange", checked)
        if self.sha == "f41929111bd62beff149a3921c74a78173b0cb40":
            self.assertTrue({"csg-cube", "plate", "vent-plate", "sample-plate",
                             "plastic-enclosure"} <= set(checked))
        print("DEV real test discovery: " + ", ".join(sorted(checked)), flush=True)

    def test_configured_verification_inputs_without_cad(self):
        """Check all configured inputs, including parked owners, without CAD."""
        if self.sha != "9d732dc18ef41a4458b87b2752346d783ada909c":
            self.skipTest("Use the documented current DEV verification-input fixture")
        plan = self.plan(self.raw)
        evidence = []
        # The real verifier imports owner-local helpers using the repository
        # root. Use this checkout, never the older EXP model tree.
        with patch.object(sys, "path", [str(self.repo), *sys.path]):
            for row in plan["models"]:
                with self.subTest(variant=row["id"]):
                    source = self.repo / row["source"]
                    expected = verification_path(source, ".expected.yml")
                    sidecar = verification_path(source, ".verify.py")
                    item = {"id": row["id"], "owner": row["owner"],
                            "active": row["owner"] in self.active,
                            "qualification_only": row.get("qualification_only", False),
                            "expected_yaml": expected.is_file(),
                            "test_functions": [], "reference_blobs": [],
                            "shared_edit_mapping": False}
                    evidence.append(item)
                    if not expected.is_file():
                        self.assertFalse(sidecar.is_file())
                        self.assertNotIn("model_tests", row)
                        continue
                    contract = load_expectations(expected)
                    if contract.get("model_checks"):
                        self.assertTrue(sidecar.is_file())
                    if sidecar.is_file():
                        self.assertIn("parameters", contract)
                        namespace = runpy.run_path(str(sidecar))
                        groups = row.get("model_tests")
                        tests = select_model_tests(namespace, model_tests=groups)
                        regression = select_model_tests(namespace, regression=True,
                                                        model_tests=groups)
                        item["test_functions"] = [name for name, _ in tests]
                        item["regression_functions"] = [name for name, _ in regression]
                        if groups is None:
                            self.assertEqual(item["test_functions"], item["regression_functions"])
                        else:
                            self.assertEqual(item["test_functions"], groups["model"])
                            self.assertEqual(item["regression_functions"], groups["regression"])
                        if "REUSE_ASSEMBLY_EDITS" in namespace:
                            self.assertIn("assembly", contract)
                            # Constructor validates one-to-one mapping to declared
                            # edits. No edit, measurement or SolidCraft session.
                            shared = SharedAssemblyEditChecks(
                                tests, namespace["REUSE_ASSEMBLY_EDITS"], contract,
                                {}, Path("unused.json"), verification="full")
                            self.assertEqual(len(shared.by_edit), len(tests))
                            item["shared_edit_mapping"] = True
                    elif "model_tests" in row:
                        self.fail("Configured test group has no Python file")
                    if "reference_step" in contract:
                        reference = contract["reference_step"]
                        reference_translation(reference)
                        self.assertTrue(reference_bytes(source, reference))
                        item["reference_blobs"].append(reference["git_blob"])
                        if "source_correction" in reference:
                            correction = reference["source_correction"]
                            self.assertTrue(reference_bytes(source, correction))
                            item["reference_blobs"].append(correction["git_blob"])
        summary = {
            "source": self.sha, "configured_cases": len(evidence),
            "expected_yaml": sum(item["expected_yaml"] for item in evidence),
            "cases_with_tests": sum(bool(item["test_functions"]) for item in evidence),
            "test_functions": sum(len(item["test_functions"]) for item in evidence),
            "shared_edit_mappings": sum(item["shared_edit_mapping"] for item in evidence),
            "reference_blobs_checked": sum(len(item["reference_blobs"]) for item in evidence),
            "cases_without_expected_yaml": [item["id"] for item in evidence
                                            if not item["expected_yaml"]],
            "cases": evidence,
        }
        # Exact counts belong to this immutable fixture only, not future
        # model acceptance criteria or a maintained second catalog inventory.
        self.assertEqual(
            [summary[key] for key in ("configured_cases", "expected_yaml",
                                      "cases_with_tests", "test_functions",
                                      "shared_edit_mappings", "reference_blobs_checked")],
            [52, 52, 28, 92, 2, 26])
        self.assertEqual(summary["cases_without_expected_yaml"], [])
        print("DEV verification inputs: " + json.dumps(
            {key: value for key, value in summary.items() if key != "cases"}), flush=True)
        output = Path(os.environ["CAD_REPLAY_EVIDENCE"]).resolve()
        self.assertFalse(output.is_relative_to(self.repo))
        output.mkdir(parents=True, exist_ok=True)
        (output / "verification-inputs.json").write_text(json.dumps(summary, indent=2) + "\n")

    def test_actual_temporary_selection_and_permanent_activation(self):
        data = yaml.safe_load((self.repo / "build.yml").read_text())
        branch = data["branch"]
        self.assertIsNone(load_build(self.repo, "dev"))
        with patch.dict(os.environ, {"GITHUB_EVENT_NAME": "pull_request",
                                     "GITHUB_BASE_REF": "dev"}, clear=True):
            selection = _selection(self.repo, self.project, branch, self.modules, self.models)
            selected = model_selection(self.project, branch, selection, self.models)
            self.assertEqual(selected.models, tuple(data["models"]))
            namespace = _output_namespace(self.project, branch, selected)
            self.assertEqual(namespace, "dev")
            mode = verification_mode(self.project, branch, selected)
            self.assertEqual(mode, data["verification"])
            plan = self.plan(selected.models, namespace=namespace, source_ref=branch,
                             verification=mode)
            self.assertEqual({row["owner"] for row in plan["models"]}, set(data["models"]))
            self.assertTrue(all(row["native"]["png"] for row in plan["models"]))
        with patch.dict(os.environ, {}, clear=True):
            permanent = _selection(self.repo, self.project, "main", self.modules, self.models)
            self.assertIsNone(permanent.models)
            self.assertEqual({m.id for m in select(self.models, permanent.models)}, self.active)
            self.assertEqual(verification_mode(self.project, "main", permanent), "full")
        if self.sha == "9d732dc18ef41a4458b87b2752346d783ada909c":
            self.assertEqual([row["id"] for row in plan["models"]],
                             ["corner-bracket", "corner-bracket-chamfer", "corner-bracket-sharp"])
        print(f"DEV temporary replay: {branch}, selected {', '.join(data['models'])}, "
              f"{mode}; permanent active {', '.join(sorted(self.active))}", flush=True)

    def test_real_diff_and_qualification_impact(self):
        fixtures = {
            "9856b5a3c880cb039850f149281fb6d3caf9dbe1": (
                "d6cece0de7fe4a679c63f0be88a093db72c8d299", "docs-only"),
            "2ddee79b05091d2bb91461cc24d6fbbff0084794": (
                "9856b5a3c880cb039850f149281fb6d3caf9dbe1", "parked-owner changes"),
            "f41929111bd62beff149a3921c74a78173b0cb40": (
                "2ddee79b05091d2bb91461cc24d6fbbff0084794", "parked-owner changes"),
            "9d732dc18ef41a4458b87b2752346d783ada909c": (
                "41d850f0a32b5fb0a3006fbd186673ed7c092c8e", "parked verification only"),
        }
        self.assertIn(self.sha, fixtures, "Use a documented immutable DEV replay fixture")
        baseline, description = fixtures[self.sha]
        expected_modules = ("pages",) if description == "parked-owner changes" else ()
        if description == "parked-owner changes":
            self.assertTrue({"csg-cube", "plate", "vent-plate"} <= self.raw.keys())
            self.assertTrue({"csg-cube", "plate", "vent-plate"}.isdisjoint(self.active))
        context = {"GITHUB_EVENT_NAME": "push", "GH_TOKEN": "fixture",
                   "GITHUB_REPOSITORY": "fixture/catalog",
                   "GITHUB_SHA": self.sha, "GITHUB_RUN_ID": "1"}
        with patch.dict(os.environ, context, clear=True), patch(
                "cad_model_ci.__main__.last_successful_dev_sha", return_value=baseline):
            selected = _selection(self.repo, self.project, "dev", self.modules, self.models)
            self.assertEqual(selected.modules, expected_modules)
            self.assertEqual(selected.models, ())
        with patch.dict(os.environ, context, clear=True), patch(
                "cad_model_ci.__main__.successful_qualification_shas", return_value=(baseline,)):
            selected, used, reason = qualification_selection(
                self.repo, self.project, "dev", self.modules, self.models,
                scope="impacted", source_sha=self.sha)
            self.assertEqual((used, reason), (baseline, "changed-impact"))
            self.assertEqual(selected.models, ())
            self.assertEqual(selected.modules, expected_modules)
        website = changed_selection(branch="dev", paths=("site/layouts/home.html",),
                                    modules=self.modules, models=self.models)
        self.assertEqual(website.modules, ("pages",))
        self.assertEqual(website.models, ())
        shared = changed_selection(branch="dev", paths=("modules/build/src/cad_model_build/plan.py",),
                                   modules=self.modules, models=self.models)
        self.assertEqual(set(shared.models), self.active)
        print(f"DEV impact replay: {description} = {expected_modules} modules, no CAD; "
              "site only = Pages tests; shared build code = active models", flush=True)


if __name__ == "__main__":
    unittest.main()
