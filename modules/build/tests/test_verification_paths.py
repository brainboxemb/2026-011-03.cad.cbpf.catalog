"""Verify the owner-local layout, including nested variants and real inventory."""
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from cad_model_build.verification_paths import verification_path


class VerificationPathTests(unittest.TestCase):
    def test_variant_and_root_paths_are_distinct(self):
        with TemporaryDirectory() as temp:
            owner = Path(temp).resolve()
            (owner / "ci.yml").touch()
            for relative in ("model.py", "center/model.py", "center/variants/plain.py"):
                source = owner / "cbpf" / relative
                for suffix in (".expected.json", ".verify.py"):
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
            with self.assertRaisesRegex(RuntimeError, "obsolete source-adjacent"):
                verification_path(owner / "cbpf/model.py", ".expected.json")

    def test_real_catalog_verification_sidecars_resolve_to_existing_sources(self):
        models = Path(__file__).resolve().parents[3] / "models"
        count = 0
        for suffix in (".expected.json", ".verify.py"):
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
