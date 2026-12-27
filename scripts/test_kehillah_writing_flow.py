"""Source-level integration checks for the writing flow and generated catalog links."""

import json
import re
import sys
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import kehillah_writing_sparks as sparks  # noqa: E402


def read(path: str) -> str:
    return (ROOT / path).read_text(encoding="utf-8-sig")


class WritingFlowTest(unittest.TestCase):
    def test_every_place_can_be_written_and_set_aside(self) -> None:
        events = read("events/kehillah_spark_events.txt")
        guis = read("common/scripted_guis/kehillah_spark_generated_gui.txt")
        loc = read("localization/english/kehillah_writing_spark_generated_l_english.yml")
        for slot in sparks.SLOTS:
            self.assertIn(f"kehillah_writing_choose_project_effect = {{ S = {slot} }}", events)
            self.assertIn(f"kehillah_spark_write_{slot} = {{", guis)
            self.assertIn(f"kehillah_spark_discard_{slot} = {{", guis)
            self.assertIn(f" kehillah_spark.0001.{slot}:0", loc)
        triggers = read("common/scripted_triggers/kehillah_writing_spark_generated_triggers.txt")
        for form in sparks.FORMS:
            self.assertIn(f"kehillah_spark_can_hold_{form}_trigger = {{", triggers)

    def test_every_niche_is_measured_named_and_counted(self) -> None:
        N = sparks.N
        effects = read("common/scripted_effects/kehillah_writing_spark_generated_effects.txt")
        values = read("common/script_values/kehillah_writing_spark_generated_values.txt")
        loc = read("localization/english/kehillah_writing_spark_generated_l_english.yml")
        measure = effects.split("kehillah_spark_measure_effect = {", 1)[1].split("\n}", 1)[0]
        count = effects.split("kehillah_niche_count_effect = {", 1)[1].split("\n}", 1)[0]
        for niche in N.NICHES:
            self.assertIn(f"local_var:kehillah_in_niche ?= flag:{niche} ", measure)
            self.assertIn(f"var:kehillah_writing_niche ?= flag:{niche} ", count)
            self.assertIn(f"kehillah_niche_taken_{niche} = {{", values)
            for key in ("kehillah_spark_book_", "kehillah_spark_card_", "kehillah_title_a_", "kehillah_title_b_"):
                self.assertIn(f" {key}{niche}:0", loc)
        # Every row an inspiration can show has its text.
        rows = set(re.findall(r"name = kehillah_out_l\d value = flag:(\w+)", effects)) - {"none"}
        self.assertEqual({row for row in rows if f" kehillah_spark_row_{row}:0" not in loc}, set())

    def test_every_historical_work_can_come_of_an_inspiration(self) -> None:
        catalog = json.loads(read("scripts/kehillah_library_catalog.json"))["works"]
        future = {key for key, work in catalog.items()
                  if not key.startswith("work_authored_") and work.get("year", 0) > 867}
        effects = read("common/scripted_effects/kehillah_writing_spark_generated_effects.txt")
        claim = effects.split("kehillah_spark_claim_effect = {", 1)[1].split("\n}", 1)[0]
        self.assertEqual(set(re.findall(r"name = kehillah_book_named_work value = flag:(work_\w+) \}", claim)), future)
        measure = effects.split("kehillah_spark_measure_effect = {", 1)[1].split("\n}", 1)[0]
        self.assertEqual(set(re.findall(r"name = kehillah_out_could value = flag:(work_\w+)", measure)), future)

    def test_every_historical_work_takes_its_place(self) -> None:
        # Daniel, 2026-12-21: no historical author may count for nothing.
        import kehillah_writing_niches as N
        values = read("common/script_values/kehillah_writing_spark_generated_values.txt")
        for key, niche in N.HISTORY.items():
            if niche != "super":
                line = next(l for l in values.splitlines() if l.startswith(f"kehillah_niche_taken_{niche} = "))
                self.assertIn(f"kehillah_wk_{key}_written }} add = 1", line)

    def test_no_kind_of_book_is_ever_full(self) -> None:
        # Daniel, 2026-12-24: "Maybe we don't need a limit of 3 per niche." A kind that competes asks for
        # more than the books the author's own rite esteems; the rest take any number.
        N = sparks.N
        effects = read("common/scripted_effects/kehillah_writing_spark_generated_effects.txt")
        values = read("common/script_values/kehillah_writing_spark_generated_values.txt")
        measure = effects.split("kehillah_spark_measure_effect = {", 1)[1].split("\n}", 1)[0]
        self.assertNotIn("kehillah_niche_taken_", measure)
        self.assertNotIn("kehillah_niche_deep_", effects + values)
        for niche in N.NICHES:
            self.assertEqual(niche in N.COMPETES, f"kehillah_niche_rival_{niche} = {{" in values, niche)
        for niche in N.STEPS:
            line = next(l for l in values.splitlines() if l.startswith(f"kehillah_niche_rival_{niche} = "))
            self.assertIn("kehillah_lib_standing_", line)  # his own rite's judgement, not the world's count
        self.assertEqual({n for n in N.NICHES if N.NICHES[n][0] == "law"} - set(N.REPEATS), {"law_code", "law_mitzvot"})

    def test_no_kind_of_book_waits_for_a_date(self) -> None:
        self.assertFalse([form for form, gate in sparks.BASE_GATE.items() if "current_date" in gate])

    def test_the_future_works_page_shows_every_kind(self) -> None:
        N = sparks.N
        page = read("gui/kehillah_sefarim_ledger.gui")
        loc = read("localization/english/kehillah_ledger_view_generated_l_english.yml")
        for niche in N.NICHES:
            self.assertIn(f"GetScriptedGui( 'kehillah_future_pick_{niche}' )" if niche in N.THESES else f"Var( 'kehillah_fw_{niche}' )", page)
            self.assertIn(f" kehillah_fw_gate_{niche}:0", loc)
        # A work of thought argues for any tenet, so its rows are the player's list and not lines of this file.
        self.assertIn("datamodel = \"[GetPlayer.MakeScope.GetList( 'kehillah_fw_tenets' )]\"", page)
        self.assertNotRegex(page, r"kehillah_fw_\w*tenet_")

    def test_an_inspiration_lasts_until_the_book_is_done(self) -> None:
        effects = read("common/scripted_effects/kehillah_writing_effects.txt")
        start = effects.split("kehillah_writing_start_effect = {", 1)[1].split("\n}", 1)[0]
        self.assertNotIn("kehillah_spark_consume_current_effect", start)
        finish = effects.split("kehillah_writing_finish_effect = {", 1)[1].split("\n}", 1)[0]
        self.assertLess(finish.index("kehillah_sefer_finish_composition_effect = yes"), finish.index("kehillah_spark_consume_current_effect = yes"))
        self.assertIn("kehillah_has_ready_spark_trigger = yes", read("common/decisions/kehillah_rabbi_book_decisions.txt"))
        hooks = {
            "common/scripted_effects/kehillah_library_effects.txt": "kehillah_spark_from_study_effect = { WORK = $WORK$ }",
            "common/scripted_effects/kehillah_reading_depth_effects.txt": "kehillah_spark_from_step_effect = { W = $W$ M = $M$ }",
            "common/scripted_effects/kehillah_bet_din_scripted_effects.txt": "trigger_event = kehillah_spark.0005",
            "common/scripted_effects/kehillah_sheelah_effects.txt": "trigger_event = kehillah_spark.0007",
            "common/scripted_effects/kehillah_machloket_effects.txt": "kehillah_spark_from_deed_debate_effect = yes",
            "events/kehillah_sermon_events.txt": "trigger_event = kehillah_spark.0006",
        }
        for path, call in hooks.items():
            self.assertIn(call, read(path), path)

    def test_no_deed_is_measured_in_a_tooltip(self) -> None:
        # An option's tooltip runs hidden effects each frame, so these deeds go through a hidden event.
        for folder in ("common", "events"):
            for path in (ROOT / folder).rglob("*.txt"):
                if path.name in ("kehillah_spark_events.txt", "kehillah_writing_spark_generated_effects.txt") or "debug" in path.name:
                    continue
                self.assertIsNone(re.search(r"^[^#\n]*kehillah_spark_from_deed_(ruling|sermon|letter)_effect", path.read_text(encoding="utf-8-sig"), re.M), path)

    def test_nothing_is_left_of_the_old_tiers(self) -> None:
        gone = ("kehillah_spark_mark_route_effect", "kehillah_writing_spark_tier", "kehillah_reading_pioneer_offer", "kehillah_spark_parshanut_tier ",
                "kehillah_writing_select_landmark_effect", "KehillahSparkJust", "kehillah_spark_writing_craft")
        for folder in ("common", "events", "gui", "localization"):
            for path in (ROOT / folder).rglob("*"):
                if path.suffix in (".txt", ".gui", ".yml") and path.name.startswith(("kehillah", "event_window_widget_kehillah")):
                    text = path.read_text(encoding="utf-8-sig")
                    for word in gone:
                        self.assertNotIn(word, text, f"{path.name}: {word}")

    def test_spark_ui_is_wired(self) -> None:
        window = read("gui/kehillah_learning_window.gui")
        cards = read("gui/kehillah_spark_cards.gui")
        widget = read("gui/kehillah_scheme_widget.gui")
        self.assertIn("kehillah_spark_sections = {}", window)
        for disc in ("parshanut", "talmudics", "hashkafa"):
            self.assertIn(f"GetList( 'kehillah_spark_slots_{disc}' )", cards)
        self.assertIn("type kehillah_spark_card = vbox", cards)
        self.assertIn("kehillah_spark_scheme_study_tt", widget)
        self.assertIn("kehillah_is_writing_scheme", read("common/schemes/scheme_types/kehillah_writing_scheme.txt"))
        self.assertEqual(cards.count("{"), cards.count("}"))

    def test_landmark_artifacts_use_direct_work_titles(self) -> None:
        effects = read("common/scripted_effects/kehillah_writing_effects.txt")
        identity = read("common/scripted_effects/kehillah_writing_landmark_artifact_generated_effects.txt")
        identity_loc = read("localization/english/kehillah_writing_landmark_artifact_l_english.yml")
        catalog = json.loads(read("scripts/kehillah_library_catalog.json"))["works"]
        future = {key for key, work in catalog.items()
                  if not key.startswith("work_authored_") and work.get("year", 0) > 867}
        self.assertIn("kehillah_writing_set_landmark_artifact_identity_effect = yes", effects)
        self.assertNotIn("set_artifact_name = kehillah_writing_manuscript_name", effects)
        for key in future:
            self.assertIn(f"var:kehillah_sefer_my_latest_work ?= flag:{key}", identity)
            self.assertIn(f"set_artifact_description = kehillah_writing_landmark_artifact_desc_{key}", identity)
            self.assertIn(f" kehillah_writing_landmark_artifact_desc_{key}:0", identity_loc)

    def test_ordinary_artifact_and_news_use_the_chosen_form(self) -> None:
        effects = read("common/scripted_effects/kehillah_writing_effects.txt")
        titles = read("common/customizable_localization/kehillah_writing_ordinary_titles_custom_loc.txt")
        artifact_identity = read("common/scripted_effects/kehillah_writing_ordinary_titles_generated_effects.txt")
        news = read("localization/english/kehillah_community_news_l_english.yml")
        events = read("events/kehillah_writing_events.txt")
        forms = set(sparks.FORMS)
        for form in forms:
            self.assertIn(f"var:kehillah_writing_ordinary_form ?= flag:{form}", titles)
            self.assertIn(f"set_artifact_name = kehillah_writing_ordinary_title_{form}", artifact_identity)
            self.assertIn(f"set_artifact_description = kehillah_writing_ordinary_desc_{form}", artifact_identity)
        # Every finished book is a work of the Ledger now; the old form titles serve inspired sefarim.
        self.assertIn("kehillah_writing_set_ordinary_artifact_identity_effect = yes", read("events/kehillah_sefer_inspiration_events.txt"))
        self.assertIn("kehillah_writing_set_landmark_artifact_identity_effect = yes", effects)
        # 2026-12-27: one notice per book, the Ledger's. The community news no longer repeats it.
        self.assertNotIn("kehillah_book_news_msg_t", news)

    def test_authored_future_work_is_visible_before_historical_date(self) -> None:
        catalog = json.loads(read("scripts/kehillah_library_catalog.json"))["works"]
        future_fixed = {key for key, work in catalog.items()
                        if not work.get("named") and not key.startswith("work_authored_")
                        and work.get("year", 0) > 867}
        available = read("common/scripted_triggers/kehillah_library_generated_triggers.txt")
        dispatch = read("common/scripted_effects/kehillah_library_study_generated_effects.txt")
        titles = read("common/customizable_localization/kehillah_writing_future_titles_custom_loc.txt")
        artifact = read("common/customizable_localization/kehillah_writing_artifact_custom_loc.txt")
        ledger = read("localization/english/kehillah_library_ledger_catalog_l_english.yml")
        catalog_loc = read("localization/english/kehillah_library_catalog_l_english.yml")
        self.assertEqual(len(future_fixed), 60)  # 2026-12-18: +20 from the catalog audit
        for key in future_fixed:
            self.assertIn(f"has_global_variable = kehillah_wk_{key}_written", available)
            self.assertIn(f"kehillah_sefer_write_named_work_effect = {{ KEY = {key} }}", dispatch)
            self.assertIn(f"KehillahFutureTitle_{key}", titles)
            self.assertIn(f"KehillahFutureComposer_{key}", ledger)
            self.assertIn(f"KehillahFutureComposer_{key}", catalog_loc)
            self.assertIn(f"flag:{key}", artifact)
            self.assertTrue(catalog[key].get("writing_title"))

    def test_landmark_belief_and_commentary_links(self) -> None:
        catalog = json.loads(read("scripts/kehillah_library_catalog.json"))["works"]
        selector = read("common/scripted_effects/kehillah_writing_spark_generated_effects.txt")
        writing_triggers = read("common/scripted_triggers/kehillah_writing_triggers.txt")
        study = read("common/scripted_effects/kehillah_library_study_generated_effects.txt")
        authorship = read("common/scripted_effects/kehillah_sefer_authorship_effects.txt")
        commentary_index = read("common/customizable_localization/kehillah_library_commentary_custom_loc.txt")
        future = {key: work for key, work in catalog.items()
                  if not key.startswith("work_authored_") and work.get("year", 0) > 867}
        for key, work in future.items():
            thesis = work.get("writing_thesis_tenet")
            self.assertEqual(bool(thesis), bool(work.get("argues_for")), key)
            if thesis:
                self.assertIn(thesis, work["argues_for"])
                self.assertIn(f"kehillah_writing_believes_thesis_trigger = {{ TENET = {thesis} }}", selector)
            if work.get("commentary_on"):
                self.assertIn(f"kehillah_sefer_commentary_authority_{key}_effect", study)
                self.assertIn(f"KehillahCommentaryItem_{key}", commentary_index)
        self.assertIn("kehillah_sefer_commentary_authority_$KEY$_effect = yes", authorship)
        belief = writing_triggers.split("kehillah_writing_believes_thesis_trigger = {", 1)[1].split("}", 2)[0]
        self.assertIn("has_personal_tenet = $TENET$", belief)
        self.assertIn("rite_has_tenet = $TENET$", belief)
        self.assertNotIn("knows_tenet", belief)
        self.assertIn("AMOUNT = kehillah_reception_commentary_value", study)
        self.assertEqual(catalog["work_maggid_mishneh"]["commentary_on"], "work_mishneh_torah")
        self.assertIn("KEY = work_mishneh_torah AMOUNT = kehillah_reception_commentary_value", study)

    def test_writing_localization_has_ck3_encoding(self) -> None:
        for path in (ROOT / "localization/english").glob("kehillah_writing*.yml"):
            self.assertTrue(path.read_bytes().startswith(b"\xef\xbb\xbf"), path.name)

    def test_early_thought_has_sources_before_later_forms_open(self) -> None:
        catalog = json.loads(read("scripts/kehillah_library_catalog.json"))["works"]
        triggers = read("common/scripted_triggers/kehillah_writing_triggers.txt")
        self.assertEqual(catalog["work_emunot_vedeot"]["year"], 933)
        self.assertEqual(catalog["work_chovot_halevavot"]["year"], 1080)
        for key in ("work_mishnah", "work_philo_allegorical", "work_memar_marqah"):
            self.assertLessEqual(catalog[key]["year"], 867)
        early_dialogue = triggers.split("kehillah_writing_dialogue_trigger = {", 1)[1].split("kehillah_writing_systematic_dialogue_trigger = {", 1)[0]
        self.assertNotIn("work_emunot_vedeot", early_dialogue)
        self.assertNotIn("work_chovot_halevavot", early_dialogue)
        self.assertIn("current_date >= 933.1.1", triggers)
        self.assertIn("current_date >= 1080.1.1", triggers)

    def test_a_manuscript_names_its_book_and_keeps_it_remembered(self) -> None:
        artifact = read("common/customizable_localization/kehillah_writing_artifact_custom_loc.txt")
        refs = read("common/scripted_effects/kehillah_writing_artifact_refs_effects.txt")
        books = read("common/scripted_effects/kehillah_book_object_effects.txt")
        authored = read("common/scripted_effects/kehillah_sefer_authorship_effects.txt")
        self.assertIn("kehillah_is_book_trigger = { BOOK = var:kehillah_artifact_work }", artifact)
        self.assertIn("name = kehillah_bk_manuscript", refs)
        self.assertIn("NOT = { exists = var:kehillah_bk_manuscript }", books)
        self.assertIn("add_to_variable_list = { name = kehillah_mastered_works", authored)


if __name__ == "__main__":
    unittest.main()
