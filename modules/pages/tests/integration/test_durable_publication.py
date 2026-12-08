"""Opt-in real generated-output test. All publication targets are local Git fixtures."""

from pathlib import Path
import json
import os
import subprocess
import tempfile
import unittest

from cad_model_pages.assemble import assemble
from cad_model_pages.history import git_head
from cad_model_pages.publish import publish
from cad_model_pages.verify import read_durable_scopes


class DurablePublicationIntegration(unittest.TestCase):
    def git(self, repo, *args):
        return subprocess.run(["git", "-C", str(repo), *args], check=True,
                              capture_output=True, text=True).stdout.strip()

    def test_existing_catalog_assembles_and_publishes_to_local_remote(self):
        repo = Path.cwd().resolve()
        durable = Path(os.environ["CAD_PAGES_DURABLE_CHECKOUT"]).resolve()
        renderer, build_sha = git_head(repo), git_head(durable)
        scopes = read_durable_scopes(durable)
        stable_cad = scopes["main"]["source_sha"]
        self.assertEqual({name: len(plan["models"]) for name, plan in scopes.items()},
                         {"main": 49, "dev": 49, "test": 48})

        # A detached EXP checkout need not contain the historical rolling PR
        # commit. Resolve missing objects from the read-only original source
        # remote before creating the isolated local publication remote.
        for sha in dict.fromkeys(plan["source_sha"] for plan in scopes.values()):
            probe = subprocess.run(["git", "-C", str(repo), "cat-file", "-e",
                                    sha + "^{commit}"], capture_output=True)
            if probe.returncode:
                self.git(repo, "fetch", "--no-tags", "origin", sha)

        with tempfile.TemporaryDirectory(prefix="cad-pages-integration-") as tmp:
            root = Path(tmp)
            remote, source, site = root / "origin.git", root / "source", root / "site"
            # Shared objects are read-only inputs. The bare repository has
            # independent refs and is discarded after the test.
            self.git(root, "clone", "--bare", "--shared", str(repo), str(remote))
            self.git(remote, "config", "user.name", "Local Pages Test")
            self.git(remote, "config", "user.email", "test@example.invalid")
            # EXP and MAIN diverged. This local-only commit represents the
            # candidate renderer after future acceptance, without merging
            # anything into the real repository.
            stable = self.git(remote, "commit-tree", renderer + "^{tree}",
                              "-p", stable_cad, "-m", "Local renderer fixture")
            self.git(remote, "update-ref", "refs/heads/main", stable)
            self.git(remote, "symbolic-ref", "HEAD", "refs/heads/main")
            self.git(remote, "fetch", "--no-tags", "--depth=1", "--update-shallow",
                     str(durable), build_sha + ":refs/heads/build")
            self.git(root, "clone", "--shared", "--branch", "main",
                     str(remote), str(source))
            self.assertEqual(self.git(source, "remote", "get-url", "origin"), str(remote))

            assemble(repo=source, build_root=durable, destination=site,
                     base_url="https://example.test/catalog/",
                     source_repository="brainboxemb/2026-011-04.cad.cbpf.catalog")
            # All publisher writes go to the disposable bare repository.
            commit = publish(repo=source, site=site, build_root=durable,
                             source_ref="main", source_sha=stable)
            self.assertEqual(self.git(remote, "rev-parse", "refs/heads/gh-pages"), commit)
            for scope, plan in scopes.items():
                prefix = "" if scope == "main" else scope + "/"
                evidence = json.loads(self.git(remote, "show", commit + ":" +
                                               prefix + "pages-build.json"))
                self.assertEqual(evidence["source_commit"], plan["source_sha"])
                self.assertEqual(evidence["renderer_commit"], stable)
                self.assertEqual(evidence["build_commit"], build_sha)
                for row in plan["models"]:
                    self.git(remote, "cat-file", "-e", commit + ":" + prefix +
                             "models/" + row["id"] + "/index.html")
            self.assertEqual(self.git(remote, "rev-parse", "refs/heads/main"), stable)
            self.assertEqual(self.git(remote, "rev-parse", "refs/heads/build"), build_sha)
            self.assertEqual(publish(repo=source, site=site, build_root=durable,
                                     source_ref="main", source_sha=stable), commit)
            preview = root / "preview"
            assemble(repo=source, build_root=durable, destination=preview,
                     base_url="https://example.test/catalog/", scope="test",
                     expected_source_sha=scopes["test"]["source_sha"],
                     source_repository="brainboxemb/2026-011-04.cad.cbpf.catalog")
            evidence = json.loads((preview / "pages-build.json").read_text())
            self.assertEqual(evidence["namespace"], "test")
            self.assertEqual(evidence["source_commit"], scopes["test"]["source_sha"])
            self.assertFalse((preview / "dev").exists())
            self.assertFalse((preview / "test").exists())
            self.assertEqual(self.git(remote, "rev-parse", "refs/heads/gh-pages"), commit)
            status = self.git(source, "status", "--porcelain", "--untracked-files=all",
                              "--", "site", "models", "ci.yml")
            self.assertEqual(status, "")
            print("Renderer worktree status after Hugo: clean", flush=True)
            print(f"Local publication: {len(scopes)} scopes, "
                  f"{sum(len(p['models']) for p in scopes.values())} variants; "
                  f"renderer {stable}; generated {build_sha}", flush=True)

        self.assertEqual(git_head(repo), renderer)
        self.assertEqual(git_head(durable), build_sha)


if __name__ == "__main__":
    unittest.main()
