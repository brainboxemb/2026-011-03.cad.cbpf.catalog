from pathlib import Path
import hashlib
import json
import shutil
import subprocess
import tempfile
import unittest
from unittest.mock import patch

from cad_model_pages.publish import _replace_site, publish, PagesPublishError


class PagesPublishTests(unittest.TestCase):
    def test_replace_site_removes_stale_files_and_adds_nojekyll(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            source = root / "generated"
            target = root / "target"
            (source / "models/simple-box").mkdir(parents=True)
            (source / "index.html").write_text("home", encoding="utf-8")
            (source / "models/simple-box/index.html").write_text(
                "model",
                encoding="utf-8",
            )
            target.mkdir()
            (target / "stale.txt").write_text("stale", encoding="utf-8")

            _replace_site(source, target)

            self.assertFalse((target / "stale.txt").exists())
            self.assertEqual(
                (target / "models/simple-box/index.html").read_text(
                    encoding="utf-8"
                ),
                "model",
            )
            self.assertTrue((target / ".nojekyll").is_file())


class LocalPagesPublicationTests(unittest.TestCase):
    """Test Git publication with synthetic site inputs and a local bare remote."""

    def git(self, cwd, *args):
        return subprocess.run(["git", *args], cwd=cwd, check=True,
                              capture_output=True, text=True).stdout.strip()

    def init(self, path, branch):
        path.mkdir()
        self.git(path, "init", "-b", branch)
        self.git(path, "config", "user.name", "Local Test")
        self.git(path, "config", "user.email", "test@example.invalid")
        self.git(path, "remote", "add", "origin", str(self.remote))

    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        root = Path(temporary.name)
        self.remote, self.repo = root / "origin.git", root / "source"
        self.seed, self.build_root, self.site = root / "seed", root / "generated", root / "site"
        self.git(root, "init", "--bare", str(self.remote))
        self.init(self.repo, "main")
        (self.repo / "ci.yml").write_text(
            "branches: {stable: main, development: dev, experimental: exp, temporary_prefixes: [issue/, fix/]}\n"
            "generated: {build_branch: build, pages_branch: gh-pages}\n")
        self.git(self.repo, "add", ".")
        self.git(self.repo, "commit", "-m", "earlier source")
        self.earlier = self.git(self.repo, "rev-parse", "HEAD")
        self.git(self.repo, "commit", "--allow-empty", "-m", "stable source")
        self.sha = self.git(self.repo, "rev-parse", "HEAD")
        self.git(self.repo, "push", "origin", "main")
        self.init(self.seed, "build")
        for scope in ("main", "dev", "exp", "test"):
            directory = self.seed / scope
            directory.mkdir()
            plan = {"schema": 1, "namespace": scope, "models": [{"id": "box"}],
                    "source_ref": "issue/review" if scope == "test" else scope,
                    "source_sha": self.sha if scope == "main" else self.earlier}
            (directory / "build-plan.json").write_text(json.dumps(plan))
        self.git(self.seed, "add", ".")
        self.git(self.seed, "commit", "-m", "generated inputs")
        self.build_sha = self.git(self.seed, "rev-parse", "HEAD")
        self.git(self.seed, "push", "origin", "build")
        self.git(root, "clone", "--branch", "build", str(self.remote), str(self.build_root))
        pages = root / "previous-pages"
        self.init(pages, "gh-pages")
        (pages / "stale.txt").write_text("previous site")
        self.git(pages, "add", ".")
        self.git(pages, "commit", "-m", "previous site")
        self.git(pages, "push", "origin", "gh-pages")
        for scope in ("main", "dev", "exp", "test"):
            output = self.site if scope == "main" else self.site / scope
            output.mkdir(parents=True)
            (output / "index.html").write_text(f"site {scope}")
            plan_path = self.build_root / scope / "build-plan.json"
            plan = json.loads(plan_path.read_text())
            self.write_evidence(scope, {
                "schema": 1, "namespace": scope, "source_commit": plan["source_sha"],
                "renderer_commit": self.sha, "plan_source_sha": plan["source_sha"], "build_commit": self.build_sha,
                "plan_sha256": hashlib.sha256(plan_path.read_bytes()).hexdigest(),
            })

    def evidence_path(self, scope):
        return (self.site if scope == "main" else self.site / scope) / "pages-build.json"

    def write_evidence(self, scope, evidence):
        self.evidence_path(scope).write_text(json.dumps(evidence))

    def publish(self):
        return publish(repo=self.repo, site=self.site, build_root=self.build_root,
                       source_ref="main", source_sha=self.sha)

    def pages_sha(self):
        return self.git(self.remote, "rev-parse", "refs/heads/gh-pages")

    def move_build(self):
        (self.seed / "new.txt").write_text("new generated revision")
        self.git(self.seed, "add", ".")
        self.git(self.seed, "commit", "-m", "new generated revision")
        self.git(self.seed, "push", "origin", "build")

    def test_exact_complete_site_replaces_pages_without_touching_inputs(self):
        old = self.pages_sha()
        commit = self.publish()
        self.assertNotEqual(commit, old)
        self.assertEqual(self.pages_sha(), commit)
        for scope in ("main", "dev", "exp", "test"):
            path = "index.html" if scope == "main" else f"{scope}/index.html"
            self.assertEqual(self.git(self.remote, "show", f"refs/heads/gh-pages:{path}"),
                             f"site {scope}")
        self.assertNotIn("stale.txt", self.git(self.remote, "ls-tree", "--name-only", commit))
        self.assertEqual(self.git(self.remote, "rev-parse", "refs/heads/main"), self.sha)
        self.assertEqual(self.git(self.remote, "rev-parse", "refs/heads/build"), self.build_sha)
        self.assertEqual(self.publish(), commit)

    def test_incomplete_or_wrong_slice_never_updates_pages(self):
        before = self.pages_sha()
        path = self.evidence_path("dev")
        evidence = json.loads(path.read_text())
        for changes in ({"build_commit": None}, {"build_commit": "a" * 40},
                        {"source_commit": self.sha}, {"renderer_commit": self.earlier},
                        {"plan_sha256": "wrong"},
                        {"namespace": "test"}):
            self.write_evidence("dev", {**evidence, **changes})
            with self.subTest(changes=changes), self.assertRaisesRegex(PagesPublishError, "evidence"):
                self.publish()
            self.assertEqual(self.pages_sha(), before)
        path.unlink()
        with self.assertRaisesRegex(PagesPublishError, "evidence"):
            self.publish()
        self.write_evidence("dev", evidence)
        (self.site / "test/index.html").unlink()
        with self.assertRaisesRegex(PagesPublishError, "index"):
            self.publish()
        self.assertEqual(self.pages_sha(), before)

    def test_website_update_uses_accepted_cad_without_changing_build(self):
        old = self.publish()
        (self.repo / "site").mkdir()
        (self.repo / "site/layout.html").write_text("new renderer")
        self.git(self.repo, "add", ".")
        self.git(self.repo, "commit", "-m", "website only")
        self.sha = self.git(self.repo, "rev-parse", "HEAD")
        self.git(self.repo, "push", "origin", "main")
        for scope in ("main", "dev", "exp", "test"):
            evidence = json.loads(self.evidence_path(scope).read_text())
            self.write_evidence(scope, {**evidence, "renderer_commit": self.sha})
        commit = self.publish()
        self.assertNotEqual(commit, old)
        self.assertEqual(self.pages_sha(), commit)
        self.assertEqual(self.git(self.remote, "rev-parse", "refs/heads/build"), self.build_sha)
        evidence = json.loads(self.git(self.remote, "show", "gh-pages:pages-build.json"))
        self.assertNotEqual(evidence["source_commit"], self.sha)
        self.assertEqual(evidence["renderer_commit"], self.sha)

    def test_pr_renderer_cannot_publish_even_with_correct_cad_inputs(self):
        before = self.pages_sha()
        self.git(self.repo, "switch", "-c", "issue/review")
        self.git(self.repo, "commit", "--allow-empty", "-m", "unaccepted renderer")
        sha = self.git(self.repo, "rev-parse", "HEAD")
        for scope in ("main", "dev", "exp", "test"):
            evidence = json.loads(self.evidence_path(scope).read_text())
            self.write_evidence(scope, {**evidence, "renderer_commit": sha})
        with self.assertRaisesRegex(PagesPublishError, "exact stable source"):
            publish(repo=self.repo, site=self.site, build_root=self.build_root,
                    source_ref="issue/review", source_sha=sha)
        with self.assertRaisesRegex(PagesPublishError, "source ref moved: main"):
            publish(repo=self.repo, site=self.site, build_root=self.build_root,
                    source_ref="main", source_sha=sha)
        self.assertEqual(self.pages_sha(), before)

    def test_unrelated_stable_cad_source_is_rejected(self):
        before = self.pages_sha()
        path = self.seed / "main/build-plan.json"
        plan = json.loads(path.read_text())
        plan["source_sha"] = self.build_sha
        path.write_text(json.dumps(plan))
        self.git(self.seed, "add", ".")
        self.git(self.seed, "commit", "-m", "unrelated stable input")
        self.git(self.seed, "push", "origin", "build")
        self.git(self.build_root, "pull", "--ff-only")
        self.build_sha = self.git(self.build_root, "rev-parse", "HEAD")
        with self.assertRaisesRegex(PagesPublishError, "not an ancestor"):
            self.publish()
        self.assertEqual(self.pages_sha(), before)

    def test_stale_generated_commit_rejected_before_publication(self):
        before = self.pages_sha()
        self.move_build()
        with self.assertRaisesRegex(PagesPublishError, "source ref moved: build"):
            self.publish()
        self.assertEqual(self.pages_sha(), before)

    def test_generated_ref_moving_during_assembly_rejects_push(self):
        before = self.pages_sha()

        def move_after_replace(source, target):
            _replace_site(source, target)
            self.move_build()

        with patch("cad_model_pages.publish._replace_site", side_effect=move_after_replace):
            with self.assertRaisesRegex(PagesPublishError, "source ref moved: build"):
                self.publish()
        self.assertEqual(self.pages_sha(), before)

    def test_stable_ref_moving_during_assembly_rejects_push(self):
        before = self.pages_sha()

        def move_after_replace(source, target):
            _replace_site(source, target)
            # Advance the actual remote ref from another checkout, without
            # changing the publisher's renderer checkout.
            other = self.repo.parent / "other-stable"
            self.git(self.repo.parent, "clone", "--branch", "main", str(self.remote), str(other))
            self.git(other, "config", "user.name", "Local Test")
            self.git(other, "config", "user.email", "test@example.invalid")
            self.git(other, "commit", "--allow-empty", "-m", "new stable renderer")
            self.git(other, "push", "origin", "main")

        with patch("cad_model_pages.publish._replace_site", side_effect=move_after_replace):
            with self.assertRaisesRegex(PagesPublishError, "source ref moved: main"):
                self.publish()
        self.assertEqual(self.pages_sha(), before)

    def test_dirty_renderer_cannot_publish(self):
        before = self.pages_sha()
        (self.repo / "site").mkdir()
        (self.repo / "site/untracked.html").write_text("changed renderer")
        with self.assertRaisesRegex(PagesPublishError, "not clean"):
            self.publish()
        self.assertEqual(self.pages_sha(), before)

    def test_missing_tracked_optional_scope_cannot_be_removed_from_site(self):
        before = self.pages_sha()
        shutil.rmtree(self.build_root / "test")
        shutil.rmtree(self.site / "test")
        with self.assertRaisesRegex(PagesPublishError, "not materialized: test"):
            self.publish()
        self.assertEqual(self.pages_sha(), before)

    def test_dirty_generated_checkout_rejected(self):
        before = self.pages_sha()
        (self.build_root / "dev/build-plan.json").write_text("{}")
        with self.assertRaises(PagesPublishError):
            self.publish()
        self.assertEqual(self.pages_sha(), before)


if __name__ == "__main__":
    unittest.main()
