import json
import os
import random
import sys
import unittest
from datetime import date
from pathlib import Path
from urllib.parse import parse_qs

try:
    import jsonschema
except ImportError:
    # CI sets REQUIRE_SCHEMA_TESTS so a broken install fails instead of silently skipping.
    if os.environ.get("REQUIRE_SCHEMA_TESTS"):
        raise
    jsonschema = None

ROOT = Path(__file__).resolve().parents[1]
EXAMPLES = ROOT / "examples" / "fitness"
sys.path.insert(0, str(ROOT / "scripts"))

import homefolder_link  # noqa: E402
from select_exercises import choose, equipment_available, log_weight, sample_without_replacement, weight  # noqa: E402


class WeightTests(unittest.TestCase):
    def test_one_week_multiplies_by_recency_factor(self):
        self.assertAlmostEqual(weight(5, 7), 7.5)

    def test_priority_scales_linearly(self):
        self.assertAlmostEqual(weight(10, 0) / weight(1, 0), 10)

    def test_rejects_out_of_range_inputs(self):
        for args in [(0, 0), (11, 0), (5, -1), (5, 0, 0.5)]:
            with self.assertRaises(ValueError):
                log_weight(*args)

    def test_years_of_neglect_do_not_overflow(self):
        candidates = [
            {"id": "old", "log_weight": log_weight(1, 3650)},
            {"id": "new", "log_weight": log_weight(10, 0)},
        ]
        chosen = sample_without_replacement(candidates, 1, random.Random(0))
        self.assertEqual(chosen[0]["id"], "old")


class SelectionTests(unittest.TestCase):
    def test_exclusion_and_recency(self):
        rows = choose(EXAMPLES / "coach", date(2026, 1, 5), "pull", 10, ["pull-up"], 42)
        self.assertEqual({r["id"] for r in rows}, {"cable-row", "inverted-row"})
        cable_row = next(r for r in rows if r["id"] == "cable-row")
        self.assertEqual(cable_row["days_since_last_performed"], 0)

    def test_logs_after_selection_date_are_ignored(self):
        rows = choose(EXAMPLES / "coach", date(2026, 1, 4), "pull", 10, seed=1)
        cable_row = next(r for r in rows if r["id"] == "cable-row")
        self.assertIsNone(cable_row["last_performed"])

    def test_location_filters_by_equipment(self):
        home = choose(EXAMPLES / "coach", date(2026, 1, 5), "pull", 10, seed=1, location="home")
        self.assertEqual({r["id"] for r in home}, {"pull-up", "inverted-row"})
        gym = choose(EXAMPLES / "coach", date(2026, 1, 5), "posterior-chain", 10, seed=1, location="downtown-gym")
        self.assertEqual({r["id"] for r in gym}, {"romanian-deadlift", "back-extension", "single-leg-rdl"})

    def test_equipment_alternatives(self):
        self.assertTrue(equipment_available([], set()))
        self.assertTrue(equipment_available(["bench", ["rings", "squat-rack"]], {"bench", "squat-rack"}))
        self.assertFalse(equipment_available(["bench", ["rings", "squat-rack"]], {"bench"}))

    def test_unknown_location_is_an_error(self):
        with self.assertRaises(ValueError):
            choose(EXAMPLES / "coach", date(2026, 1, 5), "pull", 1, location="moon-base")

    def test_samples_without_replacement(self):
        rows = choose(EXAMPLES / "coach", date(2026, 1, 5), "pull", 10, seed=7)
        self.assertEqual(len(rows), len({r["id"] for r in rows}))


class StyleTests(unittest.TestCase):
    SECTIONS = ["## Week", "## Effort and progression", "## Adjusting to recovery", "## Logging", "## Categories used"]

    def test_styles_have_standard_sections(self):
        styles = [p for p in (ROOT / "styles").glob("*.md") if p.name != "README.md"]
        self.assertTrue(styles)
        for path in styles:
            text = path.read_text()
            for section in self.SECTIONS:
                with self.subTest(style=path.stem, section=section):
                    self.assertIn(section, text)

    def test_example_default_style_exists(self):
        prefs = json.loads((EXAMPLES / "coach/configuration/preferences.json").read_text())
        self.assertTrue((ROOT / "styles" / f"{prefs['training']['style']}.md").exists())


class HomefolderLinkTests(unittest.TestCase):
    def params(self, **kwargs):
        return parse_qs(homefolder_link.link(**kwargs).split("?", 1)[1], strict_parsing=True)

    def grants(self, **kwargs):
        details = json.loads(self.params(**kwargs)["authorization_details"][0])
        return {d["folder"]: d for d in details}

    def test_reads_all_fitness_data_and_manages_coach_data(self):
        grants = self.grants()
        self.assertTrue(grants["fitness"]["subtree"])
        self.assertEqual(grants["fitness"]["actions"], ["list", "read"])
        self.assertTrue(grants["fitness/coach"]["subtree"])
        self.assertEqual(grants["fitness/coach"]["actions"], ["list", "read", "create", "modify", "manage"])

    def test_prefix(self):
        self.assertEqual(set(self.grants(prefix="health")), {"health", "health/coach"})

    def test_readme_link_is_current(self):
        self.assertIn(homefolder_link.link(), (ROOT / "README.md").read_text())

    def test_link_matches_homefolder_authorization_details(self):
        query = homefolder_link.link().split("?", 1)[1]
        params = self.params()
        self.assertEqual(set(params), {"name", "authorization_details"})
        [name] = params["name"]
        self.assertRegex(name, r"^[A-Za-z0-9 .,:;_/()\[\]@#&+'-]{1,120}$")
        self.assertLessEqual(len(query), 6000)
        operations = {"list", "read", "create", "modify", "manage"}
        for detail in json.loads(params["authorization_details"][0]):
            self.assertEqual(detail["type"], "homefolder_folder")
            self.assertLessEqual(set(detail), {"type", "folder", "subtree", "actions"})
            self.assertLessEqual(set(detail["actions"]), operations)


@unittest.skipIf(jsonschema is None, "pip install jsonschema to validate examples")
class SchemaTests(unittest.TestCase):
    def test_examples_match_schemas(self):
        cases = [
            ("coach/daily-logs/*.json", "daily-log"),
            ("coach/exercise-pool/*.json", "exercise"),
            ("coach/goals/*.json", "goal"),
            ("coach/configuration/preferences.json", "preferences"),
            ("coach/configuration/selection-policy.json", "selection-policy"),
            ("coach/locations/*.json", "location"),
            ("daily-summaries/*.json", "wearable-summary"),
        ]
        for pattern, name in cases:
            schema = json.loads((ROOT / "assets/schemas" / f"{name}.schema.json").read_text())
            jsonschema.Draft202012Validator.check_schema(schema)
            files = list(EXAMPLES.glob(pattern))
            self.assertTrue(files, f"no examples match {pattern}")
            for path in files:
                with self.subTest(path=path.relative_to(EXAMPLES)):
                    jsonschema.validate(
                        json.loads(path.read_text()), schema,
                        format_checker=jsonschema.FormatChecker(),
                    )


if __name__ == "__main__":
    unittest.main()
