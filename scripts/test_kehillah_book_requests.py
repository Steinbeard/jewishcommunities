"""Cross-system regression checks for the missing-foundations acquisition flow."""
import sys
import unittest
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'scripts'))
import kehillah_library_catalog as catalog
from kehillah_open_book import other_rules
from kehillah_work_ids import PLACEHOLDER
from kehillah_employment import span


def read(path):
    return (ROOT / path).read_text(encoding='utf-8-sig')


def body(text, key):
    found = span(text, key)
    assert found, key
    return text[found[1]:found[2]]


class BookRequests(unittest.TestCase):
    def test_catalog_regeneration_preserves_unlocks_and_all_foundations(self):
        """A new catalog work must inherit visibility and merchant availability."""
        order, works = catalog.load()
        written = {}
        with patch.object(catalog, 'write', side_effect=lambda path, lines: written.update({path: lines})):
            catalog.write_acquisition_gui(order, works)
            catalog.write_missing_foundation_files(order)
        for path, lines in written.items():
            self.assertEqual(*other_rules('\n'.join(lines), path.read_text(encoding='utf-8-sig'), path), str(path))
        acquired = read('common/scripted_guis/kehillah_library_acquire_work_gui.txt')
        missing = read('common/scripted_effects/kehillah_library_missing_foundation_effects.txt')
        for work in order:
            if work == PLACEHOLDER:  # any book written in play
                work = '-'
            with self.subTest(work=work):
                action = body(acquired, 'kehillah_lib_acquire_' + work)
                self.assertIn('kehillah_lib_seek_copy_unlocked_trigger = yes', body(action, 'is_shown'))
                self.assertIn('kehillah_lib_seek_copy_unlocked_trigger = yes', body(action, 'is_valid'))
                self.assertIn('name = kehillah_lib_missing_foundations target = ' + ('scope:kehillah_bk' if work == '-' else 'flag:' + work), missing)

    def test_alert_and_library_offer_the_ordinary_route(self):
        alert = read('common/important_actions/kehillah_library_foundation_actions.txt')
        self.assertIn('decision = decision:kehillah_seek_book_merchant_decision', alert)
        self.assertIn('scope:decision = { open_view_data = decision_detail }', alert)
        self.assertNotIn('set_variable', body(alert, 'effect'))
        self.assertIn('kehillah_bm_can_request_trigger = yes', alert)
        gui = read('gui/kehillah_domicile_library.gui')
        menu = read('gui/kehillah_library_menu.gui')
        self.assertIn("GetDecisionWithKey( 'kehillah_seek_book_merchant_decision' )", menu)
        self.assertIn("OpenGameViewData( 'decision_detail', Decision.Self )", menu)
        self.assertNotIn("GetScriptedGui( 'kehillah_bm_request' ).Execute", gui)
        self.assertNotIn("GetScriptedGui( 'kehillah_bm_request' ).Execute", menu)
        # One on the shelf's card, one on the Ledger's (2026-12-29: the library's full work page is gone).
        for page in (gui, read('gui/kehillah_sefarim_ledger.gui')):
            self.assertEqual(page.count("text = \"KEHILLAH_SEFARIM_SEEK\""), 1)
            self.assertIn("GetScriptedGui( 'kehillah_lib_seek_copy_unlocked' ).IsShown", page)
        request = body(read('common/scripted_triggers/kehillah_book_merchant_triggers.txt'), 'kehillah_bm_can_request_trigger')
        self.assertNotIn('has_perk', request)
        self.assertNotIn('employs_court_position', request)

    def test_library_menu_keeps_status_in_a_tooltip_and_requires_confirmation(self):
        gui = read('gui/kehillah_domicile_library.gui')
        menu = read('gui/kehillah_library_menu.gui').replace('type ', '').replace(' = widget {', ' = {').replace(' = button {', ' = {')
        indicator = body(menu.replace(' = kehillah_library_utility_button {', ' = {'), 'kehillah_library_acquire_button')
        tooltip = body(indicator, 'tooltipwidget')
        for key in ['KEHILLAH_BM_MISSING_FOUNDATIONS', 'KEHILLAH_BM_REQUEST_PENDING']:
            self.assertEqual(indicator.count(key), tooltip.count(key))
        start = gui.index('### The genre tabs.')
        end = gui.index('### 2026-11-10 (Daniel: the Bavli warning', start)
        self.assertEqual(gui[start:end].count('button_standard_list = {'), 3)
        self.assertNotIn('kehillah_book_merchant_shortcut', gui)
        self.assertIn('kehillah_library_utilities = {', gui)
        for host in ['gui/kehillah_library_window.gui', 'gui/window_domicile.gui']:
            self.assertNotIn('kehillah_library_actions_popup = {', read(host))
            self.assertNotIn('kehillah_library_actions_button = {', read(host))
        loc = read('localization/english/kehillah_book_request_l_english.yml')
        for key, label in [('STUDIES', 'My Studies'), ('BOOKS', 'All Known Books'), ('ACQUIRE', 'Acquire More Books')]:
            self.assertIn(f'KEHILLAH_LIBRARY_MENU_{key}:0 "{label}"', loc)
        self.assertNotIn('kehillah_bm_request_effect', read('common/scripted_guis/kehillah_book_request_gui.txt'))
        self.assertIn('kehillah_bm_request_effect = yes', read('common/decisions/kehillah_book_merchant_decisions.txt'))

    def test_contract_reserves_public_funds_on_the_title_before_offering(self):
        effects = read('common/scripted_effects/kehillah_book_contract_effects.txt')
        request = body(effects, 'kehillah_bc_post_effect')
        self.assertIn('kehillah_bm_request_pending', body(request, 'primary_title'))
        self.assertIn('kehillah_spend_communal_funds_effect', request)
        self.assertLess(request.index('kehillah_spend_communal_funds_effect'), request.index('kehillah_bc_offer_effect'))
        self.assertIn('name = kehillah_bc_escrow value = $BUDGET$', request)
        dealer = read('common/scripted_effects/kehillah_book_merchant_effects.txt')
        self.assertIn('kehillah_bm_deliver_request_effect = yes', body(dealer, 'kehillah_bm_yearly_effect'))
        self.assertIn('kehillah_bc_pay_effect = { N = $N$ }', body(dealer, 'kehillah_bm_buy_effect'))

    def test_requested_stock_uses_full_foundations_and_never_duplicates_it(self):
        dealer = read('common/scripted_effects/kehillah_book_merchant_effects.txt')
        stock = read('common/scripted_effects/kehillah_book_contract_stock_effects.txt')
        requested = body(stock, 'kehillah_bc_fill_haul_effect').split('clear_variable_list', 1)[0]
        self.assertIn('kehillah_bm_fill_foundational_slot_effect = yes', requested)
        self.assertNotIn('random', requested)
        foundations = body(dealer, 'kehillah_bm_fill_foundational_slot_effect')
        self.assertIn('variable = kehillah_lib_missing_foundations', foundations)
        self.assertNotIn('kehillah_lib_missing_found_1', foundations)
        self.assertIn('var:kehillah_bm_pick_holders > 0', foundations)
        self.assertIn('target = scope:kehillah_bm_buyer.var:kehillah_bm_work_1', foundations)


if __name__ == '__main__':
    unittest.main()
