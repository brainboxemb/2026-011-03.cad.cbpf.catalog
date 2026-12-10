import base64
import struct
import tempfile
import unittest
from pathlib import Path
from unittest.mock import Mock, patch

from cad_model_build.snapshot_batch import SnapshotBatch, supports_snapshot_camera


class NativePresentationTests(unittest.TestCase):
    def setUp(self):
        self.png = b"\x89PNG\r\n\x1a\n" + b"\0" * 8 + struct.pack(">II", 1280, 800)
        self.camera = {"target": [0, 0, 5], "yaw": 0, "pitch": -1.55,
                       "distance": 90, "fov": 0}

    def test_default_uses_existing_forge_screenshot(self):
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp) / "model.png"
            engine = Mock()
            engine.screenshot.side_effect = lambda path, **kwargs: path.write_bytes(self.png)
            batch = SnapshotBatch(Path(tmp))
            with patch.object(batch, "session", return_value=(engine, Mock())):
                self.assertTrue(batch.snapshot(target, None))
            engine.screenshot.assert_called_once_with(target, view="iso", width=1280,
                                                       height=800, grid=False, axes=False)
            self.assertEqual(len(batch.native_snapshots), 1)
            self.assertEqual(batch.snapshot_process_starts, [])

    def test_explicit_camera_uses_existing_native_transport(self):
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp) / "top.png"
            engine, backend = Mock(), Mock()
            session = backend._require_session.return_value
            session.call.return_value = {"content": [{"type": "image", "mimeType": "image/png",
                "data": base64.b64encode(self.png).decode()}]}
            batch = SnapshotBatch(Path(tmp))
            with patch.object(batch, "session", return_value=(engine, backend)):
                self.assertTrue(batch.snapshot(target, self.camera))
            session.call.assert_called_once_with("screenshot", {"camera": self.camera,
                "width": 1280, "height": 800, "grid": False, "axes": False})
            self.assertEqual(target.read_bytes(), self.png)
            engine.screenshot.assert_not_called()

    def test_unsupported_camera_is_explicit_cli_case(self):
        self.assertTrue(supports_snapshot_camera(self.camera))
        self.assertFalse(supports_snapshot_camera({"pitch": -1.55}))
        self.assertFalse(supports_snapshot_camera({**self.camera, "up": "y"}))
        batch = SnapshotBatch(Path("."))
        with patch.object(batch, "session") as session:
            self.assertFalse(batch.snapshot(Path("unused.png"), {"yaw": 1}))
        session.assert_not_called()

    def test_exploded_capture_and_following_ordinary_capture_share_live_session(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            engine, backend = Mock(), Mock()
            batch = SnapshotBatch(root)
            state = {"view": None}
            events = []

            def native_query(owner, command, params):
                self.assertIs(owner, backend)
                events.append((command, params))
                if command == "explode.list":
                    return {"views": [{"name": "Review", "id": 17}]}
                self.assertEqual(command, "explode.show")
                state["view"] = params["view"]

            def capture(path, **kwargs):
                events.append(("screenshot", state["view"]))
                path.write_bytes(self.png)

            engine.screenshot.side_effect = capture
            with patch.object(batch, "session", return_value=(engine, backend)), \
                    patch("cad_model_build.snapshot_batch.query", side_effect=native_query):
                self.assertTrue(batch.snapshot(root / "exploded.png", None, exploded_view="Review"))
                self.assertTrue(batch.snapshot(root / "assembled.png", None))
            self.assertEqual(events, [
                ("explode.list", {}), ("explode.show", {"view": 17}),
                ("screenshot", 17), ("explode.show", {"view": None}),
                ("screenshot", None),
            ])
            self.assertEqual(batch.native_snapshots[0]["exploded_view"], "Review")
            self.assertEqual(batch.native_snapshots[0]["view_id"], 17)
            self.assertTrue(batch.native_snapshots[0]["assembled_restored"])
            self.assertNotIn("exploded_view", batch.native_snapshots[1])
            self.assertEqual(batch.snapshot_process_starts, [])
            engine.save.assert_not_called()

    def test_exploded_capture_restores_even_when_native_capture_fails(self):
        with tempfile.TemporaryDirectory() as tmp:
            batch = SnapshotBatch(Path(tmp))
            engine, backend = Mock(), Mock()
            engine.screenshot.side_effect = RuntimeError("capture failed")
            with patch.object(batch, "session", return_value=(engine, backend)), \
                    patch("cad_model_build.snapshot_batch.query") as query:
                query.return_value = {"views": [{"name": "Review", "id": 17}]}
                with self.assertRaisesRegex(RuntimeError, "capture failed"):
                    batch.snapshot(Path(tmp) / "failed.png", None, exploded_view="Review")
            self.assertEqual([call.args for call in query.call_args_list], [
                (backend, "explode.list", {}),
                (backend, "explode.show", {"view": 17}),
                (backend, "explode.show", {"view": None}),
            ])
            self.assertEqual(batch.native_snapshots, [])

    def test_missing_or_ambiguous_named_view_fails_without_capture(self):
        with tempfile.TemporaryDirectory() as tmp:
            batch = SnapshotBatch(Path(tmp))
            engine, backend = Mock(), Mock()
            for views in ([], [{"name": "Review", "id": 1}, {"name": "Review", "id": 2}]):
                with self.subTest(views=views), \
                        patch.object(batch, "session", return_value=(engine, backend)), \
                        patch("cad_model_build.snapshot_batch.query") as query:
                    query.return_value = {"views": views}
                    with self.assertRaisesRegex(RuntimeError, "Expected one exploded view"):
                        batch.snapshot(Path(tmp) / "unused.png", None, exploded_view="Review")
                    query.assert_called_once_with(backend, "explode.list", {})
            engine.screenshot.assert_not_called()

    def test_exploded_capture_rejects_unsupported_camera_before_session(self):
        batch = SnapshotBatch(Path("."))
        with patch.object(batch, "session") as session:
            with self.assertRaisesRegex(RuntimeError, "supported native camera"):
                batch.snapshot(Path("unused.png"), {"yaw": 1}, exploded_view="Review")
            with self.assertRaisesRegex(RuntimeError, "non-empty text"):
                batch.snapshot(Path("unused.png"), None, exploded_view=" ")
            session.assert_not_called()

    def test_exploded_explicit_camera_uses_native_transport_between_view_commands(self):
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp) / "exploded.png"
            engine, backend = Mock(), Mock()
            batch = SnapshotBatch(Path(tmp))
            events = []

            def native_query(owner, command, params):
                events.append((command, params))
                return {"views": [{"name": "Review", "id": 17}]}

            def capture(method, params):
                events.append((method, params))
                return {"content": [{"type": "image", "mimeType": "image/png",
                                     "data": base64.b64encode(self.png).decode()}]}

            backend._require_session.return_value.call.side_effect = capture
            with patch.object(batch, "session", return_value=(engine, backend)), \
                    patch("cad_model_build.snapshot_batch.query", side_effect=native_query):
                self.assertTrue(batch.snapshot(target, self.camera, exploded_view="Review"))
            self.assertEqual(events, [
                ("explode.list", {}), ("explode.show", {"view": 17}),
                ("screenshot", {"camera": self.camera, "width": 1280, "height": 800,
                                "grid": False, "axes": False}),
                ("explode.show", {"view": None}),
            ])
            self.assertEqual(target.read_bytes(), self.png)
