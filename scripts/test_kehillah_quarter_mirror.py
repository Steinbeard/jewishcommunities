"""Source checks for the Jewish quarter district mirror (2026-11-29).

python -X utf8 -m pytest -q scripts/test_kehillah_quarter_mirror.py
docs/spec/2026-11-29-quarter-district-mirror.md
"""
import re
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import kehillah_quarter_mirror as m  # noqa: E402

OUT = [
    "common/buildings/kehillah_quarter_mirror_buildings.txt",
    "common/scripted_effects/kehillah_quarter_mirror_effects.txt",
    "events/kehillah_quarter_mirror_debug_events.txt",
    "localization/english/kehillah_quarter_mirror_l_english.yml",
]


def read(path):
    return (ROOT / path).read_text(encoding="utf-8-sig")


def block(text, key):
    start = re.search(rf"(?m)^{re.escape(key)} = \{{", text)
    assert start, key
    depth, i = 0, start.end() - 1
    for j in range(i, len(text)):
        depth += {"{": 1, "}": -1}.get(text[j], 0)
        if depth == 0:
            return text[i:j + 1]
    raise AssertionError(key)


class QuarterMirrorTest(unittest.TestCase):
    def test_generator_is_reproducible(self):
        before = [read(p) for p in OUT]
        subprocess.run([sys.executable, "-X", "utf8", str(ROOT / "scripts/kehillah_quarter_mirror.py")], check=True, capture_output=True)
        self.assertEqual(before, [read(p) for p in OUT])

    def test_every_tier_maps_to_a_real_domicile_building(self):
        domicile = read("common/domiciles/buildings/kehillah_domicile_buildings.txt")
        for t in m.TRACKS:
            for d in t["domicile"]:
                self.assertRegex(domicile, rf"(?m)^{d} = \{{")

    def test_chains_link_and_are_script_only(self):
        b = read(OUT[0])
        for keys in [m.chain_keys(t) for t in m.TRACKS]:
            for i, k in enumerate(keys):
                body = block(b, k)
                self.assertIn(f"has_global_variable = {m.FLAG}", body)
                if i + 1 < len(keys):
                    self.assertIn(f"next_building = {keys[i + 1]}", body)
                else:
                    self.assertNotIn("next_building", body)

    def test_primary_is_fixed_with_room_for_every_track(self):
        body = block(read(OUT[0]), m.PRIMARY)
        self.assertIn(f"building_slots_for_host_district = {1 + len(m.TRACKS)}", body)
        # Only the test-only probe tier follows it.
        self.assertNotIn("next_building", body.replace(f"next_building = {m.PROBE}", ""))
        self.assertIn(f"has_global_variable = {m.FLAG}", body)
        # Moved, not duplicated.
        self.assertNotRegex(read("common/buildings/kehillah_jewish_quarter_buildings.txt"), r"(?m)^kehillah_jewish_quarter_01 = \{")

    def test_place_effect_sets_the_flag_around_the_layout(self):
        # Live 2026-11-29: without it the district was laid out empty.
        place = read("common/scripted_effects/kehillah_quarter_effects.txt")
        i = place.index("add_regular_district = kehillah_jewish_quarter_district")
        self.assertIn(f"set_global_variable = {m.FLAG}", place[i - 200:i])
        self.assertIn(f"remove_global_variable = {m.FLAG}", place[i:i + 200])

    def test_district_lists_each_chain_start(self):
        d = read("common/districts/kehillah_jewish_quarter_districts.txt")
        for t in m.TRACKS:
            self.assertIn(m.chain_keys(t)[0], d)

    def test_sync_adds_and_removes_only_and_never_touches_the_primary(self):
        s = read(OUT[1])
        # Live 2026-11-29: replace_building_effect refused every tier change and
        # destroyed the primary it failed on.
        self.assertNotIn("replace_building_effect", s)
        self.assertNotIn("upgrade_building_effect", s)
        self.assertNotIn(f"remove_building = {m.PRIMARY}", s)
        self.assertNotIn(f"add_building = {m.PRIMARY}", s)
        for t in m.TRACKS:
            for k in m.chain_keys(t):
                self.assertIn(f"add_building = {k}", s)
                self.assertIn(f"remove_building = {k}", s)
        self.assertIn(f"has_building = {m.PRIMARY}", s)
        self.assertIn(f"remove_global_variable = {m.FLAG}", s)

    def test_sync_is_hooked(self):
        self.assertIn("kehillah_quarter_mirror_sync_effect = yes", read("common/scripted_effects/kehillah_quarter_effects.txt"))
        self.assertIn("kehillah_quarter_mirror_sync_effect = yes", read("common/on_action/kehillah_on_actions.txt"))

    def test_every_building_has_names(self):
        loc = read(OUT[3]) + read("localization/english/kehillah_community_inspector_l_english.yml")
        for k in [m.PRIMARY] + [k for t in m.TRACKS for k in m.chain_keys(t)]:
            for pre in ("building_", "building_type_"):
                self.assertRegex(loc, rf"(?m)^ {pre}{k}:0 \"")
                self.assertRegex(loc, rf"(?m)^ {pre}{k}_desc:0 \"")
        self.assertNotRegex(loc, r'(?m)^\s*[A-Za-z0-9_.]+:[0-9]+"')


if __name__ == "__main__":
    unittest.main()
