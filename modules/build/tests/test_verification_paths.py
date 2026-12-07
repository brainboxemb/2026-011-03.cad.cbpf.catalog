"""Verify the owner-local layout, including nested variants and real inventory."""
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

import yaml

from cad_model_build.verification_paths import load_expectations, verification_path


class VerificationPathTests(unittest.TestCase):
    def test_variant_and_root_paths_are_distinct(self):
        with TemporaryDirectory() as temp:
            owner = Path(temp).resolve()
            (owner / "ci.yml").touch()
            for relative in ("model.py", "center/model.py", "center/variants/plain.py"):
                source = owner / "cbpf" / relative
                for suffix in (".expected.yml", ".verify.py"):
                    self.assertEqual(
                        verification_path(source, suffix),
                        (owner / "verify" / relative).with_suffix(suffix),
                    )

    def test_legacy_sidecar_is_rejected_even_when_new_file_exists(self):
        with TemporaryDirectory() as temp:
            owner = Path(temp)
            (owner / "ci.yml").touch()
            for name in ("cbpf", "verify"):
                (owner / name).mkdir()
                (owner / name / "model.expected.json").touch()
            with self.assertRaisesRegex(RuntimeError, "Obsolete verification file"):
                verification_path(owner / "cbpf/model.py", ".expected.yml")

    def test_real_catalog_verification_sidecars_resolve_to_existing_sources(self):
        models = Path(__file__).resolve().parents[3] / "models"
        count = 0
        for suffix in (".expected.yml", ".verify.py"):
            for path in models.rglob("*" + suffix):
                self.assertIn("verify", path.parts, path)
                owner = next(parent for parent in path.parents
                             if parent.name == "verify" and (parent.parent / "ci.yml").is_file())
                relative = path.relative_to(owner).as_posix()
                source = owner.parent / "cbpf" / (relative.removesuffix(suffix) + ".py")
                self.assertTrue(source.is_file(), source)
                self.assertEqual(verification_path(source, suffix), path)
                count += 1
        self.assertGreater(count, 0)

    def test_real_contracts_are_readable_and_active_entries_have_expectations(self):
        models = Path(__file__).resolve().parents[3] / "models"
        self.assertEqual(list(models.rglob("*.expected.json")), [])
        for path in models.rglob("*.expected.yml"):
            with self.subTest(path=path):
                load_expectations(path)
        for config in models.rglob("ci.yml"):
            data = yaml.safe_load(config.read_text(encoding="utf-8"))
            if data.get("kind") == "group" or not data.get("process", True):
                continue
            entries = ([{"source": data["source"]}] if "source" in data
                       else data["variants"]) + data.get("qualifications", [])
            for entry in entries:
                with self.subTest(source=entry["source"], owner=config.parent):
                    path = verification_path(config.parent / entry["source"], ".expected.yml")
                    self.assertTrue(path.is_file(), path)

    def test_bad_expectations_fail_with_filename(self):
        good = "tolerance_mm: 0.001\ntolerance_mm3: 0.01\nbodies: [{closed: true}]\n"
        with TemporaryDirectory() as temp:
            path = Path(temp) / "model.expected.yml"
            path.write_text(good)
            self.assertEqual(load_expectations(path)["tolerance_mm"], 0.001)
            for bad in (good + "bodies: []\n",
                        good.replace("closed: true", "closed: true, closed: false"),
                        good + "unknown_assertion: true\n",
                        good.replace("0.001", ".nan"),
                        good.replace("0.001", "true"),
                        good.replace("[{closed: true}]", "[]"),
                        good + "model_checks: 'yes'\n",
                        "!!python/object:example {}"):
                with self.subTest(bad=bad):
                    path.write_text(bad)
                    with self.assertRaisesRegex(RuntimeError, "model.expected.yml"):
                        load_expectations(path)
