from dataclasses import replace
from pathlib import Path
import unittest

from cad_model_ci.items import CadModel, PythonModule, discover_models, discover_modules
from cad_model_ci.config import BuildSelection, ConfigError, load_project
from cad_model_ci.selection import changed_selection, expand_model_dependents


MODULES = (
    PythonModule("ci", Path("modules/ci"), impact="full", watch=("modules/ci/**",)),
    PythonModule("build", Path("modules/build"), impact="models", watch=("modules/build/**",)),
    PythonModule("merge-policy", Path("modules/merge-policy"), watch=("modules/merge-policy/**",)),
)
MODELS = (
    CadModel(
        "box",
        Path("models/box"),
        "forge",
        Path("scpf/model.py"),
        watch=("models/box/**", "models/components/ci.yml"),
    ),
    CadModel(
        "plate",
        Path("models/plate"),
        "forge",
        Path("scpf/model.py"),
        watch=("models/plate/**",),
    ),
    CadModel(
        "screen",
        Path("models/screen"),
        "forge",
        Path("scpf/model.py"),
        watch=("models/screen/**",),
        dependencies=("box",),
    ),
    CadModel(
        "case",
        Path("models/case"),
        "forge",
        Path("scpf/model.py"),
        watch=("models/case/**",),
        dependencies=("screen",),
    ),
    CadModel(
        "parked",
        Path("models/parked"),
        "forge",
        Path("scpf/model.py"),
        watch=("models/parked/**",),
        process=False,
    ),
    CadModel(
        "parked-dependent",
        Path("models/parked-dependent"),
        "forge",
        Path("scpf/model.py"),
        watch=("models/parked-dependent/**",),
        dependencies=("box",),
        process=False,
    ),
)


