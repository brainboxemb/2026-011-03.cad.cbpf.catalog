from dataclasses import dataclass
from hashlib import sha1
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import Mock, patch

from cad_model_build.reference_verification import (
    _verify_historical_correction, _verify_multi_reference, match_reference_bodies,
    reference_bytes, reference_translation,
    verify_comparison, verify_saved_reference,
)


class ReferenceVerificationTests(unittest.TestCase):
    def test_reference_hash_and_local_path(self):
        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "ci.yml").touch()
            source = root / "cbpf" / "model.py"
            source.parent.mkdir()
            reference = root / "reference"
            reference.mkdir()
            data = b"ISO-10303-21;\n"
            (reference / "reference.step").write_bytes(data)
            contract = {"file": "reference/reference.step",
                        "git_blob": sha1(f"blob {len(data)}\0".encode() + data).hexdigest()}
            self.assertEqual(reference_bytes(source, contract), data)
            for override in ({"file": "../reference.step"}, {"file": "reference.step"}, {"git_blob": "bad"}):
                with self.assertRaises(RuntimeError):
                    reference_bytes(source, {**contract, **override})

    def test_owner_reference_paths_for_nested_sources_and_corrections(self):
        with TemporaryDirectory() as tmp:
            root = Path(tmp) / "owner"
            source = root / "cbpf" / "variants" / "model.py"
            source.parent.mkdir(parents=True)
            source.touch()
            (root / "ci.yml").touch()
            reference = root / "reference" / "variants"
            reference.mkdir(parents=True)
            data = b"ISO-10303-21;\n"
            (reference / "original.step").write_bytes(data)
            (reference / "correction.step").write_bytes(data)
            contract = {"git_blob": sha1(f"blob {len(data)}\0".encode() + data).hexdigest()}
            for file in ("original.step", "correction.step"):
                self.assertEqual(reference_bytes(source, {
                    **contract, "file": f"reference/variants/{file}"}), data)
            for path in ("../original.step", "reference/../../outside.step",
                         "cbpf/variants/original.step", "/tmp/reference.step",
                         "reference\\variants\\original.step"):
                with self.assertRaises(RuntimeError):
                    reference_bytes(source, {**contract, "file": path})
            outside = Path(tmp) / "outside.step"
            outside.write_bytes(data)
            (reference / "escape.step").symlink_to(outside)
            with self.assertRaisesRegex(RuntimeError, "escapes"):
                reference_bytes(source, {**contract, "file": "reference/variants/escape.step"})
            with self.assertRaisesRegex(RuntimeError, "blob mismatch"):
                reference_bytes(source, {"file": "reference/variants/original.step", "git_blob": "bad"})

    def test_catalog_reference_layout_and_pinned_bytes(self):
        models = Path(__file__).resolve().parents[3] / "models"
        for step in models.rglob("*"):
            if not step.is_file() or step.suffix.lower() not in (".step", ".stp"):
                continue
            with self.subTest(asset=step.relative_to(models)):
                owner = next(p for p in step.parents if (p / "ci.yml").is_file())
                self.assertTrue(step.is_relative_to(owner / "reference"))
                self.assertTrue((owner / "reference" / "README.md").is_file())
        for expectation in models.rglob("*.expected.json"):
            contract = json.loads(expectation.read_text(encoding="utf-8")).get("reference_step")
            if contract is None:
                continue
            source = expectation.with_name(expectation.name.removesuffix(".expected.json") + ".py")
            for ref in (contract, contract.get("source_correction")):
                if ref is not None:
                    with self.subTest(contract=expectation.relative_to(models), file=ref["file"]):
                        self.assertTrue(reference_bytes(source, ref))

    def test_reference_translation_is_explicit_and_finite(self):
        self.assertEqual(reference_translation({}), (0, 0, 0))
        self.assertEqual(reference_translation({"translation_mm": [0, 0, 26.8]}),
                         (0, 0, 26.8))
        for value in (None, [1, 2], [0, 0, True], [0, 0, "1"],
                      [0, 0, float("nan")], [0, 0, float("inf")]):
            with self.assertRaises(RuntimeError):
                reference_translation({"translation_mm": value})

    def test_comparison_fails_closed(self):
        contract = {"tolerance_mm": 0.05, "volume_tolerance_mm3": 0.05}
        report = {"identical": True, "deviation": {"max_mm": 0.01},
                  "difference": {"volume_mm3": -0.02}}
        verify_comparison(report, contract)
        for override in ({"identical": False}, {"deviation": {"max_mm": 0.051}},
                         {"difference": {"volume_mm3": -0.051}},
                         {"deviation": {"max_mm": float("nan")}}):
            with self.assertRaises(RuntimeError):
                verify_comparison({**report, **override}, contract)

    def test_multi_body_matching_uses_world_pose_not_order_or_name(self):
        @dataclass(frozen=True)
        class Body:
            name: str
            minimum: tuple
            maximum: tuple
            volume_mm3: float = 1.0
            closed: bool = True

        a = Body("left", (-2, 0, 0), (-1, 1, 1))
        b = Body("right", (1, 0, 0), (2, 1, 1))
        ra = Body("import2", a.minimum, a.maximum)
        rb = Body("import1", b.minimum, b.maximum)
        contract = {"body_count": 2, "tolerance_mm": 0.05, "volume_tolerance_mm3": 0.05}
        self.assertEqual(match_reference_bodies([a, b], [rb, ra], contract),
                         [(a, ra), (b, rb)])
        for refs in ([ra], [ra, ra], [ra, Body("wrong", b.minimum, b.maximum, 1.1)],
                     [ra, Body("open", b.minimum, b.maximum, closed=False)],
                     [ra, Body("shifted", (1.2, 0, 0), (2.2, 1, 1))]):
            with self.assertRaises(RuntimeError):
                match_reference_bodies([a, b], refs, contract)
        for count in (True, 1, 3):
            with self.assertRaises(RuntimeError):
                match_reference_bodies([a, b], [ra, rb], {**contract, "body_count": count})


    def test_reference_mismatch_reports_other_pairs_but_still_fails_gate(self):
        @dataclass(frozen=True)
        class Body:
            name: str
            minimum: tuple
            maximum: tuple
            volume_mm3: float = 1.0
            closed: bool = True

        a = Body("a", (0, 0, 0), (1, 1, 1))
        b = Body("b", (2, 0, 0), (3, 1, 1))
        ra = Body("ra", a.minimum, a.maximum, 0.8)
        rb = Body("rb", b.minimum, b.maximum)

        class Engine:
            def measure(self):
                return [a, b, ra, rb]

        contract = {"body_count": 2, "tolerance_mm": 0.05,
                    "volume_tolerance_mm3": 0.05, "spacing_mm": 0.25}
        report = {"status": "failed"}

        def compare(backend, command, params):
            different = params["a"] == "a"
            return {"identical": not different,
                    "deviation": {"max_mm": 0.2 if different else 0},
                    "difference": {"volume_mm3": 0.2 if different else 0}}

        with patch("cad_model_build.reference_verification.query", side_effect=compare):
            with self.assertRaisesRegex(RuntimeError, "1/2 comparisons passed"):
                _verify_multi_reference(Engine(), None, [a, b], contract, report)
        self.assertEqual(report["status"], "failed")
        self.assertEqual(report["passed_pairs"], 1)
        self.assertIn("matching_error", report)
        self.assertEqual([row["status"] for row in report["pairs"]], ["failed", "passed"])


    def test_historical_correction_requires_exact_missing_cut_signature(self):
        from copy import deepcopy

        correction = {"minimum": [-1, 0, 0], "maximum": [1, 1, 2],
                      "historical_volume_mm3": 4, "corrected_volume_mm3": 3,
                      "historical_deviation_mm": 1, "missing_cut_regions": 2,
                      "historical_faces": 6, "corrected_faces": 18,
                      "provenance": "source revision and independently reconstructed STEP"}
        a = {"minimum": [-1, 0, 0], "maximum": [1, 1, 2],
             "closed": True, "volume_mm3": 3}
        row = {"candidate": a, "reference": {**a, "volume_mm3": 4},
               "comparison": {"identical": False, "deviation": {"max_mm": 1},
                              "difference": {"volume_mm3": 1},
                              "only_in_a": {"regions": 0}, "only_in_b": {"regions": 2},
                              "unlisted_regions": 0, "a": {"faces": 18}, "b": {"faces": 6}}}
        contract = {"tolerance_mm": 0.05, "volume_tolerance_mm3": 0.05}
        _verify_historical_correction(row, correction, contract)
        for key, value in (("only_in_a", {"regions": 1}), ("only_in_b", {"regions": 3}),
                           ("difference", {"volume_mm3": 0.9}),
                           ("deviation", {"max_mm": 1.1}), ("unlisted_regions", 1)):
            changed = deepcopy(row)
            changed["comparison"][key] = value
            with self.assertRaises(RuntimeError):
                _verify_historical_correction(changed, correction, contract)
        with self.assertRaises(RuntimeError):
            _verify_historical_correction(row, {**correction, "historical_volume_mm3": 4.1}, contract)

    def test_source_correction_is_not_implicit_single_body_override(self):
        with self.assertRaisesRegex(RuntimeError, "explicit multi-body reference"):
            verify_saved_reference(saved=None, source=None, batch=None,
                                   contract={"source_correction": {}}, evidence=None)

    def test_diagnostic_correction_never_accepts_open_reference(self):
        @dataclass(frozen=True)
        class Body:
            name: str
            minimum: tuple
            maximum: tuple
            volume_mm3: float = 1.0
            closed: bool = True

        a = Body("a", (0, 0, 0), (1, 1, 1))
        b = Body("b", (2, 0, 0), (3, 1, 1))
        ra = Body("ra", a.minimum, a.maximum, 0.8, closed=False)
        rb = Body("rb", b.minimum, b.maximum)

        class Engine:
            def measure(self):
                return [a, b, ra, rb]

        contract = {"body_count": 2, "tolerance_mm": 0.05,
                    "volume_tolerance_mm3": 0.05, "spacing_mm": 0.25,
                    "source_correction": {}}
        report = {"status": "failed"}
        with patch("cad_model_build.reference_verification.query") as compare:
            with self.assertRaisesRegex(RuntimeError, "Expected closed"):
                _verify_multi_reference(Engine(), None, [a, b], contract, report)
        compare.assert_not_called()
        self.assertEqual(report["status"], "failed")


