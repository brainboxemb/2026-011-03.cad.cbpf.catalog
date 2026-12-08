from pathlib import Path
import tempfile
import json
from unittest.mock import patch
import unittest

from cad_model_pages.build import _stage_build_scope, build
from cad_model_pages.verify import PagesVerificationError


class PagesBuildTests(unittest.TestCase):
    def test_exp_build_requires_matching_source_before_staging_or_rendering(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            scope = root / "exp"
            scope.mkdir()
            destination = root / "generated"
            destination.mkdir()
            (destination / "keep").touch()
            plan = {"schema": 1, "namespace": "exp", "source_ref": "exp",
                    "source_sha": "a" * 40, "models": [{"id": "box"}]}
            path = scope / "build-plan.json"
            with (patch("cad_model_pages.build.git_head", return_value="a" * 40),
                  patch("cad_model_pages.build._stage_build_scope") as stage,
                  patch("cad_model_pages.build.subprocess.run") as render):
                for changes, ref in (({"source_sha": "b" * 40}, "exp"),
                                     ({"source_ref": "dev"}, "exp"),
                                     ({}, "main"),
                                     ({"namespace": "main"}, "exp"),
                                     ({"publication_previews": False}, "exp")):
                    path.write_text(json.dumps({**plan, **changes}))
                    with self.subTest(changes=changes, ref=ref), self.assertRaises(PagesVerificationError):
                        build(source_root=root, build_scope=scope, destination=destination,
                              base_url="https://example.test/exp/", source_ref=ref)
                    stage.assert_not_called()
                    render.assert_not_called()
                    self.assertTrue((destination / "keep").exists())

    def test_keeps_scope_when_already_at_mount_path(self):
        with tempfile.TemporaryDirectory() as tmp:
            source = Path(tmp) / "source"
            scope = source / "prepared-build/main"
            scope.mkdir(parents=True)
            (scope / "build-plan.json").write_text(
                '{"schema": 1}',
                encoding="utf-8",
            )

            staged = _stage_build_scope(source, scope, {"models": []})

            self.assertEqual(staged, scope.resolve())
            self.assertTrue((staged / "build-plan.json").is_file())

    def test_stages_any_build_scope_at_site_mount_path(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            source = root / "source"
            build_scope = root / "build-dev"
            source.mkdir()
            build_scope.mkdir()
            (build_scope / "build-plan.json").write_text(
                '{"schema": 1}',
                encoding="utf-8",
            )

            model = build_scope / "models/box"
            model.mkdir(parents=True)
            (model / "solidcraft.json").write_text('{"commands": []}')
            for name in ("model.sc", "model.step", "model.png", "model.stl"):
                (model / name).write_bytes(b"native")
            stale = source / "prepared-build/main/models/old"
            stale.mkdir(parents=True)
            (stale / "solidcraft.json").write_text("{}")
            plan = {"models": [{"id": "box", "commands": "models/box/solidcraft.json"}]}
            staged = _stage_build_scope(source, build_scope, plan)

            self.assertEqual(staged, source / "prepared-build/main")
            self.assertEqual(
                {p.relative_to(staged).as_posix() for p in staged.rglob("*") if p.is_file()},
                {"build-plan.json", "models/box/solidcraft.json"},
            )
            self.assertEqual((staged / "build-plan.json").read_text(), '{"schema": 1}')
            self.assertEqual((staged / "models/box/solidcraft.json").read_text(), '{"commands": []}')
            self.assertTrue((model / "model.step").is_file())

    def test_invalid_input_does_not_replace_previous_mount(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            source, scope = root / "source", root / "dev"
            mount = source / "prepared-build/main"
            mount.mkdir(parents=True)
            (mount / "keep").touch()
            scope.mkdir()
            (scope / "build-plan.json").write_text("{}")
            for command in ("../outside.json", "models/other/solidcraft.json", "models/box/solidcraft.json"):
                with self.subTest(command=command), self.assertRaises(PagesVerificationError):
                    _stage_build_scope(source, scope, {"models": [{"id": "box", "commands": command}]})
                self.assertTrue((mount / "keep").exists())


if __name__ == "__main__":
    unittest.main()
