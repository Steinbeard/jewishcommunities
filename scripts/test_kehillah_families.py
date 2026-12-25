"""The householder families' square, list and markers (2026-12-25)."""
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def read(path):
    return (ROOT / path).read_text(encoding='utf-8-sig')


class Families(unittest.TestCase):
    def test_both_places_open_the_registered_list(self):
        self.assertIn('gui/kehillah_families_window.gui = kehillah_families_window',
                      read('gui/scripted_widgets/kehillah_scripted_widgets.txt'))
        for path in ('gui/kehillah_domain_dashboard.gui', 'gui/kehillah_employment.gui'):
            text = read(path)
            self.assertIn("GetScriptedGui('kehillah_families_open').Execute(", text, path)
            self.assertIn("GetVariableSystem.Set('kehillah_families_show', 'yes')", text, path)

    def test_the_domain_tab_has_no_row_of_its_own_for_them(self):
        # The tab must fit without a scrollbar (Daniel, 2026-12-25).
        realm = read('gui/window_my_realm.gui')
        self.assertIn('kehillah_dom_families_chip = { position = { 296 4 } }', realm)
        self.assertIn('blockoverride "header_extra" { kehillah_dom_economy_button = {} }', realm)
        self.assertNotIn('kehillah_dom_families_strip', realm)

    def test_every_text_key_exists(self):
        loc = ''.join(p.read_text(encoding='utf-8-sig') for p in (ROOT / 'localization/english').rglob('*.yml'))
        keys = set(re.findall(r'^ ([\w.]+):', loc, re.M))
        used = set(re.findall(r'(?:text|tooltip) = "(\w+)"', read('gui/kehillah_families_window.gui')))
        ours = read('gui/kehillah_domain_dashboard.gui').split('type kehillah_dom_families_chip')[1].split('type kehillah_dom_pillar_card')[0]
        used |= set(re.findall(r'(?:text|tooltip) = "(\w+)"', ours))
        used |= set(re.findall(r'localization_key = (\w+)', read('common/customizable_localization/kehillah_household_custom_loc.txt')))
        self.assertGreater(len(used), 15)
        self.assertEqual(sorted(used - keys), [])

    def test_the_marker_is_kept_by_the_refresh(self):
        text = read('common/scripted_effects/kehillah_household_effects.txt')
        self.assertEqual(text.count('kehillah_household_mark_members_effect = yes'), 1)
        self.assertIn('desc = kehillah_household_member_modifier_custom_desc', text)
        body = read('common/modifiers/kehillah_household_modifiers.txt').split('kehillah_household_member_modifier = {')[1]
        self.assertEqual(body.split('}')[0].strip(), 'icon = family_mixed')


if __name__ == '__main__':
    unittest.main()
