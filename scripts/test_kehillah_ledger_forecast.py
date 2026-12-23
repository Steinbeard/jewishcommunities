"""Regression checks for depth forecasts without changing a teacher's mastery."""
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import kehillah_track_chance as forecast


class ForecastTests(unittest.TestCase):
    def test_target_and_cost_change_but_teacher_depth_does_not(self):
        part = "kehillah_reading_work_test_pshat"
        rootname = "kehillah_lib_mastery_chance_work_test"
        definitions = {
            rootname: "{ value = 50 if = { limit = { kehillah_reading_work_test_method = 2 } add = aid } subtract = " + part + "_step_cost }",
            "aid": "{ value = 0 scope:teacher = { if = { limit = { scope:student = { " + part + "_target = 3 } " + part + "_depth >= 3 } add = 20 } } }",
            part + "_target": "{ value = " + part + "_depth add = 1 }",
            part + "_depth": "{ value = 2 }",
            part + "_step_cost": "{ value = " + part + "_depth multiply = kehillah_depth_step_difficulty }",
        }
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / forecast.OUT).parent.mkdir(parents=True)
            with patch.object(forecast, "track_profiles", return_value={"work_test": ["pshat"]}), patch.object(forecast, "load_defs", return_value=definitions):
                forecast.write_track_chances(root, {"pshat": (2, "Peshat")})
            output = (root / forecast.OUT).read_text(encoding="utf-8-sig")
        depth = "scope:kehillah_forecast_depth"
        self.assertIn(part + "_target_t2_df = {\n\tvalue = " + depth + "\n}", output)
        self.assertIn(part + "_step_cost_t2_df = {\n\tvalue = " + depth + "\n\tsubtract = 1\n"
                      "\tmultiply = kehillah_depth_step_difficulty\n}", output)
        self.assertIn(part + "_target_t2_df = 3", output)
        self.assertIn(part + "_depth >= 3", output)
        self.assertNotIn(part + "_depth_t2_df", output)
        self.assertIn(rootname + "_t2_df = {", output)
        for d in range(1, 6):
            self.assertIn(f"{rootname}_t2_d{d} = {{ value = 0 if = {{ limit = {{ save_temporary_scope_value_as = "
                          f"{{ name = kehillah_forecast_depth value = {d} }} }} value = {rootname}_t2_df }} }}", output)


if __name__ == "__main__":
    unittest.main()
