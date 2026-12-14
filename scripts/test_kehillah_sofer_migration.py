"""Cross-system checks for the study-house scribal branch and legacy saves."""
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'scripts'))
import kehillah_employment as gen
from kehillah_crisis_loss_lists import building_keys


def read(path):
    return (ROOT / path).read_text(encoding='utf-8-sig')


def body(text, key):
    found = gen.span(text, key)
    assert found, key
    return text[found[1]:found[2]]


class SoferMigration(unittest.TestCase):
    def test_construction_has_one_new_route_and_a_legacy_upgrade(self):
        old = read('common/domiciles/buildings/kehillah_domicile_buildings.txt')
        new = read('common/domiciles/buildings/kehillah_employment_buildings.txt')
        for tier, parent in [(1, 'kehillah_beit_midrash_01'), (2, 'kehillah_study_sofer_01')]:
            room = body(new, f'kehillah_study_sofer_0{tier}')
            self.assertIn('allowed_domicile_types = { kehillah_quarter }', room)
            self.assertIn('previous_building = ' + parent, room)
            self.assertNotIn('always = no', body(room, 'can_construct'))
        for key in ['kehillah_sofer_workshop_01', 'kehillah_copyists_01']:
            self.assertIn('always = no', body(body(old, key), 'can_construct'))
        upgrade = body(body(old, 'kehillah_sofer_workshop_02'), 'can_construct')
        self.assertIn('has_domicile_building_or_higher = kehillah_sofer_workshop_01', upgrade)
        self.assertNotIn('kehillah_sofer_facility_1_present_trigger', upgrade)

    def test_study_house_keeps_capacity_for_its_other_specialties(self):
        text = read('common/domiciles/buildings/kehillah_domicile_buildings.txt')
        for tier, slots in enumerate([2, 3, 3, 4, 4], 1):
            self.assertIn(f'internal_slots = {slots}', body(text, f'kehillah_beit_midrash_0{tier}'))

    def test_fresh_starts_add_parent_before_room_and_never_seed_legacy(self):
        for path, key in [
            ('common/scripted_effects/kehillah_scripted_effects.txt', 'kehillah_worms_developed_start_effect'),
            ('common/scripted_effects/kehillah_domicile_seed_effects.txt', 'kehillah_seed_historical_sofer_workshops_effect'),
            ('common/scripted_effects/kehillah_start_eminence_effects.txt', 'kehillah_grant_start_buildings_effect'),
        ]:
            text = read(path)
            section = body(text, key)
            self.assertLess(section.index('kehillah_beit_midrash_01'), section.index('kehillah_study_sofer_01'))
            self.assertNotIn('add_domicile_building = kehillah_sofer_workshop_01', section)
            self.assertNotIn('BUILDING = kehillah_sofer_workshop_01', section)

    def test_continuity_and_damage_cover_both_families(self):
        text = read('common/scripted_effects/kehillah_scripted_effects.txt')
        record = body(text, 'kehillah_record_quarter_effect')
        self.assertIn('kehillah_sofer_facility_2_present_trigger', record)
        self.assertIn('kehillah_sofer_facility_1_present_trigger', record)
        restore = body(text, 'kehillah_restore_quarter_effect')
        for stem in ['kehillah_sofer_workshop', 'kehillah_study_sofer']:
            for tier in [1, 2]:
                self.assertIn(f'{stem}_0{tier}', restore)
                cleanup = read('common/scripted_effects/kehillah_candidacy_effects.txt')
                self.assertIn(f'B = {stem}_0{tier}', cleanup)
            damage = body(read('common/scripted_effects/kehillah_mob_effects.txt'), 'kehillah_pogrom_burn_learning_effect')
            self.assertIn(f'B = {stem}', damage)
        for tier in [1, 2]:
            key = f'kehillah_study_sofer_0{tier}'
            self.assertIn(key, building_keys())
            self.assertIn(key + '_domicile_building:', read('localization/english/kehillah_employment_l_english.yml'))


if __name__ == '__main__':
    unittest.main()
