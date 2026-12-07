"""Offline tests of the disposable paired-benchmark evidence contract."""
import json
from pathlib import Path
import tempfile
import unittest

from cad_model_build.paired_benchmark import compare, read_evidence


class PairedBenchmarkTests(unittest.TestCase):
    def evidence(self, root):
        row = {"id": "a", "status": "passed", "elapsed_seconds": 10,
               "direct_rpc": {"inspect.compare": {"count": 1, "elapsed_seconds": 3}}}
        plan = {"source_sha": "sha", "verification": "full", "forge": {"version": "pin"},
                "solidcraft": {"version": "0.57.0"}, "models": [{"id": "a"}]}
        report = {**plan, "models": [row], "status": "passed", "actual_workers": 3,
                  "elapsed_seconds": 10, "environment": {"cpu_model": "cpu"}}
        host = {**plan, "status": "passed"}
        for name, value in (("build-plan", plan), ("performance", report),
                            ("host-performance", host),
                            ("native-batch-sessions", {"status": "passed", "process_starts": [1]*6})):
            (root / f"{name}.json").write_text(json.dumps(value))
        return report

    def test_exact_inventory(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self.evidence(root)
            a = read_evidence(root, "sha", 1)
            self.assertIn("Common cases (1)", compare(a, a))
            with self.assertRaises(ValueError):
                read_evidence(root, "wrong", 1)
            with self.assertRaises(ValueError):
                read_evidence(root, "sha", 2)

    def test_reject_failed_model(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            report = self.evidence(root)
            report["models"][0]["status"] = "failed"
            (root / "performance.json").write_text(json.dumps(report))
            with self.assertRaises(ValueError):
                read_evidence(root, "sha", 1)

    def test_added_case_and_runner_mismatch(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self.evidence(root)
            a = read_evidence(root, "sha", 1)
            report, rows = a
            b = (dict(report), {**rows, "b": dict(rows["a"], id="b")})
            self.assertIn("Added: b", compare(a, b))
            b[0]["environment"] = {"cpu_model": "different"}
            with self.assertRaises(ValueError):
                compare(a, b)


if __name__ == "__main__":
    unittest.main()
