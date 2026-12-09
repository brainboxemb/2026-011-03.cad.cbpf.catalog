import subprocess
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import yaml

from cad_model_ci.history import changed_paths, last_successful_dev_sha, toolchain_pin_update


class HistoryTests(unittest.TestCase):
    @patch("cad_model_ci.history._json")
    def test_last_successful_dev_excludes_pull_request_and_current_target(self, get):
        get.return_value = {
            "workflow_runs": [
                {
                    "id": 22,
                    "event": "workflow_dispatch",
                    "display_title": "Publish TEST 12",
                    "status": "completed",
                    "conclusion": "success",
                    "head_sha": "not-a-build",
                },
                {
                    "id": 20,
                    "event": "pull_request",
                    "status": "completed",
                    "conclusion": "success",
                    "head_sha": "pr",
                },
                {
                    "id": 19,
                    "event": "push",
                    "status": "completed",
                    "conclusion": "success",
                    "head_sha": "target",
                },
                {
                    "id": 18,
                    "event": "push",
                    "status": "completed",
                    "conclusion": "success",
                    "head_sha": "baseline",
                },
            ]
        }
        self.assertEqual(
            last_successful_dev_sha(
                repository="owner/repo",
                branch="dev",
                token="token",
                current_run_id=21,
                target_sha="target",
            ),
            "baseline",
        )

    @patch("cad_model_ci.history.subprocess.run")
    def test_non_ancestor_baseline_forces_full_fallback(self, run):
        run.return_value.returncode = 1
        self.assertIsNone(changed_paths(".", "old", "new"))

    @patch("cad_model_ci.history.subprocess.run")
    def test_changed_paths_uses_exact_baseline_and_target(self, run):
        ancestor = type("Result", (), {"returncode": 0})()
        diff = type("Result", (), {"stdout": "modules/build/ci.yml\nmodels/box/model.yml\n"})()
        run.side_effect = [ancestor, diff]
        self.assertEqual(
            changed_paths(".", "aaa", "bbb"),
            ("modules/build/ci.yml", "models/box/model.yml"),
        )
        self.assertEqual(
            run.call_args_list[1].args[0],
            ["git", "-C", ".", "diff", "--no-renames", "--name-only", "aaa", "bbb", "--"],
        )

    @patch("cad_model_ci.history.subprocess.run")
    def test_unreadable_diff_returns_no_baseline(self, run):
        run.side_effect = [
            type("Result", (), {"returncode": 0})(),
            subprocess.CalledProcessError(1, ["git", "diff"]),
        ]
        self.assertIsNone(changed_paths(".", "old", "new"))

    def test_pin_update_with_model_file_moved_to_docs_is_not_pin_only(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp)

            def git(*args):
                return subprocess.check_output(
                    ["git", "-C", str(repo), *args], text=True,
                    stderr=subprocess.STDOUT).strip()

            git("init")
            git("config", "user.email", "test@example.invalid")
            git("config", "user.name", "Test")
            config = {
                "dependencies": {
                    "forge": {"version": "old", "snapshot": "step0121"},
                    "solidcraft": {"image": "image:old", "version": "0.57.0"},
                }
            }
            (repo / "ci.yml").write_text(yaml.safe_dump(config))
            model = repo / "models/box/model.py"
            model.parent.mkdir(parents=True)
            model.write_text("# existing model\n")
            git("add", ".")
            git("commit", "-m", "baseline")
            baseline = git("rev-parse", "HEAD")

            config["dependencies"]["forge"]["version"] = "new"
            (repo / "ci.yml").write_text(yaml.safe_dump(config))
            git("add", "ci.yml")
            git("commit", "-m", "pin only")
            pin_only = git("rev-parse", "HEAD")
            self.assertTrue(toolchain_pin_update(
                repo, baseline, pin_only, changed_paths(repo, baseline, pin_only)))

            (repo / "docs").mkdir()
            git("mv", "models/box/model.py", "docs/model.py")
            git("commit", "-m", "move model")
            target = git("rev-parse", "HEAD")
            paths = changed_paths(repo, baseline, target)
            self.assertEqual(set(paths), {"ci.yml", "docs/model.py", "models/box/model.py"})
            self.assertFalse(toolchain_pin_update(repo, baseline, target, paths))

    @patch("cad_model_ci.history.subprocess.check_output")
    def test_only_dependency_versions_allow_regression(self, show):
        before = {
            "schema": 1,
            "dependencies": {
                "forge": {"repository": "owner/repo", "version": "old", "snapshot": "step0121"},
                "solidcraft": {"image": "image:old", "version": "0.57.0",
                               "allowed_paths": ["/usr/share/fonts"]},
            },
            "execution": {"native_workers": 3},
        }

        def changed(**kwargs):
            result = yaml.safe_load(yaml.safe_dump(before))
            result["dependencies"]["forge"].update(kwargs)
            return result

        after = changed(version="new", snapshot="step0122")
        show.side_effect = [yaml.safe_dump(before), yaml.safe_dump(after)]
        self.assertTrue(toolchain_pin_update(".", "old", "new", ("ci.yml", "docs/change.md", "build.yml")))
        self.assertEqual(show.call_args_list[0].args[0],
                         ["git", "-C", ".", "show", "old:ci.yml"])
        self.assertEqual(show.call_args_list[1].args[0],
                         ["git", "-C", ".", "show", "new:ci.yml"])

        cases = [
            before,
            changed(version="new", repository="other/repo"),
            {**after, "execution": {"native_workers": 4}},
            yaml.safe_load(yaml.safe_dump(after)),
        ]
        cases[-1]["dependencies"]["solidcraft"]["allowed_paths"] = []
        for config in cases:
            show.side_effect = [yaml.safe_dump(before), yaml.safe_dump(config)]
            with self.subTest(config=config):
                self.assertFalse(toolchain_pin_update(".", "old", "new", ("ci.yml",)))

        show.reset_mock()
        for path in ("models/box/verify/model.verify.py", "modules/build/src/build.py",
                     ".github/workflows/ci.yml", "AGENTS.md"):
            self.assertFalse(toolchain_pin_update(".", "old", "new", ("ci.yml", path)))
        show.assert_not_called()
        show.side_effect = subprocess.CalledProcessError(1, ["git"])
        self.assertFalse(toolchain_pin_update(".", "old", "new", ("ci.yml",)))


if __name__ == "__main__":
    unittest.main()
