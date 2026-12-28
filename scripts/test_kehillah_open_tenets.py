"""A work of thought argues for any tenet its author or his rite holds (2026-12-25)."""
import re, unittest
from pathlib import Path
import kehillah_tenets as tenets
import kehillah_writing_niches as niches
import kehillah_writing_sparks as sparks
ROOT = Path(__file__).resolve().parents[1]
def read(p): return (ROOT / p).read_text(encoding="utf-8-sig")
def body(text, name):
    """The block called name, comments left out."""
    text = re.sub(r"#.*", "", text); i = text.index(f"\n{name} = {{") + 1; depth = 0
    for j in range(text.index("{", i), len(text)):
        depth += {"{": 1, "}": -1}.get(text[j], 0)
        if not depth: return text[i:j + 1]
MADE = read("common/scripted_effects/kehillah_writing_spark_generated_effects.txt")
NAMES = read("common/scripted_effects/kehillah_tenet_generated_effects.txt")
LOC = read("localization/english/kehillah_tenet_generated_l_english.yml")
SPARKS = read("localization/english/kehillah_writing_spark_generated_l_english.yml")
OLD = read("common/scripted_effects/kehillah_books_from_slots_generated_effects.txt")
LEDGER = read("common/scripted_effects/kehillah_ledger_view_effects.txt")


