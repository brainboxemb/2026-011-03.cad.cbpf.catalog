from pathlib import Path
from types import SimpleNamespace
import tempfile
import unittest

from cad_model_build.drawing_artifacts import export_declared_drawings, attach_drawing_artifacts


class NativeDrawingArtifactTests(unittest.TestCase):
    def test_explicit_native_exports_and_plan_paths(self):
        class Engine:
            def create_drawing(self, model, *, name):
                return name

            def inspect_drawing(self, drawing):
                return {"name": drawing, "sheets": [{"name": "Sheet 1"}]}

            def export(self, drawing, path):
                path.write_bytes(b"%PDF-1.7" if path.suffix == ".pdf" else b"\x89PNG\r\n\x1a\n")

        with tempfile.TemporaryDirectory() as tmp:
            output = Path(tmp)
            root = output / "models/plate"
            root.mkdir(parents=True)
            model = SimpleNamespace(drawings=[SimpleNamespace(name="Plate", artifact_stem="Plate")])
            export_declared_drawings(Engine(), model, root)
            plan = {"models": [{"commands": "models/plate/solidcraft.json", "drawings": []}]}
            attach_drawing_artifacts(output, plan)
            (row,) = plan["models"][0]["drawings"]
            self.assertEqual(row["path"], "models/plate/drawings/Plate.pdf")
            self.assertEqual(row["preview"], "models/plate/drawings/Plate.png")
            self.assertEqual(row["inspect"], "models/plate/drawings/Plate.json")
            (root / "drawings/Plate.pdf").write_bytes(b"not PDF")
            with self.assertRaises(RuntimeError):
                attach_drawing_artifacts(output, plan)
