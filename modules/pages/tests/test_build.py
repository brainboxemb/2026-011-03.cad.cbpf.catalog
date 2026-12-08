from pathlib import Path
import tempfile
import json
import subprocess
from types import SimpleNamespace
from unittest.mock import patch
import unittest

from cad_model_pages.build import _stage_build_scope, build, build_checkout_commit
from cad_model_pages.verify import PagesVerificationError


class PagesBuildTests(unittest.TestCase):
    def test_durable_checkout_is_identified_and_dirty_output_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            scope = root / "dev"
            scope.mkdir()
            plan = scope / "build-plan.json"
            plan.write_text("{}")
            def git(*args):
                return subprocess.run(["git", *args], cwd=root, check=True,
                                      capture_output=True, text=True).stdout.strip()
            self.assertIsNone(build_checkout_commit(scope))
            git("init")
            git("config", "user.name", "Local Test")
            git("config", "user.email", "test@example.invalid")
            git("add", ".")
            git("commit", "-m", "generated")
            self.assertEqual(build_checkout_commit(scope), git("rev-parse", "HEAD"))
            plan.write_text('{"changed": true}')
            with self.assertRaisesRegex(PagesVerificationError, "not clean"):
                build_checkout_commit(scope)

    def test_render_uses_actual_checkout_revisions_and_retains_evidence(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            source, scope, dest = root / "source", root / "generated/dev", root / "pages"
            (source / "site").mkdir(parents=True)
            scope.mkdir(parents=True)
            plan = {"schema": 1, "namespace": "dev", "source_sha": "a" * 40,
                    "models": [{"id": "box"}]}
            (scope / "build-plan.json").write_text(json.dumps(plan))
            with (patch("cad_model_pages.build.git_head", return_value="b" * 40),
                  patch("cad_model_pages.build.build_checkout_commit", return_value="c" * 40),
                  patch("cad_model_pages.build._stage_build_scope"),
                  patch("cad_model_pages.build.build_manifest"),
                  patch("cad_model_pages.build.write_manifest"),
                  patch("cad_model_pages.build.subprocess.run", return_value=SimpleNamespace(
                      stdout="github.com/imfing/hextra@v0.13.0")) as hugo,
                  patch("cad_model_pages.build.verify") as verify):
                dest.mkdir()
                # Hugo creates the output directory, including in the real CLI.
                def render(*args, **kwargs):
                    dest.mkdir(exist_ok=True)
                    return SimpleNamespace(stdout="github.com/imfing/hextra@v0.13.0")
                hugo.side_effect = render
                build(source_root=source, build_scope=scope, destination=dest,
                      base_url="https://example.test/dev/", source_ref="dev")
                env = hugo.call_args.kwargs["env"]
                self.assertEqual(env["HUGO_PARAMS_SOURCEREF"], "b" * 40)
                self.assertEqual(env["HUGO_PARAMS_BUILDREF"], "c" * 40)
                self.assertEqual(verify.call_args.kwargs["build_scope"], scope)
                self.assertEqual(verify.call_args.kwargs["build_ref"], "c" * 40)
                evidence = json.loads((dest / "pages-build.json").read_text())
                self.assertEqual(evidence["source_commit"], "b" * 40)
                self.assertEqual(evidence["plan_source_sha"], "a" * 40)
                self.assertEqual(evidence["build_commit"], "c" * 40)
                self.assertEqual(evidence["namespace"], "dev")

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

    def test_rejects_scope_at_mount_path_without_deleting_it(self):
        with tempfile.TemporaryDirectory() as tmp:
            source = Path(tmp) / "source"
            scope = source / "build/pages-input"
            scope.mkdir(parents=True)
            (scope / "build-plan.json").write_text(
                '{"schema": 1}',
                encoding="utf-8",
            )

            with self.assertRaisesRegex(PagesVerificationError, "overlaps"):
                _stage_build_scope(source, scope, {"models": []})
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
            stale = source / "build/pages-input/models/old"
            stale.mkdir(parents=True)
            (stale / "solidcraft.json").write_text("{}")
            plan = {"models": [{"id": "box", "commands": "models/box/solidcraft.json"}]}
            staged = _stage_build_scope(source, build_scope, plan)

            self.assertEqual(staged, source / "build/pages-input")
            self.assertEqual(
                {p.relative_to(staged).as_posix() for p in staged.rglob("*") if p.is_file()},
                {"build-plan.json", "models/box/solidcraft.json"},
            )
            self.assertEqual((staged / "build-plan.json").read_text(), '{"schema": 1}')
            self.assertEqual((staged / "models/box/solidcraft.json").read_text(), '{"commands": []}')
            self.assertTrue((model / "model.step").is_file())

    def test_destination_cannot_replace_source_or_generated_checkout(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            source, scope = root / "source", root / "generated/dev"
            (source / "site").mkdir(parents=True)
            scope.mkdir(parents=True)
            (scope / "build-plan.json").write_text(json.dumps({
                "schema": 1, "namespace": "dev", "models": [{"id": "box"}],
            }))
            with (patch("cad_model_pages.build.git_head", return_value="b" * 40),
                  patch("cad_model_pages.build.build_checkout_commit", return_value="c" * 40),
                  patch("cad_model_pages.build._stage_build_scope") as stage,
                  patch("cad_model_pages.build.subprocess.run") as render):
                for dest in (source / ".git", source / "modules",
                             source / "build/pages-input", scope.parent / "main"):
                    dest.mkdir(parents=True)
                    (dest / "keep").touch()
                    with self.subTest(dest=dest), self.assertRaisesRegex(
                            PagesVerificationError, "overlaps"):
                        build(source_root=source, build_scope=scope, destination=dest,
                              base_url="https://example.test/dev/", source_ref="dev")
                    self.assertTrue((dest / "keep").exists())
                stage.assert_not_called()
                render.assert_not_called()

    def test_invalid_input_does_not_replace_previous_mount(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            source, scope = root / "source", root / "dev"
            mount = source / "build/pages-input"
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