class LinkedComparisonTests(unittest.TestCase):
    @dataclass(frozen=True)
    class Body:
        name: str
        minimum: tuple
        maximum: tuple
        volume_mm3: float = 1.0
        closed: bool = True

    def execute(self, *, reuse=True, wrong_pose=False, near_limit=False, audit_only=False, correction=False, failed=False):
        body = self.Body
        candidates = [body("c1", (0, 0, 0), (1, 1, 1)),
                      body("c2", (10, 0, 0), (11, 1, 1))]
        references = [body("r1", (0, 0, 0), (1, 1, 1)),
                      body("r2", (10, 0, 0), (11, 1, 1))]
        tree = {"components": [
            {"id": 1, "name": "candidate", "bodies": ["C"]},
            {"id": 2, "name": "reference", "bodies": ["R"]},
        ]}
        def row(name, comp, path, origin):
            return {"component": comp, "path": [path],
                    "frame": {"origin": origin, "x": [1, 0, 0],
                              "y": [0, 1, 0], "z": [0, 0, 1]},
                    "bodies": [{"name": name, "closed": True}]}
        mass = {"occurrences": [
            row("c1", 1, 1, [0, 0, 0]), row("r1", 2, 2, [0, 0, 0]),
            row("c2", 1, 3, [10, 0, 0]),
            row("r2", 2, 4, [10.01 if wrong_pose else 10, 0, 0]),
        ]}
        engine = Mock()
        engine.measure.return_value = candidates + references
        contract = {"body_count": 2, "tolerance_mm": 0.05, "volume_tolerance_mm3": 0.05,
                    "spacing_mm": 0.25, "reuse_linked_definitions": reuse,
                    "audit_linked_definitions": audit_only}
        if correction:
            contract["source_correction"] = {}
        report = {}
        def native(backend, method, args):
            if method == "component.list":
                return tree
            if method == "assembly.mass_properties":
                return mass
            self.assertEqual(method, "inspect.compare")
            self.assertEqual(args["spacing"], 0.25)
            self.assertEqual(args["tolerance"], 0.05)
            return {"identical": not failed, "deviation": {"max_mm": 0.05 if near_limit else 0.01},
                    "difference": {"volume_mm3": 0}}
        with patch("cad_model_build.reference_verification.query", side_effect=native) as query:
            _verify_multi_reference(engine, object(), candidates, contract, report)
        return report, [call.args[1] for call in query.call_args_list]

    def test_one_definition_and_two_physical_occurrences(self):
        report, calls = self.execute()
        self.assertEqual(report["direct_comparisons"], 1)
        self.assertEqual(report["linked_occurrences"], 1)
        self.assertEqual(calls.count("inspect.compare"), 1)
        self.assertEqual(report["pairs"][1]["verification"], "linked-definition")
        self.assertNotIn("comparison", report["pairs"][1])
        self.assertEqual(report["pairs"][1]["comparison_reused_from"]["candidate"], "c1")

    def test_failed_pose_proof_and_near_threshold_compare_all(self):
        for kwargs in ({"wrong_pose": True}, {"near_limit": True}):
            report, calls = self.execute(**kwargs)
            self.assertEqual(report["direct_comparisons"], 2)
            self.assertEqual(calls.count("inspect.compare"), 2)
            self.assertEqual(report["linked_occurrences"], 0)

    def test_default_no_extra_probes_and_all_direct(self):
        report, calls = self.execute(reuse=False)
        self.assertEqual(calls, ["inspect.compare", "inspect.compare"])
        self.assertEqual(report["direct_comparisons"], 2)

    def test_invalid_opt_in_fails_closed(self):
        with self.assertRaises(RuntimeError):
            self.execute(reuse="yes")

    def test_audit_only_never_skips_comparison(self):
        report, calls = self.execute(reuse=False, audit_only=True)
        self.assertTrue(report["occurrence_audit"]["all_groups_eligible_for_review"])
        self.assertEqual(calls.count("inspect.compare"), 2)
        self.assertEqual(report["linked_occurrences"], 0)

    def test_historical_correction_cannot_opt_in_to_reuse(self):
        with self.assertRaisesRegex(RuntimeError, "historical correction"):
            self.execute(correction=True)

    def test_failed_representative_cannot_pass_linked_pairs(self):
        with self.assertRaisesRegex(RuntimeError, "0/2"):
            self.execute(failed=True)