class SelectionTests(unittest.TestCase):
    def test_changed_model_selects_only_that_model(self):
        result = changed_selection(
            branch="dev",
            paths=("models/box/model.yml",),
            modules=MODULES,
            models=MODELS,
        )
        self.assertEqual(result.modules, ())
        self.assertEqual(result.models, ("box",))


    def test_owner_local_verification_does_not_expand_to_consumers(self):
        for path in ("models/box/verify/model.expected.yml",
                     "models/box/verify/model.expected.json",
                     "models/box/verify/variants/sharp.verify.py",
                     "models/box/verify/verification.py",
                     "models/box/verify/qualification.md",
                     "models/box/cbpf/model.expected.json",
                     "models/box/cbpf/model.verify.py",
                     "models/box/cbpf/verification.md",
                     "models/box/cbpf/qualification.md"):
            with self.subTest(path=path):
                direct = changed_selection(branch="dev", paths=(path,),
                                           modules=MODULES, models=MODELS)
                self.assertEqual(direct.models, ("box",))
                self.assertEqual(expand_model_dependents(direct, MODELS).models, ("box",))

    def test_source_and_test_changes_still_expand_transitively(self):
        direct = changed_selection(
            branch="dev", paths=("models/box/cbpf/model.py",
                                 "models/screen/cbpf/model.verify.py"),
            modules=MODULES, models=MODELS)
        self.assertEqual(direct.models, ("box", "screen"))
        self.assertEqual(expand_model_dependents(direct, MODELS).models,
                         ("box", "screen", "case"))

    def test_external_watches_and_unclassified_inputs_remain_conservative(self):
        for path in ("models/box/cbpf/production-reference.step",
                     "models/box/cbpf/lookup.json", "models/box/ci.yml"):
            with self.subTest(path=path):
                direct = changed_selection(branch="dev", paths=(path,),
                                           modules=MODULES, models=MODELS)
                self.assertEqual(expand_model_dependents(direct, MODELS).models,
                                 ("box", "screen", "case"))
        watched = tuple(replace(model, watch=(*model.watch, "shared/model.expected.json"))
                        if model.id == "box" else model for model in MODELS)
        direct = changed_selection(branch="dev", paths=("shared/model.expected.json",),
                                   modules=MODULES, models=watched)
        self.assertEqual(expand_model_dependents(direct, watched).models,
                         ("box", "screen", "case"))

    def test_real_catalog_persistence_contract_change_replay(self):
        # Reproduce the exact model-local change set of PR #57 against the
        # discovered catalog, not a synthetic dependency graph.
        repo = Path(__file__).resolve().parents[3]
        project = load_project(repo)
        modules = discover_modules(repo, project)
        # Replay against the production participants in memory; the temporary
        # development process flags must not change this historical test.
        replay_owners = {"hub75-panel", "benchdog-clamp", "wood-leddisplay-v1",
                         "wood-leddisplay-v2", "hub75-display-frame-2panel",
                         "hub75-screen", "hub75-screen-2panel"}
        models = tuple(replace(model, process=True) if model.id in replay_owners
                       else model for model in discover_models(repo, project))
        paths = (
            "models/components/hub75_panel/cbpf/detailed.expected.json",
            "models/components/hub75_panel/cbpf/verification.md",
            "models/subassemblies/benchdog_clamp/cbpf/model.expected.json",
            "models/subassemblies/benchdog_clamp/cbpf/qualification.md",
            "build.yml",
        )
        result = expand_model_dependents(changed_selection(
            branch="dev", paths=paths, modules=modules, models=models), models)
        self.assertEqual(set(result.models), {"hub75-panel", "benchdog-clamp"})
        self.assertEqual(result.modules, ())
        source_change = expand_model_dependents(changed_selection(
            branch="dev", paths=("models/components/hub75_panel/cbpf/HubPanel.py",),
            modules=modules, models=models), models)
        self.assertTrue({"hub75-panel", "wood-leddisplay-v1", "wood-leddisplay-v2"} <= set(source_change.models))
        local_change = expand_model_dependents(changed_selection(
            branch="dev", paths=("models/assemblies/wood_leddisplay_V1/cbpf/WoodDisplayV1Assemblies.py",),
            modules=modules, models=models), models)
        self.assertIn("wood-leddisplay-v1", local_change.models)
        self.assertNotIn("wood-leddisplay-v2", local_change.models)

    def test_selected_component_expands_to_transitive_dependents(self):
        selection = BuildSelection(
            branch="dev",
            modules=(),
            models=("box",),
            tasks=("test", "build"),
        )
        result = expand_model_dependents(selection, MODELS)
        self.assertEqual(result.models, ("box", "screen", "case"))

    def test_unknown_selected_model_is_not_silently_discarded(self):
        selection = BuildSelection("dev", (), ("missing",), ("build",))
        with self.assertRaisesRegex(ConfigError, "unknown model"):
            expand_model_dependents(selection, MODELS)

    def test_dependent_expansion_preserves_build_overrides(self):
        selection = BuildSelection(
            branch="issue/review",
            modules=(),
            models=("box",),
            tasks=("test", "build"),
            forge_ref="a" * 40,
            output_scope="test",
        )
        result = expand_model_dependents(selection, MODELS)

        self.assertEqual(result.forge_ref, "a" * 40)
        self.assertEqual(result.output_scope, "test")
        self.assertEqual(result.models, ("box", "screen", "case"))

    def test_changed_process_false_model_is_not_selected_automatically(self):
        result = changed_selection(
            branch="dev",
            paths=("models/parked/model.yml",),
            modules=MODULES,
            models=MODELS,
        )
        self.assertEqual(result.modules, ())
        self.assertEqual(result.models, ())

    def test_model_impact_module_excludes_process_false_models(self):
        result = changed_selection(
            branch="dev",
            paths=("modules/build/src/build.py",),
            modules=MODULES,
            models=MODELS,
        )
        self.assertEqual(result.modules, ("build",))
        self.assertEqual(result.models, ("box", "case", "plate", "screen"))

    def test_dependent_expansion_does_not_auto_add_process_false_models(self):
        selection = BuildSelection(
            branch="dev",
            modules=(),
            models=("box",),
            tasks=("test", "build"),
        )
        result = expand_model_dependents(selection, MODELS)
        self.assertEqual(result.models, ("box", "screen", "case"))

    def test_changed_group_config_selects_models_in_that_group(self):
        result = changed_selection(
            branch="dev",
            paths=("models/components/ci.yml",),
            modules=MODULES,
            models=MODELS,
        )
        self.assertEqual(result.modules, ())
        self.assertEqual(result.models, ("box",))

    def test_changed_merge_policy_selects_only_itself(self):
        result = changed_selection(
            branch="dev",
            paths=("modules/merge-policy/src/policy.py",),
            modules=MODULES,
            models=MODELS,
        )
        self.assertEqual(result.modules, ("merge-policy",))
        self.assertEqual(result.models, ())

    def test_changed_build_module_adds_all_models(self):
        result = changed_selection(
            branch="dev",
            paths=("modules/build/src/build.py",),
            modules=MODULES,
            models=MODELS,
        )
        self.assertEqual(result.modules, ("build",))
        self.assertEqual(result.models, ("box", "case", "plate", "screen"))

    def test_changed_ci_module_is_full(self):
        result = changed_selection(
            branch="dev",
            paths=("modules/ci/src/selection.py",),
            modules=MODULES,
            models=MODELS,
        )
        self.assertIsNone(result.modules)
        self.assertIsNone(result.models)

    def test_root_ci_change_is_full(self):
        result = changed_selection(
            branch="dev",
            paths=("ci.yml",),
            modules=MODULES,
            models=MODELS,
        )
        self.assertIsNone(result.modules)
        self.assertIsNone(result.models)

    def test_docs_and_build_yml_have_no_dev_build_impact(self):
        result = changed_selection(
            branch="dev",
            paths=("docs/manual.md", "build.yml"),
            modules=MODULES,
            models=MODELS,
        )
        self.assertEqual(result.modules, ())
        self.assertEqual(result.models, ())


if __name__ == "__main__":
    unittest.main()