class OpenTenets(unittest.TestCase):
    def test_every_tenet_of_this_mod_is_known_by_name(self):
        ours = {m for p in (ROOT / "common/religion/tenet_types").glob("*.txt") for m in re.findall(r"^(tenet_\w+) = \{", p.read_text(encoding="utf-8-sig"), re.M)}
        self.assertLessEqual(ours, set(tenets.TENETS))
        for t in tenets.TENETS:
            self.assertIn(f"scope:kehillah_tenet_asked = tenet:{t} }} set_local_variable = {{ name = kehillah_tenet_flag value = flag:{t} }}", NAMES)
            self.assertIn(f"tenet:{t} = {{ save_", body(NAMES, "kehillah_tenet_of_flag_effect"))
            self.assertIn(f" {tenets.KEY.format(t)}:0 ", LOC)
            self.assertIn(f" kehillah_spark_row_{t}:0 ", SPARKS)
            self.assertIn(f" kehillah_study_reward_{t}:0 ", LOC)

    def test_a_kind_of_thought_is_its_form(self):
        for form in niches.THESES: self.assertEqual(niches.NICHES[form], (form, None))
        self.assertFalse([n for n in niches.NICHES if "tenet_" in n])
        self.assertLessEqual({t for ts in niches.THESES.values() for t in ts}, set(tenets.TENETS))

    def test_an_author_chooses_among_all_he_holds(self):
        for form, likely in niches.THESES.items():
            pick = re.sub(r"\s+", " ", body(MADE, f"kehillah_thesis_pick_{form}_effect"))
            self.assertIn("every_personal_tenet = {", pick); self.assertIn("every_rite_tenet = { status = core", pick)
            self.assertIn("remove_from_list = kehillah_theses", pick)  # a list outlives its effect
            for t in likely: self.assertIn(f"this = tenet:{t}", pick)  # more likely, and no more than that
            tried = body(MADE, f"kehillah_thesis_consider_{form}_effect")
            self.assertNotIn("tenet:tenet_", tried)
            self.assertEqual(form in niches.ONCE_A_TENET, f"kehillah_argued_{form}" in tried, form)

    def test_he_writes_once_for_a_tenet_in_a_form_and_as_often_as_he_likes_in_disputes(self):
        self.assertEqual(set(niches.THESES) - set(niches.ONCE_A_TENET), {"disputation"})
        count = body(MADE, "kehillah_niche_count_effect")
        for form in niches.ONCE_A_TENET:
            self.assertIn(f"add_to_variable_list = {{ name = kehillah_argued_{form} target = var:kehillah_writing_tenet_is }}", count)
        self.assertNotIn("kehillah_argued_disputation", MADE)

    def test_a_book_keeps_its_tenet_for_rules_and_its_flag_for_texts(self):
        record = read("common/scripted_effects/kehillah_open_book_generated_effects.txt")
        for fact in ("kehillah_bk_tenet", "kehillah_bk_argues"): self.assertIn(f"set_variable = {{ name = {fact} ", record)
        for p, use in {"common/script_values/kehillah_library_standing_values.txt": "has_tenet_status = { tenet = scope:kehillah_bk.var:kehillah_bk_argues status = prohibited } } max = 3",
                       "common/scripted_effects/kehillah_library_study_generated_effects.txt": "kehillah_sefer_teach_own_tenet_book_effect = yes",
                       "common/script_values/kehillah_review_stance_values.txt": "expected_tenet_fulfillment_change(scope:kehillah_bk.var:kehillah_bk_argues)",
                       "common/scripted_effects/kehillah_canon_generated_effects.txt": "kehillah_bk_argues ?= scope:kehillah_mo_tenet",
                       "common/scripted_effects/kehillah_minds_generated_effects.txt": "kehillah_minds_tenet_open_trigger = { TENET = scope:kehillah_bk.var:kehillah_bk_argues }"}.items():
            self.assertIn(use, read(p), p)

    def test_no_rule_reads_the_old_numbers_but_the_carry_over(self):
        allowed = {"kehillah_books_from_slots_generated_effects.txt"}
        for folder in ("common", "events", "gui", "localization"):
            for p in (ROOT / folder).rglob("kehillah*"):
                if p.suffix in (".txt", ".gui", ".yml") and p.name not in allowed:
                    self.assertIsNone(re.search(r"_tenet_[ab]\b|kehillah_leaning_tenet|kehillah_minds_tenet\b|kehillah_(wrote|niche_n)_\w+_tenet_", p.read_text(encoding="utf-8-sig")), p.name)

    def test_an_older_save_carries_over_once(self):
        once = body(OLD, "kehillah_books_from_slots_once_effect")
        self.assertIn("NOT = { has_global_variable = kehillah_tenets_are_open }", once)
        self.assertLess(once.index("kehillah_books_from_slots_effect = yes"), once.index("kehillah_tenets_carry_over_effect = yes"))
        carry = body(OLD, "kehillah_tenets_carry_over_effect")
        for form, likely in niches.THESES.items():
            for t in likely:
                self.assertIn(f"kehillah_niche_count_carry_over_effect = {{ FORM = {form} TENET = {t} }}", carry)
                if form != "disputation": self.assertIn(f"add_to_variable_list = {{ name = kehillah_argued_{form} target = tenet:{t} }}", carry)
        self.assertIn("has_global_variable = kehillah_tenets_are_open", read("common/on_action/kehillah_synod_on_actions.txt"))

    def test_future_works_counts_every_dated_work_of_thought(self):
        table = body(LEDGER, "kehillah_future_thought_open_effect")
        for work, form in sparks.HIST_NICHE.items():
            if form in niches.THESES:
                self.assertIn(f"has_global_variable = kehillah_wk_{work}_written }} kehillah_future_count_effect = {{ FORM = {form} TENET = flag:{sparks.HIST_TENET[work]} }}", table)

    def test_a_flag_from_a_variable_is_not_saved_as_a_value(self):
        # save_scope_value_as takes a flag written out, not one read from a variable (seen in the game,
        # 2026-12-26): every book written in play was counted under one broken key.
        for name in ("scripted_effects/kehillah_ledger_view_effects.txt", "scripted_guis/kehillah_ledger_view_guis.txt"):
            text = (ROOT / "common" / name).read_text(encoding="utf-8-sig")
            self.assertNotRegex(text, r"scope_value_as = \{ name = kehillah_fw_row")
            # The window hands the row over itself; saving it again there writes an error on every click.
            (self.assertIn if "effects" in name else self.assertNotIn)("save_temporary_scope_as = kehillah_fw_row", text)

    def test_a_second_book_of_a_kind_carries_its_tenet_in_its_name(self):
        # 2026-12-27: "The Ethics of Isaac of Worms", then "The Ethics of Isaac of Worms on Pacifism".
        name = re.sub(r"\s+", " ", body(read("common/scripted_effects/kehillah_book_object_effects.txt"), "kehillah_book_name_effect"))
        for key in ("1A", "1AB"):  # asked before the plain name, which is the fallback
            self.assertRegex(name, rf"exists = var:kehillah_bk_argues kehillah_book_name_taken_trigger = yes }} set_title_name = KEHILLAH_BOOK_TITLE_{key} ")
            self.assertLess(name.index(f"KEHILLAH_BOOK_TITLE_{key} "), name.index(f"KEHILLAH_BOOK_TITLE_{key.replace('A', '')} "))
        alike = body(read("common/scripted_triggers/kehillah_book_object_triggers.txt"), "kehillah_book_named_alike_trigger")
        for part in ("NOT = { this = scope:kehillah_book_to_name }", "var:kehillah_bk_style ?= 1", "kehillah_book_same_author_name_trigger = yes", "kehillah_book_same_kind_name_trigger = yes", "var:kehillah_bk_place ?=", "var:kehillah_bk_argues ?="):
            self.assertIn(part, alike)
        texts = read("localization/english/kehillah_book_object_l_english.yml")
        self.assertRegex(texts, r'KEHILLAH_BOOK_TITLE_1A:0 "\$KEHILLAH_BOOK_TITLE_1\$ on \[')
        self.assertRegex(texts, r'KEHILLAH_BOOK_TITLE_1AB:0 "\$KEHILLAH_BOOK_TITLE_1B\$ on \[')
        for form in niches.THESES: self.assertIn(f' kehillah_title_b_{form}:0 ""', SPARKS)  # nothing else follows the name
        # The naming event shows the player the same name, and forgets the tenet with the rest.
        writing = read("common/scripted_effects/kehillah_writing_effects.txt")
        self.assertIn("name = kehillah_title_tenet", body(writing, "kehillah_writing_open_titles_effect"))
        self.assertIn("remove_variable = kehillah_title_tenet", body(writing, "kehillah_writing_clear_result_effect"))
        self.assertIn("has_variable = kehillah_title_tenet", body(read("common/customizable_localization/kehillah_book_subject_generated_custom_loc.txt"), "KehillahTitleTail"))


if __name__ == "__main__": unittest.main()
