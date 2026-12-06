from dataclasses import dataclass
from hashlib import sha1
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import Mock, patch

from cad_model_build.reference_verification import (
    _verify_multi_reference, match_reference_bodies, reference_bytes, reference_translation, verify_comparison,
)


class ReferenceVerificationTests(unittest.TestCase):
    def test_reference_hash_and_local_path(self):
        with TemporaryDirectory() as tmp:
            source = Path(tmp) / "model.py"
            data = b"ISO-10303-21;\n"
            source.with_name("reference.step").write_bytes(data)
            contract = {"file": "reference.step",
                        "git_blob": sha1(f"blob {len(data)}\0".encode() + data).hexdigest()}
            self.assertEqual(reference_bytes(source, contract), data)
            for override in ({"file": "../reference.step"}, {"git_blob": "bad"}):
                with self.assertRaises(RuntimeError):
                    reference_bytes(source, {**contract, **override})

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


class LinkedComparisonTests(unittest.TestCase):
    @dataclass(frozen=True)
    class Body:
        name: str
        minimum: tuple
        maximum: tuple
        volume_mm3: float = 1.0
        closed: bool = True

    def execute(self, *, reuse=True, wrong_pose=False, near_limit=False):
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
                    "spacing_mm": 0.25, "reuse_linked_definitions": reuse}
        report = {}
        def native(backend, method, args):
            if method == "component.list":
                return tree
            if method == "assembly.mass_properties":
                return mass
            self.assertEqual(method, "inspect.compare")
            self.assertEqual(args["spacing"], 0.25)
            self.assertEqual(args["tolerance"], 0.05)
            return {"identical": True, "deviation": {"max_mm": 0.05 if near_limit else 0.01},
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
