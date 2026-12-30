"""Generate the Beit Midrash library catalog from one table.

Run from the repository root:  python scripts/kehillah_library_catalog.py

ADDED 2026-10-15; WIDENED 2026-11-08 for the Sefer redesign
(docs/spec/2026-11-08-sefer-system-redesign.md, build record in
docs/implementation/2026-11-08-sefer-redesign-build.md).

Each work is ONE row in kehillah_library_catalog.json.  Since 2026-11-08 this
script also writes every per-work list the mod used to keep by hand -- study
dispatch, ownership triggers, the selected-book GUI actions, donation, the
reader roster, the yeshiva's mastery draw -- so a new work is added in one
place.  Its outputs:

  common/script_values/kehillah_library_catalog_values.txt
      per-work numbers the GUI reads dynamically, keyed by the work's flag:
        kehillah_lib_genre_<flag>      1 parshanut, 2 talmudics, 3 hashkafa
        kehillah_lib_rank_<flag>       shelf band 1 foundational .. 5 obscure
        kehillah_lib_frame_<flag>      frame in kehillah_sefer_rank_frames.dds
        kehillah_lib_year_<flag>       composition year (the game date)
        kehillah_lib_corpus_<flag>     0 none, 1 Bavli, 2 Yerushalmi, 3 Tanakh
        kehillah_lib_canon_<flag>      0 none, 11 Oral Torah, 12 Prophets and
                                       Writings, 13 Torah
        kehillah_lib_tradition_<flag>  1 Rabbanite, 2 Karaite, 3 shared
        kehillah_lib_slot_<flag>       genre * 10 + band (shelf order), 0 in a corpus
      Authored-slot works read genre, year and slot from global variables.
  common/script_values/kehillah_library_standing_values.txt
      standing: per-work ceiling, floor and baseline (rite scope) and the
      viewer's standing (character scope), section 3 of the spec.
  common/scripted_effects/kehillah_library_study_generated_effects.txt
      study dispatch by numeric ID, the yeshiva's mastery draw, the per-work
      after-study hooks (tenets taught) and the standing dispatchers.
  common/scripted_triggers/kehillah_library_generated_triggers.txt
      track ownership, the current-work checks and per-work availability.
  common/scripted_guis/kehillah_library_study_gui.txt
  common/scripted_guis/kehillah_library_readers_gui.txt
  common/scripted_guis/kehillah_library_work_actions_gui.txt  (donate, studied)
  localization/english/kehillah_library_catalog_l_english.yml
  localization/english/kehillah_library_catalog_prose_l_english.yml
      prose for works added after 2026-11-08 (older works keep hand-written
      prose in kehillah_library_panel_l_english.yml).
  common/customizable_localization/kehillah_library_authored_custom_loc.txt
      the titles and kinds of books written during play.
  common/script_values/kehillah_library_language_values.txt
  common/scripted_effects/kehillah_library_language_generated_effects.txt
      2026-11-10: the reader's fluency in each work's language (`lang`), the
      Learning a mastery needs, and reading as practice in Hebrew or Aramaic.
  plus, as before, the acquisition and V49 journey files listed below.

Author records are maintained in character history. The catalog gives their
credits and generates the cache used by the shelf and ledger.
"""

import json
from kehillah_work_ids import numbered
import re
import sys
from pathlib import Path
from kehillah_mastery_methods import METHODS, has_profile, is_core, known, method_terms, profiles_for, write_methods
from kehillah_reading_depth import NOT_GUIDES, depth_chance_lines


def core_lines(f, profile):
    """2026-12-12: the core-text depth and aid lines (scripts/kehillah_reading_depth.py)."""
    return depth_chance_lines(f, profile, METHODS, lambda m: [s for s in profile[m] if s not in NOT_GUIDES])
from kehillah_chance_hovers import tradition_points
from kehillah_chance_groups import regroup
from kehillah_writing_landmarks import FORMS as CLAIMABLE

ROOT = Path(__file__).resolve().parents[1]
CATALOG = ROOT / "scripts/kehillah_library_catalog.json"
VALUES = ROOT / "common/script_values/kehillah_library_catalog_values.txt"
STANDING_VALUES = ROOT / "common/script_values/kehillah_library_standing_values.txt"
STUDY_EFFECTS = ROOT / "common/scripted_effects/kehillah_library_study_generated_effects.txt"
TRIGGERS = ROOT / "common/scripted_triggers/kehillah_library_generated_triggers.txt"
STUDY_GUI = ROOT / "common/scripted_guis/kehillah_library_study_gui.txt"
READERS_GUI = ROOT / "common/scripted_guis/kehillah_library_readers_gui.txt"
ACTIONS_GUI = ROOT / "common/scripted_guis/kehillah_library_work_actions_gui.txt"
AUTHOR_EFFECTS = ROOT / "common/scripted_effects/kehillah_library_authors_effects.txt"
LOC = ROOT / "localization/english/kehillah_library_catalog_l_english.yml"
PROSE_LOC = ROOT / "localization/english/kehillah_library_catalog_prose_l_english.yml"
COMMENTARY_CUSTOM_LOC = ROOT / "common/customizable_localization/kehillah_library_commentary_custom_loc.txt"
COMMENTARY_LOC = ROOT / "localization/english/kehillah_library_commentary_l_english.yml"
COMMENTARY_USE_EFFECTS = ROOT / "common/scripted_effects/kehillah_commentary_use_generated_effects.txt"
AUTHORED_CUSTOM_LOC = ROOT / "common/customizable_localization/kehillah_library_authored_custom_loc.txt"
ACQUIRE_EFFECTS = ROOT / "common/scripted_effects/kehillah_library_acquisition_effects.txt"
ACQUIRE_GUI = ROOT / "common/scripted_guis/kehillah_library_acquire_work_gui.txt"
ACQUIRE_CUSTOM_LOC = ROOT / "common/customizable_localization/kehillah_library_acquisition_custom_loc.txt"
CATALOG_LIST_EFFECTS = ROOT / "common/scripted_effects/kehillah_library_catalog_list_effects.txt"
JOURNEY_GUI = ROOT / "common/scripted_guis/kehillah_library_journey_gui.txt"
JOURNEY_EFFECTS = ROOT / "common/scripted_effects/kehillah_library_journey_generated_effects.txt"
JOURNEY_CUSTOM_LOC = ROOT / "common/customizable_localization/kehillah_library_journey_custom_loc.txt"
STUDY_CUSTOM_LOC = ROOT / "common/customizable_localization/kehillah_study_torah_custom_loc.txt"
MASTERED_HAND = ROOT / "localization/english/kehillah_study_mastered_l_english.yml"
MASTERED_LOC = ROOT / "localization/english/kehillah_study_mastered_generated_l_english.yml"
# 2026-11-08: the Beit Midrash shelf and the Sefarim ledger.
SHELF_VALUES = ROOT / "common/script_values/kehillah_library_shelf_values.txt"
SHELF_EFFECTS = ROOT / "common/scripted_effects/kehillah_library_shelf_effects.txt"
LEDGER_LOC = ROOT / "localization/english/kehillah_library_ledger_catalog_l_english.yml"
# 2026-11-10: the languages a book is written in (docs/spec/2026-11-10-sefer-languages.md).
LANGUAGE_VALUES = ROOT / "common/script_values/kehillah_library_language_values.txt"
LANGUAGE_EFFECTS = ROOT / "common/scripted_effects/kehillah_library_language_generated_effects.txt"
NAMED_LANGUAGES = ROOT / "common/customizable_localization/kehillah_named_language_generated_custom_loc.txt"
# 2026-11-11: the Bet Din docket by order of the Mishnah
# (docs/spec/2026-11-11-rulings-sermons-and-gates.md section 2).
CITE_TRIGGERS = ROOT / "common/scripted_triggers/kehillah_din_citation_generated_triggers.txt"
CITE_EFFECTS = ROOT / "common/scripted_effects/kehillah_din_citation_generated_effects.txt"
CITE_CUSTOM_LOC = ROOT / "common/customizable_localization/kehillah_din_citation_custom_loc.txt"
TOPIC_LOC = ROOT / "localization/english/kehillah_din_topics_l_english.yml"
TOPIC_CUSTOM_LOC = ROOT / "common/customizable_localization/kehillah_din_topics_custom_loc.txt"
CITE_LOG_LOC = ROOT / "localization/english/kehillah_din_citation_log_l_english.yml"
# 2026-11-11: sermons cite Parshanut works by kind (same spec, section 3).
SERMON_EFFECTS = ROOT / "common/scripted_effects/kehillah_sermon_generated_effects.txt"
# 2026-11-11: Machshavah changes minds (same spec, section 4).
MINDS_EFFECTS = ROOT / "common/scripted_effects/kehillah_minds_generated_effects.txt"
MINDS_CUSTOM_LOC = ROOT / "common/customizable_localization/kehillah_minds_custom_loc.txt"
# 2026-11-11: reviews, haskamah and cherem (docs/spec/2026-11-11-reviews-and-cherem.md).
REVIEW_TRIGGERS = ROOT / "common/scripted_triggers/kehillah_review_generated_triggers.txt"
REVIEW_EFFECTS = ROOT / "common/scripted_effects/kehillah_review_generated_effects.txt"
REVIEW_GUI = ROOT / "common/scripted_guis/kehillah_review_gui.txt"
REVIEW_CUSTOM_LOC = ROOT / "common/customizable_localization/kehillah_review_custom_loc.txt"
STANCE_VALUES = ROOT / "common/script_values/kehillah_review_stance_values.txt"
REVIEW_AI_EFFECTS = ROOT / "common/scripted_effects/kehillah_review_ai_generated_effects.txt"
# 2026-11-11: the cherem trait's teshuvah surrenders forbidden books.
CHEREM_TRIGGERS = ROOT / "common/scripted_triggers/kehillah_cherem_generated_triggers.txt"
CHEREM_EFFECTS = ROOT / "common/scripted_effects/kehillah_cherem_generated_effects.txt"
# A work's `lang` key and its CK3 language. All vanilla; vanilla's Hebrew is
# language_israelite (spoken by the extinct `hebrew` culture). Judeo-Arabic is Arabic.
READING_LANGUAGES = {
    "hebrew": "language_israelite",
    "aramaic": "language_aramaic",
    "arabic": "language_arabic",
    "greek": "language_greek",
    "latin": "language_latin",
    # Ge'ez is CK3's Ethiopic language; vanilla's Middle Tamil includes
    # Malayalam, the closest useful language for the Cochin charter.
    "ethiopic": "language_ethiopic",
    "tamil": "language_tamil",
}
# 2026-11-10, revision 4 (Daniel): no in-between fluency. Knowing a language is
# vanilla's yes or no; the liturgical tongue of the reader's faith
# (kehillah_liturgical_language_trigger) softens the penalty for not knowing
# it, and is the only language learned by reading.
# The first works of the catalog have their own hand-written opening text in
# kehillah_study_torah.0002 (kehillah_l_english.yml); every later work opens with
# its per-work study line instead.
OPENING_DESC_WORKS = 23

GENRES = {"parshanut": 1, "talmudics": 2, "hashkafa": 3}
GENRE_BY_N = {v: k for k, v in GENRES.items()}
# rank name -> (shelf band, frame in the rank-frame strip). The band only orders
# the shelf; a work's standing is per rite (kehillah_lib_standing_<flag>).
RANKS = {"Foundational": (1, 1), "Essential": (2, 1), "Celebrated": (3, 2), "Popular": (4, 3), "Obscure": (5, 4)}
CORPORA = {"": 0, "bavli": 1, "yerushalmi": 2, "tanakh": 3}
# 2026-11-11 (one scale): 0 Anathema .. 8 Authoritative earned; canon 9
# Foundational, 10 Prophetic, 11 Divine. 2 Rejected is also where a rite puts
# canon it does not receive (the Talmud for a Karaite). The Samaritan Torah
# and Beta Israel Orit are scripture only in their respective traditions.
TOP_EARNED = 8
OUTSIDE_CANON = 2
# 2026-11-11 (Daniel): a Jewish faith with neither tradition (the Beta Israel,
# the Samaritans) has simply not met the other works: Obscure.
UNKNOWN_TO_FAITH = 4
CANON = {"": 0, "oral_torah": 9, "neviim_ketuvim": 10, "torah": 11,
         "samaritan_torah": 11, "haymanot_orit": 11}
TRADITIONS = {"rabbanite": 1, "karaite": 2, "shared": 3,
              "samaritan": 4, "haymanot": 5}
GAMEPLAY = "#bold;color_porple "
BOM = "﻿"
HEADER = [
    "# GENERATED by scripts/kehillah_library_catalog.py from",
    "# scripts/kehillah_library_catalog.json -- edit the catalog, not this file.",
]

# Authored-slot book kinds (the composing chain's first choice) and titles.
AUTHORED_KINDS = {
    1: ("Commentary on the Torah", 1),
    2: ("Commentary on the Talmud", 2),
    3: ("Responsa", 2),
    4: ("Code of Law", 2),
    5: ("Treatise of Philosophy", 3),
    6: ("Book of Piyyutim", 1),
    7: ("Novellae on the Talmud", 2),
    8: ("Polemic", 3),
}
# (2026-11-08: authored works are named by author and kind; no title list.)

# Until 2026-12-25 a book written in play held its tenet as a number in this list. Only older saves are
# read by it now (kehillah_reform_build.py, kehillah_books_from_slots.py): never change its order.
TENET_INDEX = [
    "tenet_kehillah_scholarly_study", "tenet_literalism", "tenet_kehillah_hokhmah",
    "tenet_unrelenting_faith", "tenet_religious_legal_pronouncements", "tenet_kehillah_scholarly_study",
    "tenet_religious_legal_pronouncements", "tenet_communal_identity", "tenet_kehillah_avelei_tziyon",
    "tenet_esotericism", "tenet_asceticism", "tenet_kehillah_kiddush_hashem",
    "tenet_kehillah_sacred_liturgy",
    "tenet_kehillah_covenant_community",
    "tenet_kehillah_messianic_hope",
    "tenet_kehillah_prophetic_revelation",
    "tenet_kehillah_temple_service",
]


def argued_tenets(order, works):
    """Every tenet a book of the catalog argues for, once each."""
    return list(dict.fromkeys(t for f in order for t in works[f].get("argues_for") or []))


def own_tenet(f):
    """The tenet a book written in play argues for, any there is (scripts/kehillah_tenets.py). Unset when none."""
    return f"global_var:kehillah_wk_{f}_argues"


def ceiling_lines(t, ind):
    """How high a rite's view of tenet t lets a book that argues for it climb."""
    return [
        f"{ind}if = {{ limit = {{ has_tenet_status = {{ tenet = {t} status = prohibited }} }} max = 3 }}",
        f"{ind}else_if = {{ limit = {{ NOT = {{ has_at_least_tenet_status = {{ tenet = {t} status = known }} }} }} max = 5 }}",
        f"{ind}else_if = {{ limit = {{ NOT = {{ has_at_least_tenet_status = {{ tenet = {t} status = permitted }} }} }} max = 6 }}",
        f"{ind}else_if = {{ limit = {{ NOT = {{ has_at_least_tenet_status = {{ tenet = {t} status = core }} }} }} max = 7 }}",
    ]


AUTHOR_NAMES = {}
AUTHOR_CHARACTERS = {}


def load():
    # 2026-12-14 study rework, stage 3: the catalog's `form` field (scripts/kehillah_book_forms.py).
    from kehillah_book_forms import set_forms
    set_forms(CATALOG)
    data = json.loads(CATALOG.read_text(encoding="utf-8"))
    AUTHOR_NAMES.clear()
    AUTHOR_NAMES.update(data["author_names"])
    AUTHOR_CHARACTERS.clear()
    AUTHOR_CHARACTERS.update(data["author_characters"])
    for key, work in data["works"].items():
        slug = work.get("composer_char")
        if slug and (slug not in AUTHOR_NAMES or slug not in AUTHOR_CHARACTERS):
            raise ValueError(f"{key}: author {slug} needs a name and a character ID")
    return data["order"], data["works"]


def write(path, lines):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(BOM + "\r\n".join(lines) + "\r\n", encoding="utf-8", newline="")


def authored(w):
    return bool(w.get("authored"))


def needs_writing(w):
    """Named and authored works exist in the world only once written."""
    return bool(w.get("named") or w.get("authored"))


def writable_future(w):
    """A dated, fixed work whose niche is open in at least one bookmark."""
    return not authored(w) and w.get("year", 0) > 867


def author_cache_condition(w):
    slug = w.get("composer_char")
    return f"exists = var:kehillah_lib_author_{slug}" if slug else ""


def write_author_cache():
    out = [
        "# Generated by scripts/kehillah_library_catalog.py. Scope: the player.",
        "# The library and ledger refresh this cache before displaying author links.",
        "kehillah_lib_cache_authors_effect = {",
    ]
    for slug, character in AUTHOR_CHARACTERS.items():
        variable = f"kehillah_lib_author_{slug}"
        out += [
            f"\tif = {{ limit = {{ exists = var:{variable} }} remove_variable = {variable} }}",
            "\tif = {",
            f"\t\tlimit = {{ exists = character:{character} }}",
            f"\t\tset_variable = {{ name = {variable} value = character:{character} }}",
            "\t}",
        ]
    # 2026-12-13 (library redesign): the book card names your living rebbes in its Aids.
    out += ["\tkehillah_lib_card_rebbes_effect = yes", "}", "",
            "# Scope: the player. kehillah_lib_my_rebbes: his living rebbes, for the book card.",
            "kehillah_lib_card_rebbes_effect = {",
            "\tclear_variable_list = kehillah_lib_my_rebbes",
            "\tsave_scope_as = kehillah_lib_card_student",
            "\tevery_relation = {",
            "\t\ttype = kehillah_rebbe",
            "\t\tlimit = { is_alive = yes }",
            "\t\tsave_scope_as = kehillah_lib_card_rebbe",
            "\t\tscope:kehillah_lib_card_student = { add_to_variable_list = { name = kehillah_lib_my_rebbes target = scope:kehillah_lib_card_rebbe } }",
            "\t}"]
    out.append("}")
    write(AUTHOR_EFFECTS, out)


# 2026-12-06 (Daniel: commentaries on a whole Talmud; the Talmuds read as
# commentary on the Mishnah). `commentary_on` names one work, or a corpus as
# "corpus:<name>", whose covered volumes are those in the work's `topics_from_orders`
# (all of them when it lists none). `gemara_on` is the Talmud volumes' own
# link to the Mishnah: shown in the ledger and the commentary index only, so
# mastering a Talmud order still sparks as before (kehillah_writing_sparks.py
# treats anything with `commentary_on` as a commentary).
# 2026-12-08 (Daniel: Onkelos and the midrashim expound the Torah): `expounds`
# is the same display-only link for translations, midrashim and the older
# commentaries; same values as `commentary_on`.
CORPUS_NAMES = {"bavli": "Talmud Bavli", "yerushalmi": "Talmud Yerushalmi", "tanakh": "Tanakh"}


def volume_key(f):
    """A corpus volume's own order or part: work_bavli_moed -> moed."""
    return f.rsplit("_", 1)[1]


def commentary_targets(w, works, key="commentary_on"):
    """The works a commentary glosses, in catalog order."""
    t = w.get(key)
    if not t:
        return []
    if t.startswith("corpus:"):
        corpus = t.split(":", 1)[1]
        covers = set(w.get("topics_from_orders") or [])
        return [k for k, v in works.items()
                if v.get("corpus") == corpus and (not covers or volume_key(k) in covers)]
    return [t]


def commentary_label(w):
    """Localization for what a commentary glosses."""
    t = w.get("commentary_on", "")
    if t.startswith("corpus:"):
        return f"$kehillah_lib_corpus_name_{t.split(':', 1)[1]}$"
    return f"$kehillah_lib_name_{t}$"


def shown_targets(w, works):
    """Every work the ledger lists this one as being on."""
    gemara = [w["gemara_on"]] if w.get("gemara_on") else []
    return gemara + commentary_targets(w, works) + commentary_targets(w, works, "expounds")


def glossed_by(base, works):
    """Every work that comments on `base`: commentaries, and Talmud volumes on the Mishnah."""
    return [k for k, v in works.items() if base in shown_targets(v, works)]


def study_commentary_terms(base, works):
    """Give one named term, preferring mastered glosses to borrowed copies."""
    glosses = [key for key, row in works.items() if base in commentary_targets(row, works)]
    out = []
    for tier, condition in (
        ("mastered", "is_target_in_variable_list = { name = kehillah_mastered_works target = flag:%s }"),
        ("copy", "kehillah_study_commentary_copy_trigger = { WORK = flag:%s }"),
    ):
        for key in glosses:
            branch = "else_if" if out else "if"
            out += [f"\t{branch} = {{", f"\t\tlimit = {{ {condition % key} }}",
                    f'\t\tadd = {{ value = kehillah_study_commentary_{tier} desc = kehillah_commentary_{tier}_{key} format = "KEHILLAH_LIB_CHANCE_TERM_FORMAT" }}',
                    "\t}"]
    return out


def write_commentary_uses(works):
    """The strongest commentary a citing judge or preacher has read on the book he cites, by the size
    the study system gives it (COMMENTARY). A commentary's size is its largest in any reading.
    Written ones count by their own size. One that his rite bans gives nothing."""
    from kehillah_book_forms import COMMENTARY
    rank = {"small": 1, "medium": 2, "large": 3}
    table = {}
    for key, rows in COMMENTARY.items():
        sizes = {}
        for targets, readings in rows:
            for t in targets:
                sizes[t] = max(sizes.get(t, 0), max(rank[s] for s in readings.values()))
        table[key] = sizes
    table["work_maggid_mishneh"] = {"work_mishneh_torah": 2}  # on a code, not a core text
    rows = [(size, 0, key, [t for t, s in sizes.items() if s == size])
            for key, sizes in table.items() for size in set(sizes.values())]
    rows += [(size, 1, key, None) for key, w in works.items() if authored(w) for size in (3, 2, 1)]
    effects = HEADER + [
        "# Scope: a judge or a preacher; run it from a hidden event, not an option. $BASE$ is the flag of the",
        "# work he cites. var:kehillah_commentary_size: 3 large, 2 medium, 1 small, 0 none;",
        "# var:kehillah_commentary_work: the commentary. Only the strongest counts.",
        "kehillah_commentary_measure_effect = {",
        "\tset_variable = { name = kehillah_commentary_size value = 0 }",
        "\tset_variable = { name = kehillah_commentary_work value = flag:none }",
        "\t# A commentary on the whole Talmud is one on each order of the Bavli.",
        "\tset_local_variable = { name = kehillah_base_is_bavli value = 0 }",
        "\tif = { limit = { OR = { " + " ".join(f"$BASE$ ?= flag:{k}" for k, w in works.items() if w.get("corpus") == "bavli")
        + " } } set_local_variable = { name = kehillah_base_is_bavli value = 1 } }"]
    for i, (size, written, key, targets) in enumerate(sorted(rows, key=lambda r: (-r[0], r[1], r[2]))):
        if written:
            # 2026-12-26: asked through kehillah_same_work_trigger. $BASE$ may be a book written in play, and a
            # flag set against a title writes an error (879 lines in seventeen years of Rashi's campaign). The same
            # for a book written on another book written in play, when it is asked whether it is on the whole Talmud.
            on = (f"global_var:kehillah_wk_{key}_size ?= {size} OR = {{ kehillah_same_work_trigger = {{ A = global_var:kehillah_wk_{key}_on B = $BASE$ }} "
                  f"AND = {{ local_var:kehillah_base_is_bavli ?= 1 NOT = {{ kehillah_is_book_trigger = {{ BOOK = global_var:kehillah_wk_{key}_on }} }} "
                  f"global_var:kehillah_wk_{key}_on ?= flag:talmud_whole }} }}")
        else:
            on = " ".join(f"$BASE$ ?= flag:{t}" for t in targets)
            on = on if len(targets) == 1 else f"OR = {{ {on} }}"
        effects.append(f"\t{'if' if i == 0 else 'else_if'} = {{ limit = {{ {held(key, '', 'kehillah_mastered_works')} {on} kehillah_lib_standing_{key} >= 2 }} "
                       f"set_variable = {{ name = kehillah_commentary_size value = {size} }} set_variable = {{ name = kehillah_commentary_work value = flag:{key} }} }}")
    write(COMMENTARY_USE_EFFECTS, effects + ["}"])
    # The lines of the older study chance, on works that are not core texts.
    loc = ["l_english:", " # Generated by scripts/kehillah_library_catalog.py."]
    for key, row in works.items():
        if commentary_targets(row, works):
            name = f"$kehillah_lib_name_{key}$"
            loc += [f' kehillah_commentary_copy_{key}:0 "Commentary on hand ({name})"',
                    f' kehillah_commentary_mastered_{key}:0 "Commentary mastered ({name})"']
    write(ROOT / "localization/english/kehillah_commentary_use_generated_l_english.yml", loc)


def short(f):
    return f.removeprefix("work_")


def circulation_year(w):
    return w.get("circulation_year", w["year"])


def avail_lines(f, w, ind):
    """Trigger lines: the work is in circulation in this campaign."""
    out = []
    if needs_writing(w):
        out.append(f"{ind}has_global_variable = kehillah_wk_{f}_written")
    elif circulation_year(w) > 1:
        if writable_future(w):
            # 2026-11-24 (Daniel): a dated landmark exists once written -- by
            # history before the game's start (kehillah_sefer_mark_historical_
            # works_effect) or by a scholar during it. It no longer appears by
            # itself on its catalog year.
            out.append(f"{ind}has_global_variable = kehillah_wk_{f}_written")
        else:
            out.append(f"{ind}current_date >= {circulation_year(w)}.1.1")
    return out


def held(f, ind="", lst="kehillah_library_works"):
    return f"{ind}is_target_in_variable_list = {{ name = {lst} target = flag:{f} }}"


def reread_ok(f):
    """A mastered work can be revisited for a new method or for devotion."""
    specialization = f" kehillah_reading_{f}_has_new_method_trigger = yes" if has_profile(f) else ""
    return (f"OR = {{ NOT = {{ {held(f, '', 'kehillah_mastered_works')} }} "
            f"kehillah_lib_standing_{f} >= 9{specialization} }}")


def study_call(f, w, ind):
    """Call the shared study effect for f with its literal track."""
    if authored(w):
        out = []
        for n, g in ((2, "talmudics"), (3, "hashkafa")):
            out += [
                f"{ind}{'if' if n == 2 else 'else_if'} = {{",
                f"{ind}\tlimit = {{ kehillah_lib_genre_{f} = {n} }}",
                f"{ind}\tkehillah_study_specific_work_effect = {{ WORK = flag:{f} TRACK = {g} KEY = {f} }}",
                f"{ind}}}",
            ]
        out += [
            f"{ind}else = {{",
            f"{ind}\tkehillah_study_specific_work_effect = {{ WORK = flag:{f} TRACK = parshanut KEY = {f} }}",
            f"{ind}}}",
        ]
        return out
    return [f"{ind}kehillah_study_specific_work_effect = {{ WORK = flag:{f} TRACK = {w['genre']} KEY = {f} }}"]


def study_tt_key(f, w):
    """The per-work study flavor line, e.g. kehillah_study_torah.talmudics.mishnah_tt."""
    if authored(w):
        return f"kehillah_study_torah.authored.{short(f)}_tt"
    return f"kehillah_study_torah.{w['genre']}.{short(f)}_tt"


# ---------------------------------------------------------------------------
# Catalog values
# ---------------------------------------------------------------------------

def dyn_value(name, default, gvar):
    return [
        f"{name} = {{",
        f"\tvalue = {default}",
        f"\tif = {{ limit = {{ has_global_variable = {gvar} }} value = global_var:{gvar} }}",
        "}",
    ]


def write_values(order, works):
    out = HEADER + [
        "# The library panel reads these dynamically per work flag, e.g.",
        "# ScriptValue( Concatenate( 'kehillah_lib_genre_', Scope.GetFlagName ) ).",
        "",
        "# 1 parshanut, 2 talmudics, 3 hashkafa",
    ]
    for f in order:
        w = works[f]
        if authored(w):
            out += dyn_value(f"kehillah_lib_genre_{f}", 1, f"kehillah_wk_{f}_genre")
        else:
            out.append(f"kehillah_lib_genre_{f} = {GENRES[w['genre']]}")
    out += ["", "# shelf band: 1 foundational, 2 essential, 3 celebrated, 4 popular, 5 obscure"]
    for f in order:
        out.append(f"kehillah_lib_rank_{f} = {RANKS[works[f]['rank_name']][0]}")
    out += [
        "",
        "# frame in gfx/interface/icons/kehillah_library/kehillah_sefer_rank_frames.dds,",
        "# by the work's standing in the viewer's rite (scope: the player): canon 1,",
        "# Authoritative 2, Celebrated or Esteemed 3, lower 4.",
    ]
    for f in order:
        out += [
            f"kehillah_lib_frame_{f} = {{",
            "\tvalue = 4",
            f"\tif = {{ limit = {{ kehillah_lib_standing_{f} >= 9 }} value = 1 }}",
            f"\telse_if = {{ limit = {{ kehillah_lib_standing_{f} >= 8 }} value = 2 }}",
            f"\telse_if = {{ limit = {{ kehillah_lib_standing_{f} >= 6 }} value = 3 }}",
            "}",
        ]
    out += ["", "# composition year (the game date; Jan 1 is a dating convention)"]
    for f in order:
        w = works[f]
        if authored(w) or w.get("named") or writable_future(w):
            out += dyn_value(f"kehillah_lib_year_{f}", w["year"], f"kehillah_wk_{f}_year")
        else:
            out.append(f"kehillah_lib_year_{f} = {w['year']}")
    out += ["", "# 0 stands alone, 1 a Bavli seder, 2 a Yerushalmi seder, 3 a division of the Tanakh"]
    for f in order:
        out.append(f"kehillah_lib_corpus_{f} = {CORPORA[works[f]['corpus']]}")
    out += ["", "# canon tier, fixed by doctrine and the reader's Rabbinic rite: 0 none, 9 Foundational, 10 Prophetic, 11 Divine"]
    for f in order:
        w = works[f]
        canon = CANON[w.get("canon", "")]
        canon_rite = w.get("canon_rite", "")
        if canon_rite == "bavli_rabbanite":
            out += [
                f"kehillah_lib_canon_{f} = {{",
                "\tvalue = 0",
                "\tif = { limit = { rite ?= { kehillah_rite_bavli_trigger = yes } }",
                f"\t\tvalue = {canon}",
                "\t}",
                "}",
            ]
        elif canon_rite == "yerushalmi":
            out += [
                f"kehillah_lib_canon_{f} = {{",
                "\tvalue = 0",
                "\tif = { limit = { rite ?= { kehillah_rite_minhag_yerushalmi_trigger = yes } }",
                f"\t\tvalue = {canon}",
                "\t}",
                "}",
            ]
        else:
            out.append(f"kehillah_lib_canon_{f} = {canon}")
    out += ["", "# 1 Rabbanite, 2 Karaite, 3 shared scripture"]
    for f in order:
        out.append(f"kehillah_lib_tradition_{f} = {TRADITIONS[works[f].get('tradition', 'rabbanite')]}")
    out += [
        "",
        "# Shelf slot = genre * 10 + band (so a genre box lists Foundational first,",
        "# Obscure last); 0 for a work shown inside its corpus card instead.",
    ]
    for f in order:
        w = works[f]
        if authored(w):
            out += [
                f"kehillah_lib_slot_{f} = {{",
                f"\tvalue = kehillah_lib_genre_{f}",
                "\tmultiply = 10",
                "\tadd = 5",
                "}",
            ]
            continue
        slot = 0 if CORPORA[w["corpus"]] else GENRES[w["genre"]] * 10 + RANKS[w["rank_name"]][0]
        out.append(f"kehillah_lib_slot_{f} = {slot}")
    out += [
        "",
        "# 1 when the hover card can link the work's author: for a historical work,",
        "# the author character is stored on the player; for a work written in this",
        "# campaign, its author is recorded in a global variable. Scope: the player.",
    ]
    for f in order:
        w = works[f]
        cached = author_cache_condition(w)
        if needs_writing(w) or writable_future(w):
            out += [
                f"kehillah_lib_author_ready_{f} = {{",
                "\tvalue = 0",
                f"\tif = {{ limit = {{ exists = global_var:kehillah_wk_{f}_author }} add = 1 }}",
            ]
            if cached:
                out.append(f"\telse_if = {{ limit = {{ {cached} }} add = 1 }}")
            elif not needs_writing(w):
                out.append("\telse = { add = 1 }")
            out.append("}")
        elif cached:
            out += [
                f"kehillah_lib_author_ready_{f} = {{",
                "\tvalue = 0",
                f"\tif = {{ limit = {{ {cached} }} add = {{ value = 1 }} }}",
                "}",
            ]
        else:
            out.append(f"kehillah_lib_author_ready_{f} = 1")
    for genre, n in GENRES.items():
        out += [
            "",
            f"# Works of this genre the title's library holds ({genre}); scope: title.",
            "# 2026-11-10 (Daniel): each corpus volume counts on its own -- the Torah,",
            "# the Prophets and the Writings are three works, each Bavli order one.",
            f"kehillah_lib_genre_{n}_held_count_value = {{",
            "\tvalue = 0",
        ]
        for f in order:
            w = works[f]
            if authored(w):
                out += [
                    "\tif = {",
                    f"\t\tlimit = {{ {held(f)} kehillah_lib_genre_{f} = {n} }}",
                    "\t\tadd = { value = 1 }",
                    "\t}",
                ]
            elif w["genre"] == genre:
                out += [
                    "\tif = {",
                    f"\t\tlimit = {{ {held(f)} }}",
                    "\t\tadd = { value = 1 }",
                    "\t}",
                ]
        out.append("}")
    write(VALUES, out)


# ---------------------------------------------------------------------------
# Standing values (spec section 3)
# ---------------------------------------------------------------------------

_CANON_CANDIDATES = None


# 2026-12-13 (Daniel: "Yes, build it"): books the Hekhalot Canon doctrine
# (kehillah_canon_hekhalot_doctrine, the Merkabah rite) holds as Foundational.
# Elsewhere they stay ordinary, earned books; only the standing a Hekhalot rite
# sees is fixed at 9, by the same path as what a Synod receives (kehillah_canon_received).
# docs/spec/2026-12-13-canon-doctrine.md.
HEKHALOT_CANON = ("work_sefer_yetzirah", "work_hekhalot_rabbati")


def canon_candidates(works):
    """2026-12-12: works a Synod may receive into a rite's canon: those with a
    reading profile (so depth applies) that doctrine does not already fix."""
    global _CANON_CANDIDATES
    if _CANON_CANDIDATES is None:
        _CANON_CANDIDATES = {k for k in profiles_for(works, commentary_targets) if not works[k].get("canon")}
    return _CANON_CANDIDATES


def write_standing_values(order, works):
    out = HEADER + [
        "# Standing, docs/spec/2026-11-08-sefer-system-redesign.md section 3.",
        "# One scale (docs/spec/2026-11-11-standing-one-scale.md): 0 Anathema,",
        "# 1 Banned, 2 Rejected, 3 Contested, 4 Obscure, 5 Popular, 6 Celebrated,",
        "# 7 Esteemed, 8 Authoritative; canon 9 Foundational, 10 Prophetic, 11 Divine",
        "# is fixed by doctrine and never stored. Canon a rite does not receive (the",
        "# Talmud for a Karaite) reads 2 Rejected.",
        "",
        "# ---- ceilings (rite scope): the least favourable status among the tenets a",
        "# work argues for sets how high it may climb in this rite; a core tenet it",
        "# argues against takes two tiers off.",
    ]
    for f in order:
        w = works[f]
        if w.get("canon"):
            continue
        out += [f"kehillah_lib_ceiling_{f} = {{", f"\tvalue = {TOP_EARNED}"]
        if authored(w):
            out += [f"\tif = {{ limit = {{ exists = {own_tenet(f)} }}", *ceiling_lines(own_tenet(f), "\t\t"), "\t}"]
        if authored(w) or in_play(f, w):
            # 2026-11-10 (Sefer languages): a book in its author's own tongue is
            # less esteemed than one in Hebrew or Aramaic, by how prestigious that
            # tongue is among vanilla's royal courts (_lang_prestige 2 / 1 / 0).
            out += [f"\tif = {{ limit = {{ global_var:kehillah_wk_{f}_lang ?= flag:vernacular }}",
                    f"\t\tif = {{ limit = {{ global_var:kehillah_wk_{f}_lang_prestige ?= 2 }} max = kehillah_book_vernacular_ceiling_great }}",
                    f"\t\telse_if = {{ limit = {{ global_var:kehillah_wk_{f}_lang_prestige ?= 1 }} max = kehillah_book_vernacular_ceiling_court }}",
                    "\t\telse = { max = kehillah_book_vernacular_ceiling }",
                    "\t}"]
        out += [f"\tmax = kehillah_lib_ceiling_of_{t}" for t in w.get("argues_for", [])]
        for t in w.get("argues_against", []):
            out += [
                "\tif = {",
                f"\t\tlimit = {{ rite_has_tenet = {t} }}",
                "\t\tsubtract = 2",
                "\t}",
            ]
        out += ["\tmin = 1", "}"]
    # 2026-12-23: written once per tenet. The 100 authored slots each repeated these lines for
    # every tenet, and CK3 re-reads every script value whenever one of these files is saved.
    out += ["", "# ---- the highest standing one tenet allows a work that argues for it (rite scope)."]
    for t in argued_tenets(order, works):
        out += [
            f"kehillah_lib_ceiling_of_{t} = {{",
            f"\tvalue = {TOP_EARNED}",
            *ceiling_lines(t, "\t"),
            "}",
        ]
    out += ["", "# ---- floors (rite scope): antiquity, and a core tenet the work argues for."]
    for f in order:
        w = works[f]
        if w.get("canon"):
            continue
        out += [f"kehillah_lib_floor_{f} = {{", "\tvalue = 1"]
        if w.get("floor"):
            out += [
                "\tif = {",
                "\t\tlimit = { kehillah_rite_rabbanite_trigger = yes }",
                f"\t\tmin = {w['floor']}",
                "\t}",
            ]
        for t in w.get("argues_for", []):
            out += [
                "\tif = {",
                f"\t\tlimit = {{ rite_has_tenet = {t} }}",
                "\t\tmin = 5",
                "\t}",
            ]
        out += [f"\tmax = kehillah_lib_ceiling_{f}", "}"]
    out += ["", "# ---- baselines (rite scope): the tier a work starts at, by faith family."]
    for f in order:
        w = works[f]
        if w.get("canon"):
            continue
        b = w.get("baseline", {"rabbinic": 4, "karaite": 4})
        other = UNKNOWN_TO_FAITH
        out += [
            f"kehillah_lib_baseline_{f} = {{",
            f"\tvalue = {other}",
            "\tif = {",
            "\t\tlimit = { kehillah_rite_rabbanite_trigger = yes }",
            f"\t\tvalue = {b['rabbinic']}",
            "\t}",
            "\telse_if = {",
            "\t\tlimit = { kehillah_rite_toric_trigger = yes }",
            f"\t\tvalue = {b['karaite']}",
            "\t}",
            "\telse_if = {",
            "\t\tlimit = { kehillah_rite_samaritan_trigger = yes }",
            f"\t\tvalue = {b.get('samaritan', UNKNOWN_TO_FAITH)}",
            "\t}",
            "\telse_if = {",
            "\t\tlimit = { kehillah_rite_haymanot_trigger = yes }",
            f"\t\tvalue = {b.get('haymanot', UNKNOWN_TO_FAITH)}",
            "\t}",
            "}",
        ]
    out += [
        "",
        "# ---- the viewer's standing (character scope): canon by doctrine, otherwise",
        "# the stored tier of the viewer's rite, or the baseline before it is seeded.",
    ]
    for f in order:
        w = works[f]
        canon = w.get("canon")
        out.append(f"kehillah_lib_standing_{f} = {{")
        if canon == "torah":
            # 2026-12-29 (Daniel): the Samaritans and the Beta Israel have a Torah of their own.
            # The first reject this one; the second, who read the Orit in Ge'ez, hardly know it.
            out += [
                f"\tvalue = {CANON['torah']}",
                "\tif = {",
                "\t\tlimit = { rite ?= { kehillah_rite_samaritan_trigger = yes } }",
                f"\t\tvalue = {OUTSIDE_CANON}",
                "\t}",
                "\telse_if = {",
                "\t\tlimit = { rite ?= { kehillah_rite_haymanot_trigger = yes } }",
                f"\t\tvalue = {UNKNOWN_TO_FAITH}",
                "\t}",
            ]
        elif canon == "neviim_ketuvim":
            out += [
                f"\tvalue = {CANON['neviim_ketuvim']}",
                "\tif = {",
                "\t\tlimit = { rite ?= { kehillah_rite_samaritan_trigger = yes } }",
                f"\t\tvalue = {OUTSIDE_CANON}",
                "\t}",
            ]
        elif canon == "oral_torah" and w.get("canon_rite") == "bavli_rabbanite":
            out += [
                f"\tvalue = {UNKNOWN_TO_FAITH}",
                "\tif = {",
                "\t\tlimit = { rite ?= { kehillah_rite_bavli_trigger = yes } }",
                f"\t\tvalue = {CANON['oral_torah']}",
                "\t}",
                "\telse_if = {",
                "\t\t# 2026-12-08 (Daniel): the Palestinian rite respects the Bavli: Authoritative.",
                "\t\tlimit = { rite ?= { kehillah_rite_rabbanite_trigger = yes } }",
                f"\t\tvalue = {TOP_EARNED}",
                "\t}",
                "\telse_if = {",
                "\t\tlimit = { rite ?= { kehillah_rite_toric_trigger = yes } }",
                f"\t\tvalue = {OUTSIDE_CANON}",
                "\t}",
                "\telse_if = {",
                "\t\tlimit = { NOT = { faith.religion = religion:judaism_religion } }",
                f"\t\tvalue = {CANON['oral_torah']}",
                "\t}",
            ]
        elif canon == "oral_torah" and w.get("canon_rite") == "yerushalmi":
            out += [
                f"\tvalue = {UNKNOWN_TO_FAITH}",
                "\tif = {",
                "\t\tlimit = { rite ?= { kehillah_rite_minhag_yerushalmi_trigger = yes } }",
                f"\t\tvalue = {CANON['oral_torah']}",
                "\t}",
                "\telse_if = {",
                "\t\t# 2026-11-15 (Daniel): Authoritative to every other Rabbanite rite; the Bavli",
                "\t\t# prevails where they differ, but the Yerushalmi is no Karaite book.",
                "\t\tlimit = { rite ?= { kehillah_rite_rabbanite_trigger = yes } }",
                f"\t\tvalue = {TOP_EARNED}",
                "\t}",
                "\telse_if = {",
                "\t\tlimit = { rite ?= { kehillah_rite_toric_trigger = yes } }",
                f"\t\tvalue = {OUTSIDE_CANON}",
                "\t}",
                "\telse_if = {",
                "\t\tlimit = { NOT = { faith.religion = religion:judaism_religion } }",
                f"\t\tvalue = {CANON['oral_torah']}",
                "\t}",
            ]
        elif canon == "oral_torah":
            out += [
                f"\tvalue = {UNKNOWN_TO_FAITH}",
                "\tif = {",
                "\t\tlimit = { rite ?= { kehillah_rite_rabbanite_trigger = yes } }",
                f"\t\tvalue = {CANON['oral_torah']}",
                "\t}",
                "\telse_if = {",
                "\t\tlimit = { rite ?= { kehillah_rite_toric_trigger = yes } }",
                f"\t\tvalue = {OUTSIDE_CANON}",
                "\t}",
                "\telse_if = {",
                "\t\tlimit = { NOT = { faith.religion = religion:judaism_religion } }",
                f"\t\tvalue = {CANON['oral_torah']}",
                "\t}",
            ]
        elif canon == "samaritan_torah":
            out += [
                f"\tvalue = {UNKNOWN_TO_FAITH}",
                "\tif = {",
                "\t\tlimit = { rite ?= { kehillah_rite_samaritan_trigger = yes } }",
                f"\t\tvalue = {CANON['samaritan_torah']}",
                "\t}",
            ]
        elif canon == "haymanot_orit":
            out += [
                f"\tvalue = {UNKNOWN_TO_FAITH}",
                "\tif = {",
                "\t\tlimit = { rite ?= { kehillah_rite_haymanot_trigger = yes } }",
                f"\t\tvalue = {CANON['haymanot_orit']}",
                "\t}",
            ]
        else:
            b = w.get("baseline", {"rabbinic": 4, "karaite": 4})
            out += [
                f"\tvalue = {UNKNOWN_TO_FAITH}",
                "\tif = {",
                f"\t\tlimit = {{ rite ?= {{ has_variable = kehillah_standing_{f} }} }}",
                f"\t\tvalue = rite.var:kehillah_standing_{f}",
                "\t}",
                "\telse_if = {",
                "\t\tlimit = { rite ?= { kehillah_rite_rabbanite_trigger = yes } }",
                f"\t\tvalue = {b['rabbinic']}",
                "\t}",
                "\telse_if = {",
                "\t\tlimit = { rite ?= { kehillah_rite_toric_trigger = yes } }",
                f"\t\tvalue = {b['karaite']}",
                "\t}",
                "\telse_if = {",
                "\t\tlimit = { rite ?= { kehillah_rite_samaritan_trigger = yes } }",
                f"\t\tvalue = {b.get('samaritan', UNKNOWN_TO_FAITH)}",
                "\t}",
                "\telse_if = {",
                "\t\tlimit = { rite ?= { kehillah_rite_haymanot_trigger = yes } }",
                f"\t\tvalue = {b.get('haymanot', UNKNOWN_TO_FAITH)}",
                "\t}",
            ]
            # 2026-12-12: received into this rite's canon by a Synod
            # (docs/spec/2026-12-12-mastery-depth-and-lineages.md, section 1).
            if f in canon_candidates(works) or f == "work_authored_01":
                out += [f"\tif = {{ limit = {{ rite ?= {{ is_target_in_variable_list = {{ name = kehillah_canon_received target = flag:{f} }} }} }} value = 9 }}"]
            if f in HEKHALOT_CANON:
                out += ["\tif = { limit = { rite ?= { rite_has_doctrine = kehillah_canon_hekhalot_doctrine } } value = 9 }"]
        out.append("}")
    # 2026-11-10 (Daniel): the Sefarim ledger can show how ANOTHER rite ranks
    # the world's books. The same rules as the viewer's standing above, read
    # on the rite itself (scope: a rite) instead of through a character.
    out += [
        "",
        "# ---- a rite's standing (rite scope), for the ledger's rite selector: the",
        "# viewer's standing above, read on the rite itself.",
    ]
    for f in order:
        w = works[f]
        canon = w.get("canon")
        out.append(f"kehillah_lib_rite_standing_{f} = {{")
        if canon == "torah":
            out += [
                f"\tvalue = {CANON['torah']}",
                "\tif = {",
                "\t\tlimit = { kehillah_rite_samaritan_trigger = yes }",
                f"\t\tvalue = {OUTSIDE_CANON}",
                "\t}",
                "\telse_if = {",
                "\t\tlimit = { kehillah_rite_haymanot_trigger = yes }",
                f"\t\tvalue = {UNKNOWN_TO_FAITH}",
                "\t}",
            ]
        elif canon == "neviim_ketuvim":
            out += [
                f"\tvalue = {CANON['neviim_ketuvim']}",
                "\tif = {",
                "\t\tlimit = { kehillah_rite_samaritan_trigger = yes }",
                f"\t\tvalue = {OUTSIDE_CANON}",
                "\t}",
            ]
        elif canon == "oral_torah" and w.get("canon_rite") == "bavli_rabbanite":
            out += [
                f"\tvalue = {UNKNOWN_TO_FAITH}",
                "\tif = {",
                "\t\tlimit = { kehillah_rite_bavli_trigger = yes }",
                f"\t\tvalue = {CANON['oral_torah']}",
                "\t}",
                "\telse_if = {",
                "\t\t# 2026-12-08 (Daniel): the Palestinian rite respects the Bavli: Authoritative.",
                "\t\tlimit = { kehillah_rite_rabbanite_trigger = yes }",
                f"\t\tvalue = {TOP_EARNED}",
                "\t}",
                "\telse_if = {",
                "\t\tlimit = { kehillah_rite_toric_trigger = yes }",
                f"\t\tvalue = {OUTSIDE_CANON}",
                "\t}",
            ]
        elif canon == "oral_torah" and w.get("canon_rite") == "yerushalmi":
            out += [
                f"\tvalue = {UNKNOWN_TO_FAITH}",
                "\tif = {",
                "\t\tlimit = { kehillah_rite_minhag_yerushalmi_trigger = yes }",
                f"\t\tvalue = {CANON['oral_torah']}",
                "\t}",
                "\telse_if = {",
                "\t\t# 2026-11-15 (Daniel): Authoritative to every other Rabbanite rite; the Bavli",
                "\t\t# prevails where they differ, but the Yerushalmi is no Karaite book.",
                "\t\tlimit = { kehillah_rite_rabbanite_trigger = yes }",
                f"\t\tvalue = {TOP_EARNED}",
                "\t}",
                "\telse_if = {",
                "\t\tlimit = { kehillah_rite_toric_trigger = yes }",
                f"\t\tvalue = {OUTSIDE_CANON}",
                "\t}",
            ]
        elif canon == "oral_torah":
            out += [
                f"\tvalue = {UNKNOWN_TO_FAITH}",
                "\tif = {",
                "\t\tlimit = { kehillah_rite_rabbanite_trigger = yes }",
                f"\t\tvalue = {CANON['oral_torah']}",
                "\t}",
                "\telse_if = {",
                "\t\tlimit = { kehillah_rite_toric_trigger = yes }",
                f"\t\tvalue = {OUTSIDE_CANON}",
                "\t}",
            ]
        elif canon == "samaritan_torah":
            out += [
                f"\tvalue = {UNKNOWN_TO_FAITH}",
                "\tif = {",
                "\t\tlimit = { kehillah_rite_samaritan_trigger = yes }",
                f"\t\tvalue = {CANON['samaritan_torah']}",
                "\t}",
            ]
        elif canon == "haymanot_orit":
            out += [
                f"\tvalue = {UNKNOWN_TO_FAITH}",
                "\tif = {",
                "\t\tlimit = { kehillah_rite_haymanot_trigger = yes }",
                f"\t\tvalue = {CANON['haymanot_orit']}",
                "\t}",
            ]
        else:
            b = w.get("baseline", {"rabbinic": 4, "karaite": 4})
            out += [
                f"\tvalue = {UNKNOWN_TO_FAITH}",
                "\tif = {",
                f"\t\tlimit = {{ has_variable = kehillah_standing_{f} }}",
                f"\t\tvalue = var:kehillah_standing_{f}",
                "\t}",
                "\telse_if = {",
                "\t\tlimit = { kehillah_rite_rabbanite_trigger = yes }",
                f"\t\tvalue = {b['rabbinic']}",
                "\t}",
                "\telse_if = {",
                "\t\tlimit = { kehillah_rite_toric_trigger = yes }",
                f"\t\tvalue = {b['karaite']}",
                "\t}",
                "\telse_if = {",
                "\t\tlimit = { kehillah_rite_samaritan_trigger = yes }",
                f"\t\tvalue = {b.get('samaritan', UNKNOWN_TO_FAITH)}",
                "\t}",
                "\telse_if = {",
                "\t\tlimit = { kehillah_rite_haymanot_trigger = yes }",
                f"\t\tvalue = {b.get('haymanot', UNKNOWN_TO_FAITH)}",
                "\t}",
            ]
            if f in canon_candidates(works) or f == "work_authored_01":
                out += [f"\tif = {{ limit = {{ is_target_in_variable_list = {{ name = kehillah_canon_received target = flag:{f} }} }} value = 9 }}"]
            if f in HEKHALOT_CANON:
                out += ["\tif = { limit = { rite_has_doctrine = kehillah_canon_hekhalot_doctrine } value = 9 }"]
        out.append("}")
    # 2026-11-15 (Daniel): missing books matter only if this rite receives them
    # as Foundational or higher. Read the current leader's rite, not a stale
    # title cache or a broad Rabbanite/Karaite classification.
    out += ["", "# ---- missing foundations (scope: a library title).",
            "kehillah_lib_foundational_missing_count_value = {", "\tvalue = 0"]
    for f in order:
        out += ["\tif = {", "\t\tlimit = {",
                f"\t\t\tkehillah_lib_available_{f}_trigger = yes",
                f"\t\t\tholder ?= {{ kehillah_lib_standing_{f} >= 9 }}",
                f"\t\t\tNOT = {{ {held(f)} }}",
                "\t\t}", "\t\tadd = 1", "\t}"]
    out.append("}")
    # 2026-11-11 (Daniel): owned books add Greatness by their standing in the
    # leader's rite; banned books take it away (kehillah_greatness_baseline_value).
    out += ["", "# ---- the library's Greatness (scope: a Kehillah leader): every work his",
            "# community holds, weighted by its standing in his rite, between",
            "# kehillah_lib_greatness_min and kehillah_lib_greatness_max.",
            "kehillah_bd_library_works_value = {", "\tvalue = 0"]
    for f in order:
        st = f"kehillah_lib_standing_{f}"
        out += [
            "\tif = {",
            f"\t\tlimit = {{ primary_title ?= {{ {held(f)} }} }}",
            f"\t\tif = {{ limit = {{ {st} >= 9 }} add = kehillah_lib_greatness_canon }}",
            f"\t\telse_if = {{ limit = {{ {st} = 8 }} add = kehillah_lib_greatness_authoritative }}",
            f"\t\telse_if = {{ limit = {{ {st} = 7 }} add = kehillah_lib_greatness_esteemed }}",
            f"\t\telse_if = {{ limit = {{ {st} = 6 }} add = kehillah_lib_greatness_celebrated }}",
            f"\t\telse_if = {{ limit = {{ {st} = 5 }} add = kehillah_lib_greatness_popular }}",
            f"\t\telse_if = {{ limit = {{ {st} = 4 }} add = kehillah_lib_greatness_obscure }}",
            f"\t\telse_if = {{ limit = {{ {st} = 1 }} add = kehillah_lib_greatness_banned }}",
            f"\t\telse_if = {{ limit = {{ {st} = 0 }} add = kehillah_lib_greatness_anathema }}",
            "\t}",
        ]
    out += ["\tmin = kehillah_lib_greatness_min", "\tmax = kehillah_lib_greatness_max", "}"]
    out += ["", "# ---- copies (any scope): how many registered libraries hold the work."]
    for f in order:
        out += [
            f"kehillah_lib_copies_{f} = {{",
            "\tvalue = 0",
            "\tevery_in_global_list = {",
            "\t\tvariable = kehillah_libraries",
            f"\t\tlimit = {{ exists = holder {held(f)} }}",
            "\t\tadd = 1",
            "\t}",
            "}",
        ]
    out += ["", "# ---- the viewer rite's ceiling for the work (character scope), for the Standing row."]
    for f in order:
        w = works[f]
        if w.get("canon") and w.get("canon_rite") == "bavli_rabbanite":
            out += [
                f"kehillah_lib_view_ceiling_{f} = {{",
                f"\tvalue = {OUTSIDE_CANON}",
                "\tif = { limit = { rite ?= { kehillah_rite_bavli_trigger = yes } }",
                f"\t\tvalue = {CANON[w['canon']]}",
                "\t}",
                "\telse_if = { limit = { rite ?= { kehillah_rite_rabbanite_trigger = yes } }",
                f"\t\tvalue = {TOP_EARNED}",
                "\t}",
                "}",
            ]
            continue
        if w.get("canon") and w.get("canon_rite") == "yerushalmi":
            out += [
                f"kehillah_lib_view_ceiling_{f} = {{",
                f"\tvalue = {OUTSIDE_CANON}",
                "\tif = { limit = { rite ?= { kehillah_rite_minhag_yerushalmi_trigger = yes } }",
                f"\t\tvalue = {CANON[w['canon']]}",
                "\t}",
                "\telse_if = { limit = { rite ?= { kehillah_rite_rabbanite_trigger = yes } }",
                f"\t\tvalue = {TOP_EARNED}",
                "\t}",
                "}",
            ]
            continue
        if w.get("canon"):
            out.append(f"kehillah_lib_view_ceiling_{f} = {{ value = {CANON[w['canon']]} }}")
            continue
        out += [
            f"kehillah_lib_view_ceiling_{f} = {{",
            f"\tvalue = {TOP_EARNED}",
            "\tif = {",
            f"\t\tlimit = {{ rite ?= {{ has_variable = kehillah_ceiling_{f} }} }}",
            f"\t\tvalue = rite.var:kehillah_ceiling_{f}",
            "\t}",
            "}",
        ]
    out += canon_view_lines(order, works)
    write(STANDING_VALUES, out)


def canon_view_lines(order, works):
    """2026-12-13 (Daniel: explain "why it's that status (maybe some key stats about your
    rite's interactions with the book), and what the next and lower levels would be"; approved
    "Build both"). Character scope, for the card's standing hover only:
      kehillah_lib_canon_state_<flag>: how the rite's yearly reckoning
      (kehillah_standing_recalc_work_effect) stands for it. 1 falling (its reception is below
      its place and its floor does not hold it), 2 holding, 3 rising, 4 ready to rise but held
      by the next tier's gate (scholars for Esteemed, reliance for Authoritative), 5 at the
      ceiling its tenets set; plus 10 when it was read, approved, taught or cited lately.
      0: not reckoned in his rite (canon, or never seeded).
      kehillah_lib_canon_masters_<flag>: scholars who have mastered it (the gate's count)."""
    out = ["", "# ---- the standing hover (character scope; 2026-12-13, canon_view_lines)."]
    # 2026-12-13 (Daniel: "Minhag Ashkenaz's Rabbinic Canon doctrine sets Torah as Divine"):
    # what sets the viewer rite's canon: the Rabbinic Canon doctrine, 1 Babylonian, 2 Land of
    # Israel, 6 Chariot; 3 Scripture Alone, 4 Samaritan, 5 Orit; 0 none (a non-Jewish rite, or a
    # restored Temple Priesthood).
    out += [
        "kehillah_lib_canon_doctrine = {",
        "\tvalue = 0",
        # 2026-12-21: every branch's canon is a doctrine in the one Canon slot, read inside its branch.
        "\tif = { limit = { rite ?= { kehillah_rite_rabbanite_trigger = yes rite_has_doctrine = kehillah_canon_hekhalot_doctrine } } value = 6 }",
        "\telse_if = { limit = { rite ?= { kehillah_rite_minhag_yerushalmi_trigger = yes } } value = 2 }",
        "\telse_if = { limit = { rite ?= { kehillah_rite_bavli_trigger = yes } } value = 1 }",
        "\telse_if = { limit = { rite ?= { kehillah_rite_toric_trigger = yes } } value = 3 }",
        "\telse_if = { limit = { rite ?= { kehillah_rite_samaritan_trigger = yes } } value = 4 }",
        "\telse_if = { limit = { rite ?= { kehillah_rite_haymanot_trigger = yes NOT = { rite_has_doctrine = temple_authority_kohanim_doctrine } } } value = 5 }",
        "}",
    ]
    own_scripture = {"samaritan_torah": 4, "haymanot_orit": 5}
    for f in order:
        w = works[f]
        # 1: the viewer's rite holds it as canon (its standing is a canon tier); 2: a canon
        # work that stands below canon here (the Yerushalmi for a Babylonian rite, the Talmud
        # for Karaites, the Prophets for Samaritans); 0: not a canon work, or another
        # tradition's scripture the viewer's doctrine does not speak to.
        c = w.get("canon")
        if f in HEKHALOT_CANON:
            out += [f"kehillah_lib_canon_view_{f} = {{ value = 0 if = {{ limit = {{ kehillah_lib_canon_doctrine = 6 }} value = 1 }} }}"]
        elif not c:
            out += [f"kehillah_lib_canon_view_{f} = {{ value = 0 }}"]
        elif c in own_scripture:
            out += [f"kehillah_lib_canon_view_{f} = {{ value = 0 if = {{ limit = {{ kehillah_lib_canon_doctrine = {own_scripture[c]} }} value = 2 if = {{ limit = {{ kehillah_lib_standing_{f} >= 9 }} value = 1 }} }} }}"]
        else:
            out += [f"kehillah_lib_canon_view_{f} = {{ value = 2 if = {{ limit = {{ kehillah_lib_standing_{f} >= 9 }} value = 1 }} }}"]
        out += [f"kehillah_lib_canon_masters_{f} = {{ value = 0 if = {{ limit = {{ exists = global_var:kehillah_wk_{f}_masters }} value = global_var:kehillah_wk_{f}_masters }} }}"]
        if w.get("canon"):
            out += [f"kehillah_lib_canon_state_{f} = {{ value = 0 }}"]
            continue
        st, rc = f"var:kehillah_standing_{f}", f"var:kehillah_reception_{f}"
        out += [f"kehillah_lib_canon_state_{f} = {{", "\tvalue = 0", "\tif = {",
                f"\t\tlimit = {{ rite ?= {{ has_variable = kehillah_standing_{f} has_variable = kehillah_reception_{f} }} }}",
                "\t\tvalue = 2",
                "\t\tif = {",
                f"\t\t\tlimit = {{ rite = {{ {rc} >= {{ value = {st} multiply = 10 }} }} }}",
                "\t\t\tvalue = 3",
                f"\t\t\tif = {{ limit = {{ rite = {{ {st} >= kehillah_lib_ceiling_{f} }} }} value = 5 }}",
                f"\t\t\telse_if = {{ limit = {{ rite = {{ NOT = {{ kehillah_standing_next_gate_met_trigger = {{ KEY = {f} }} }} }} }} value = 4 }}",
                "\t\t}",
                f"\t\telse_if = {{ limit = {{ rite = {{ {rc} < {{ value = {st} subtract = 1 multiply = 10 }} {st} > kehillah_lib_floor_{f} }} }} value = 1 }}",
                f"\t\tif = {{ limit = {{ rite = {{ has_variable = kehillah_touched_{f} }} }} add = 10 }}",
                "\t}", "}"]
    return out


# ---------------------------------------------------------------------------
# Generated triggers
# ---------------------------------------------------------------------------

def write_triggers(order, works):
    out = HEADER + [
        "# Moved here from kehillah_scripted_triggers.txt on 2026-11-08 so new works",
        "# need no hand-kept lists. Same names, same parameters, same meaning.",
        "",
    ]
    for genre in GENRES:
        members = [f for f in order if works[f]["genre"] == genre and not authored(works[f])]
        out += [f"kehillah_owns_{genre}_work_trigger = {{", "\t$LIBRARY$ = {", "\t\tOR = {"]
        out += [held(f, "\t\t\t") for f in members]
        for f in order:
            if authored(works[f]):
                out.append(f"\t\t\tAND = {{ {held(f)} kehillah_lib_genre_{f} = {GENRES[genre]} }}")
        out += ["\t\t}", "\t}", "}", ""]
        out += [f"kehillah_missing_{genre}_work_trigger = {{", "\t$LIBRARY$ = {", "\t\tOR = {"]
        for f in members:
            if works[f].get("tradition") == "karaite":
                continue
            av = avail_lines(f, works[f], "\t\t\t\t")
            if av:
                out += ["\t\t\tAND = {"] + av + [f"\t\t\t\tNOT = {{ {held(f)} }}", "\t\t\t}"]
            else:
                out.append(f"\t\t\tNOT = {{ {held(f)} }}")
        out += ["\t\t}", "\t}", "}", ""]
    out += [
        "# 2026-11-24: scope the reader. $LIBRARY$ holds a work he may study now: one",
        "# not yet mastered, or a canon work (a reread is for Foundational and up).",
        "kehillah_study_torah_has_readable_work_trigger = {",
        "	OR = {",
    ] + [f"		AND = {{ $LIBRARY$ = {{ {held(f)} }} {reread_ok(f)} }}" for f in order] + [
        "	}",
        "}",
        "",
        "kehillah_owns_any_torah_work_trigger = {",
        "\tOR = {",
        "\t\tkehillah_owns_parshanut_work_trigger = { LIBRARY = $LIBRARY$ }",
        "\t\tkehillah_owns_talmudics_work_trigger = { LIBRARY = $LIBRARY$ }",
        "\t\tkehillah_owns_hashkafa_work_trigger = { LIBRARY = $LIBRARY$ }",
        "\t}",
        "}",
        "",
        "# Scope: the studying character. Does $LIBRARY$ still hold the work named by",
        "# kehillah_study_current_work_id (the scheme's numeric bridge, 1..N in catalog order)?",
        "kehillah_study_torah_current_work_still_owned_trigger = {",
        "\tOR = {",
    ]
    for i, f in numbered(order):
        out += [
            "\t\tAND = {",
            f"\t\t\tvar:kehillah_study_current_work_id = {i}",
            f"\t\t\t$LIBRARY$ = {{ {held(f)} }}",
            "\t\t}",
        ]
    out += ["\t}", "}", "", "# The current work has another already-studied work of the same field.",
            "kehillah_study_torah_has_same_track_reference_trigger = {", "\tOR = {"]
    for i, f in numbered(order):
        w = works[f]
        if authored(w):
            continue
        others = [g for g in order if g != f and not authored(works[g]) and works[g]["genre"] == w["genre"]]
        out += [
            "\t\tAND = {",
            f"\t\t\tvar:kehillah_study_current_work_id = {i}",
            "\t\t\tOR = {",
        ]
        out += [held(g, "\t\t\t\t", "kehillah_studied_works") for g in others]
        out += ["\t\t\t}", "\t\t}"]
    out += ["\t}", "}", ""]
    out += ["# Per-work: in circulation in this campaign (any scope)."]
    for f in order:
        av = avail_lines(f, works[f], "\t")
        out += [f"kehillah_lib_available_{f}_trigger = {{"] + (av or ["\talways = yes"]) + ["}"]
    redeemable = [f for f in order if not works[f].get("canon") or works[f].get("canon") == "oral_torah"]
    redeemable = [f for f in redeemable if works[f]["corpus"] != "tanakh"]
    out += [
        "",
        "# Scope: a character with var:kehillah_own_library. The ransom pool holds a",
        "# work his library lacks.",
        "kehillah_lib_can_redeem_trigger = {",
        "\tvar:kehillah_own_library ?= {",
        "\t\tOR = {",
    ]
    for f in redeemable:
        out += [
            "\t\t\tAND = {",
            f"\t\t\t\tis_target_in_global_variable_list = {{ name = kehillah_ransom_pool target = flag:{f} }}",
            f"\t\t\t\tNOT = {{ {held(f)} }}",
            "\t\t\t}",
        ]
    out += ["\t\t}", "\t}", "}"]
    out += ["", "# Per-work: the work argues for a tenet, so a Machloket over it can split a rite."]
    for f in order:
        ts = works[f].get("argues_for", [])
        out.append(f"kehillah_sefer_work_can_split_{f}_trigger = {{ {'always = yes' if ts else 'always = no'} }}")
    out += ["", "# Per-work, scope a reader: the work argues for a tenet his rite prohibits."]
    for f in order:
        ts = works[f].get("argues_for", [])
        out.append(f"kehillah_sefer_work_heterodox_{f}_trigger = {{")
        if authored(works[f]):
            out += ["\trite ?= {", f"\t\ttrigger_if = {{ limit = {{ exists = {own_tenet(f)} }} has_tenet_status = {{ tenet = {own_tenet(f)} status = prohibited }} }}",
                    "\t\ttrigger_else = { always = no }", "\t}"]
        elif len(ts) == 1:
            out += ["\trite ?= {", f"\t\thas_tenet_status = {{ tenet = {ts[0]} status = prohibited }}", "\t}"]
        elif ts:
            out += ["\trite ?= {", "\t\tOR = {"]
            out += [f"\t\t\thas_tenet_status = {{ tenet = {t} status = prohibited }}" for t in ts]
            out += ["\t\t}", "\t}"]
        else:
            out.append("\talways = no")
        out.append("}")
    out += ["", "# Scope: the studying character. The work named by kehillah_study_current_work_id",
            "# (the scheme's numeric bridge) is a Hashkafa work. Read by kehillah_study_torah.0003."]
    out += ["kehillah_study_current_work_is_hashkafa_trigger = {", "	OR = {"]
    out += [f"		var:kehillah_study_current_work_id = {i}"
            for i, f in numbered(order) if works[f]["genre"] == "hashkafa"]
    out += ["	}", "}"]
    # 2026-11-11 (Daniel: offer "one option of each genre that you haven't
    # read"): scope the reader. $LIBRARY$ holds a work of genre <g> (1-3)
    # that the reader has not mastered.
    for g in (1, 2, 3):
        out += [
            "",
            f"kehillah_study_torah_unread_in_genre_{g}_trigger = {{",
            "\tOR = {",
        ]
        for f in order:
            w = works[f]
            if not authored(w) and GENRES[w["genre"]] != g:
                continue
            genre_test = f"kehillah_lib_genre_{f} = {g} " if authored(w) else ""
            out.append(
                f"\t\tAND = {{ {genre_test}$LIBRARY$ = {{ {held(f)} }} "
                f"NOT = {{ {held(f, '', 'kehillah_mastered_works')} }} }}"
            )
        out += ["\t}", "}"]
    write(TRIGGERS, out)


# ---------------------------------------------------------------------------
# Generated effects: study dispatch, yeshiva draw, per-work hooks, standing
# ---------------------------------------------------------------------------

def write_study_effects(order, works):
    out = HEADER + [
        "# Moved here from kehillah_library_effects.txt / kehillah_yeshiva_effects.txt",
        "# on 2026-11-08. THE NUMERIC-ID BRIDGE: kehillah_study_current_work_id is the",
        "# work's 1-based position in the catalog's order list. Never reorder that list;",
        "# new works are appended.",
        "",
        "# Scope: the studying character. Draw a work $LIBRARY$ holds. Tanakh, Talmud",
        "# and the reader's own tradition are drawn more often.",
        "kehillah_study_torah_pick_next_work_effect = {",
        "\trandom_list = {",
    ]
    for i, f in numbered(order):
        w = works[f]
        weight = 2 if w.get("canon") else 1
        out += [
            f"\t\t{weight} = {{",
            f"\t\t\ttrigger = {{ $LIBRARY$ = {{ {held(f)} }} {reread_ok(f)} }}",
        ]
        out += [
            f"\t\t\tset_variable = {{ name = kehillah_study_current_work_id value = {i} }}",
            f"\t\t\tcustom_tooltip = {study_tt_key(f, w)}",
            "\t\t}",
        ]
    out += ["\t}", "\tkehillah_study_sync_current_work_effect = yes", "}", ""]

    # 2026-11-15: the scheme panel (gui/kehillah_scheme_widget.gui) needs the
    # current work as a flag to name it, show its icon and open its library.
    # Scope: the studying character. Mirror the numeric ID into a flag variable.
    out += [
        "# Scope: the studying character. Mirror kehillah_study_current_work_id into",
        "# var:kehillah_study_current_work (a flag), which the scheme panel reads.",
        "kehillah_study_sync_current_work_effect = {",
        "\t# The scheme panel's book card reads standings from var:kehillah_lib_view_reader,",
        "\t# which the library window sets only once opened; seed it for the player.",
        "\tif = {",
        "\t\tlimit = { is_ai = no NOT = { exists = var:kehillah_lib_view_reader } }",
        "\t\tset_variable = { name = kehillah_lib_view_reader value = this }",
        "\t}",
        "\tif = {",
        "\t\tlimit = { NOT = { has_variable = kehillah_study_current_work_id } }",
        "\t\tremove_variable = kehillah_study_current_work",
        "\t}",
    ]
    for i, f in numbered(order):
        out += [
            f"\telse_if = {{",
            f"\t\tlimit = {{ var:kehillah_study_current_work_id ?= {i} }}",
            f"\t\tset_variable = {{ name = kehillah_study_current_work value = flag:{f} }}",
            "\t}",
        ]
    out += ["}", ""]

    # 2026-11-11 (Daniel: "change it to offer one option of each genre that you
    # haven't read, if you have one available, and also a come back later to
    # choose option"). The completion event (kehillah_study_torah.0001) offers,
    # per genre, one work $LIBRARY$ holds that the reader has not mastered:
    # var:kehillah_study_offer_<g> its numeric ID, var:kehillah_study_offer_<g>_work
    # its flag (for the option's name). Canon works are drawn twice as often, as
    # in the old picker.
    out += [
        "# Scope: the studying character. One unmastered work per genre, for the",
        "# completion event's options.",
        "kehillah_study_torah_offer_effect = {",
        "\tkehillah_study_torah_clear_offers_effect = yes",
    ]
    for g in (1, 2, 3):
        out += [
            "\tif = {",
            f"\t\tlimit = {{ kehillah_study_torah_unread_in_genre_{g}_trigger = {{ LIBRARY = $LIBRARY$ }} }}",
            "\t\trandom_list = {",
        ]
        for i, f in numbered(order):
            w = works[f]
            if not authored(w) and GENRES[w["genre"]] != g:
                continue
            weight = 2 if w.get("canon") else 1
            cond = [f"$LIBRARY$ = {{ {held(f)} }}", f"NOT = {{ {held(f, '', 'kehillah_mastered_works')} }}"]
            if authored(w):
                cond.insert(0, f"kehillah_lib_genre_{f} = {g}")
            out += [
                f"\t\t\t{weight} = {{",
                f"\t\t\t\ttrigger = {{ {' '.join(cond)} }}",
                f"\t\t\t\tset_variable = {{ name = kehillah_study_offer_{g} value = {i} }}",
                f"\t\t\t\tset_variable = {{ name = kehillah_study_offer_{g}_work value = flag:{f} }}",
                "\t\t\t}",
            ]
        out += ["\t\t}", "\t}"]
    out += [
        "}",
        "",
        "# Scope: the studying character. Take the offered work of genre $GENRE$:",
        "# it becomes the course's current work, with its own study line.",
        "kehillah_study_torah_take_offer_effect = {",
    ]
    for i, f in numbered(order):
        out += [
            f"\t{'if' if i == 1 else 'else_if'} = {{",
            f"\t\tlimit = {{ var:kehillah_study_offer_$GENRE$ ?= {i} }}",
            f"\t\tset_variable = {{ name = kehillah_study_current_work_id value = {i} }}",
            f"\t\tcustom_tooltip = {study_tt_key(f, works[f])}",
            "\t}",
        ]
    out += ["\tkehillah_study_sync_current_work_effect = yes", "}", "", "# Scope: the studying character. Resolve the work the numeric ID names.",
            "kehillah_study_torah_resolve_current_work_effect = {"]
    for i, f in numbered(order):
        out += [
            f"\t{'if' if i == 1 else 'else_if'} = {{",
            f"\t\tlimit = {{ var:kehillah_study_current_work_id = {i} }}",
        ]
        out += study_call(f, works[f], "\t\t")
        out.append("\t}")
    # 2026-11-24 (Daniel: "the work convinces you" as "an event that can happen
    # while you study a machshava work"): a player's first reading of a
    # Machshavah book may persuade him of a tenet it argues for that he does not
    # yet hold, in the course (kehillah_minds.0001), not after it.
    out += ["}", "", "# Scope: a player reading the work the numeric ID names (scheme on_monthly).",
            "# Sets var:kehillah_minds_argues / _work when a first reading of a Machshavah",
            "# book argues for a tenet he does not yet hold.",
            "kehillah_study_torah_minds_pick_effect = {", "\tkehillah_minds_forget_effect = yes",
            "\tremove_variable = kehillah_minds_work"]
    first = True
    for i, f in numbered(order):
        w = works[f]
        if w["genre"] != "hashkafa" and not authored(w):
            continue
        out += [f"\t{'if' if first else 'else_if'} = {{",
                f"\t\tlimit = {{ var:kehillah_study_current_work_id = {i} kehillah_lib_genre_{f} = 3 "
                f"NOT = {{ is_target_in_variable_list = {{ name = kehillah_mastered_works target = flag:{f} }} }} }}",
                f"\t\tkehillah_minds_pick_{f}_effect = yes",
                f"\t\tif = {{ limit = {{ has_variable = kehillah_minds_argues }} set_variable = {{ name = kehillah_minds_work value = flag:{f} }} }}",
                "\t}"]
        first = False
    out += [
        "}",
        "",
        "# Scope: a present student, in the yeshiva tick (scope:kehillah_tick_title,",
        "# scope:kehillah_tick_leader). He masters one work the library holds and he has",
        "# not mastered -- a work of the yeshiva's focus three times as likely, a work",
        "# its standing in his rite makes Authoritative or better twice as likely.",
        "kehillah_yeshiva_master_a_work_effect = {",
        "\trandom_list = {",
    ]
    for f in order:
        w = works[f]
        if authored(w):
            continue
        g = w["genre"]
        out += [
            "\t\t1 = {",
            "\t\t\ttrigger = {",
            f"\t\t\t\tscope:kehillah_tick_title = {{ {held(f)} }}",
            f"\t\t\t\tNOT = {{ {held(f, '', 'kehillah_mastered_works')} }}",
            *([f"\t\t\t\tkehillah_reading_{f}_aid > 0"] if w.get("corpus") in {"bavli", "yerushalmi"} else []),
            "\t\t\t}",
            "\t\t\tmodifier = {",
            "\t\t\t\tadd = 2",
            f"\t\t\t\tscope:kehillah_tick_title = {{ var:kehillah_yeshiva_specialization ?= flag:{g} }}",
            "\t\t\t}",
            "\t\t\tmodifier = {",
            "\t\t\t\tadd = 1",
            f"\t\t\t\tkehillah_lib_standing_{f} >= 8",
            "\t\t\t}",
            f"\t\t\tkehillah_yeshiva_record_work_effect = {{ WORK = {f} TRACK = {g} }}",
            "\t\t}",
        ]
    out += ["\t}", "}", ""]

    # Per-work hooks after a first mastery: teach tenets and record reception.
    out += [
        "# ---- per-work hooks. kehillah_sefer_work_tenets_<flag>_effect: scope the reader,",
        "# after a FIRST mastery. Teaches the tenets the work argues for (vanilla",
        "# knowledge for a playable reader; kehillah_book_tenets for anyone) and nudges",
        "# their popularity in the reader's faith. See section 4.1 of the spec.",
    ]
    for f in order:
        w = works[f]
        out.append(f"kehillah_sefer_work_tenets_{f}_effect = {{")
        tenets = w.get("argues_for", [])
        if not tenets:
            out.append("\t# argues for no tenet")
        for t in tenets:
            out.append(f"\tkehillah_sefer_teach_tenet_effect = {{ TENET = {t} }}")
        if authored(w):
            out.append(f"\tif = {{ limit = {{ exists = {own_tenet(f)} }} kehillah_sefer_teach_own_tenet_effect = {{ SLOT = {f} }} }}")
        out.append("}")
    out += ["", "# kehillah_sefer_work_first_tenet_<flag>_effect: saves the first tenet the work argues for as",
            "# scope:kehillah_mt_subject; nothing when it argues for none. A Machloket's outcome brings a reform",
            "# question on it (kehillah_reform_queue_from_machloket_effect)."]
    for f in order:
        ts = works[f].get("argues_for", [])
        first = (f"if = {{ limit = {{ exists = {own_tenet(f)} }} {own_tenet(f)} = {{ save_scope_as = kehillah_mt_subject }} }}" if authored(works[f])
                 else f"tenet:{ts[0]} = {{ save_scope_as = kehillah_mt_subject }}" if ts else "")
        out.append(f"kehillah_sefer_work_first_tenet_{f}_effect = {{ {first} }}")
    out += [
        "",
        "# kehillah_sefer_work_fit_<flag>_effect: scope the reader. Sets",
        "# var:kehillah_sefer_fit to 1 when one of his personal tenets is one the work",
        "# argues for, -1 when it is one the work argues against (spec section 4.1).",
    ]
    for f in order:
        w = works[f]
        out += [f"kehillah_sefer_work_fit_{f}_effect = {{", "\tset_variable = { name = kehillah_sefer_fit value = 0 }"]
        if authored(w):
            out.append(f"\tif = {{ limit = {{ exists = {own_tenet(f)} has_personal_tenet = {own_tenet(f)} }} set_variable = {{ name = kehillah_sefer_fit value = 1 }} }}")
        for t in w.get("argues_for", []):
            out += [f"\tif = {{ limit = {{ has_personal_tenet = {t} }} set_variable = {{ name = kehillah_sefer_fit value = 1 }} }}"]
        for t in w.get("argues_against", []):
            out += [f"\tif = {{ limit = {{ has_personal_tenet = {t} }} set_variable = {{ name = kehillah_sefer_fit value = -1 }} }}"]
        out.append("}")
    out += [
        "",
        "# kehillah_sefer_work_corpus_<flag>_effect: scope the reader, after a",
        "# successful reading. Counts the volume toward the current round of its",
        "# corpus (spec section 5.3); a work in no corpus does nothing.",
    ]
    for f in order:
        c = works[f]["corpus"]
        body = f"\tkehillah_sefer_round_progress_effect = {{ CORPUS = {c} KEY = {f} }}" if c else "\t# in no corpus"
        out += [f"kehillah_sefer_work_corpus_{f}_effect = {{", body, "}"]
    out += [
        "",
        "# Scope: none. Named works whose historical date has passed by the start",
        "# of this game (or the first year this save runs the redesign) count as",
        "# written; later ones wait for a scholar's ambition (Daniel, 2026-11-08).",
        "kehillah_sefer_mark_historical_works_effect = {",
    ]
    for f in order:
        w = works[f]
        # 2026-11-24: dated landmarks too -- written by history before the start.
        if not (w.get("named") or writable_future(w)):
            continue
        out += [
            "\tif = {",
            "\t\tlimit = {",
            f"\t\t\tcurrent_year >= {w['year'] if w.get('named') else circulation_year(w)}",
            f"\t\t\tNOT = {{ has_global_variable = kehillah_wk_{f}_written }}",
            "\t\t}",
            f"\t\tset_global_variable = {{ name = kehillah_wk_{f}_written value = yes }}",
            f"\t\tset_global_variable = {{ name = kehillah_wk_{f}_year value = {w['year']} }}",
            f"\t\tkehillah_sefer_ensure_counters_effect = {{ KEY = {f} }}",
            "\t}",
        ]
    out += ["}", ""]
    out += [
        "# Scope: a faith. Nudge the popularity of the tenets a work argues for",
        "# ($AMOUNT$ may be negative) -- a Machloket's resolution (section 6.4).",
    ]
    for f in order:
        w = works[f]
        out.append(f"kehillah_sefer_work_popularity_{f}_effect = {{")
        ts = w.get("argues_for", [])
        for t in ts:
            out.append(f"\tchange_tenet_popularity = {{ target = tenet:{t} change = $AMOUNT$ }}")
        if authored(w):
            out.append(f"\tif = {{ limit = {{ exists = {own_tenet(f)} }} change_tenet_popularity = {{ target = {own_tenet(f)} change = $AMOUNT$ }} }}")
        if not ts and not authored(w):
            out.append("\t# argues for no tenet; the argument is still read so every call has one shape")
            out.append("\tsave_temporary_scope_value_as = { name = kehillah_unused_amount value = $AMOUNT$ }")
        out.append("}")
    out += [
        "",
        "# Scope: a champion of the work. Found a rite with its first tenet as core:",
        "# a Machloket's schism, through vanilla's own dynamic rite (section 6.4).",
        "# A work arguing for no tenet cannot split a rite.",
    ]
    for f in order:
        w = works[f]
        ts = w.get("argues_for", [])
        out.append(f"kehillah_sefer_work_schism_{f}_effect = {{")
        if ts:
            out += [
                "\tcreate_dynamic_rite = {",
                "\t\tsave_scope_as = kehillah_schism_rite",
                "\t\tconvert = yes",
                f"\t\tcore_tenet_override_entry = tenet:{ts[0]}",
                "\t}",
            ]
        else:
            out.append("\t# argues for no tenet")
        out.append("}")
    out += [
        "",
        "# 2026-11-11: kehillah_sefer_cite_in_ruling_effect (a random citation after a",
        "# good ruling) is replaced by the judge's own choice of authority:",
        "# common/scripted_effects/kehillah_din_citation_generated_effects.txt.",
    ]
    def dispatch(name, test, call, keys, comment):
        lines = ["", f"# {comment}", f"{name} = {{"]
        for i, k in enumerate(keys):
            lines += [
                f"\t{'if' if i == 0 else 'else_if'} = {{",
                f"\t\tlimit = {{ {test} ?= flag:{k} }}",
                f"\t\t{call.format(k=k)}",
                "\t}",
            ]
        if not keys:
            lines.append("\t# none")
        lines.append("}")
        return lines

    named_keys = [f for f in order if writable_future(works[f])]
    noncanon = [f for f in order if not works[f].get("canon") and works[f]["corpus"] != "tanakh"]
    out += dispatch("kehillah_sefer_write_named_work_dispatch_effect", "var:kehillah_book_named_work",
                    "kehillah_sefer_write_named_work_effect = {{ KEY = {k} }}", named_keys,
                    "Scope: the author. Write the named work his ambition chose.")
    out += dispatch("kehillah_sefer_count_commentary_dispatch_effect", "var:kehillah_book_comment_on",
                    "kehillah_sefer_bump_counter_effect = {{ KEY = {k} COUNTER = commentaries }} "
                    "kehillah_standing_add_reception_effect = {{ KEY = {k} AMOUNT = kehillah_reception_commentary_value }}",
                    noncanon, "Scope: the author of a gloss. The work he glossed gains a commentary.")
    out += dispatch("kehillah_sefer_approbation_dispatch_effect", "scope:kehillah_appr_asker.var:kehillah_sefer_my_latest_work",
                    "kehillah_sefer_approbation_effect = {{ KEY = {k} }}", noncanon,
                    "Scope: the approver. Endorse the asker's latest work.")
    out += dispatch("kehillah_sefer_endorse_dispatch_effect", "var:kehillah_sefer_named_work",
                    "kehillah_sefer_endorse_effect = {{ KEY = {k} }}", noncanon,
                    "Scope: a head of rite. Endorse the work he chose.")
    out += dispatch("kehillah_sefer_condemn_dispatch_effect", "var:kehillah_sefer_named_work",
                    "kehillah_sefer_condemn_effect = {{ KEY = {k} }}", noncanon,
                    "Scope: a head of rite. Condemn the work he chose.")
    out += ["", "# Per future work, scope the author: a commentary counts toward the work it glosses."]
    for f in order:
        w = works[f]
        if not writable_future(w):
            continue
        # 2026-12-06: a commentary may gloss a whole corpus ("corpus:bavli"); it
        # then counts toward each volume it covers (commentary_targets).
        targets = commentary_targets(w, works)
        target = targets[0] if targets else None
        out.append(f"kehillah_sefer_count_commentary_target_{f}_effect = {{")
        counted = [t for t in targets if t in noncanon]
        for t in counted:
            out.append(f"\tkehillah_sefer_bump_counter_effect = {{ KEY = {t} COUNTER = commentaries }}")
            out.append(f"\tkehillah_standing_add_reception_effect = {{ KEY = {t} AMOUNT = kehillah_reception_commentary_value }}")
        if not counted:
            out.append("\t# glosses a canonical text or nothing")
        out.append("}")
        out.append(f"kehillah_sefer_commentary_authority_{f}_effect = {{")
        if target and target in works:
            if works[target].get("canon"):
                out.append(f"\tkehillah_standing_add_reception_effect = {{ KEY = {f} AMOUNT = 4 }}")
            else:
                out.extend([
                    f"\tif = {{ limit = {{ kehillah_lib_standing_{target} >= 6 }} kehillah_standing_add_reception_effect = {{ KEY = {f} AMOUNT = 6 }} }}",
                    f"\telse_if = {{ limit = {{ kehillah_lib_standing_{target} <= 2 }} kehillah_standing_add_reception_effect = {{ KEY = {f} AMOUNT = -4 }} }}",
                ])
        else:
            out.append("\t# this work is not a commentary")
        out.append("}")
    out += [
        "",
        "# Scope: a head of rite. Load the works he may endorse or condemn: written,",
        "# non-canon, held somewhere, Popular or better (to endorse) in his rite.",
        "kehillah_sefer_build_judgeable_works_effect = {",
        "\tclear_variable_list = kehillah_sefer_judgeable",
    ]
    for f in noncanon:
        out += [
            "\tif = {",
            "\t\tlimit = {",
            f"\t\t\tkehillah_lib_available_{f}_trigger = yes",
            f"\t\t\tkehillah_lib_copies_{f} >= 1",
            f"\t\t\tkehillah_lib_standing_{f} >= 5",
            "\t\t}",
            f"\t\tadd_to_variable_list = {{ name = kehillah_sefer_judgeable target = flag:{f} }}",
            "\t}",
        ]
    out += ["}"]
    out += [
        "",
        "# ---- seized books and the ransom pool (section 7.1). Title scope: a",
        "# library whose books are sold off -- every work but the Tanakh enters",
        "# the global pool any Jewish library may redeem from.",
        "kehillah_lib_move_all_to_ransom_effect = {",
    ]
    for f in noncanon + [g for g in order if works[g].get("canon") == "oral_torah"]:
        out += [
            "\tif = {",
            f"\t\tlimit = {{ {held(f)} }}",
            f"\t\tremove_list_variable = {{ name = kehillah_library_works target = flag:{f} }}",
            f"\t\tif = {{ limit = {{ NOT = {{ is_target_in_global_variable_list = {{ name = kehillah_ransom_pool target = flag:{f} }} }} }}",
            f"\t\t\tadd_to_global_variable_list = {{ name = kehillah_ransom_pool target = flag:{f} }}",
            "\t\t}",
            "\t}",
        ]
    out += [
        "\tkehillah_lib_refresh_cache_effect = yes",
        "}",
        "",
        "# Title scope: a library emptied (burned, or given away), Tanakh aside.",
        "kehillah_lib_clear_all_but_tanakh_effect = {",
        "\tclear_variable_list = kehillah_library_works",
        "\tkehillah_lib_seed_tanakh_effect = yes",
        "\tkehillah_lib_refresh_cache_effect = yes",
        "}",
        "",
        "# Scope: a library holder. Redeem one seized work his library lacks, a",
        "# missing Bavli order first.",
        "kehillah_lib_redeem_one_effect = {",
        "\tvar:kehillah_own_library ?= { save_scope_as = kehillah_redeem_library }",
        "\tif = {",
        "\t\tlimit = { exists = scope:kehillah_redeem_library }",
        "\t\trandom_list = {",
    ]
    for f in noncanon + [g for g in order if works[g].get("canon") == "oral_torah"]:
        weight = 5 if works[f]["corpus"] == "bavli" else 1
        out += [
            f"\t\t\t{weight} = {{",
            "\t\t\t\ttrigger = {",
            f"\t\t\t\t\tis_target_in_global_variable_list = {{ name = kehillah_ransom_pool target = flag:{f} }}",
            f"\t\t\t\t\tscope:kehillah_redeem_library = {{ NOT = {{ {held(f)} }} }}",
            "\t\t\t\t}",
            f"\t\t\t\tremove_list_global_variable = {{ name = kehillah_ransom_pool target = flag:{f} }}",
            f"\t\t\t\tscope:kehillah_redeem_library = {{ add_to_variable_list = {{ name = kehillah_library_works target = flag:{f} }} kehillah_lib_refresh_cache_effect = yes }}",
            f"\t\t\t\tset_variable = {{ name = kehillah_sefer_named_work value = flag:{f} }}",
            "\t\t\t}",
        ]
    out += ["\t\t}", "\t}", "}"]
    out += [
        "",
        "# Scope: a scholar arriving at scope:kehillah_chest_library (section 7.1).",
        "# He brings a copy of one work he mastered that the library lacks, a",
        "# Bavli order more often; nothing if he has none to give.",
        "kehillah_sefer_scholar_chest_pick_effect = {",
        "\tif = {",
        "\t\tlimit = {",
        "\t\t\tOR = {",
    ]
    chest = [f for f in order if works[f]["corpus"] != "tanakh"]
    for f in chest:
        out.append(f"\t\t\t\tAND = {{ {held(f, '', 'kehillah_mastered_works')} scope:kehillah_chest_library = {{ NOT = {{ {held(f)} }} }} }}")
    out += ["\t\t\t}", "\t\t}", "\t\trandom_list = {"]
    for f in chest:
        weight = 4 if works[f]["corpus"] == "bavli" else 1
        out += [
            f"\t\t\t{weight} = {{",
            f"\t\t\t\ttrigger = {{ {held(f, '', 'kehillah_mastered_works')} scope:kehillah_chest_library = {{ NOT = {{ {held(f)} }} }} }}",
            f"\t\t\t\tscope:kehillah_chest_library = {{ add_to_variable_list = {{ name = kehillah_library_works target = flag:{f} }} kehillah_lib_refresh_cache_effect = yes }}",
            "\t\t\t}",
        ]
    out += ["\t\t}", "\t}", "}"]
    out += [
        "",
        "# Title scope: a sack seizes one volume (never the Tanakh) into the",
        "# ransom pool (section 7.2).",
        "kehillah_lib_seize_one_effect = {",
        "\tif = {",
        "\t\tlimit = {",
        "\t\t\tOR = {",
    ]
    out += [f"\t\t\t\t{held(f)}" for f in chest]
    out += ["\t\t\t}", "\t\t}", "\t\trandom_list = {"]
    for f in chest:
        out += [
            "\t\t\t1 = {",
            f"\t\t\t\ttrigger = {{ {held(f)} }}",
            f"\t\t\t\tremove_list_variable = {{ name = kehillah_library_works target = flag:{f} }}",
            f"\t\t\t\tif = {{ limit = {{ NOT = {{ is_target_in_global_variable_list = {{ name = kehillah_ransom_pool target = flag:{f} }} }} }}",
            f"\t\t\t\t\tadd_to_global_variable_list = {{ name = kehillah_ransom_pool target = flag:{f} }}",
            "\t\t\t\t}",
            "\t\t\t}",
        ]
    out += ["\t\t}", "\t\tkehillah_lib_refresh_cache_effect = yes", "\t}", "}"]
    out += [
        "",
        "# Scope: a champion with var:kehillah_sefer_named_work set (event option).",
        "kehillah_sefer_schism_dispatch_effect = {",
    ]
    first = True
    for f in order:
        if not works[f].get("argues_for"):
            continue
        out += [
            f"\t{'if' if first else 'else_if'} = {{",
            f"\t\tlimit = {{ var:kehillah_sefer_named_work ?= flag:{f} }}",
            f"\t\tkehillah_sefer_work_schism_{f}_effect = yes",
            "\t}",
        ]
        first = False
    out += ["}", ""]

    # Standing: seeding and yearly recalculation, rite scope.
    out += [
        "# ---- standing (rite scope). Seed every non-canon work's tier and reception from",
        "# its baseline, inheriting from the faith's main rite when that is already seeded.",
        "kehillah_standing_seed_rite_effect = {",
    ]
    for f in order:
        w = works[f]
        if w.get("canon") or needs_writing(w):
            continue
        out.append(f"\tkehillah_standing_seed_work_effect = {{ KEY = {f} }}")
    out += [
        "\tset_variable = { name = kehillah_standing_ready value = yes }",
        "}",
        "",
        "# Rite scope. Seed one written work (named or authored) when it is written.",
        "kehillah_standing_seed_written_works_effect = {",
    ]
    for f in order:
        w = works[f]
        if not needs_writing(w):
            continue
        out += [
            "\tif = {",
            "\t\tlimit = {",
            f"\t\t\thas_global_variable = kehillah_wk_{f}_written",
            f"\t\t\tNOT = {{ has_variable = kehillah_standing_{f} }}",
            "\t\t}",
            f"\t\tkehillah_standing_seed_work_effect = {{ KEY = {f} }}",
            "\t}",
        ]
    out += [
        "}",
        "",
        "# Rite scope. Yearly: recalculate every seeded work.",
        "kehillah_standing_yearly_rite_effect = {",
        "\tkehillah_standing_seed_written_works_effect = yes",
    ]
    for f in order:
        w = works[f]
        if w.get("canon"):
            continue
        out += [
            "\tif = {",
            f"\t\tlimit = {{ has_variable = kehillah_standing_{f} }}",
            f"\t\tkehillah_standing_recalc_work_effect = {{ KEY = {f} }}",
            "\t}",
        ]
    out += [
        "}",
        "",
        "# Rite scope. After a reform changes a tenet's status or a rite's core",
        "# tenets, every seeded work's ceiling is refreshed at once and its tier",
        "# clamped to the new ceiling and floor (the tenet-reform loop, 2026-11-08).",
        "kehillah_standing_refresh_ceilings_rite_effect = {",
    ]
    for f in order:
        w = works[f]
        if w.get("canon"):
            continue
        out += [
            "\tif = {",
            f"\t\tlimit = {{ has_variable = kehillah_standing_{f} }}",
            f"\t\tset_variable = {{ name = kehillah_ceiling_{f} value = kehillah_lib_ceiling_{f} }}",
            f"\t\tif = {{ limit = {{ var:kehillah_standing_{f} > 0 }} clamp_variable = {{ name = kehillah_standing_{f} min = kehillah_lib_floor_{f} max = kehillah_lib_ceiling_{f} }} }}",
            "\t}",
        ]
    out += [
        "}",
        "",
        "# Rite scope. 2026-11-11 (one scale): an older save's Classic, Authoritative",
        "# and Venerated (8-10) all become Authoritative (8); kehillah_sefer_migrate_save_effect.",
        "kehillah_standing_one_scale_rite_effect = {",
    ]
    for f in order:
        w = works[f]
        if w.get("canon"):
            continue
        out.append(f"\tif = {{ limit = {{ has_variable = kehillah_standing_{f} var:kehillah_standing_{f} > {TOP_EARNED} }} "
                   f"set_variable = {{ name = kehillah_standing_{f} value = {TOP_EARNED} }} }}")
    out += [
        "}",
        "",
        "# Rite scope. 2026-11-11 (Daniel): a Jewish rite of neither tradition (the Beta",
        "# Israel, the Samaritans) had seeded other traditions' works as Banned or",
        "# Rejected; they are Obscure to it. Once, from kehillah_sefer_migrate_save_effect.",
        "kehillah_standing_other_faiths_obscure_rite_effect = {",
    ]
    for f in order:
        w = works[f]
        if w.get("canon"):
            continue
        out.append(f"\tif = {{ limit = {{ has_variable = kehillah_standing_{f} var:kehillah_standing_{f} < {UNKNOWN_TO_FAITH} }} "
                   f"set_variable = {{ name = kehillah_standing_{f} value = {UNKNOWN_TO_FAITH} }} "
                   f"set_variable = {{ name = kehillah_reception_{f} value = {UNKNOWN_TO_FAITH * 10 - 5} }} }}")
    out += [
        "}",
        "",
        "# Title scope (a library). Count its Banned works in its holder's rite into",
        "# var:kehillah_lib_banned_count. Section 4 of Daniel's 2026-11-08 decisions.",
        "kehillah_lib_count_banned_effect = {",
        "\tset_variable = { name = kehillah_lib_banned_count value = 0 }",
        "\tif = {",
        "\t\tlimit = { exists = holder }",
        "\t\tholder = { save_scope_as = kehillah_banned_viewer }",
    ]
    for f in order:
        w = works[f]
        if w.get("canon"):
            continue
        out += [
            "\t\tif = {",
            f"\t\t\tlimit = {{ {held(f)} scope:kehillah_banned_viewer = {{ kehillah_lib_standing_{f} <= 1 }} }}",
            "\t\t\tchange_variable = { name = kehillah_lib_banned_count add = 1 }",
            "\t\t}",
        ]
    out += ["\t}", "}", ""]

    write(STUDY_EFFECTS, out)


# ---------------------------------------------------------------------------
# GUI: selected-book study, readers, donate/studied
# ---------------------------------------------------------------------------

def write_study_gui(order, works):
    out = HEADER + [
        "# Selected-book starters for the Learn Torah personal scheme. 2026-11-08:",
        "# each takes scope:library, the library whose shelf the button sits on (the",
        "# Library body's Title, or the library picked in the Learn Torah decision),",
        "# and is valid only at the library where the reader is",
        "# (kehillah_study_at_library_trigger, 2026-12-22). The course remembers that library (var:kehillah_study_library).",
        "# 10 Piety, as the decision costs.",
        "# 2026-11-11: or, for a course waiting for its next book (\"choose later\" in",
        "# kehillah_study_torah.0001), the next book, free: the course goes on.",
        "# 2026-11-11 (Daniel: \"make the learn button able to replace the current",
        "# scheme with a confirmation\"): partway through a book, the button stores",
        "# the new book and asks first (kehillah_study_torah.0008).",
    ]
    for i, f in numbered(order):
        out += [
            "",
            f"kehillah_lib_study_{f} = {{",
            "	scope = character",
            "	saved_scopes = { library }",
            "	is_shown = { always = yes }",
            "	is_valid = {",
            "		custom_tooltip = {",
            "			text = kehillah_lib_study_cannot_tt",
            "			kehillah_lib_can_choose_study_trigger = yes",
            "		}",
            "		custom_tooltip = {",
            "			text = kehillah_lib_study_reading_now_tt",
            f"			NOT = {{ var:kehillah_study_current_work_id ?= {i} }}",
            "		}",
            "		custom_tooltip = {",
            "			text = kehillah_lib_study_reread_cannot_tt",
            f"			{reread_ok(f)}",
            "		}",
            f"		scope:library = {{ is_target_in_variable_list = {{ name = kehillah_library_works target = flag:{f} }} }}",
            "		custom_tooltip = {",
            "			text = kehillah_study_library_not_readable_tt",
            "			kehillah_study_at_library_trigger = { CHARACTER = root LIBRARY = scope:library }",
            "		}",
            "	}",
            "	effect = {",
            "		if = {",
            "			limit = { kehillah_study_can_switch_book_trigger = yes }",
            f"			set_variable = {{ name = kehillah_study_pending_work_id value = {i} }}",
            "			set_variable = { name = kehillah_study_pending_library value = scope:library }",
            "			trigger_event = kehillah_study_torah.0008",
            "		}",
            "		else = {",
            "			kehillah_lib_study_start_course_effect = {",
            f"				WORK_ID = {i}",
            "			}",
            "		}",
            "	}",
            "}",
        ]
    write(STUDY_GUI, out)


def write_readers_gui(order):
    out = HEADER + [
        "# Reader roster for selected books. The global index is populated on mastery.",
        "# A player's older-save mastery is indexed when that player opens a roster.",
    ]
    for i, f in numbered(order):
        out += [
            "",
            f"kehillah_lib_readers_{f} = {{",
            "\tscope = character",
            "\tis_shown = { always = yes }",
            "\tis_valid = { always = yes }",
            "\teffect = {",
            "\t\tclear_variable_list = kehillah_lib_readers",
            "\t\tkehillah_lib_index_yeshiva_readers_effect = yes",
            f"\t\tset_variable = {{ name = kehillah_lib_readers_work_id value = {i} }}",
            "\t\tif = {",
            "\t\t\tlimit = {",
            f"\t\t\t\t{held(f, '', 'kehillah_mastered_works')}",
            "\t\t\t\tNOT = { is_target_in_global_variable_list = { name = kehillah_sefer_masters target = this } }",
            "\t\t\t}",
            "\t\t\tadd_to_global_variable_list = { name = kehillah_sefer_masters target = this }",
            "\t\t}",
            "\t\tsave_scope_as = kehillah_lib_reader_viewer",
            # 2026-12-13 (library redesign): the deepest first, so the best teachers lead.
            "\t\tordered_in_global_list = {",
            "\t\t\tvariable = kehillah_sefer_masters",
            f"\t\t\torder_by = kehillah_lib_best_depth_{f}",
            "\t\t\tmax = 60",
            "\t\t\tcheck_range_bounds = no",
            "\t\t\tlimit = {",
            "\t\t\t\tis_alive = yes",
            "\t\t\t\tOR = {",
            "\t\t\t\t\thas_trait = kehillah_rabbi_trait",
            "\t\t\t\t\thas_trait = lifestyle_scholar",
            # 2026-11-08: Karaites have no clergy; every Karaite reader counts.
            "\t\t\t\t\tkehillah_is_karaite_character_trigger = yes",
            "\t\t\t\t}",
            f"\t\t\t\t{held(f, '', 'kehillah_mastered_works')}",
            "\t\t\t}",
            "\t\t\tsave_scope_as = kehillah_lib_reader_candidate",
            "\t\t\tscope:kehillah_lib_reader_viewer = {",
            "\t\t\t\tadd_to_variable_list = { name = kehillah_lib_readers target = scope:kehillah_lib_reader_candidate }",
            "\t\t\t}",
            "\t\t}",
            "\t}",
            "}",
            "",
            f"kehillah_lib_readers_loaded_{f} = {{",
            "\tscope = character",
            "\tis_shown = { always = yes }",
            f"\tis_valid = {{ has_variable = kehillah_lib_readers_work_id var:kehillah_lib_readers_work_id = {i} }}",
            "}",
        ]
    # 2026-12-13 (library redesign): the living masters' row marks your rebbe and your
    # school. Scope: the player; scope:target is the master.
    out += ["", "kehillah_lib_is_my_rebbe = {", "\tscope = character", "\tsaved_scopes = { target }",
            "\tis_shown = { always = yes }",
            "\tis_valid = { exists = scope:target has_relation_kehillah_rebbe = scope:target }", "}",
            "", "kehillah_lib_shares_my_school = {", "\tscope = character", "\tsaved_scopes = { target }",
            "\tis_shown = { always = yes }",
            "\tis_valid = { exists = scope:target NOT = { this = scope:target } exists = var:kehillah_school "
            "exists = scope:target.var:kehillah_school var:kehillah_school = scope:target.var:kehillah_school }", "}",
            "", "# Scope: the player (also scope:kehillah_reading_student); scope:target a rebbe: is he here to teach?",
            "kehillah_lib_rebbe_is_here = {", "\tscope = character", "\tsaved_scopes = { target kehillah_reading_student }",
            "\tis_shown = { always = yes }",
            "\tis_valid = { exists = scope:target scope:target = { kehillah_depth_rebbe_is_here_trigger = yes } }", "}"]
    write(READERS_GUI, out)


CARD_LOC = ROOT / "localization/english/kehillah_book_card_generated_l_english.yml"


def write_card_loc(order, works):
    """2026-12-13 (library redesign, item 20): the shared book card's spark line, short.
    One option, not a list of three; on a core text, deepening rather than a first mastery."""
    import kehillah_writing_sparks as ws
    out = ["l_english:", " # GENERATED by scripts/kehillah_library_catalog.py (write_card_loc) -- edit the generator."]
    for f in order:
        if authored(works[f]):
            out += [f' kehillah_card_spark_{f}:0 ""', f' kehillah_card_spark_core_{f}:0 ""']
            continue
        line = core = f"#weak {ws.book_line(f)}#!"
        out += [f' kehillah_card_spark_{f}:0 "{line}"', f' kehillah_card_spark_core_{f}:0 "{core}"']
    write(CARD_LOC, out)


def write_actions_gui(order, works):
    out = HEADER + [
        "# Moved from kehillah_map_view_gui.txt 2026-11-08. Donate a copy (Tanakh never",
        "# leaves: every library keeps it), and the mastered check mark.",
    ]
    for f in order:
        w = works[f]
        valid = [f"\t\tkehillah_lib_own_library_has_trigger = {{ WORK = flag:{f} }}"]
        if w["corpus"] == "tanakh":
            valid = ["\t\talways = no"]
        out += [
            "",
            f"kehillah_lib_donate_{f} = {{",
            "\tscope = character",
            "\tis_shown = { always = yes }",
            "\tis_valid = {",
        ] + valid + [
            "\t}",
            "\teffect = {",
            "\t\tkehillah_lib_refresh_own_library_effect = yes",
            f"\t\tsave_scope_value_as = {{ name = kehillah_donate_work value = flag:{f} }}",
            "\t\ttrigger_event = kehillah_library.0001",
            "\t}",
            "}",
            "",
            f"kehillah_lib_studied_{f} = {{",
            "\tscope = character",
            "\tis_shown = { always = yes }",
            f"\tis_valid = {{ {held(f, '', 'kehillah_mastered_works')} }}",
            "\teffect = { }",
            "}",
        ]
    write(ACTIONS_GUI, out)


# ---------------------------------------------------------------------------
# Localization
# ---------------------------------------------------------------------------

def author_link(slug):
    character = f"GetScriptedCharacterByHistoryID('{AUTHOR_CHARACTERS[slug]}')"
    linked_name = f"{character}.GetShortUIName"
    return (
        f"[Select_CString( Or( StringIsEmpty( {character}.GetShortUINameNoTooltip ), "
        f"StringIsEmpty( {linked_name} ) ), Localize( 'kehillah_lib_author_name_{slug}' ), {linked_name} )]"
    )


def historical_author_credit(w, linked=False):
    slug = w.get("composer_char")
    if not slug:    # no character of his own, but often a name (2026-12-27)
        return short_byline(w)
    return author_link(slug) if linked else AUTHOR_NAMES[slug]


def historical_or_written_credit(f):
    return f"[GetPlayer.Custom('KehillahLibraryAuthor_{f}')]"


def written_author_possessive(f):
    return f"[GetGlobalVariable('kehillah_wk_{f}_author').GetCharacter.GetFirstNamePossessiveNoTooltip]"


def written_author_link(f):
    return f"[GetGlobalVariable('kehillah_wk_{f}_author').GetCharacter.GetShortUIName]"


def write_loc(order, works):
    lines = ["l_english:"]
    lines.extend(f' kehillah_lib_author_name_{slug}:0 "{name}"' for slug, name in AUTHOR_NAMES.items())
    lines += [
        ' KEHILLAH_LIB_ROW_GENRE:0 "Genre"',
        ' KEHILLAH_LIB_ROW_RANK:0 "Canonicity"',  # 2026-11-11: was Standing (Daniel)
        ' KEHILLAH_LIB_ROW_COMPOSER:0 "Composer"',
        ' KEHILLAH_LIB_ROW_COMPOSED:0 "Composed"',
    ]
    for genre, n in GENRES.items():
        lines.append(
            f" KEHILLAH_LIB_GROUP_{genre.upper()}:0 "
            f"\"$KEHILLAH_LIB_TRACK_{genre.upper()}$ (#weak [Title.MakeScope.ScriptValue('kehillah_lib_genre_{n}_held_count_value')|0]#!)\""
        )
    for f in order:
        w = works[f]
        subject = f"$kehillah_lib_subject_{f}$"
        plain_name = w.get("composer_name") or AUTHOR_NAMES.get(w.get("composer_char") or "", "")
        if w.get("composer_char") or writable_future(w):
            who = historical_or_written_credit(f) if writable_future(w) else historical_author_credit(w, linked=True)
            plain = historical_author_credit(w)
            composer = who
            composer_plain = who if writable_future(w) else plain
        elif needs_writing(w):
            composer = who = written_author_link(f)
            composer_plain = w["composer"] or plain_name
            plain = plain_name
        else:
            composer = composer_plain = w["composer"]
            who = plain = w["composer_name"]
        lines.append(f' kehillah_lib_composer_{f}:0 "{composer}"')
        lines.append(f' kehillah_lib_composer_plain_{f}:0 "{composer_plain}"')
        if w.get("composer_linked"):
            lines.append(f' kehillah_lib_composer_linked_{f}:0 "{w["composer_linked"]}"')
        if needs_writing(w) or writable_future(w):
            lines.append(f' kehillah_lib_year_text_{f}:0 "[GetPlayer.MakeScope.ScriptValue(\'kehillah_lib_year_{f}\')|0]"')
        elif w.get("year_text"):
            lines.append(f' kehillah_lib_year_text_{f}:0 "{w["year_text"]}"')
        else:
            lines.append(f' kehillah_lib_year_text_{f}:0 "{w["year"]}"')
        lines.append(f' kehillah_lib_summary_{f}:0 "Work of {subject}"')
        if w.get("canon"):
            who_line = f"{w['credit']} {{who}}."
        elif needs_writing(w) or writable_future(w):
            who_line = f"{w['credit']} {{who}}."
        else:
            who_line = f"{w['credit']} {{who}} around {w['year']}."
            plain = who
        blurb = lambda name: f"A work of {GAMEPLAY}{subject}#!. " + who_line.format(who=name)
        lines.append(f' kehillah_lib_blurb_{f}:0 "{blurb(who)}"')
        lines.append(f' kehillah_lib_blurb_plain_{f}:0 "{blurb(plain)}"')
    write(LOC, lines)


def write_prose_loc(order, works):
    lines = ["l_english:"]
    track = {"parshanut": "PARSHANUT", "talmudics": "TALMUDICS", "hashkafa": "HASHKAFA"}
    commentary_bases = {base for base in order if glossed_by(base, works)}
    for f in order:
        w = works[f]
        if authored(w):
            n = int(f.split("_")[-1])
            name = f"[GetPlayer.Custom('KehillahAuthoredTitle{n:02d}')]"
            lines += [
                f' kehillah_lib_name_{f}:0 "{name}"',
                f' kehillah_lib_subject_{f}:0 "[GetPlayer.Custom(\'KehillahAuthoredKind{n:02d}\')]"',
                f' kehillah_lib_desc_{f}:0 "A [GetPlayer.Custom(\'KehillahAuthoredKind{n:02d}\')|l], written in this campaign by {written_author_link(f)}."',
                f' kehillah_lib_detail_{f}:0 "$kehillah_lib_desc_{f}$ Its standing in each rite is earned: copies, readers, approbations, teaching and citations raise it, controversy can sink it."',
                f' kehillah_lib_tt_{f}:0 "#T $kehillah_lib_name_{f}$#!\\n#weak $kehillah_lib_subject_{f}$#!\\n\\n$kehillah_lib_detail_{f}$"',
                f' {study_tt_key(f, w)}:0 "You take up $kehillah_lib_name_{f}$ and read it closely."',
                f' kehillah_yeshiva_msg_work_{f}:0 "[kehillah_msg_talmid.GetTitledFirstName] has mastered $kehillah_lib_name_{f}$ at the yeshiva."',
            ]
            continue
        p = w.get("prose")
        if not p:
            continue
        t = track[w["genre"]]
        name = p["name"]
        description = p["desc"]
        detail = p["detail"]
        if w.get("commentary_on"):
            detail += f"\\n\\n#weak Commentary on {commentary_label(w)}#!"
        if writable_future(w) and w.get("writing_title"):
            name = f"[GetPlayer.Custom('KehillahFutureTitle_{f}')]"
            description = f"[GetPlayer.Custom('KehillahFutureDesc_{f}')]"
            detail = f"[GetPlayer.Custom('KehillahFutureDetail_{f}')]"
            if w.get("commentary_on"):
                detail += f"\\n\\n#weak Commentary on {commentary_label(w)}#!"
        commentary_index = f"\\n\\n$kehillah_lib_commentaries_{f}$" if f in commentary_bases else ""
        # 2026-12-22: a broad book says so. The Mishnah's and Halakhot Gedolot's hovers are in the hand-written panel file.
        broad = " · $kehillah_din_broad_word$" if is_broad(f, w) else ""
        lines += [
            f' kehillah_lib_name_{f}:0 "{name}"',
            f' kehillah_lib_subject_{f}:0 "$KEHILLAH_LIB_TRACK_{t}$"',
            f' kehillah_lib_desc_{f}:0 "{description}"',
            f' kehillah_lib_detail_{f}:0 "{detail}"',
            f' kehillah_lib_tt_{f}:0 "#T $kehillah_lib_name_{f}$#!\\n#weak $KEHILLAH_LIB_TRACK_{t}${broad}#!\\n\\n$kehillah_lib_detail_{f}${commentary_index}"',
            f' {study_tt_key(f, w)}:0 "{p["study"]}"',
            f' kehillah_yeshiva_msg_work_{f}:0 "[kehillah_msg_talmid.GetTitledFirstName] has mastered $kehillah_lib_name_{f}$ at the yeshiva."',
        ]
    write(PROSE_LOC, lines)


def write_commentary_index(order, works):
    """Show the commentaries currently in circulation on each base work hover."""
    # 2026-12-06: a corpus commentary is indexed under each volume it covers,
    # and the Mishnah lists the Talmud volumes (glossed_by).
    glosses = {base: set(glossed_by(base, works)) for base in order}
    targets = {base: [key for key in order if key in glosses[base]]
               for base in order if glosses[base]}
    custom = ["# Generated by scripts/kehillah_library_catalog.py."]
    loc = ["l_english:"]
    loc += [f' kehillah_lib_corpus_name_{c}:0 "{name}"' for c, name in CORPUS_NAMES.items()]
    emitted = set()  # a corpus commentary glosses many bases; define its item once
    for base, children in targets.items():
        custom += [f"KehillahCommentaryIndex_{base} = {{", "\ttype = character", "\ttext = {"]
        if len(children) == 1:
            custom.append(f"\t\ttrigger = {{ kehillah_lib_available_{children[0]}_trigger = yes }}")
        else:
            custom.append("\t\ttrigger = { OR = {")
            custom += [f"\t\t\tkehillah_lib_available_{child}_trigger = yes" for child in children]
            custom.append("\t\t} }")
        custom += [f"\t\tlocalization_key = kehillah_commentary_index_{base}_known", "\t}",
                   f"\ttext = {{ trigger = {{ always = no }} localization_key = kehillah_commentary_index_{base}_none fallback = yes }}", "}"]
        items = "".join(f"[GetPlayer.Custom('KehillahCommentaryItem_{child}')]" for child in children)
        loc += [f' kehillah_lib_commentaries_{base}:0 "[GetPlayer.Custom(\'KehillahCommentaryIndex_{base}\')]"',
                f' kehillah_commentary_index_{base}_known:0 "#T Known commentaries#!{items}"',
                f' kehillah_commentary_index_{base}_none:0 "#weak No commentary in circulation yet.#!"']
        for child in (c for c in children if c not in emitted):
            emitted.add(child)
            custom += [f"KehillahCommentaryItem_{child} = {{", "\ttype = character",
                       f"\ttext = {{ trigger = {{ kehillah_lib_available_{child}_trigger = yes }} localization_key = kehillah_commentary_item_{child}_known }}",
                       f"\ttext = {{ trigger = {{ always = no }} localization_key = kehillah_commentary_item_{child}_none fallback = yes }}", "}"]
            loc += [f' kehillah_commentary_item_{child}_known:0 "\\n$kehillah_lib_name_{child}$"',
                    f' kehillah_commentary_item_{child}_none:0 ""']
    write(COMMENTARY_CUSTOM_LOC, custom)
    write(COMMENTARY_LOC, loc)


def write_authored_custom_loc(order, works):
    out = HEADER + [
        "# Who wrote each landmark work, once it is written in play. Type character: any",
        "# character root works, since the triggers read global variables.",
    ]
    for f in order:
        w = works[f]
        if not writable_future(w):
            continue
        out += [f"KehillahLibraryAuthor_{f} = {{", "\ttype = character",
                f"\ttext = {{ trigger = {{ exists = global_var:kehillah_wk_{f}_author }} localization_key = kehillah_lib_credit_written_{f} }}"]
        if w.get("composer_char"):
            out.append(f"\ttext = {{ trigger = {{ {author_cache_condition(w)} }} localization_key = kehillah_lib_credit_historical_{f} }}")
        out += [f"\ttext = {{ fallback = yes localization_key = kehillah_lib_byline_plain_{f} }}", "}"]
    write(AUTHORED_CUSTOM_LOC, out)


# ---------------------------------------------------------------------------
# Acquisition (V48) and journey (V49), as before, now with availability
# ---------------------------------------------------------------------------

def write_acquisition_effects(order, works):
    out = HEADER + [
        "# Rebuilds the title-owned list shown by the Library's acquisition page.",
        "# A work is added only once it circulates in this campaign and only while",
        "# unowned. Missing Bavli orders are kept on a second, priority list so the",
        "# page and the AI put completing the Shas first (spec section 5.2).",
        "# Scope: the acquiring character; LIBRARY is the title to acquire for.",
        "",
        "kehillah_library_refresh_acquisition_candidates_effect = {",
        "\tkehillah_lib_resolve_own_library_effect = yes",
        "\tscope:kehillah_own_library_scope ?= {",
        "\t\tclear_variable_list = kehillah_library_acquisition_candidates",
        "\t\tclear_variable_list = kehillah_library_acquisition_priority",
    ]
    for f in order:
        w = works[f]
        if w["corpus"] == "tanakh":
            continue
        av = avail_lines(f, w, "\t\t\t\t")
        out += ["\t\tif = {", "\t\t\tlimit = {"] + av + [
            f"\t\t\t\tNOT = {{ {held(f)} }}",
            "\t\t\t}",
            f"\t\t\tadd_to_variable_list = {{ name = kehillah_library_acquisition_candidates target = flag:{f} }}",
        ]
        if w["corpus"] == "bavli":
            out += [f"\t\t\tadd_to_variable_list = {{ name = kehillah_library_acquisition_priority target = flag:{f} }}"]
        out.append("\t\t}")
    out += ["\t}", "}"]
    write(ACQUIRE_EFFECTS, out)


def ledger_order(order, works):
    """The Sefarim ledger lists works by date: historical works by year (catalog
    order breaks ties), then the books written in play, by slot."""
    fixed = [f for f in order if not authored(works[f])]
    fixed.sort(key=lambda f: (works[f]["year"], order.index(f)))
    return fixed + [f for f in order if authored(works[f])]


def known_lines(f, w, ind):
    """Extra ledger gate (scope: the player), currently none.

    Daniel's 2026-11-15 accessibility direction: every historical catalog
    work is visible and can use V48's distant-network acquisition route once
    it has entered circulation, even if no registered library holds it. The
    availability gate emitted by ``avail_lines`` still hides unwritten named
    works and unused authored slots. A future network/perk discovery system
    may replace this deliberately permissive interim rule.
    """
    return []


def rite_known_lines(f, w, ind):
    """Extra ledger gate for another rite's view, currently none.

    Keep the rites' Ledger views consistent with the player's permissive
    interim catalog rule in ``known_lines``. Reception is still displayed as
    that rite's own standing; this changes knowledge and acquisition access,
    not endorsement.
    """
    return []


def write_catalog_list_effects(order, works):
    """The Sefarim ledger (2026-11-08): every work the community knows of."""
    out = HEADER + [
        "# The Sefarim ledger (2026-11-08; it replaced the Library's All works page",
        "# the same day): rebuilds the player's kehillah_lib_catalog_works with every",
        "# work in circulation that the community knows of (known_lines in the",
        "# generator), by date, and counts them (var:kehillah_lib_catalog_count). A",
        "# GUI cannot read a global list, so the ledger reads this character list.",
        "# Scope: the player (scripted guis kehillah_lib_catalog_refresh and",
        "# kehillah_lib_ledger_open, common/scripted_guis/kehillah_library_catalog_page_gui.txt).",
        "",
        "kehillah_lib_refresh_catalog_list_effect = {",
        "\tkehillah_lib_refresh_own_library_effect = yes",
        "\tclear_variable_list = kehillah_lib_catalog_works",
        "\tset_variable = { name = kehillah_lib_catalog_count value = 0 }",
    ]
    def append_rows(sequence, known=known_lines):
        for f in sequence:
            add = [
                f"add_to_variable_list = {{ name = kehillah_lib_catalog_works target = flag:{f} }}",
                "change_variable = { name = kehillah_lib_catalog_count add = 1 }",
            ]
            cond = avail_lines(f, works[f], "\t\t\t") + known(f, works[f], "\t\t\t")
            if cond:
                out.extend(["\tif = {", "\t\tlimit = {"] + cond + ["\t\t}"] + [f"\t\t{a}" for a in add] + ["\t}"])
            else:
                out.extend(f"\t{a}" for a in add)

    append_rows(ledger_order(order, works))
    out += ["}", "", "# The same known-work rules, sorted by displayed catalog name.",
            "kehillah_lib_refresh_catalog_name_effect = {",
            "\tkehillah_lib_refresh_own_library_effect = yes",
            "\tclear_variable_list = kehillah_lib_catalog_works",
            "\tset_variable = { name = kehillah_lib_catalog_count value = 0 }"]
    # The historical display names live in the generated localization. Authored
    # slots receive names in play, so keep them after the fixed titles.
    names = {}
    for path in (LOC, PROSE_LOC):
        for flag, name in re.findall(r'^\s*kehillah_lib_name_(work_[a-z0-9_]+):0 "([^"]*)"', path.read_text(encoding="utf-8-sig"), re.M):
            names[flag] = name
    by_name = sorted(order, key=lambda f: (authored(works[f]), names.get(f, f).casefold()))
    append_rows(by_name)
    out += ["}"]
    # 2026-11-10: the same list as ANOTHER rite knows it (rite_known_lines), for
    # the ledger's rite selector. The ledger's dispatcher
    # (kehillah_ledger_rebuild_effect, common/scripted_effects/
    # kehillah_library_ledger_effects.txt) picks the pair to run.
    for name, sequence in (("list", ledger_order(order, works)), ("name", by_name)):
        out += ["",
                f"# Scope: the player. var:kehillah_ledger_rite = the rite to list for ({'by date' if name == 'list' else 'by name'}).",
                f"kehillah_lib_refresh_rite_catalog_{name}_effect = {{",
                "\tkehillah_lib_refresh_own_library_effect = yes",
                "\tclear_variable_list = kehillah_lib_catalog_works",
                "\tset_variable = { name = kehillah_lib_catalog_count value = 0 }",
                "\tvar:kehillah_ledger_rite ?= { save_scope_as = kehillah_ledger_view_rite }",
                "\tif = {",
                "\t\tlimit = { exists = scope:kehillah_ledger_view_rite }"]
        start = len(out)
        append_rows(sequence, rite_known_lines)
        out[start:] = ["\t" + line for line in out[start:]]
        out += ["\t}", "}"]
    write(CATALOG_LIST_EFFECTS, out)


# ---------------------------------------------------------------------------
# The shelf and the ledger (2026-11-08)
# ---------------------------------------------------------------------------

# Binding tier by the viewer's standing: (lowest standing, tier). Tier 1 is an
# Anathema, kept only to answer it; 7 the canon binding (2026-11-11, one scale).
SPINE_TIERS = [(1, 2), (3, 3), (5, 4), (7, 5), (8, 6), (9, 7)]
# Spine width in pixels by tier, as drawn by scripts/kehillah_generate_library_ui_assets.py.
# 2026-11-11: the spines are painted 1.25x larger; the shelf viewport has no
# scrollbar margin now (about 500 px inside the smaller, domicile host).
SPINE_WIDTH = {1: 18, 2: 12, 3: 18, 4: 22, 5: 28, 6: 32, 7: 38}
SPINE_GAP = 2
SHELF_ROW_WIDTH = 470
SPINE_VARIANTS = 4
# Works shown in a centrepiece instead of on the shelf: the Tanakh (the ark),
# the Bavli (the Shas case) and the Yerushalmi (its own set on the Talmud shelf).
CENTREPIECE_CORPORA = ("tanakh", "bavli", "yerushalmi")


def spine_variants(order, works):
    """A colour variant per work, cycling within its genre in catalog order, so
    neighbouring books on a shelf differ. Books written in play cycle by slot."""
    seen = {g: 0 for g in GENRES}
    out = {}
    for f in order:
        w = works[f]
        if authored(w):
            out[f] = int(f.split("_")[-1]) % SPINE_VARIANTS + 1
            continue
        out[f] = seen[w["genre"]] % SPINE_VARIANTS + 1
        seen[w["genre"]] += 1
    return out


def write_shelf_values(order, works):
    variants = spine_variants(order, works)
    out = HEADER + [
        "# The Beit Midrash shelf (2026-11-08). Every book has the same height; its",
        "# width and the quality of its binding follow its standing in the viewer's",
        "# rite, so a book that rises or falls is rebound on the next draw. Design:",
        "# docs/implementation/2026-11-08-library-shelf-and-ledger.md.",
        "",
        "# ---- binding tier (scope: the viewer) from kehillah_lib_standing_<flag>:",
        "# 1 Anathema, 2 a loose quire (Banned, Rejected), 3 limp vellum (Contested,",
        "# Obscure), 4 half-leather (Popular, Celebrated), 5 tooled leather (Esteemed),",
        "# 6 gilt leather (Authoritative), 7 the canon binding (Foundational and up).",
    ]
    for f in order:
        out += [f"kehillah_lib_spine_tier_{f} = {{", "\tvalue = 1"]
        # highest first so each branch is a plain lower bound
        branches = list(reversed(SPINE_TIERS))
        for i, (lo, tier) in enumerate(branches):
            kw = "if" if i == 0 else "else_if"
            out.append(f"\t{kw} = {{ limit = {{ kehillah_lib_standing_{f} >= {lo} }} value = {tier} }}")
        out.append("}")
    out += ["", "# ---- shelf width in pixels, gap included (scope: the viewer)."]
    for f in order:
        out += [f"kehillah_lib_spine_width_{f} = {{", f"\tvalue = {SPINE_WIDTH[1] + SPINE_GAP}"]
        for i, tier in enumerate(sorted(SPINE_WIDTH, reverse=True)[:-1]):
            kw = "if" if i == 0 else "else_if"
            out.append(f"\t{kw} = {{ limit = {{ kehillah_lib_spine_tier_{f} = {tier} }} value = {SPINE_WIDTH[tier] + SPINE_GAP} }}")
        out.append("}")
    out += ["", "# ---- frame in each kehillah_spine_t<tier>.dds strip (any scope): four",
            "# colours per genre, (genre - 1) * 4 + variant."]
    for f in order:
        w = works[f]
        if authored(w):
            out += [
                f"kehillah_lib_spine_frame_{f} = {{",
                f"\tvalue = kehillah_lib_genre_{f}",
                "\tsubtract = 1",
                f"\tmultiply = {SPINE_VARIANTS}",
                f"\tadd = {variants[f]}",
                "}",
            ]
        else:
            out.append(f"kehillah_lib_spine_frame_{f} = {(GENRES[w['genre']] - 1) * SPINE_VARIANTS + variants[f]}")
    out += ["", "# ---- stable work mark, independent of rite and binding tier."]
    for index, f in numbered(order):
        out.append(f"kehillah_lib_spine_mark_{f} = {index}")
    out += ["", "# ---- 1 when the scoped library title holds the work (scope: a library title).",
            "# A window asks this of the player's library even when there is none, every frame:",
            "# without exists = this each question is an entry in error.log (2026-12-27)."]
    for f in order:
        out += [f"kehillah_lib_held_{f} = {{", "\tvalue = 0", f"\tif = {{ limit = {{ exists = this {held(f)} }} value = 1 }}", "}"]
    out += [
        "",
        "# ---- shelf entries the scoped library holds, every genre (scope: a library",
        "# title). Each corpus volume counts on its own, as in the genre counts.",
        "kehillah_lib_shelf_count_value = {",
        "\tvalue = kehillah_lib_genre_1_held_count_value",
        "\tadd = kehillah_lib_genre_2_held_count_value",
        "\tadd = kehillah_lib_genre_3_held_count_value",
        "}",
    ]
    out += ["", "# ---- 1 when the scoped library has commissioned a copy of the work (scope:",
            "# a library title)."]
    for f in order:
        out += [
            f"kehillah_lib_sought_{f} = {{",
            "\tvalue = 0",
            f"\tif = {{ limit = {{ exists = this {held(f, '', 'kehillah_library_commission_work')} }} value = 1 }}",
            "}",
        ]
    write(SHELF_VALUES, out)


def write_shelf_effects(order, works):
    out = HEADER + [
        "# Lays out the Beit Midrash shelf (2026-11-08). The GUI cannot measure the",
        "# books it lists, so this fills each genre's shelves here: books in band order",
        "# (Foundational first), a new shelf when the next binding would overflow",
        f"# {SHELF_ROW_WIDTH} px. It also picks each genre's reading-stand book: the held work",
        "# of the highest standing in the viewer's rite. The stand is shown for",
        "# Machshavah, which has no foundational work, and for Talmudics when the viewer's",
        "# rite does not hold the Bavli canonical (a Karaite library).",
        "# Scope: the viewer; scope:library is the library shown. Results are variables",
        "# on the viewer: kehillah_lib_row_<flag> (shelf number, 0 when the book is",
        "# not on a shelf), kehillah_lib_rows_<genre> (shelves used),",
        "# kehillah_lib_stand_<genre> (the stand's work, when there is one) and, for each book",
        "# on a shelf, kehillah_lib_shown_tier_<flag> and kehillah_lib_shown_standing_<flag>.",
        "# Run by the scripted gui kehillah_lib_shelf_layout.",
        "",
        "kehillah_lib_shelf_layout_effect = {",
        "\tkehillah_lib_card_flags_effect = yes",
    ]
    for g in GENRES.values():
        out += [
            f"\tset_variable = {{ name = kehillah_lib_acc_{g} value = 0 }}",
            f"\tset_variable = {{ name = kehillah_lib_rowc_{g} value = 1 }}",
            f"\tset_variable = {{ name = kehillah_lib_best_{g} value = -1 }}",
            f"\tset_variable = {{ name = kehillah_lib_stand_{g} value = flag:none }}",
        ]
    shelf = [f for f in order if works[f]["corpus"] not in CENTREPIECE_CORPORA]
    # Every work's row is kept set (0 = not on a shelf), the centrepieces'
    # included, and an empty stand holds flag:none, so the GUI never reads an
    # unset variable.
    for f in order:
        out.append(f"\tset_variable = {{ name = kehillah_lib_row_{f} value = 0 }}")

    def per_genre(f, effect, genres=tuple(GENRES.values())):
        w = works[f]
        if authored(w):
            return [f"\tif = {{ limit = {{ kehillah_lib_genre_{f} = {g} }} {effect} = {{ G = {g} F = {f} }} }}"
                    for g in genres]
        if GENRES[w["genre"]] not in genres:
            return []
        return [f"\t{effect} = {{ G = {GENRES[w['genre']]} F = {f} }}"]

    # Machshavah always has a stand; Talmudics only where the viewer's rite does
    # not hold the Bavli canonical. Parshanut has the ark instead.
    out += ["", "\t# The reading stands."]
    for f in shelf:
        out += per_genre(f, "kehillah_lib_shelf_stand_try_effect", (3,))
    out += ["\tif = {", f"\t\tlimit = {{ kehillah_lib_standing_work_bavli_moed < {CANON['oral_torah']} }}"]
    for f in shelf:
        out += ["\t" + ln for ln in per_genre(f, "kehillah_lib_shelf_stand_try_effect", (2,))]
    out += ["\t}"]
    out += ["", "\t# The shelves, band by band."]
    for band in range(1, 6):
        for f in shelf:
            w = works[f]
            if RANKS[w["rank_name"]][0] != band:
                continue
            out += per_genre(f, "kehillah_lib_shelf_place_effect")
    out += [""]
    # Remove-then-set: only the GUI reads these, and reading them in a limit keeps
    # the engine's set-but-never-used lint quiet (as in kehillah_library_authors_effects).
    for g in GENRES.values():
        out += [
            f"\tif = {{ limit = {{ exists = var:kehillah_lib_rows_{g} }} remove_variable = kehillah_lib_rows_{g} }}",
            f"\tset_variable = {{ name = kehillah_lib_rows_{g} value = var:kehillah_lib_rowc_{g} }}",
            f"\tif = {{ limit = {{ var:kehillah_lib_acc_{g} = 0 }} set_variable = {{ name = kehillah_lib_rows_{g} value = 0 }} }}",
        ]
    out += ["}", ""]
    out += [
        "# Parameters G (genre) and F (work flag): the held work of the highest",
        "# standing so far takes the genre's reading stand.",
        "kehillah_lib_shelf_stand_try_effect = {",
        "\tif = {",
        "\t\tlimit = {",
        "\t\t\tscope:library ?= { is_target_in_variable_list = { name = kehillah_library_works target = flag:$F$ } }",
        "\t\t\tkehillah_lib_standing_$F$ > var:kehillah_lib_best_$G$",
        "\t\t}",
        "\t\tset_variable = { name = kehillah_lib_best_$G$ value = kehillah_lib_standing_$F$ }",
        "\t\tset_variable = { name = kehillah_lib_stand_$G$ value = flag:$F$ }",
        "\t}",
        "}",
        "",
        f"# Parameters G and F: put a held book on the next shelf with room ({SHELF_ROW_WIDTH} px).",
        "kehillah_lib_shelf_place_effect = {",
        "\tif = {",
        "\t\tlimit = {",
        "\t\t\tscope:library ?= { is_target_in_variable_list = { name = kehillah_library_works target = flag:$F$ } }",
        "\t\t\tNOT = { var:kehillah_lib_stand_$G$ ?= flag:$F$ }",
        "\t\t}",
        "\t\tchange_variable = { name = kehillah_lib_acc_$G$ add = kehillah_lib_spine_width_$F$ }",
        "\t\tif = {",
        f"\t\t\tlimit = {{ var:kehillah_lib_acc_$G$ > {SHELF_ROW_WIDTH} }}",
        "\t\t\tchange_variable = { name = kehillah_lib_rowc_$G$ add = 1 }",
        "\t\t\tset_variable = { name = kehillah_lib_acc_$G$ value = kehillah_lib_spine_width_$F$ }",
        "\t\t}",
        "\t\tset_variable = { name = kehillah_lib_row_$F$ value = var:kehillah_lib_rowc_$G$ }",
        # 2026-12-23: the spine's binding and standing, stored. The GUI read the script values
        # thirteen times a frame for every visible book, some 5,500 checks each.
        "\t\tif = { limit = { exists = var:kehillah_lib_shown_tier_$F$ } remove_variable = kehillah_lib_shown_tier_$F$ }",
        "\t\tset_variable = { name = kehillah_lib_shown_tier_$F$ value = kehillah_lib_spine_tier_$F$ }",
        "\t\tif = { limit = { exists = var:kehillah_lib_shown_standing_$F$ } remove_variable = kehillah_lib_shown_standing_$F$ }",
        "\t\tset_variable = { name = kehillah_lib_shown_standing_$F$ value = kehillah_lib_standing_$F$ }",
        "\t}",
        "}",
    ]
    # 2026-12-13 (library redesign): the one shared book card reads its work from its
    # Scope, as a list row gives it. Hosts that know the work only by name (the hover
    # card of a centrepiece, the panel, All details, the Ledger's pane) take it from
    # global var kehillah_wk_<work>_card, which holds flag:<work>. Set once, at the
    # first shelf layout or Ledger opening (an older save too); bump the version flag
    # when the list of works grows.
    out += ["", "# Scope: any. The book card's datacontext for every work (2026-12-13).",
            "kehillah_lib_card_flags_effect = {",
            "\tif = {",
            "\t\tlimit = { NOT = { has_global_variable = kehillah_lib_card_flags_1 } }",
            "\t\tset_global_variable = { name = kehillah_lib_card_flags_1 value = yes }"]
    out += [f"\t\tset_global_variable = {{ name = kehillah_wk_{f}_card value = flag:{f} }}" for f in order]
    out += ["\t}", "}"]
    write(SHELF_EFFECTS, out)


def short_byline(w):
    """The Author column: one short name. "an anonymous author" -> "Anonymous";
    "the Prophets" -> "The Prophets"; else the composer note."""
    if w.get("byline"):
        return w["byline"]
    n = w.get("composer_name")
    if n:
        if n.startswith(("an ", "a ")):
            return "Anonymous"
        return n[0].upper() + n[1:]
    return w["composer"]


# What a byline adds to a character's name. Never the father's: the game puts
# that in by itself ("Joshua ben Nun ben Nun" was seen, 2026-12-27).
BYLINE_PLACES = {
    "kehillah_sefer_author_eleazar_of_worms": " of Worms",
}


def author_byline_name(text):
    """Keep the linked personal name and nickname without titles in book bylines."""
    for who, place in BYLINE_PLACES.items():
        if f"GetScriptedCharacterByHistoryID('{who}')" in text and text.endswith("]"):
            text += place
    return text.replace('.GetShortUINameNoTooltip', '.GetFirstNameNoTooltip').replace(
        '.GetShortUIName', '.GetFirstNameNicknamed'
    )


def write_ledger_loc(order, works):
    """Per-work lines of the Sefarim ledger: place, language, author, tenets."""
    lines = ["l_english:"]
    for f in order:
        w = works[f]
        if authored(w):
            lines += [
                f' kehillah_lib_place_{f}:0 "$KEHILLAH_SEFARIM_PLACE_WRITTEN_IN_PLAY$"',
                # 2026-11-10: the language its author chose (Sefer languages).
                f' kehillah_lib_language_{f}:0 "[GetPlayer.Custom(\'KehillahAuthoredLang{int(f.split("_")[-1]):02d}\')]"',
                f' kehillah_lib_lang_vernacular_{f}:0 "[GetGlobalVariable(\'kehillah_wk_{f}_lang_culture\').Culture.GetName] vernacular"',
                f' kehillah_lib_byline_{f}:0 "{author_byline_name(written_author_link(f))}"',
                f' kehillah_lib_byline_plain_{f}:0 "$KEHILLAH_SEFARIM_AUTHOR_UNKNOWN$"',
                f' kehillah_lib_tenets_{f}:0 "[Select_CString( GetGlobalVariable(\'kehillah_wk_{f}_tenet\').IsSet, '
                f'Localize( Concatenate( \'kehillah_tenet_\', GetGlobalVariable(\'kehillah_wk_{f}_tenet\').GetFlagName ) ), Localize( \'KEHILLAH_SEFARIM_TENETS_NONE\' ) )]"',
                f' kehillah_lib_class_{f}:0 "{w["rank_name"]}"',
            ]
            continue
        if w.get("composer_char") or writable_future(w):
            plain = historical_author_credit(w)
            byline = historical_or_written_credit(f) if writable_future(w) else historical_author_credit(w, linked=True)
            if writable_future(w):
                lines.append(f' kehillah_lib_credit_written_{f}:0 "{author_byline_name(written_author_link(f))}"')
                if w.get("composer_char"):
                    lines.append(f' kehillah_lib_credit_historical_{f}:0 "{author_byline_name(historical_author_credit(w, linked=True))}"')
        elif needs_writing(w):
            byline = written_author_link(f)
            # 2026-11-11: the short, capitalised name (short_byline) for the Author column.
            plain = short_byline(w) if w.get("composer_name") else (AUTHOR_NAMES.get(w.get("composer_char") or "", "") or w["composer"])
        else:
            # 2026-11-11 (Daniel: author values simple and consistent): one short
            # name, never the full composer note (that stays on composer_plain_).
            byline = plain = short_byline(w)
        tenets = [f"$" + t + "_name$" for t in (w.get("argues_for") or [])]
        against = [f"#N $" + t + "_name$#!" for t in (w.get("argues_against") or [])]
        text = ", ".join(tenets)
        if against:
            text = (text + "; " if text else "") + "$KEHILLAH_SEFARIM_AGAINST$ " + ", ".join(against)
        lines += [
            f' kehillah_lib_place_{f}:0 "{w.get("place", "")}"',
            *([f' kehillah_lib_language_{f}:0 "[GetPlayer.Custom(\'KehillahNamedLang_{f}\')]"',
               f' kehillah_lib_language_catalog_{f}:0 "{w.get("language", "")}"',
               f' kehillah_lib_language_own_{f}:0 "[GetGlobalVariable(\'kehillah_wk_{f}_lang_culture\').Culture.GetLanguage.GetNameNoTooltip]"']
              if in_play(f, w) else [f' kehillah_lib_language_{f}:0 "{w.get("language", "")}"']),
            f' kehillah_lib_byline_{f}:0 "{author_byline_name(byline)}"',
            f' kehillah_lib_byline_plain_{f}:0 "{plain}"',
            f' kehillah_lib_tenets_{f}:0 "{text or "$KEHILLAH_SEFARIM_TENETS_NONE$"}"',
            f' kehillah_lib_class_{f}:0 "{w["rank_name"]}"',
        ]
    write(LEDGER_LOC, lines)


def write_named_languages(order, works):
    """2026-12-27: the language shown for a historical work: the one a player wrote it in, else
    the catalog's."""
    out = list(HEADER)
    for f in order:
        if not in_play(f, works[f]):
            continue
        g = f"global_var:kehillah_wk_{f}_lang"
        out += [f"KehillahNamedLang_{f} = {{", "\ttype = character",
                f"\ttext = {{ trigger = {{ {g} ?= flag:vernacular exists = {g}_culture }} localization_key = kehillah_lib_language_own_{f} }}",
                f"\ttext = {{ trigger = {{ {g} ?= flag:hebrew }} localization_key = language_israelite_name }}",
                f"\ttext = {{ trigger = {{ {g} ?= flag:aramaic }} localization_key = language_aramaic_name }}",
                f"\ttext = {{ localization_key = kehillah_lib_language_catalog_{f} }}", "}"]
    write(NAMED_LANGUAGES, out)


def work_language(f, w):
    lang = w.get("lang") or "hebrew"
    if lang not in READING_LANGUAGES:
        raise SystemExit(f"{f}: unknown lang {lang!r}; add it to READING_LANGUAGES")
    return lang


def in_play(f, w):
    """2026-12-27 (Daniel): a player who writes a historical work chooses its language, so the
    language of these works is read from global_var:kehillah_wk_<work>_lang when it is set
    (kehillah_writing.0013, kehillah_language_write_effect), else from the catalog."""
    return not authored(w) and f in CLAIMABLE


def nested(lines, ind="\t"):
    return [ind + line for line in lines]


def fluency_lines(lang, ind):
    """Fluency in one language, as vanilla has it: 1 knows it, 0 does not."""
    return [f"{ind}if = {{ limit = {{ knows_language = {READING_LANGUAGES[lang]} }} add = 1 }}"]


def tongue_lines(f, w):
    """2026-12-13 (Daniel: colour the language by whether you know it, and say in its hover
    how): kehillah_lib_tongue_<flag>, character scope, for display only. 3 his mother tongue
    (his culture's language), 2 a language he has learned, 1 a liturgical tongue of his faith
    he does not speak, 0 unknown to him. The mastery chance still reads kehillah_lib_fluency_."""
    def core(lang, ind):
        key = READING_LANGUAGES[lang]
        return [f"{ind}if = {{ limit = {{ culture ?= {{ has_cultural_pillar = {key} }} }} value = 3 }}",
                f"{ind}else_if = {{ limit = {{ knows_language = {key} }} value = 2 }}",
                f"{ind}else_if = {{ limit = {{ kehillah_liturgical_language_trigger = {{ LANG = {key} }} }} value = 1 }}"]

    def chosen():
        """In the language its author chose."""
        g = f"global_var:kehillah_wk_{f}"
        out = ["\tif = {", f"\t\tlimit = {{ {g}_lang ?= flag:vernacular }}",
                "\t\tif = {", f"\t\t\tlimit = {{ exists = {g}_lang_culture culture ?= {{ has_same_culture_language = {g}_lang_culture }} }}", "\t\t\tvalue = 3", "\t\t}",
                "\t\telse_if = {", f"\t\t\tlimit = {{ exists = {g}_lang_culture knows_language_of_culture = {g}_lang_culture }}", "\t\t\tvalue = 2", "\t\t}",
                "\t}", "\telse_if = {", f"\t\tlimit = {{ {g}_lang ?= flag:aramaic }}"]
        return out + core("aramaic", "\t\t") + ["\t}", "\telse = {"] + core("hebrew", "\t\t") + ["\t}"]
    out = [f"kehillah_lib_tongue_{f} = {{", "\tvalue = 0"]
    if in_play(f, w):
        out += ["\tif = {", f"\t\tlimit = {{ has_global_variable = kehillah_wk_{f}_lang }}"]
        out += nested(chosen()) + ["\t}", "\telse = {"] + core(work_language(f, w), "\t\t") + ["\t}"]
    elif authored(w):
        out += chosen()
    else:
        out += core(work_language(f, w), "\t")
    return out + ["}"]


def exposure_line(lang, ind):
    """A reading counts toward learning its language; the effect itself counts
    it only when that is the liturgical tongue of the reader's faith."""
    return [f"{ind}kehillah_language_exposure_effect = {{ LANG = {READING_LANGUAGES[lang]} }}"]


def language_term_lines(f, w, ind):
    """The language terms of the mastery chance, for a reader who does not
    know the book's language. A liturgical tongue of his faith costs
    kehillah_study_chance_liturgical_<language> (one term, shrinking with each
    book he masters in it; revision 5), which a yeshiva and a Dayyan who knows
    it each offset, never past zero (revision 6); any other language costs
    kehillah_study_chance_foreign."""
    T = '"KEHILLAH_LIB_CHANCE_TERM_FORMAT"'

    def lit_body(lang, i):
        key = READING_LANGUAGES[lang]
        return [
            f"{i}add = {{ value = kehillah_study_chance_liturgical_{key} desc = KEHILLAH_LIB_CHANCE_LITURGICAL format = {T} }}",
            f"{i}if = {{ limit = {{ kehillah_study_chance_yeshiva_{key} > 0 }} add = {{ value = kehillah_study_chance_yeshiva_{key} desc = KEHILLAH_LIB_CHANCE_YESHIVA format = {T} }} }}",
            f"{i}if = {{ limit = {{ kehillah_study_chance_dayyan_{key} > 0 }} add = {{ value = kehillah_study_chance_dayyan_{key} desc = KEHILLAH_LIB_CHANCE_DAYYAN format = {T} }} }}",
        ]

    def lit_cond(lang):
        return f"kehillah_liturgical_language_trigger = {{ LANG = {READING_LANGUAGES[lang]} }}"
    foreign = f"{ind}else = {{ add = {{ value = kehillah_study_chance_foreign desc = KEHILLAH_LIB_CHANCE_FOREIGN format = {T} }} }}"
    if authored(w):
        g = f"global_var:kehillah_wk_{f}"
        return ([f"{ind}if = {{", f"{ind}\tlimit = {{ {g}_lang ?= flag:aramaic {lit_cond('aramaic')} }}"]
                + lit_body("aramaic", ind + "\t")
                + [f"{ind}}}", f"{ind}else_if = {{",
                   f"{ind}\tlimit = {{ NOT = {{ {g}_lang ?= flag:aramaic }} NOT = {{ {g}_lang ?= flag:vernacular }} {lit_cond('hebrew')} }}"]
                + lit_body("hebrew", ind + "\t") + [f"{ind}}}", foreign])
    lang = work_language(f, w)
    if in_play(f, w):
        # The catalog's language, unless the player who wrote it chose another.
        g = f"global_var:kehillah_wk_{f}"

        def written_in(key):
            if key == lang:
                return f"OR = {{ NOT = {{ has_global_variable = kehillah_wk_{f}_lang }} {g}_lang ?= flag:{key} }}"
            return f"{g}_lang ?= flag:{key}"
        out = []
        for n, key in enumerate(dict.fromkeys([lang, "hebrew", "aramaic"])):
            out += [f"{ind}{'else_if' if n else 'if'} = {{", f"{ind}\tlimit = {{ {written_in(key)} {lit_cond(key)} }}",
                    *lit_body(key, ind + "\t"), f"{ind}}}"]
        return out + [foreign]
    return ([f"{ind}if = {{", f"{ind}\tlimit = {{ {lit_cond(lang)} }}"] + lit_body(lang, ind + "\t")
            + [f"{ind}}}", foreign])


def per_language_value_lines():
    """For each language a sefer can be written in (character scope, the
    reader): the liturgical penalty after the books he has mastered in it, and
    the yeshiva's and the Dayyan's offsets, each capped by what is left of it."""
    out = ["", "# Per language (revision 6): the liturgical penalty, and the yeshiva's and",
           "# Dayyan's offsets, which never take it past zero."]
    for key in READING_LANGUAGES.values():
        out += [
            f"kehillah_study_chance_liturgical_{key} = {{",
            "	value = kehillah_study_chance_liturgical",
            "	if = {",
            f"		limit = {{ has_variable = kehillah_lang_exposure_{key} }}",
            f"		add = {{ value = var:kehillah_lang_exposure_{key} multiply = kehillah_study_chance_liturgical_step }}",
            "	}",
            "	max = 0",
            "}",
            f"kehillah_study_chance_liturgical_gap_{key} = {{",
            f"	value = kehillah_study_chance_liturgical_{key}",
            "	multiply = -1",
            "}",
            f"kehillah_study_chance_yeshiva_{key} = {{",
            "	value = 0",
            "	if = { limit = { kehillah_language_yeshiva_help_trigger = yes } add = kehillah_study_chance_yeshiva_help }",
            f"	max = kehillah_study_chance_liturgical_gap_{key}",
            "}",
            f"kehillah_study_chance_dayyan_room_{key} = {{",
            f"	value = kehillah_study_chance_liturgical_gap_{key}",
            f"	subtract = kehillah_study_chance_yeshiva_{key}",
            "}",
            f"kehillah_study_chance_dayyan_{key} = {{",
            "	value = 0",
            f"	if = {{ limit = {{ kehillah_language_dayyan_help_trigger = {{ LANG = {key} }} }} add = kehillah_study_chance_dayyan_help }}",
            f"	max = kehillah_study_chance_dayyan_room_{key}",
            "}",
        ]
    return out


TRACKS = ("parshanut", "talmudics", "hashkafa")


def depth_lines(track, ind):
    """Depth in the book's field: the Rabbi trait's track, or for a Karaite
    (no clergy) his Scholar experience."""
    t = track
    return [
        f"{ind}if = {{",
        f"{ind}\tlimit = {{ has_trait = kehillah_rabbi_trait has_trait_xp = {{ trait = kehillah_rabbi_trait track = {t} value >= 100 }} }}",
        f"{ind}\tadd = {{ value = kehillah_study_chance_depth_deep desc = KEHILLAH_LIB_CHANCE_DEPTH_{t.upper()} format = \"KEHILLAH_LIB_CHANCE_TERM_FORMAT\" }}",
        f"{ind}}}",
        f"{ind}else_if = {{",
        f"{ind}\tlimit = {{ has_trait = kehillah_rabbi_trait has_trait_xp = {{ trait = kehillah_rabbi_trait track = {t} value >= 50 }} }}",
        f"{ind}\tadd = {{ value = kehillah_study_chance_depth_some desc = KEHILLAH_LIB_CHANCE_DEPTH_{t.upper()} format = \"KEHILLAH_LIB_CHANCE_TERM_FORMAT\" }}",
        f"{ind}}}",
    ]


# 2026-12-14 study rework (B3, C): the forms that offer a trait -- mysticism (Mystic),
# poetry (Poet), science (Physician) -- are demanding Reads.
# 2026-12-14 study rework, stage 3: the demanding forms (C), from the catalog's `form`.
from kehillah_book_forms import FORMS as _FORMS
DEMANDING = {key for key, form in _FORMS.items() if form in ("mysticism", "poetry", "science")}
assert len(DEMANDING) == 14, sorted(DEMANDING)  # 2026-12-18: 10 + Enoch, Kallir, Hakhmoni, Sha'arei Orah


def base_lines(reading, base):
    """2026-12-22 (Daniel): a first reading of a core text starts higher than a step of
    interpretation, and says so in the base chance, not in a row of its own."""
    return [f"\tif = {{ limit = {{ {reading}_course = -1 }} add = {{ value = {base}_first desc = KEHILLAH_LIB_CHANCE_BASE }} }}",
            f"\telse = {{ add = {{ value = {base} desc = KEHILLAH_LIB_CHANCE_BASE }} }}"]


def favour_factors(reading, profile):
    """2026-12-14 study rework, stage 1 (reading-traditions R2, R6): on a core text, a tenet that
    favours the course's reading (the rite's or the reader's own) gives the larger bonus; a reading
    the rite holds without one gives the slight bonus."""
    out = []
    for method in profile:
        n = METHODS[method][0]
        out += [(f"{reading}_course = {n} kehillah_reading_favoured_{method}_trigger = yes",
                 "kehillah_reading_favoured_bonus", f"kehillah_reading_favoured_{method}_label"),
                (f"{reading}_course = {n} NOT = {{ kehillah_reading_favoured_{method}_trigger = yes }} kehillah_reading_rite_state_{method} >= 2",
                 "kehillah_reading_held_bonus", "kehillah_reading_held_label")]
    return out


def same_method_reread_limit(work, profile):
    """Keep familiarity for an ordinary reread, excluding courses that can add a depth pip."""
    reading = f"kehillah_reading_{work}"
    read = held(work, "", "kehillah_mastered_works")
    branches = []
    for method in profile:
        advancing = f"{reading}_core_trigger = yes {read} {reading}_{method}_depth < {reading}_max_depth"
        branches.append(
            f"AND = {{ {reading}_course = {METHODS[method][0]} {known(work, method)} "
            f"NAND = {{ {advancing} }} }}"
        )
    return branches[0] if len(branches) == 1 else "OR = { " + " ".join(branches) + " }"


def talmud_chance_lines(f, w, profile):
    """Render the same factor list as raw preparation and as visible chance contributions."""
    reading = f"kehillah_reading_{f}"
    if w.get("corpus") == "tanakh":
        return scripture_chance_lines(f, w, profile)
    iyyun, pesak, aggadah = (METHODS[method][0] for method in ("iyyun", "pesak", "aggadah"))
    factors = [
        ("", "kehillah_study_chance_learning_term", "KEHILLAH_LIB_CHANCE_LEARNING"),
        # 2026-12-22 (Daniel): the study tradition and Scholarly Study are one row, explained on hover.
        (f"{tradition_points('law')} > 0", tradition_points("law"), f"KEHILLAH_STUDY_TRADITION_ROW_{f}"),
        (f"{reading}_course = {iyyun}", "4", "kehillah_reading_name_iyyun"),
        (f"{reading}_course = {iyyun} has_trait_xp = {{ trait = kehillah_rabbi_trait track = talmudics value >= 30 }}", "6", "KEHILLAH_LIB_CHANCE_DEPTH_TALMUDICS"),
        # 2026-12-14: Religious Law's bonus to Pesak is now the generic favoured line (favour_factors).
        *favour_factors(reading, profile),
        (f"{reading}_course = {pesak} kehillah_deed_ruling_count_value >= 2", "5", "kehillah_reading_ruling_experience"),
        (f"{reading}_course = {aggadah}", "-3", "kehillah_reading_name_aggadah"),
        (f"{reading}_course = {aggadah} has_trait_xp = {{ trait = kehillah_rabbi_trait track = parshanut value >= 30 }}", "9", "KEHILLAH_LIB_CHANCE_DEPTH_PARSHANUT"),
        (f"kehillah_lib_tenet_fit_{f} = 1", "kehillah_study_chance_tenet_fit", "KEHILLAH_LIB_CHANCE_TENET_FOR"),
        (f"kehillah_lib_standing_{f} >= 8", "kehillah_study_chance_standing_high", f"KEHILLAH_STANDING_ROW_{f}"),
        (f"kehillah_lib_standing_{f} >= 6 kehillah_lib_standing_{f} < 8", "kehillah_study_chance_standing_mid", f"KEHILLAH_STANDING_ROW_{f}"),
        (f"kehillah_lib_standing_{f} = 5", "kehillah_study_chance_standing_low", f"KEHILLAH_STANDING_ROW_{f}"),
        ("has_trait = diligent", "kehillah_study_chance_trait", "trait_diligent"),
        ("has_trait = lifestyle_scholar", "kehillah_study_chance_trait", "trait_lifestyle_scholar"),
        ("has_trait = theologian", "kehillah_study_chance_trait_minor", "trait_theologian"),
        (same_method_reread_limit(f, profile), "kehillah_study_chance_reread", "KEHILLAH_LIB_CHANCE_REREAD"),
        (f"has_variable = kehillah_study_torah_mastery_bonus var:kehillah_study_current_work ?= flag:{f} NOT = {{ has_variable = kehillah_reading_visit_library }}", "kehillah_reading_course_insight", "kehillah_reading_course_insight_label"),
    ]
    raw = [f"{reading}_preparation = {{", "\tvalue = 0"]
    chance = [f"kehillah_lib_mastery_chance_{f} = {{", *base_lines(reading, "kehillah_reading_base_talmud")]
    for condition, amount, label in factors:
        actual = f'add = {{ value = {{ value = {amount} multiply = {reading}_preparation_scalar }} desc = {label} format = "KEHILLAH_LIB_CHANCE_TERM_FORMAT" }}'
        raw.append(f"\tif = {{ limit = {{ {condition} }} add = {amount} }}" if condition else f"\tadd = {amount}")
        chance.append(f"\tif = {{ limit = {{ {condition} }} {actual} }}" if condition else f"\t{actual}")
    chance += ["\tif = {", f"\t\tlimit = {{ kehillah_lib_fluency_{f} = 0 }}"] + language_term_lines(f, w, "\t\t")
    chance += ["\t}",
               f"\tif = {{ limit = {{ kehillah_lib_tenet_fit_{f} = -1 }} subtract = {{ value = kehillah_study_chance_tenet_fit desc = KEHILLAH_LIB_CHANCE_TENET_AGAINST }} }}",
               f"\tif = {{ limit = {{ kehillah_lib_standing_{f} < 3 }} subtract = {{ value = kehillah_study_chance_standing_rejected desc = KEHILLAH_STANDING_ROW_{f} }} }}",
               f"\telse_if = {{ limit = {{ kehillah_lib_standing_{f} < 5 }} subtract = {{ value = kehillah_study_chance_standing_obscure desc = KEHILLAH_STANDING_ROW_{f} }} }}",
               "\tif = { limit = { has_trait = lazy } subtract = { value = kehillah_study_chance_trait desc = trait_lazy } }"]
    chance += core_lines(f, profile)
    chance += ["\tmin = kehillah_study_chance_min", "\tmax = kehillah_study_chance_max", "}"]
    return raw + ["}"] + chance


def scripture_chance_lines(f, w, profile):
    """2026-12-10 (docs/spec/2026-12-10-reading-traditions.md): Tanakh study uses
    the Talmud's preparation ceiling. Each reading's own affinity is one row."""
    reading = f"kehillah_reading_{f}"
    factors = [
        ("", "kehillah_study_chance_learning_term", "KEHILLAH_LIB_CHANCE_LEARNING"),
        (f"{tradition_points('scripture')} > 0", tradition_points("scripture"), f"KEHILLAH_STUDY_TRADITION_ROW_{f}"),
        ("", "kehillah_literal_reading_bonus_value", "KEHILLAH_LIB_CHANCE_LITERAL_STUDY"),
        *[(f"{reading}_course = {METHODS[method][0]}", f"kehillah_reading_affinity_{method}", f"kehillah_reading_name_{method}") for method in profile],
        *favour_factors(reading, profile),
        ("has_trait = diligent", "kehillah_study_chance_trait", "trait_diligent"),
        ("has_trait = lifestyle_scholar", "kehillah_study_chance_trait", "trait_lifestyle_scholar"),
        ("has_trait = theologian", "kehillah_study_chance_trait_minor", "trait_theologian"),
        (same_method_reread_limit(f, profile), "kehillah_study_chance_reread", "KEHILLAH_LIB_CHANCE_REREAD"),
        (f"has_variable = kehillah_study_torah_mastery_bonus var:kehillah_study_current_work ?= flag:{f} NOT = {{ has_variable = kehillah_reading_visit_library }}", "kehillah_reading_course_insight", "kehillah_reading_course_insight_label"),
    ]
    raw = [f"{reading}_preparation = {{", "\tvalue = 0"]
    chance = [f"kehillah_lib_mastery_chance_{f} = {{", *base_lines(reading, "kehillah_reading_base_specialized")]
    for condition, amount, label in factors:
        actual = f'add = {{ value = {{ value = {amount} multiply = {reading}_preparation_scalar }} desc = {label} format = "KEHILLAH_LIB_CHANCE_TERM_FORMAT" }}'
        raw.append(f"\tif = {{ limit = {{ {condition} }} add = {amount} }}" if condition else f"\tadd = {amount}")
        chance.append(f"\tif = {{ limit = {{ {condition} }} {actual} }}" if condition else f"\t{actual}")
    chance += ["\tif = {", f"\t\tlimit = {{ kehillah_lib_fluency_{f} = 0 }}"] + language_term_lines(f, w, "\t\t")
    chance += ["\t}", "\tif = { limit = { has_trait = lazy } subtract = { value = kehillah_study_chance_trait desc = trait_lazy } }"]
    chance += core_lines(f, profile)
    chance += ["\tmin = kehillah_study_chance_min", "\tmax = kehillah_study_chance_max", "}"]
    return raw + ["}"] + chance


def mastery_chance_lines(f, w, works, profile=None):
    """2026-11-10 (Daniel): Learning makes a book much harder or easier, but
    any book can be tried. kehillah_lib_mastery_chance_<flag> (reader scope)
    is the chance a reading ends in mastery, as a breakdown whose terms the
    book detail and the Learn Torah picker show."""
    T = '"KEHILLAH_LIB_CHANCE_TERM_FORMAT"'
    # 2026-12-14 study rework: the Mishnah is a core text too (is_core).
    talmud = bool(profile) and is_core(f)
    base = "kehillah_study_chance_base"
    # 2026-12-10: a work with a second reading keeps the ordinary model and its commentaries.
    if profile and is_core(f):
        base = "kehillah_reading_base_specialized"

    out = [f"kehillah_lib_tenet_fit_{f} = {{", "\tvalue = 0"]
    if authored(w):
        out.append(f"\tif = {{ limit = {{ exists = {own_tenet(f)} has_personal_tenet = {own_tenet(f)} }} value = 1 }}")
    for t in w.get("argues_for", []):
        out += [f"\tif = {{ limit = {{ has_personal_tenet = {t} }} value = 1 }}"]
    for t in w.get("argues_against", []):
        out += [f"\tif = {{ limit = {{ has_personal_tenet = {t} }} value = -1 }}"]
    if talmud:
        return out + ["}"] + talmud_chance_lines(f, w, profile)
    out += ["}", f"kehillah_lib_mastery_chance_{f} = {{",
            *(base_lines(f"kehillah_reading_{f}", base) if profile else [f"\tadd = {{ value = {base} desc = KEHILLAH_LIB_CHANCE_BASE }}"]),
            f"\tadd = {{ value = kehillah_study_chance_learning_term desc = KEHILLAH_LIB_CHANCE_LEARNING format = {T} }}",
            "\tif = {",
            f"\t\tlimit = {{ kehillah_lib_fluency_{f} = 0 }}"]
    out += language_term_lines(f, w, "\t\t")
    out += ["\t}"]
    if profile:
        out += method_terms(f, profile)
    # 2026-12-14 study rework: every book but the sacred texts keeps the commentaries on it.
    if not profile or not is_core(f):
        out += study_commentary_terms(f, works)
    if authored(w):
        for n, t in enumerate(TRACKS, start=1):
            out += [f"\t{'if' if n == 1 else 'else_if'} = {{", f"\t\tlimit = {{ global_var:kehillah_wk_{f}_genre ?= {n} }}"]
            out += depth_lines(t, "\t\t")
            out += ["\t}"]
    else:
        out += depth_lines(w["genre"], "\t")
    out += [
        "\tif = {",
        "\t\tlimit = { NOT = { has_trait = kehillah_rabbi_trait } kehillah_is_karaite_character_trigger = yes has_trait_xp = { trait = lifestyle_scholar value >= 50 } }",
        f"\t\tadd = {{ value = kehillah_study_chance_depth_some desc = KEHILLAH_LIB_CHANCE_DEPTH_KARAITE format = {T} }}",
        "\t}",
    ]
    # 2026-12-22 (Daniel): the study tradition and Scholarly Study are one row, explained on hover.
    # Rabbinic learning counts on law, Scripture for those outside it, and Torah study on the rest.
    kinds = ([("kehillah_lib_genre_%s = 2 " % f, "law"), ("kehillah_lib_genre_%s = 1 " % f, "scripture"), ("", "torah")] if authored(w)
             else [("", {"talmudics": "law", "parshanut": "scripture"}.get(w["genre"], "torah"))])
    for n, (genre, kind) in enumerate(kinds):
        row = (f"if = {{ limit = {{ {tradition_points(kind)} > 0 }} "
               f"add = {{ value = {tradition_points(kind)} desc = KEHILLAH_STUDY_TRADITION_ROW_{kind} format = {T} }} }}")
        # A book of a named kind keeps its branch, so a later one never claims it.
        out += [f"\t{'else_if' if n else 'if'} = {{ limit = {{ {genre}}} {row} }}" if genre else
                f"\telse = {{ {row} }}" if n else f"\t{row}"]
    genre_scripture = f"kehillah_lib_genre_{f} = 1 " if authored(w) else "" if w["genre"] == "parshanut" else "always = no "
    out += [
        "\tif = {",
        f"\t\tlimit = {{ {genre_scripture} }}",
        f"\t\tadd = {{ value = kehillah_literal_reading_bonus_value desc = KEHILLAH_LIB_CHANCE_LITERAL_STUDY format = {T} }}",
        "\t}",
    ]

    # A vanilla rationalist tenet and our Jewish-flavored equivalent both
    # encourage reading speculative theology. The authored slots use their
    # chosen genre at runtime. This belongs in the book's actual chance so
    # the study scheme, ledger and mastery roll continue to agree.
    if authored(w) or w["genre"] == "hashkafa":
        genre = "global_var:kehillah_wk_%s_genre ?= 3 " % f if authored(w) else ""
        out += [
            "\tif = {",
            f"\t\tlimit = {{ {genre}OR = {{ rite ?= {{ rite_has_tenet = tenet_kehillah_hokhmah }} rite ?= {{ rite_has_tenet = tenet_alexandrian_catechism }} has_personal_tenet = tenet_kehillah_hokhmah has_personal_tenet = tenet_alexandrian_catechism }} }}",
            f"\t\tadd = {{ value = kehillah_reasoned_reading_bonus_value desc = KEHILLAH_LIB_CHANCE_RATIONAL_THEOLOGY format = {T} }}",
            "\t}",
        ]
    out += [
        "\tif = {",
        f"\t\tlimit = {{ kehillah_lib_tenet_fit_{f} = 1 }}",
        f"\t\tadd = {{ value = kehillah_study_chance_tenet_fit desc = KEHILLAH_LIB_CHANCE_TENET_FOR format = {T} }}",
        "\t}",
        "\telse_if = {",
        f"\t\tlimit = {{ kehillah_lib_tenet_fit_{f} = -1 }}",
        f"\t\tsubtract = {{ value = kehillah_study_chance_tenet_fit desc = KEHILLAH_LIB_CHANCE_TENET_AGAINST format = {T} }}",
        "\t}",
        # 2026-11-24 (Daniel): the book's standing in the reader's rite eases or
        # hardens the reading -- a well-established text has its commentaries and
        # teachers, an obscure or contested one does not. Scale: 0 Anathema ..
        # 4 Obscure, 5 Popular .. 8 Authoritative, 9+ Foundational and canon.
        # 2026-12-14 study rework (B3): one rung per band, Popular and Celebrated 0.
        "\tif = {",
        f"\t\tlimit = {{ kehillah_lib_standing_{f} >= 8 }}",
        f"\t\tadd = {{ value = kehillah_read_standing_authoritative desc = KEHILLAH_STANDING_ROW_{f} format = {T} }}",
        "\t}",
        "\telse_if = {",
        f"\t\tlimit = {{ kehillah_lib_standing_{f} = 7 }}",
        f"\t\tadd = {{ value = kehillah_read_standing_esteemed desc = KEHILLAH_STANDING_ROW_{f} format = {T} }}",
        "\t}",
        "\telse_if = {",
        f"\t\tlimit = {{ kehillah_lib_standing_{f} = 4 }}",
        f"\t\tsubtract = {{ value = kehillah_read_standing_obscure desc = KEHILLAH_STANDING_ROW_{f} format = {T} }}",
        "\t}",
        "\telse_if = {",
        f"\t\tlimit = {{ kehillah_lib_standing_{f} >= 2 kehillah_lib_standing_{f} <= 3 }}",
        f"\t\tsubtract = {{ value = kehillah_read_standing_contested desc = KEHILLAH_STANDING_ROW_{f} format = {T} }}",
        "\t}",
        "\telse_if = {",
        f"\t\tlimit = {{ kehillah_lib_standing_{f} <= 1 }}",
        f"\t\tsubtract = {{ value = kehillah_read_standing_banned desc = KEHILLAH_STANDING_ROW_{f} format = {T} }}",
        "\t}",
        # 2026-12-14 study rework (C, D7): a grammar of Hebrew read helps every Hebrew book.
        *([f"\tif = {{ limit = {{ OR = {{ is_target_in_variable_list = {{ name = kehillah_mastered_works target = flag:work_radak_shorashim }} "
           f"is_target_in_variable_list = {{ name = kehillah_mastered_works target = flag:work_agron_david_al_fasi }} }} }} "
           f"add = {{ value = kehillah_book_grammar_bonus desc = KEHILLAH_READ_GRAMMAR format = {T} }} }}"]
          if not authored(w) and work_language(f, w) == "hebrew" and f not in ("work_radak_shorashim", "work_agron_david_al_fasi") else []),
        # 2026-12-14 study rework (B3): a book that offers a trait is a demanding Read.
        *([f"\tsubtract = {{ value = kehillah_read_demanding desc = KEHILLAH_READ_DEMANDING format = {T} }}"] if f in DEMANDING else []),
        f"\tif = {{ limit = {{ has_trait = diligent }} add = {{ value = kehillah_study_chance_trait desc = trait_diligent format = {T} }} }}",
        f"\tif = {{ limit = {{ has_trait = lazy }} subtract = {{ value = kehillah_study_chance_trait desc = trait_lazy format = {T} }} }}",
        f"\tif = {{ limit = {{ has_trait = lifestyle_scholar }} add = {{ value = kehillah_study_chance_trait desc = trait_lifestyle_scholar format = {T} }} }}",
        f"\tif = {{ limit = {{ has_trait = theologian }} add = {{ value = kehillah_study_chance_trait_minor desc = trait_theologian format = {T} }} }}",
    ]
    if profile:
        same_method = same_method_reread_limit(f, profile)
        out += [f"\tif = {{ limit = {{ {same_method} }} add = {{ value = kehillah_study_chance_reread desc = KEHILLAH_LIB_CHANCE_REREAD format = {T} }} }}",
                f"\tif = {{ limit = {{ has_variable = kehillah_study_torah_mastery_bonus var:kehillah_study_current_work ?= flag:{f} NOT = {{ has_variable = kehillah_reading_visit_library }} }} add = {{ value = kehillah_reading_course_insight desc = kehillah_reading_course_insight_label format = {T} }} }}"]
        out += core_lines(f, profile)
        out += ["\tmax = kehillah_study_chance_max"]
    else:
        out += ["\tif = {",
                f"\t\tlimit = {{ {held(f, '', 'kehillah_mastered_works')} }}",
                f"\t\tadd = {{ value = kehillah_study_chance_reread desc = KEHILLAH_LIB_CHANCE_REREAD format = {T} }}",
                "\t}",
                "\tif = {",
                "\t\tlimit = { has_variable = kehillah_study_torah_mastery_bonus }",
                f"\t\tadd = {{ value = 100 desc = KEHILLAH_LIB_CHANCE_GUIDED format = {T} }}",
                "\t\tmax = 100",
                "\t}", "\telse = { max = kehillah_study_chance_max }"]
    out += ["\tmin = kehillah_study_chance_min", "}"]
    return out


def write_language_files(order, works):
    """2026-11-10: knowing a book's language makes it easier to master.

    One language per work (`lang`). A book written in play takes the language
    its author chose (global_var:kehillah_wk_<slot>_lang: flag:aramaic,
    flag:vernacular with _lang_culture, otherwise Hebrew).
    kehillah_lib_fluency_<flag> (character scope): 1 knows its language, 0
    does not (vanilla's knows_language; no in-between).
    kehillah_lib_learning_needed_<flag> (character scope): the Learning the
    shared study effect asks for a mastery, as a breakdown the book detail's
    tooltip shows. kehillah_lib_read_languages_<flag>_effect: a reading in
    its language counts toward learning it, when that is the liturgical
    tongue of the reader's faith."""
    vals = HEADER + [
        "# 2026-11-10 (docs/spec/2026-11-10-sefer-languages.md). Character scope: the reader.",
        "# Tunables in common/script_values/kehillah_language_values.txt.",
    ]
    effs = HEADER + [
        "# 2026-11-10 (docs/spec/2026-11-10-sefer-languages.md). Character scope: the reader,",
        "# after a reading of the work, from kehillah_study_specific_work_effect.",
    ]
    vals += per_language_value_lines()
    profiles = profiles_for(works, commentary_targets)
    for f in order:
        w = works[f]
        vals += [f"kehillah_lib_fluency_{f} = {{", "	value = 0"]
        effs += [f"kehillah_lib_read_languages_{f}_effect = {{"]
        if in_play(f, w):
            g = f"global_var:kehillah_wk_{f}"
            lang = work_language(f, w)
            vals += ["	if = {", f"		limit = {{ {g}_lang ?= flag:vernacular }}",
                     f"		if = {{ limit = {{ exists = {g}_lang_culture knows_language_of_culture = {g}_lang_culture }} add = 1 }}", "	}"]
            effs += ["	if = {", f"		limit = {{ {g}_lang ?= flag:vernacular }}", "	}"]
            for other in ("hebrew", "aramaic"):
                if other != lang:
                    vals += ["	else_if = {", f"		limit = {{ {g}_lang ?= flag:{other} }}", *fluency_lines(other, "		"), "	}"]
                    effs += ["	else_if = {", f"		limit = {{ {g}_lang ?= flag:{other} }}", *exposure_line(other, "		"), "	}"]
            vals += ["	else = {", *fluency_lines(lang, "		"), "	}"]
            effs += ["	else = {", *exposure_line(lang, "		"), "	}"]
        elif authored(w):
            g = f"global_var:kehillah_wk_{f}"
            vals += [f"	if = {{",
                     f"		limit = {{ {g}_lang ?= flag:vernacular }}",
                     f"		if = {{",
                     f"			limit = {{",
                     f"				exists = {g}_lang_culture",
                     f"				knows_language_of_culture = {g}_lang_culture",
                     f"			}}",
                     f"			add = 1",
                     f"		}}",
                     f"	}}",
                     f"	else_if = {{",
                     f"		limit = {{ {g}_lang ?= flag:aramaic }}"]
            vals += fluency_lines("aramaic", "		")
            vals += ["	}", "	else = {"] + fluency_lines("hebrew", "		") + ["	}"]
            effs += [f"	if = {{",
                     f"		limit = {{ {g}_lang ?= flag:aramaic }}"]
            effs += exposure_line("aramaic", "		")
            effs += ["	}",
                     "	else_if = {",
                     f"		limit = {{ NOT = {{ {g}_lang ?= flag:vernacular }} }}"]
            effs += exposure_line("hebrew", "		")
            effs += ["	}"]
        else:
            lang = work_language(f, w)
            vals += fluency_lines(lang, "	")
            effs += exposure_line(lang, "	")
        vals += ["}"]
        vals += tongue_lines(f, w)
        # 2026-12-13: the chance as four groups for the Study tooltip (kehillah_chance_groups.py).
        vals += regroup(mastery_chance_lines(f, w, works, profiles.get(f)), f)
        if not (profiles.get(f) and is_core(f)):
            vals += [f"kehillah_lib_preparation_ceiling_{f} = 0", f"kehillah_lib_preparation_aid_{f} = 0"]
        effs += ["}"]
    vals += ["", "# Character scope. Book-only subtotal for the current selection.",
             "kehillah_lib_study_scheme_chance = {", "\tvalue = 0"]
    for i, f in numbered(order):
        vals += [f"\tif = {{ limit = {{ var:kehillah_study_current_work_id ?= {i} }} add = kehillah_lib_mastery_chance_{f} }}"]
    vals += ["}", "", "kehillah_study_book_chance_limit_adjustment = {",
             "\tvalue = kehillah_lib_study_scheme_chance"]
    for i, f in numbered(order):
        groups = " ".join(f"subtract = kehillah_lib_chance_g{g}_{f}" for g in range(1, 5))
        vals += [f"\tif = {{ limit = {{ var:kehillah_study_current_work_id ?= {i} }} {groups} }}"]
    vals += ["}", "",
             "# Character scope. The shared input to the native scheme and course forecast.",
             "# The chavruta is not in it: his agent slot adds his contribution.",
             "kehillah_study_course_base_chance = {",
             "\tvalue = kehillah_lib_study_scheme_chance",
             "\tadd = kehillah_study_yeshiva_applied_value",
             "}", "",
             "# Character scope. Select the work id/flag and method/work flag before evaluating.",
             "# Forecast assumes the assigned slots and ordinary limits remain in place.",
             "# Other native scheme modifiers and live limit changes can affect the active chance.",
             "kehillah_study_next_course_chance = {",
             "\tvalue = 0",
             "\tif = { limit = { has_variable = kehillah_study_current_work_id }",
             "\t\tvalue = kehillah_study_course_base_chance",
             "\t\tadd = kehillah_study_course_partner_chance",
             "\t\tmin = 0",
             "\t\tmax = kehillah_study_chance_max",
             "\t\tif = { limit = { kehillah_study_course_guaranteed = 1 } value = 100 }",
             "\t}",
             "}", "",
             "kehillah_study_course_partner_chance = {",
             "\tvalue = 0",
             "\tif = {",
             "\t\tlimit = { exists = var:kehillah_study_chavrusa }",
             "\t\tvalue = kehillah_study_chavrusa_bonus_value",
             "\t\tmax = agent_scheme_contributor_max",
             "\t\tmin = agent_scheme_contributor_min",
             "\t}",
             "}", "",
             "# Character scope. Existing completion override for guided works without methods.",
             "kehillah_study_course_guaranteed = {",
             "\tvalue = 0",
             "\tif = { limit = { has_variable = kehillah_study_torah_mastery_bonus NOT = { kehillah_current_reading_has_methods_trigger = yes } } value = 1 }",
             "}", "",
             "# Scheme scope. Net native contributions and limits after the shared subtotal.",
             "kehillah_study_native_chance_adjustment = {",
             "\tvalue = scheme_success_chance",
             "\tsubtract = scheme_owner.kehillah_study_course_base_chance",
             "}", "",
             "# Scheme scope. What the chavruta in the agent slot adds, as his portrait shows it.",
             "kehillah_study_chavruta_contribution = {",
             "\tvalue = 0",
             "\tevery_scheme_agent_slot = {",
             "\t\tlimit = { is_agent_slot_type = kehillah_agent_chavruta is_filled = yes }",
             "\t\tadd = agent_slot_contribution",
             "\t}",
             "}",
             "",
             "# Scheme scope. 1 when the monthly-synced partner variable names who sits in the slot.",
             "kehillah_study_chavruta_named = {",
             "\tvalue = 0",
             "\tif = {",
             "\t\tlimit = {",
             "\t\t\tscheme_owner = { has_variable = kehillah_study_chavrusa save_temporary_scope_as = kehillah_study_tip_reader }",
             "\t\t\tany_scheme_agent_slot = {",
             "\t\t\t\tis_agent_slot_type = kehillah_agent_chavruta",
             "\t\t\t\tis_filled = yes",
             "\t\t\t\tslot_character ?= scope:kehillah_study_tip_reader.var:kehillah_study_chavrusa",
             "\t\t\t}",
             "\t\t}",
             "\t\tvalue = 1",
             "\t}",
             "}",
             "",
             "# Scheme scope. What is left after the chavruta, to a tenth of a point.",
             "kehillah_study_other_chance_adjustment = {",
             "\tvalue = kehillah_study_native_chance_adjustment",
             "\tsubtract = kehillah_study_chavruta_contribution",
             "\tmultiply = 10",
             "\tround = yes",
             "\tdivide = 10",
             "}",
             "",
             "# Character scope. The scheme heading only explains a displayed method.",
             "kehillah_study_scheme_display_method = {",
             "\tvalue = 0",
             "\tif = { limit = { kehillah_current_reading_core_trigger = yes kehillah_current_first_read_trigger = no } value = kehillah_reading_current_method }",
             "}"]
    effs += ["", "# Yearly, from kehillah_sefer_yearly_effect: every written book in its author's",
             "# own tongue takes that tongue's current prestige (vanilla court languages).",
             "kehillah_language_refresh_all_prestige_effect = {"]
    effs += [f"\tkehillah_language_refresh_prestige_effect = {{ SLOT = {f} }}" for f in order if authored(works[f])]
    effs += ["}"]
    write(LANGUAGE_VALUES, vals)
    write(LANGUAGE_EFFECTS, effs)
    write_named_languages(order, works)


def write_acquisition_gui(order, works):
    # 2026-11-11 (Daniel: "Why is this seek a copy grayed out?"): the gate checks
    # the work's circulation itself (avail_lines), not the cached candidates
    # list, which only the ledger's opening rebuilt, so a library whose ledger
    # had not been opened could seek nothing. Each condition explains itself.
    out = HEADER + ["# Each action revalidates the named missing work before opening confirmation."]
    for f in order:
        w = works[f]
        if w["corpus"] == "tanakh":
            circ = ["\t\t\talways = no"]
        else:
            circ = avail_lines(f, w, "\t\t\t\t") or ["\t\t\t\talways = yes"]
            circ = ["\t\t\tvar:kehillah_own_library ?= {"] + circ + ["\t\t\t}"]
        out += [
            "",
            f"kehillah_lib_acquire_{f} = {{",
            "\tscope = character",
            "\tis_shown = { kehillah_lib_seek_copy_unlocked_trigger = yes }",
            "\tis_valid = {",
            "\t\tis_adult = yes",
            "\t\tis_imprisoned = no",
            "\t\tkehillah_lib_can_commission_trigger = yes",
            # 2026-12-08 (Daniel): Seek a copy is an unlock (book contracts spec 7.5).
            "\t\tkehillah_lib_seek_copy_unlocked_trigger = yes",
            "\t\tcustom_tooltip = {",
            "\t\t\ttext = kehillah_lib_seek_held_tt",
            f"\t\t\tvar:kehillah_own_library ?= {{ NOT = {{ {held(f)} }} }}",
            "\t\t}",
            "\t\tcustom_tooltip = {",
            "\t\t\ttext = kehillah_lib_seek_busy_tt",
            "\t\t\tvar:kehillah_own_library ?= { kehillah_lib_acquisition_free_trigger = yes }",
            "\t\t}",
            "\t\tcustom_tooltip = {",
            "\t\t\ttext = " + ("kehillah_lib_seek_tanakh_tt" if w["corpus"] == "tanakh" else "kehillah_lib_seek_unwritten_tt"),
        ] + circ + [
            "\t\t}",
            "\t}",
            "\teffect = {",
            "\t\t# The commission events check the cached list; rebuild it first.",
            "\t\tkehillah_library_refresh_acquisition_candidates_effect = yes",
            f"\t\tset_variable = {{ name = kehillah_commission_work_loc value = flag:{f} }}",
            f"\t\tsave_scope_value_as = {{ name = kehillah_commission_work value = flag:{f} }}",
            "\t\ttrigger_event = kehillah_library.0002",
            "\t}",
            "}",
        ]
    write(ACQUIRE_GUI, out)


def work_name_custom_loc(order, key, var):
    out = [f"{key} = {{", "\ttype = character"]
    for f in order:
        out += [
            "\ttext = {",
            "\t\ttrigger = {",
            f"\t\t\thas_variable = {var}",
            f"\t\t\tvar:{var} = flag:{f}",
            "\t\t}",
            f"\t\tlocalization_key = kehillah_lib_name_{f}",
            "\t}",
        ]
    out += ["\ttext = {", "\t\tfallback = yes", "\t\tlocalization_key = KEHILLAH_LIB_COMMISSION_UNKNOWN_WORK", "\t}", "}"]
    return out


def write_acquisition_custom_loc(order):
    out = HEADER + work_name_custom_loc(order, "KehillahCommissionWorkName", "kehillah_commission_work_loc")
    out += work_name_custom_loc(order, "KehillahSeferWorkName", "kehillah_sefer_named_work")
    for n in (1, 2, 3):
        out += work_name_custom_loc(order, f"KehillahSeferCand{n}Name", f"kehillah_sefer_cand_{n}")
    out += work_name_custom_loc(order, "KehillahSeferLatestWorkName", "kehillah_sefer_my_latest_work")
    write(ACQUIRE_CUSTOM_LOC, out)


MISSING_FOUND_EFFECTS = ROOT / "common/scripted_effects/kehillah_library_missing_foundation_effects.txt"
MISSING_FOUND_CUSTOM_LOC = ROOT / "common/customizable_localization/kehillah_library_missing_foundation_custom_loc.txt"
MISSING_FOUND_DECISION = ROOT / "common/decisions/kehillah_library_foundation_decisions.txt"
MISSING_FOUND_SLOTS = 5


def write_missing_foundation_files(order):
    """2026-11-25 (Daniel: the Missing Foundational Works notice should list the
    missing works). The first MISSING_FOUND_SLOTS works that
    kehillah_lib_foundational_missing_count_value counts are kept on the
    character as var:kehillah_lib_missing_found_<n>, for the notice to name."""
    cond = lambda f: [
        f"\t\t\tkehillah_lib_available_{f}_trigger = yes",
        f"\t\t\tholder ?= {{ kehillah_lib_standing_{f} >= 9 }}",
        f"\t\t\tNOT = {{ {held(f)} }}",
    ]
    out = HEADER + [
        "# The Missing Foundational Works notice (common/important_actions/",
        "# kehillah_library_foundation_actions.txt) names the missing works. Its rules are",
        "# kehillah_lib_foundational_missing_count_value's; the first "
        f"{MISSING_FOUND_SLOTS} found, in catalog",
        "# order, go to var:kehillah_lib_missing_found_1.. on the character.",
        "# Scope: a Kehillah leader.",
        "kehillah_lib_note_missing_foundations_effect = {",
        "\tclear_variable_list = kehillah_lib_missing_foundations",
    ]
    out += [f"\tremove_variable = kehillah_lib_missing_found_{n}" for n in range(1, MISSING_FOUND_SLOTS + 1)]
    for f in order:
        out += ["\tif = {", "\t\tlimit = { primary_title ?= {"] + cond(f) + ["\t\t} }"]
        out.append(f"\t\tadd_to_variable_list = {{ name = kehillah_lib_missing_foundations target = flag:{f} }}")
        for n in range(1, MISSING_FOUND_SLOTS + 1):
            kw = "if" if n == 1 else "else_if"
            out.append(f"\t\t{kw} = {{ limit = {{ NOT = {{ has_variable = kehillah_lib_missing_found_{n} }} }} "
                       f"set_variable = {{ name = kehillah_lib_missing_found_{n} value = flag:{f} }} }}")
        out.append("\t}")
    out.append("}")
    # 2026-11-25 (Daniel: "a decision to acquire missing foundational works
    # that the notification opens ... a list of the ones you're missing that
    # you can select from, and then go through the existing acquisition
    # flow"). The decision's option list sets scope:<work> = yes; this starts
    # the same confirmation the Library's Seek button does
    # (kehillah_lib_acquire_<work> scripted guis, kehillah_library.0002).
    # 2026-12-16 (Daniel): Acquire a Foundational Work retired. The notice opens
    # Seek New Books, and the Library's Seek buttons pick a single work.
    write(MISSING_FOUND_EFFECTS, out)

    if MISSING_FOUND_DECISION.exists():
        MISSING_FOUND_DECISION.unlink()

    loc = list(HEADER) + [
        "# One line per filled slot of kehillah_lib_note_missing_foundations_effect;",
        "# empty when the slot is.",
    ]
    for n in range(1, MISSING_FOUND_SLOTS + 1):
        loc += [f"KehillahLibMissingFoundLine{n} = {{", "\ttype = character",
                "\ttext = {", f"\t\ttrigger = {{ has_variable = kehillah_lib_missing_found_{n} }}",
                f"\t\tlocalization_key = KEHILLAH_LIB_MISSING_FOUND_LINE_{n}", "\t}",
                "\ttext = {", "\t\tfallback = yes", "\t\tlocalization_key = KEHILLAH_LIB_MISSING_FOUND_NONE", "\t}", "}"]
        loc += work_name_custom_loc(order, f"KehillahLibMissingFound{n}Name", f"kehillah_lib_missing_found_{n}")
    loc += ["KehillahLibMissingFoundMore = {", "\ttype = character",
            "\ttext = {",
            f"\t\ttrigger = {{ primary_title ?= {{ kehillah_lib_foundational_missing_count_value > {MISSING_FOUND_SLOTS} }} }}",
            "\t\tlocalization_key = KEHILLAH_LIB_MISSING_FOUND_MORE", "\t}",
            "\ttext = {", "\t\tfallback = yes", "\t\tlocalization_key = KEHILLAH_LIB_MISSING_FOUND_NONE", "\t}", "}"]
    # The notice's label: the work's name when one is missing, else the count.
    loc += ["KehillahLibMissingFoundLabel = {", "\ttype = character",
            "\ttext = {",
            "\t\ttrigger = { primary_title ?= { kehillah_lib_foundational_missing_count_value = 1 } has_variable = kehillah_lib_missing_found_1 }",
            "\t\tlocalization_key = KEHILLAH_LIB_MISSING_FOUND_LABEL_ONE", "\t}",
            "\ttext = {", "\t\tfallback = yes", "\t\tlocalization_key = KEHILLAH_LIB_MISSING_FOUND_LABEL_MANY", "\t}", "}"]
    write(MISSING_FOUND_CUSTOM_LOC, loc)


def write_journey_gui(order):
    out = HEADER + [
        "# V49: which other libraries hold a selected work, and planning a Yeshiva",
        "# Visit to one of them. Since 2026-11-08 every library in kehillah_libraries",
        "# counts, landed ones included.",
    ]
    for i, f in numbered(order):
        out += [
            "",
            f"kehillah_lib_holders_{f} = {{",
            "\tscope = character",
            "\tis_shown = { always = yes }",
            "\tis_valid = { always = yes }",
            "\teffect = {",
            "\t\tclear_variable_list = kehillah_lib_holders",
            f"\t\tset_variable = {{ name = kehillah_lib_holders_work_id value = {i} }}",
            "\t\tsave_scope_as = kehillah_lib_holder_viewer",
            "\t\tevery_in_global_list = {",
            "\t\t\tvariable = kehillah_libraries",
            "\t\t\tlimit = {",
            "\t\t\t\tNOT = { scope:kehillah_lib_holder_viewer.var:kehillah_own_library ?= this }",
            "\t\t\t\texists = holder",
            f"\t\t\t\t{held(f)}",
            "\t\t\t}",
            "\t\t\tsave_scope_as = kehillah_lib_holder_candidate",
            "\t\t\tscope:kehillah_lib_holder_viewer = {",
            "\t\t\t\tadd_to_variable_list = { name = kehillah_lib_holders target = scope:kehillah_lib_holder_candidate }",
            "\t\t\t}",
            "\t\t}",
            "\t}",
            "}",
            "",
            f"kehillah_lib_holders_loaded_{f} = {{",
            "\tscope = character",
            "\tis_shown = { always = yes }",
            f"\tis_valid = {{ has_variable = kehillah_lib_holders_work_id var:kehillah_lib_holders_work_id = {i} }}",
            "}",
            "",
            f"kehillah_lib_journey_{f} = {{",
            "\tscope = character",
            "\tsaved_scopes = { target }",
            "\tis_shown = { always = yes }",
            "\tis_valid = {",
            "\t\tkehillah_journey_can_plan_trigger = yes",
            "\t\tscope:target = {",
            "\t\t\tNOT = { this = root.primary_title }",
            "\t\t\texists = holder",
            f"\t\t\t{held(f)}",
            "\t\t}",
            "\t}",
            "\teffect = {",
            f"\t\tkehillah_journey_set_plan_effect = {{ TITLE = scope:target WORK = flag:{f} }}",
            "\t}",
            "}",
        ]
    write(JOURNEY_GUI, out)


def write_journey_effects(order, works):
    out = HEADER + [
        "# V49 Yeshiva Visit helpers that need one branch per catalog work.",
        "",
        "# Study the work chosen before the journey. Scope: the traveller, in the",
        "# arrival event, with scope:kehillah_journey_planned_work saved.",
        "kehillah_journey_study_planned_work_effect = {",
        "\tkehillah_journey_study_chosen_work_effect = { WORK = scope:kehillah_journey_planned_work }",
        "}",
        "",
        "# 2026-12-16: study WORK, a saved work flag (the planned work, or one the",
        "# arrival event suggests from the host's shelves). Scope: the traveller.",
        "kehillah_journey_study_chosen_work_effect = {",
    ]
    for i, f in enumerate(order):
        w = works[f]
        out += [
            f"\t{'if' if i == 0 else 'else_if'} = {{",
            f"\t\tlimit = {{ $WORK$ = flag:{f} }}",
            f"\t\tcustom_tooltip = {study_tt_key(f, w)}",
            f"\t\tkehillah_journey_study_work_effect = {{ WORK = flag:{f} }}",
            "\t}",
        ]
    out += [
        "}",
        "",
        "# Run the study a journey option recorded in kehillah_journey_studied_work.",
        "# Called from hidden study events, never from an option. Scope: the traveller.",
        "kehillah_journey_resolve_study_effect = {",
        "\tif = { limit = { exists = scope:kehillah_journey_destination_title } set_variable = { name = kehillah_reading_visit_library value = scope:kehillah_journey_destination_title } }",
    ]
    for i, f in enumerate(order):
        out += [
            f"\t{'if' if i == 0 else 'else_if'} = {{",
            f"\t\tlimit = {{ var:kehillah_journey_studied_work ?= flag:{f} }}",
        ]
        out += study_call(f, works[f], "\t\t")
        out.append("\t}")
    out += [
        "\tremove_variable = kehillah_reading_visit_library",
        "}",
        "",
        "# 2026-12-16 (Daniel: the study scheme on a Yeshiva Visit): the scheme's",
        "# numeric id for the work in kehillah_journey_studied_work. Scope: the traveller.",
        "kehillah_journey_set_work_id_effect = {",
    ]
    for i, f in numbered(order):
        out += [
            f"\t{'if' if i == 1 else 'else_if'} = {{",
            f"\t\tlimit = {{ var:kehillah_journey_studied_work ?= flag:{f} }}",
            f"\t\tset_variable = {{ name = kehillah_study_current_work_id value = {i} }}",
            "\t}",
        ]
    out += [
        "}",
        "",
        "# Rebuild the traveller's list of works worth a journey: held by another",
        "# library and not yet mastered; works his own library lacks go on the",
        "# priority list. Scope: the traveller.",
        "kehillah_journey_build_offers_effect = {",
        "\tclear_variable_list = kehillah_journey_offer_works",
        "\tclear_variable_list = kehillah_journey_offer_priority",
        "\tclear_variable_list = kehillah_journey_offer_foundational",
    ]
    for f in order:
        out += [
            "\tif = {",
            "\t\tlimit = {",
            f"\t\t\tNOT = {{ {held(f, '', 'kehillah_mastered_works')} }}",
            "\t\t\tany_in_global_list = {",
            "\t\t\t\tvariable = kehillah_libraries",
            "\t\t\t\tNOT = { root.var:kehillah_own_library ?= this }",
            "\t\t\t\texists = holder",
            f"\t\t\t\t{held(f)}",
            "\t\t\t}",
            "\t\t}",
            f"\t\tadd_to_variable_list = {{ name = kehillah_journey_offer_works target = flag:{f} }}",
            "\t\tif = {",
            f"\t\t\tlimit = {{ NOT = {{ var:kehillah_own_library ?= {{ {held(f)} }} }} }}",
            f"\t\t\tadd_to_variable_list = {{ name = kehillah_journey_offer_priority target = flag:{f} }}",
            "\t\t}",
            "\t}",
            # 2026-12-08 (Daniel: "make it clearer that you can visit a yeshiva
            # to copy their books if you're missing e.g. foundational works";
            # book contracts spec 7.3). A foundational work home lacks is
            # suggested first, even if mastered: canon may be read again.
            "\tif = {",
            "\t\tlimit = {",
            f"\t\t\tkehillah_lib_standing_{f} >= 9",
            f"\t\t\tNOT = {{ var:kehillah_own_library ?= {{ {held(f)} }} }}",
            "\t\t\tany_in_global_list = {",
            "\t\t\t\tvariable = kehillah_libraries",
            "\t\t\t\tNOT = { root.var:kehillah_own_library ?= this }",
            "\t\t\t\texists = holder",
            f"\t\t\t\t{held(f)}",
            "\t\t\t}",
            "\t\t}",
            f"\t\tadd_to_variable_list = {{ name = kehillah_journey_offer_foundational target = flag:{f} }}",
            "\t}",
        ]
    out.append("}")
    write(JOURNEY_EFFECTS, out)


def write_journey_custom_loc(order):
    out = HEADER + ["# V49: names of the planned and suggested Yeshiva Visit works."]
    out += work_name_custom_loc(order, "KehillahJourneyWorkName", "kehillah_journey_work_loc")
    for n in (1, 2):
        out += work_name_custom_loc(order, f"KehillahJourneyOffer{n}Name", f"kehillah_journey_offer_{n}_loc")
    write(JOURNEY_CUSTOM_LOC, out)


def write_study_custom_loc(order, works):
    """2026-11-08: the opening text of kehillah_study_torah.0002 for every work.
    The event once listed the first 22 works by ID and fell back to the Kuzari,
    so every work added to the catalog later opened with the Kuzari's text."""
    out = HEADER + ["# kehillah_study_torah.0002: the work the scheme has just opened, by",
                    "# kehillah_study_current_work_id (1..N in catalog order).",
                    "KehillahStudyOpeningDesc = {", "	type = character"]
    for i, f in numbered(order):
        key = (f"kehillah_study_torah.0002.{short(f)}_desc" if i <= OPENING_DESC_WORKS
               else study_tt_key(f, works[f]))
        out += ["	text = {", "		trigger = {", "			has_variable = kehillah_study_current_work_id",
                f"			var:kehillah_study_current_work_id = {i}", "		}",
                f"		localization_key = {key}", "	}"]
    out += ["	text = {", "		fallback = yes", "		localization_key = kehillah_study_torah.0002.unknown_desc", "	}", "}"]
    # 2026-11-11: kehillah_study_torah.0008 names the book being read and the
    # one the Study button offers instead, by their catalog numbers.
    for key, var in (("KehillahStudyCurrentWorkName", "kehillah_study_current_work_id"),
                     ("KehillahStudyPendingWorkName", "kehillah_study_pending_work_id")):
        out += ["", f"{key} = {{", "	type = character"]
        for i, f in numbered(order):
            out += ["	text = {", "		trigger = {", f"			has_variable = {var}",
                    f"			var:{var} = {i}", "		}",
                    f"		localization_key = kehillah_lib_name_{f}", "	}"]
        out += ["	text = {", "		fallback = yes", "		localization_key = KEHILLAH_LIB_COMMISSION_UNKNOWN_WORK", "	}", "}"]
    # The scheme card itself uses this version. Unlike the switch-event names,
    # its fallback is a player-facing instruction rather than an unknown-work
    # placeholder.
    out += ["", "KehillahStudySchemeWorkName = {", "\ttype = character"]
    for i, f in numbered(order):
        out += ["\ttext = {", "\t\ttrigger = {", "\t\t\thas_variable = kehillah_study_current_work_id",
                f"\t\t\tvar:kehillah_study_current_work_id = {i}", "\t\t}",
                f"\t\tlocalization_key = kehillah_lib_name_{f}", "\t}"]
    out += ["\ttext = {", "\t\tfallback = yes", "\t\tlocalization_key = kehillah_study_torah.no_target", "\t}", "}"]
    # 2026-11-24 (Daniel: completion text "specific to the books"): the closing
    # paragraph of kehillah_study_torah.0001 on a first mastery, hand-written per
    # historical work in kehillah_study_mastered_l_english.yml, and the tenets the
    # book argues for (generated below into MASTERED_LOC).
    written = set(re.findall(r"^ (kehillah_study_mastered_work_\w+):", MASTERED_HAND.read_text(encoding="utf-8-sig"), re.M))
    for key, pick in (("KehillahStudyMasteredDesc", lambda f, w: (
                          "kehillah_study_mastered_authored" if authored(w)
                          else f"kehillah_study_mastered_{f}" if f"kehillah_study_mastered_{f}" in written
                          else "kehillah_study_mastered_generic")),
                      ("KehillahStudyMasteredTenets", lambda f, w: (
                          f"kehillah_study_mastered_tenets_{f}" if not authored(w) and w.get("argues_for") else None))):
        out += ["", f"{key} = {{", "\ttype = character"]
        for i, f in numbered(order):
            k = pick(f, works[f])
            if k is None:
                continue
            out += ["\ttext = {", "\t\ttrigger = {", "\t\t\thas_variable = kehillah_study_current_work_id",
                    f"\t\t\tvar:kehillah_study_current_work_id = {i}", "\t\t}",
                    f"\t\tlocalization_key = {k}", "\t}"]
        fb = "kehillah_study_mastered_generic" if key == "KehillahStudyMasteredDesc" else "kehillah_study_mastered_tenets_none"
        out += ["\ttext = {", "\t\tfallback = yes", f"\t\tlocalization_key = {fb}", "\t}", "}"]
    write(STUDY_CUSTOM_LOC, out)
    loc = ["l_english:", " # GENERATED by scripts/kehillah_library_catalog.py (write_study_custom_loc).",
           ' kehillah_study_mastered_tenets_none:0 ""']
    for f in order:
        w = works[f]
        ts = [] if authored(w) else w.get("argues_for") or []
        if not ts:
            continue
        names = [f"#high ${t}_name$#!" for t in ts]
        joined = names[0] if len(names) == 1 else ", ".join(names[:-1]) + " and " + names[-1]
        loc.append(f' kehillah_study_mastered_tenets_{f}:0 " Its argument for {joined} is clear to you now."')
    write(MASTERED_LOC, loc)


# ---------------------------------------------------------------------------
# The Bet Din docket by topic (2026-12-21, docs/spec/2026-12-14-bet-din-topics.md;
# by order of the Mishnah from 2026-11-11 until then). The tables are in
# scripts/kehillah_din_topics.py.
# ---------------------------------------------------------------------------

from kehillah_din_topics import ANSWER_TOPICS, CASE_TOPICS, SEDARIM, TOPICS, TOPIC_ORDERS, court_line, is_broad, topic_loc, work_orders, work_topics

# A gloss on a work covering several orders takes the first of these it covers.
SEDER_PREFERENCE = ("nezikin", "nashim", "moed", "kodashim", "zeraim", "tahorot")


def citable(f, w):
    return authored(w) or bool(work_topics(f, w))


def covers_topic(f, w):
    """Trigger: f covers a topic of the case, or of the answer argued (scope:kehillah_din_t1 to _t3)."""
    if authored(w):
        return f"kehillah_din_authored_covers_trigger = {{ WORK = {f} }}"
    return f"kehillah_din_{f}_covers_trigger = yes"


def covers_cond(f, w):
    """Judge-scope trigger lines: he has mastered f, and f covers the case."""
    return f"{held(f, '', 'kehillah_mastered_works')} {covers_topic(f, w)}"


def topic_trigger_lines(order, works):
    """Which topics each order and each book covers. The topics are three saved scopes, set by
    kehillah_din_case_<n>_topics_effect, by kehillah_din_answer_on_<topic>_effect (2026-12-29: one topic,
    that of the answer argued) or, in a trigger, by the _covered_trigger."""
    def any_of(ts):
        return [f"\t\tscope:kehillah_din_t{i} ?= flag:{t}" for t in ts for i in (1, 2, 3)]
    out = ["", "# The case's topics live in this order of the Mishnah."]
    for seder in SEDARIM:
        ts = [k for k, orders in TOPIC_ORDERS.items() if seder in orders]
        out += [f"kehillah_din_topic_in_{seder}_trigger = {{", "\tOR = {"] + any_of(ts) + ["\t}", "}"]
    out += ["", "# A book written in play: by the order of the work it glosses, or by its own one or two topics.",
            "kehillah_din_authored_covers_trigger = {", "\tOR = {"]
    out += [f"\t\tglobal_var:kehillah_wk_$WORK$_topic_{n} ?= scope:kehillah_din_t{i}" for n in (1, 2) for i in (1, 2, 3)]
    out += [f"\t\tAND = {{ global_var:kehillah_wk_$WORK$_seder ?= flag:{s} kehillah_din_topic_in_{s}_trigger = yes }}" for s in SEDARIM]
    out += ["\t\tAND = { global_var:kehillah_wk_$WORK$_seder ?= flag:shas OR = { " + " ".join(f"kehillah_din_topic_in_{s}_trigger = yes" for s in SEDARIM) + " } }"]
    out += ["\t}", "}", "", "# What each book of the catalog covers."]
    for f in order:
        w = works[f]
        if authored(w) or not work_topics(f, w):
            continue
        if w["corpus"] in ("bavli", "yerushalmi"):
            out.append(f"kehillah_din_{f}_covers_trigger = {{ kehillah_din_topic_in_{work_orders(f, w)[0]}_trigger = yes }}")
        elif len(work_topics(f, w)) == len(TOPICS):
            out.append(f"kehillah_din_{f}_covers_trigger = {{ exists = scope:kehillah_din_t1 }}")
        else:
            out += [f"kehillah_din_{f}_covers_trigger = {{", "\tOR = {"] + any_of(work_topics(f, w)) + ["\t}", "}"]
    out += ["", "# Scope: a judge. He has read a book that covers the case.", "kehillah_din_covers_trigger = {", "\tOR = {"]
    out += [f"\t\tAND = {{ {covers_cond(f, works[f])} }}" for f in order if citable(f, works[f])]
    out += ["\t}", "}", "", "# Scope: a judge. The same, for a case named by number."]
    for n, ts in CASE_TOPICS.items():
        out += [f"kehillah_din_case_{n}_covered_trigger = {{"]
        out += [f"\tsave_temporary_scope_value_as = {{ name = kehillah_din_t{i} value = flag:{t} }}" for i, t in enumerate((*ts, "none", "none")[:3], 1)]
        out += ["\tkehillah_din_covers_trigger = yes", "}"]
    return out


def case_effect_lines():
    """The per-case effects: its topics, the citations a judge could make, the bench's books."""
    out = ["", "# Scope: anyone in the Bet Din. The case's topics, as scopes for the coverage triggers",
           "# and as variables on the activity for text and for the ruling's measures."]
    def marks(orders):
        return " ".join(f"kehillah_din_mark_order_effect = {{ ORDER = {o} }}" for o in orders)
    for n, ts in CASE_TOPICS.items():
        a, b, c = (*ts, "none", "none")[:3]
        orders = next((TOPIC_ORDERS[t] for t in ts if TOPIC_ORDERS[t]), ())
        pick = f"kehillah_din_case_{n}_topics_effect = yes"
        if n in ANSWER_TOPICS:
            # 2026-12-29: the books are picked on the topic of the answer this judge gave.
            pick = " ".join(f"{'if' if i == 1 else 'else_if'} = {{ limit = {{ involved_activity.var:kehillah_din_argument_position ?= {i} }} kehillah_din_answer_on_{t}_effect = yes }}"
                            for i, t in enumerate(ANSWER_TOPICS[n], 1)) + f" else = {{ {pick} }}"
        out += [f"kehillah_din_case_{n}_topics_effect = {{ kehillah_din_set_topics_effect = {{ T1 = {a} T2 = {b} T3 = {c} }} {marks(orders)} }}".replace("  ", " "),
                f"kehillah_din_case_{n}_pick_effect = {{ {pick} kehillah_din_pick_citations_effect = yes }}",
                f"kehillah_din_case_{n}_bench_effect = {{ kehillah_din_case_{n}_topics_effect = yes kehillah_din_bench_topics_effect = yes }}"]
    out += ["", "# Scope: a judge. The coverage triggers and the order marks turn to the one topic an answer rests on (2026-12-29)."]
    out += [f"kehillah_din_answer_on_{t}_effect = {{ kehillah_din_set_answer_topic_effect = {{ TOPIC = {t} }} {marks(TOPIC_ORDERS[t])} }}".replace("  ", " ")
            for t in TOPIC_ORDERS if any(t in ts for ts in ANSWER_TOPICS.values())]
    return out


def topic_custom_loc():
    out = list(HEADER) + ["# The topics of the case before the court. Scope: a character in the Bet Din."]
    for i in (1, 2, 3, "Answer"):  # Answer: the topic of the answer now being argued
        out += [f"KehillahDinTopic{i} = {{", "\ttype = character"]
        for k, *_ in TOPICS:
            out += [f"\ttext = {{ trigger = {{ involved_activity ?= {{ var:kehillah_din_topic_{str(i).lower()} ?= flag:{k} }} }} localization_key = kehillah_din_topic_name_{k} }}"]
        out += ["\ttext = { fallback = yes localization_key = kehillah_din_topic_unknown }", "}"]
    return out


def coverage_report(order, works):
    """--coverage: what the tables come to, without booting the game."""
    cat = [f for f in order if not authored(works[f]) and work_topics(f, works[f])]
    print("topic: cases, books")
    for k, name, *_ in TOPICS:
        print(f"  {k:15} {sum(k in ts for ts in CASE_TOPICS.values()):3} {sum(k in work_topics(f, works[f]) for f in cat):3}")
    print("case: books of the Talmud and Mishnah, other books")
    for n, ts in CASE_TOPICS.items():
        books = [f for f in cat if set(work_topics(f, works[f])) & set(ts)]
        old = [f for f in books if works[f].get("form") == "oral_torah"]
        print(f"  {n:3} {'/'.join(ts):25} {len(old):2} {len(books) - len(old):2}" + ("" if books else "  NOTHING COVERS IT"))


BENCH_SLOTS = 5


def bench_effect_lines(order, works):
    """The bench's sources (2026-11-13, Daniel: "for each bet din case, show
    which sefarim known to your faith are relevant to the case and which if
    any of the participating judges know the text, and how that would give a
    bonus to a ruling"). docs/implementation/2026-11-13-bet-din-bench-sources.md.

    Scope: the convening leader (his rite decides what the faith knows);
    scope:kds_activity the Bet Din; scope:kds_bench_av/_j2/_j3 the judges.
    Lists every circulating work on the case's topics that stands at Popular or higher
    in his rite: first those a judge has mastered, then the rest, in catalog
    order. kehillah_din_bench_add_effect fills the shown slots and marks
    which judges know each."""
    out = ["", "# The bench's sources (2026-11-13). Scope: the convening leader;",
           "# scope:kds_activity, scope:kds_bench_av/_j2/_j3. A judge's works first.",
           "# kehillah_din_bench_add_effect (kehillah_din_citation_effects.txt) fills the slots."]
    known = []
    for f in order:
        w = works[f]
        if not citable(f, w):
            continue
        cond = [l.strip() for l in avail_lines(f, w, "")] + [covers_topic(f, w)]
        cond.append(f"kehillah_lib_standing_{f} >= kehillah_din_bench_known_standing")
        known.append((f, " ".join(cond)))
    out.append("kehillah_din_bench_topics_effect = {")
    for knows in ("", "NOT = { "):
        close = " }" if knows else ""
        for f, cond in known:
            out += ["\tif = {",
                    f"\t\tlimit = {{ {cond} {knows}kehillah_din_bench_any_knows_trigger = {{ WORK = {f} }}{close} }}",
                    f"\t\tkehillah_din_bench_add_effect = {{ WORK = {f} }}", "\t}"]
    out.append("}")
    return out


# Works the Bet Din ranks below their standing when naming its authority:
# each needs kehillah_din_cite_standing_<work> in
# common/script_values/kehillah_bet_din_sources_values.txt.
# 2026-12-21: responsa no longer are; their topics already keep them narrow.
CITE_WEAKER_WORKS = {"work_mishnah"}
CITE_TOPIC_VALUES = ROOT / "common/script_values/kehillah_din_topic_generated_values.txt"


def code_test(f, w):
    """The trigger by which a book counts as a code of law, "" when it always does, None when it never does."""
    if authored(w):
        return f"global_var:kehillah_wk_{f}_form ?= flag:law"
    return "" if w.get("form") == "code" and work_topics(f, w) else None


DEPTH_DEFS = (ROOT / "common/script_values/kehillah_mastery_methods_generated_values.txt").read_text(encoding="utf-8-sig")


BROAD_TRIGGERS = []


def code_depth(f, w):
    """His Pesak depth in a code; 1 for a book with no depth of its own."""
    has_depth = f"kehillah_reading_{f}_pesak_depth = {{" in DEPTH_DEFS
    return f"kehillah_reading_{f}_pesak_depth" if has_depth and not authored(w) else "1"


def write_topic_depth(order, works):
    """How well a judge knows the law of the case (docs/spec/2026-12-20-ways-of-reading-addendum.md, 12).

    Knowing it through Pesak or Iyyun lets him rule on it directly; the way decides the style."""
    vols = {o: [f"work_{t}_{o}" for t in ("bavli", "yerushalmi") if f"work_{t}_{o}" in works] for o in SEDARIM}

    def depth(f, m):
        return f"kehillah_reading_{f}_{m}_depth"
    out = HEADER + ["# Scope: a judge. His depth in the law of the case's topics: the best of the Bavli's and the",
                    "# Yerushalmi's volumes on the orders they live in, or the Mishnah's. The orders are the",
                    "# primary topic's, or the secondary's when the primary lives in none",
                    "# (kehillah_din_case_<n>_topics_effect).",
                    "# 2026-12-22 (Daniel): a broad book (kehillah_din_topics.py, BROAD_TOPICS) gives fewer points a",
                    "# depth, and the source worth the most points is used. This replaces \"the Mishnah's less one\"."]
    per, per_broad = "kehillah_din_cite_reliability_per_depth", "kehillah_din_cite_reliability_per_depth_broad"

    def pick(name, focused, broad):
        """Its points, whether the broad source wins (a tie goes to the focused one), and its depth."""
        BROAD_TRIGGERS.append(f"{name}_broad_trigger = {{ {name}_from_broad_points_value > {name}_from_focused_points_value }}")
        return [f"{name}_from_focused_points_value = {{ value = {focused} multiply = {per} }}",
                f"{name}_from_broad_points_value = {{ value = {broad} multiply = {per_broad} }}",
                f"{name}_points_value = {{ value = {name}_from_focused_points_value min = {name}_from_broad_points_value }}",
                f"{name}_value = {{ value = {focused} if = {{ limit = {{ {name}_broad_trigger = yes }} value = {broad} }} }}"]
    BROAD_TRIGGERS.clear()
    assert is_broad("work_mishnah", works["work_mishnah"])
    for m in ("iyyun", "pesak", "aggadah"):
        out += [f"kehillah_din_volume_{m}_value = {{", "\tvalue = 0"]
        for o in SEDARIM:
            out.append(f"\tif = {{ limit = {{ kehillah_din_in_order_trigger = {{ ORDER = {o} }} }} " + " ".join(f"min = {depth(f, m)}" for f in vols[o]) + " }")
        out.append("}")
        if m == "aggadah":  # the Mishnah has no such track
            out += [f"kehillah_din_topic_{m}_value = {{ value = kehillah_din_volume_{m}_value }}",
                    f"kehillah_din_topic_{m}_points_value = {{ value = kehillah_din_volume_{m}_value multiply = {per} }}"]
            continue
        out += [f"kehillah_din_mishnah_{m}_value = {{ value = 0 if = {{ limit = {{ kehillah_din_no_order_trigger = no }} value = {depth('work_mishnah', m)} }} }}"]
        out += pick(f"kehillah_din_topic_{m}", f"kehillah_din_volume_{m}_value", f"kehillah_din_mishnah_{m}_value")
    # Codes: the ruling is written down.
    # 2026-12-22 (the ruling rework, phase 2): a code Authoritative in his rite counts at his own Pesak
    # depth in it; a lesser code is a lesser book, cited for reading alone. A book written in play has no
    # depth of its own, and counts as the first.
    out += ["# The same through the codes he has read: an Authoritative code that covers the case, at his Pesak",
            "# depth in it. Needs scope:kehillah_din_t1 and _t2."]
    for size in ("focused", "broad"):
        out += [f"kehillah_din_{size}_code_pesak_value = {{", "\tvalue = 0"]
        for f in order:
            w = works[f]
            code = code_test(f, w)
            if code is not None and is_broad(f, w) == (size == "broad"):
                out.append(f"\tif = {{ limit = {{ {covers_cond(f, w)} {code} kehillah_lib_standing_{f} >= 8 }} min = {code_depth(f, w)} }}")
        out.append("}")
    out += pick("kehillah_din_code_pesak", "kehillah_din_focused_code_pesak_value", "kehillah_din_broad_code_pesak_value")
    out += ["# Analogy: what analysis has taught him of the rest of the Talmud, the average of his best four",
            "# orders in Iyyun. Breadth is what generalises. An analogy counts one level lower."]
    for o in SEDARIM:
        out.append(f"kehillah_din_iyyun_{o}_value = {{ value = 0 " + " ".join(f"min = {depth(f, 'iyyun')}" for f in vols[o]) + " }")
    out += ["kehillah_din_breadth_value = {", "\tvalue = 0"]
    out += ["\tadd = { value = 0 " + " ".join(f"if = {{ limit = {{ kehillah_din_iyyun_{o}_value >= {d} }} add = 1 }}" for o in SEDARIM) + " max = 4 }" for d in (1, 2, 3)]
    out += ["\tdivide = 4", "}"]
    write(CITE_TOPIC_VALUES, out)


LESSER_TRIGGER = []


def way_pick_lines(works, order=None):
    """2026-12-22 (the ruling rework, phase 2): the lesser book. Among the books he has read on the case
    that stand Obscure to Esteemed (4-7) in his rite, one is drawn by weight: 10, and 10 for each tenet
    it argues for that his faith holds. The conciliatory place holds it (the conciliatory style is gone)."""
    order = order or list(works)
    rows = []
    for f in order:
        w = works[f]
        if not citable(f, w):
            continue
        cond = f"{covers_cond(f, w)} kehillah_lib_standing_{f} >= 4 kehillah_lib_standing_{f} <= 7"
        tenets = [] if authored(w) else w.get("argues_for") or []
        mods = " ".join(f"modifier = {{ add = 10 faith = {{ has_tenet = {t} }} }}" for t in tenets)
        rows.append((f, cond, mods))
    trig = ["", "# Scope: the citing judge, with the case's topics saved. He has read a lesser book on the case (2026-12-22).",
            "kehillah_din_lesser_any_trigger = {", "\tOR = {"]
    trig += [f"\t\tAND = {{ {cond} }}" for f, cond, _ in rows]
    trig += ["\t}", "}"]
    LESSER_TRIGGER[:] = trig
    out = ["", "# Scope: the citing judge, after kehillah_din_pick_citations_effect; in a hidden block only.",
           "# The lesser book (2026-12-22), in the conciliatory place.", "kehillah_din_pick_ways_effect = {",
            "\tscope:kehillah_din_cite_activity = {",
            "\t\tremove_variable = kehillah_din_cite_innovative_mode", "\t\tremove_variable = kehillah_din_cite_conciliatory",
            "\t\tremove_variable = kehillah_din_cite_conciliatory_mode", "\t}",
            "\tif = {", "\t\tlimit = { kehillah_din_lesser_any_trigger = yes }", "\t\trandom_list = {"]
    for f, cond, mods in rows:
        out.append(f"\t\t\t10 = {{ trigger = {{ {cond} }} {mods} scope:kehillah_din_cite_activity = {{ set_variable = {{ name = kehillah_din_cite_conciliatory value = flag:{f} }} set_variable = {{ name = kehillah_din_cite_conciliatory_mode value = flag:lesser }} }} set_variable = {{ name = kehillah_din_cite_conciliatory_standing value = kehillah_lib_standing_{f} }} }}".replace("  ", " "))
    out += ["\t\t}", "\t}", "}"]
    return out


def own_branch_lines(order, works):
    out = ["", "# Scope: a judge. $WORK$, a flag, is a book of his own branch.", "kehillah_din_own_branch_trigger = {", "\tOR = {"]
    for tradition, rite in (("rabbanite", "kehillah_rite_rabbanite_trigger"), ("karaite", "kehillah_rite_toric_trigger"),
                            ("samaritan", "kehillah_rite_samaritan_trigger"), ("haymanot", "kehillah_rite_haymanot_trigger")):
        books = [f"$WORK$ ?= flag:{f}" for f in order if not authored(works[f]) and citable(f, works[f]) and works[f].get("tradition") in (tradition, "shared")]
        books += [f"AND = {{ $WORK$ ?= flag:{f} global_var:kehillah_wk_{f}_branch ?= flag:{tradition} }}" for f in order if authored(works[f])]
        out += ["\t\tAND = {", f"\t\t\trite ?= {{ {rite} = yes }}", "\t\t\tOR = {"] + [f"\t\t\t\t{b}" for b in books] + ["\t\t\t}", "\t\t}"]
    return out + ["\t}", "}"]


def write_citation_files(order, works):
    way_pick_lines(works, order)
    write_topic_depth(order, works)
    trig = HEADER + ["# The Bet Din docket by topic (2026-12-21)."] + topic_trigger_lines(order, works) + own_branch_lines(order, works) + LESSER_TRIGGER
    trig += ["", "# Scope: a judge. The law of the case rests on a broad book, which gives fewer points a depth."] + BROAD_TRIGGERS
    write(CITE_TRIGGERS, trig)
    write(TOPIC_LOC, topic_loc() + [' kehillah_din_topic_unknown:0 "the matter before us"'])
    write(TOPIC_CUSTOM_LOC, topic_custom_loc())

    def local_gt(left, name):
        # "left > local_var:name", read only where the local variable exists.
        return (f"trigger_if = {{ limit = {{ has_local_variable = {name} }} {left} > local_var:{name} }} "
                "trigger_else = { always = no }")

    eff = HEADER + [
        "# The Bet Din docket by topic (2026-12-21). Scope: the citing",
        "# judge; scope:kehillah_din_cite_activity the Bet Din. Fills up to two",
        "# authorities he could name, among the works he has mastered on the case's topics:",
        "#   kehillah_din_cite_grounded    settled law: the highest standing in his rite, Authoritative (8) or more;",
        "#   kehillah_din_cite_innovative  another reading: the same, never a code (2026-12-22);",
        "#   kehillah_din_cite_conciliatory a lesser book, Obscure to Esteemed (4-7), drawn by weight",
        "#                                  (kehillah_din_pick_ways_effect).",
    ]
    eff += [
        "kehillah_din_pick_citations_effect = {",
        "\tscope:kehillah_din_cite_activity = {",
        "\t\tremove_variable = kehillah_din_cite_grounded",
        "\t\tremove_variable = kehillah_din_cite_innovative",
        "\t}",
        "\tset_local_variable = { name = kehillah_din_best value = -1 }",
        "\tset_local_variable = { name = kehillah_din_best_reading value = -1 }",
    ]
    for f in order:
        w = works[f]
        if not citable(f, w):
            continue
        c = covers_cond(f, w)
        st = f"kehillah_lib_standing_{f}"
        # 2026-11-23 (Daniel): the Mishnah is a weaker authority than the
        # Talmuds. It ranks below its own standing when the court names a
        # grounded authority (kehillah_bet_din_sources_values.txt).
        gst = f"kehillah_din_cite_standing_{f}" if f in CITE_WEAKER_WORKS else st
        # 2026-12-18: a work cited below its standing (CITE_WEAKER_WORKS) has
        # a script value that reads another script value. Compared directly
        # with the local variable, the game failed to fetch the variable
        # ("Failed to fetch variable for 'kehillah_din_best'", error.log);
        # the plain standing values do not. Its value is saved first and
        # the saved value compared.
        # 2026-12-18 (third pass): that was not the cause. The error is logged
        # while the calling event's tooltip is built, when no local variable
        # exists; it was logged for each work the judge had mastered (the
        # mastery test before it fails for the rest). Every read of a local
        # variable now sits behind has_local_variable (local_gt below).
        if f in CITE_WEAKER_WORKS:
            eff.append(f"\tsave_temporary_scope_value_as = {{ name = kehillah_din_weaker_standing value = {gst} }}")
            best_test = local_gt("scope:kehillah_din_weaker_standing", "kehillah_din_best")
        else:
            best_test = local_gt(gst, "kehillah_din_best")
        eff += [
            "\tif = {",
            f"\t\tlimit = {{ {c} {gst if f not in CITE_WEAKER_WORKS else 'scope:kehillah_din_weaker_standing'} >= 8 {best_test} }}",
            f"\t\tset_local_variable = {{ name = kehillah_din_best value = {gst} }}",
            f"\t\tscope:kehillah_din_cite_activity = {{ set_variable = {{ name = kehillah_din_cite_grounded value = flag:{f} }} "
            f"}}",
            f"		set_variable = {{ name = kehillah_din_cite_grounded_standing value = {gst} }}",
            "\t}",
        ]
        # 2026-12-22 (phase 2): another reading. The same, Authoritative, but never a code: a code
        # settles the law, it does not read it anew.
        code = code_test(f, w)
        if code != "":
            not_code = f"NOT = {{ {code} }} " if code else ""
            eff += [
                "\tif = {",
                f"\t\tlimit = {{ {c} {not_code}{gst if f not in CITE_WEAKER_WORKS else 'scope:kehillah_din_weaker_standing'} >= 8 {local_gt(gst if f not in CITE_WEAKER_WORKS else 'scope:kehillah_din_weaker_standing', 'kehillah_din_best_reading')} }}",
                f"\t\tset_local_variable = {{ name = kehillah_din_best_reading value = {gst} }}",
                f"\t\tscope:kehillah_din_cite_activity = {{ set_variable = {{ name = kehillah_din_cite_innovative value = flag:{f} }} }}",
                f"\t\tset_variable = {{ name = kehillah_din_cite_innovative_standing value = {gst} }}",
                "\t}",
            ]
    eff += ["}"]

    noncanon = [f for f in order if not works[f].get("canon") and works[f]["corpus"] != "tanakh"]

    def dispatch(name, comment, call, keys):
        lines = ["", f"# {comment}", f"{name} = {{"]
        for i, k in enumerate(keys):
            lines += [f"\t{'if' if i == 0 else 'else_if'} = {{",
                      f"\t\tlimit = {{ $SOURCE$ ?= flag:{k} }}",
                      f"\t\t{call.format(k=k)}", "\t}"]
        lines.append("}")
        return lines

    eff += dispatch("kehillah_din_record_citation_dispatch_effect",
                    "Scope: a judge in the Bet Din. The cited work ($SOURCE$, a flag) counts a "
                    "citation, once per community; canon counts nothing.",
                    "kehillah_sefer_record_citation_effect = {{ KEY = {k} }}", noncanon)
    # 2026-11-23 (Daniel: "a list afterwards of what each judge ruled and all
    # the sources cited"): one activity log entry per citation, by work.
    citeable = [f for f in order if citable(f, works[f])]
    eff += dispatch("kehillah_din_cite_log_dispatch_effect",
                    "Scope: the Bet Din activity. Logs that $JUDGE$ cited the work ($SOURCE$) "
                    "and whether the argument held ($RESULT$ = held, middling or failed).",
                    "add_activity_log_entry = {{ key = kehillah_din_cite_log_$RESULT$_{k} tags = {{ completed }} "
                    "show_in_conclusion = yes character = $JUDGE$ }}", citeable)
    # A book written in play: the log reads its title from the judge (kehillah_book_object_l_english.yml).
    eff = [line.replace("add_activity_log_entry = { key = kehillah_din_cite_log_$RESULT$_work_authored_01",
                        "$JUDGE$ = { set_variable = { name = kehillah_din_log_book value = flag:work_authored_01 } }\n\t\tadd_activity_log_entry = { key = kehillah_din_cite_log_$RESULT$_book") for line in eff]
    eff += dispatch("kehillah_din_lesser_reception_dispatch_effect",
                    "Scope: the judge who cited it (his rite). A lesser book ($SOURCE$, a flag) that persuaded gains "
                    "$AMOUNT$ reception (2026-12-22).",
                    "kehillah_standing_add_reception_effect = {{ KEY = {k} AMOUNT = $AMOUNT$ }}", noncanon)
    eff += dispatch("kehillah_din_cite_host_standing_dispatch_effect",
                    "Scope: the convening community leader; records the host rite's actual standing "
                    "of $SOURCE$ for a citation slot ($SLOT$).",
                    "scope:kehillah_din_cite_activity = {{ set_variable = {{ name = kehillah_din_cite_$SLOT$_host_standing value = scope:kehillah_din_cite_host.kehillah_lib_standing_{k} }} }}", citeable)
    log = ["l_english:", " # GENERATED by scripts/kehillah_library_catalog.py -- edit the generator."]
    for f in citeable:
        if authored(works[f]):
            continue
        name = f"$kehillah_lib_name_{f}$"
        log += [f' kehillah_din_cite_log_held_{f}_title:0 "Cited: {name}"',
                f' kehillah_din_cite_log_held_{f}:0 "[CHARACTER.GetTitledFirstName] cited {name}, and the argument held."',
                f' kehillah_din_cite_log_middling_{f}_title:0 "Cited: {name}"',
                f' kehillah_din_cite_log_middling_{f}:0 "[CHARACTER.GetTitledFirstName] cited {name}. The argument was a middling one."',
                f' kehillah_din_cite_log_failed_{f}_title:0 "Cited: {name}"',
                f' kehillah_din_cite_log_failed_{f}:0 "[CHARACTER.GetTitledFirstName] cited {name}, but the argument did not hold."']
    log += [f' kehillah_din_link_{f}:0 "#tooltip:kehillah_lib_tt_{f} #L $kehillah_lib_name_{f}$#!#!"' for f in order]
    log += [' kehillah_din_link_mishnah_broad:0 "$kehillah_din_link_work_mishnah$ ($kehillah_din_broad_lower$)"']
    write(CITE_LOG_LOC, log)
    glossable = [f for f in order if not authored(works[f]) and work_orders(f, works[f])]
    eff += ["", "# Scope: the author of a Talmudics gloss. The book covers the order of the",
            "# work it glosses ($SLOT$ his authored slot).", "kehillah_sefer_gloss_seder_dispatch_effect = {"]
    for i, f in enumerate(glossable):
        seds = work_orders(f, works[f])
        first = next(x for x in SEDER_PREFERENCE if x in seds)
        eff += [f"\t{'if' if i == 0 else 'else_if'} = {{",
                f"\t\tlimit = {{ var:kehillah_book_comment_on ?= flag:{f} }}",
                f"\t\tset_global_variable = {{ name = kehillah_wk_$SLOT$_seder value = flag:{first} }}", "\t}"]
    eff += ["\telse_if = {", "\t\tlimit = { var:kehillah_book_comment_on ?= flag:talmud_whole }",
            "\t\tset_global_variable = { name = kehillah_wk_$SLOT$_seder value = flag:shas }", "\t}", "}"]
    eff += ["", "# Scope: none. Once, for an older save: a Talmudics book written before",
            "# orders existed covers Nezikin (kehillah_sefer_migrate_save_effect).",
            "kehillah_din_seder_migrate_effect = {"]
    for f in order:
        if authored(works[f]):
            eff += ["\tif = {",
                    f"\t\tlimit = {{ has_global_variable = kehillah_wk_{f}_written global_var:kehillah_wk_{f}_genre ?= 2 "
                    f"NOT = {{ has_global_variable = kehillah_wk_{f}_seder }} }}",
                    f"\t\tset_global_variable = {{ name = kehillah_wk_{f}_seder value = flag:nezikin }}", "\t}"]
    eff.append("}")
    eff += ["", "# Scope: none. Once, for an older save (2026-12-21): a book of responsa keeps to one topic.",
            "kehillah_din_topic_migrate_effect = {"]
    for f in order:
        if authored(works[f]):
            eff += [f"\tif = {{ limit = {{ global_var:kehillah_wk_{f}_kind ?= 3 NOT = {{ has_global_variable = kehillah_wk_{f}_topic_1 }} }} "
                    f"set_global_variable = {{ name = kehillah_wk_{f}_topic_1 value = flag:loans }} remove_global_variable = kehillah_wk_{f}_seder }}"]
    eff.append("}")
    eff += case_effect_lines()
    eff += way_pick_lines(works, order)
    eff += ["", "# Scope: the citing judge, in a hidden block, with the case's topics saved. The code that settles",
            "# the case for him: the first whose depth and size are those just measured",
            "# (kehillah_din_measure_depth_grounded_effect: kehillah_din_show_grounded_depth and _broad).",
            "kehillah_din_find_code_effect = {", "\tremove_variable = kehillah_din_show_code_work"]
    for f in order:
        code = code_test(f, works[f])
        if code is not None:
            size = "has_variable = kehillah_din_show_grounded_broad"
            size = size if is_broad(f, works[f]) else f"NOT = {{ {size} }}"
            eff.append(f"\tif = {{ limit = {{ NOT = {{ has_variable = kehillah_din_show_code_work }} {size} {covers_cond(f, works[f])} {code} kehillah_lib_standing_{f} >= 8 var:kehillah_din_show_grounded_depth = {code_depth(f, works[f])} }} set_variable = {{ name = kehillah_din_show_code_work value = flag:{f} }} }}")
    eff.append("}")
    eff += bench_effect_lines(order, works)
    write(CITE_EFFECTS, eff)

    loc = list(HEADER)
    kinds = [("Grounded", "kehillah_din_cite_grounded"), ("Innovative", "kehillah_din_cite_innovative"),
             ("Conciliatory", "kehillah_din_cite_conciliatory")]
    kinds += [(f"BenchWork{n}", f"kehillah_din_bench_work_{n}") for n in range(1, BENCH_SLOTS + 1)]
    glosses = [f for f in order if authored(works[f]) or commentary_targets(works[f], works)]
    # 2026-12-21: every book the court names is a tooltip link (kehillah_din_link_<work>).
    for slot in ("Grounded", "Innovative", "Conciliatory"):
        loc += [f"KehillahDinCom{slot} = {{", "\ttype = character"]
        loc += [f"\ttext = {{ trigger = {{ var:kehillah_din_show_{slot.lower()}_com_work ?= flag:{f} }} localization_key = kehillah_din_link_{f} }}" for f in glosses]
        loc += ["\ttext = { fallback = yes localization_key = KEHILLAH_LIB_COMMISSION_UNKNOWN_WORK }", "}"]
    loc += ["KehillahDinCodeBook = {", "\ttype = character"]
    loc += [f"\ttext = {{ trigger = {{ var:kehillah_din_show_code_work ?= flag:{f} }} localization_key = kehillah_din_link_{f} }}" for f in order if code_test(f, works[f]) is not None]
    loc += ["\ttext = { fallback = yes localization_key = KEHILLAH_LIB_COMMISSION_UNKNOWN_WORK }", "}"]
    # The volume in which he knows the law of the case best, or the Mishnah when that is worth more.
    for m in ("pesak", "iyyun", "aggadah"):
        loc += [f"KehillahDinVolume{m.capitalize()} = {{", "\ttype = character"]
        if m != "aggadah":
            loc += [f"\ttext = {{ trigger = {{ kehillah_din_topic_{m}_broad_trigger = yes }} localization_key = kehillah_din_link_mishnah_broad }}"]
        loc += [f"\ttext = {{ trigger = {{ kehillah_din_in_order_trigger = {{ ORDER = {o} }} kehillah_reading_{f}_{m}_depth >= 1 kehillah_reading_{f}_{m}_depth = kehillah_din_topic_{m}_value }} localization_key = kehillah_din_link_{f} }}"
                for o in SEDARIM for f in (f"work_bavli_{o}", f"work_yerushalmi_{o}") if f in works]
        loc += ["\ttext = { fallback = yes localization_key = kehillah_din_link_work_mishnah }", "}"]
    for kind, var in kinds:
        loc += [f"KehillahDin{kind} = {{" if kind.startswith("Bench") else f"KehillahDinCite{kind} = {{",
                "\ttype = character"]
        for f in order:
            loc += ["\ttext = {", "\t\ttrigger = {",
                    f"\t\t\tinvolved_activity ?= {{ var:{var} ?= flag:{f} }}",
                    "\t\t}", f"\t\tlocalization_key = kehillah_din_link_{f}", "\t}"]
        loc += ["\ttext = {", "\t\tfallback = yes", "\t\tlocalization_key = KEHILLAH_LIB_COMMISSION_UNKNOWN_WORK", "\t}", "}"]
    write(CITE_CUSTOM_LOC, loc)


# ---------------------------------------------------------------------------
# Sermons cite Parshanut works by kind (2026-11-11,
# docs/spec/2026-11-11-rulings-sermons-and-gates.md section 3)
# ---------------------------------------------------------------------------

# Which kinds of Parshanut fit each sermon topic. A grammar fits any topic.
SERMON_TOPICS = {
    "portion": ("torah", "torah_commentary", "targum", "midrash"),
    "comfort": ("writings", "midrash", "prophets", "poetry"),
    "tzedakah": ("writings", "midrash"),
    "peace": ("prophets", "writings"),
    "hidden": (),
    "guest": ("torah", "torah_commentary", "targum", "midrash"),
    "appeal": ("writings", "midrash"),
}
# 2026-12-21: and which forms of book (scripts/kehillah_book_forms.py). 2026-12-22
# (docs/spec/2026-12-22-sermon-delivery.md): neighbours and trouble are one subject, comfort; books of
# thought are quoted where Philosophy helps; hidden things have the mystical books.
SERMON_FORMS = {
    "ethics": ("comfort", "tzedakah", "appeal"), "liturgy": ("peace", "comfort"),
    "apologetic": ("comfort", "guest"), "poetry": ("comfort", "guest"),
    "philosophy_rationalist": ("comfort", "peace"), "theology": ("comfort", "peace"),
    "mysticism": ("hidden",),
}
# A grammar serves any subject read from the words themselves.
SERMON_GRAMMAR = tuple(t for t in SERMON_TOPICS if t != "hidden")
# A book written in play: its form, the subjects it fits, and the kind a book from before has.
AUTHORED_SERMON_FORMS = {
    "torah": ("portion", "guest"), "midrash": ("portion", "comfort", "tzedakah", "guest", "appeal"),
    "grammar": SERMON_GRAMMAR, "poetry": ("comfort", "guest"), "ethics": SERMON_FORMS["ethics"],
    "devotion": SERMON_FORMS["ethics"], "siddur": SERMON_FORMS["liturgy"], "disputation": SERMON_FORMS["apologetic"],
    "mystical": SERMON_FORMS["mysticism"],
}
AUTHORED_SERMON_KINDS = {1: ("portion", "guest"), 6: ("comfort", "guest")}
# Some subjects are matters of law too. A book that fits only so is quoted for its ruling, where no
# newer book on the subject stands beside the first.
SERMON_LAW = {"tzedakah": ("charity",), "appeal": ("charity",), "comfort": ("neighbours", "fasts", "captives"),
              "peace": ("kingdom",)}
# The portion, in the season of a festival he keeps: that festival's laws. The seasons are the
# holiday system's own (jewish_holiday_season_*, scripts/kehillah_holiday_revision_build.py).
SERMON_SEASONS = {"passover": "pesach", "weeks": "festivals", "booths": "festivals",
                  "seventh_month": "high_holy_days", "atonement": "high_holy_days"}


def any_of(conds):
    conds = list(conds)
    return conds[0] if len(conds) == 1 else "OR = { " + " ".join(conds) + " }"


def sermon_fit_cond(f, w, topic):
    """Preacher-scope trigger lines: he has mastered f, and f is a book to preach this subject from."""
    m = held(f, "", "kehillah_mastered_works")
    if authored(w):
        forms = [f"global_var:kehillah_wk_{f}_form ?= flag:{form}" for form, ts in AUTHORED_SERMON_FORMS.items() if topic in ts]
        kinds = [f"AND = {{ NOT = {{ has_global_variable = kehillah_wk_{f}_form }} global_var:kehillah_wk_{f}_kind ?= {k} }}"
                 for k, ts in AUTHORED_SERMON_KINDS.items() if topic in ts]
        return f"{any_of(forms + kinds)} {m}"
    kinds = set(w.get("kinds", []))
    if kinds & set(SERMON_TOPICS[topic]) or "grammar" in kinds and topic in SERMON_GRAMMAR or topic in SERMON_FORMS.get(w.get("form"), ()):
        return m
    return None


def sermon_law_cond(f, w, topic):
    """Preacher-scope trigger lines: he has mastered f, and f rules on what this subject is about."""
    m = held(f, "", "kehillah_mastered_works")

    def covers(law):
        if authored(w):
            return " ".join(f"global_var:kehillah_wk_{f}_topic_{n} ?= flag:{t}" for t in law for n in (1, 2))
        return "always" if set(law) & set(work_topics(f, w)) else None
    if topic == "portion":
        seasons = []
        for season, law in SERMON_SEASONS.items():
            c = covers((law,))
            test = f"jewish_holiday_season_{season}_trigger = yes"
            if c:
                seasons.append(test if c == "always" else f"AND = {{ {test} OR = {{ {c} }} }}")
        return f"{m} {any_of(seasons)}" if seasons else None
    c = covers(SERMON_LAW[topic]) if topic in SERMON_LAW else None
    return None if not c else m if c == "always" else f"{m} OR = {{ {c} }}"


def write_sermon_files(order, works):
    eff = HEADER + [
        "# The books a sermon quotes (2026-12-22, docs/spec/2026-12-22-sermon-delivery.md section 5).",
        "# Scope: the preacher; scope:kehillah_sermon_holder the character the sermon belongs to",
        "# (the community's leader, or the maggid). Among the books he has read that suit the",
        "# subject, sets on the holder:",
        "#   kehillah_sermon_cited_1  the highest standing in his rite;",
        "#   kehillah_sermon_cited_2  another: below Esteemed, not canon, the newest; or, where",
        "#                            there is none, one that only rules on the subject.",
        "# Run from a hidden event: it reads local variables.",
    ]
    for topic in SERMON_TOPICS:
        eff += [
            f"kehillah_sermon_pick_{topic}_effect = {{",
            "\tscope:kehillah_sermon_holder = {",
            "\t\tremove_variable = kehillah_sermon_cited_1",
            "\t\tremove_variable = kehillah_sermon_cited_2",
            "\t}",
            "\tset_local_variable = { name = kehillah_sermon_best value = -1 }",
            "\tset_local_variable = { name = kehillah_sermon_newest value = -1 }",
        ]
        fits = [(f, sermon_fit_cond(f, works[f], topic)) for f in order]
        fits = [(f, c) for f, c in fits if c]
        for f, c in fits:
            st = f"kehillah_lib_standing_{f}"
            eff += [f"\tif = {{ limit = {{ {c} {st} > local_var:kehillah_sermon_best }} "
                    f"set_local_variable = {{ name = kehillah_sermon_best value = {st} }} "
                    f"scope:kehillah_sermon_holder = {{ set_variable = {{ name = kehillah_sermon_cited_1 value = flag:{f} }} }} }}"]
        for f, c in fits:
            if works[f].get("canon"):
                continue
            st, yr = f"kehillah_lib_standing_{f}", f"kehillah_lib_year_{f}"
            eff += [f"\tif = {{ limit = {{ {c} {st} <= 6 {yr} > local_var:kehillah_sermon_newest "
                    f"NOT = {{ scope:kehillah_sermon_holder.var:kehillah_sermon_cited_1 ?= flag:{f} }} }} "
                    f"set_local_variable = {{ name = kehillah_sermon_newest value = {yr} }} "
                    f"scope:kehillah_sermon_holder = {{ set_variable = {{ name = kehillah_sermon_cited_2 value = flag:{f} }} }} }}"]
        law = [(f, sermon_law_cond(f, works[f], topic)) for f in order if not sermon_fit_cond(f, works[f], topic) or authored(works[f])]
        law = [(f, c) for f, c in law if c]
        if law:
            eff += ["\tif = {", "\t\tlimit = { scope:kehillah_sermon_holder = { NOT = { has_variable = kehillah_sermon_cited_2 } } }",
                    "\t\tset_local_variable = { name = kehillah_sermon_law value = -1 }"]
            eff += [f"\t\tif = {{ limit = {{ {c} NOT = {{ scope:kehillah_sermon_holder.var:kehillah_sermon_cited_1 ?= flag:{f} }} "
                    f"kehillah_lib_standing_{f} > local_var:kehillah_sermon_law }} set_local_variable = {{ name = kehillah_sermon_law value = kehillah_lib_standing_{f} }} "
                    f"scope:kehillah_sermon_holder = {{ set_variable = {{ name = kehillah_sermon_cited_2 value = flag:{f} }} }} }}"
                    for f, c in law]
            eff += ["\t\tif = {", "\t\t\tlimit = { scope:kehillah_sermon_holder = { has_variable = kehillah_sermon_cited_2 NOT = { has_variable = kehillah_sermon_cited_1 } } }",
                    "\t\t\tscope:kehillah_sermon_holder = {", "\t\t\t\tset_variable = { name = kehillah_sermon_cited_1 value = var:kehillah_sermon_cited_2 }",
                    "\t\t\t\tremove_variable = kehillah_sermon_cited_2", "\t\t\t}", "\t\t}", "\t}"]
        eff += ["}"]

    # Parshanut works a sermon can count toward their Authoritative gate.
    countable = [f for f in order if not works[f].get("canon")
                 and (authored(works[f]) or works[f].get("kinds"))]
    eff += ["", "# Scope: the preacher; scope:kehillah_sermon_title the community that heard",
            "# him. The cited work ($SOURCE$, a flag) counts a sermon toward its standing,",
            "# once per community; canon counts nothing.",
            "kehillah_sermon_record_preached_dispatch_effect = {"]
    for i, f in enumerate(countable):
        eff += [f"\t{'if' if i == 0 else 'else_if'} = {{",
                f"\t\tlimit = {{ $SOURCE$ ?= flag:{f} }}",
                f"\t\tkehillah_sermon_record_preached_effect = {{ KEY = {f} }}", "\t}"]
    eff.append("}")
    write(SERMON_EFFECTS, eff)


# ---------------------------------------------------------------------------
# Machshavah changes minds (2026-11-11,
# docs/spec/2026-11-11-rulings-sermons-and-gates.md section 4)
# ---------------------------------------------------------------------------

def write_minds_files(order, works):
    eff = HEADER + [
        "# Machshavah changes minds (2026-11-11). kehillah_minds_pick_<work>_effect,",
        "# scope the reader who has just mastered it: var:kehillah_minds_argues, the",
        "# first tenet the work argues for that is still open to him (kehillah_minds_",
        "# tenet_open_trigger), and _argues_flag, its flag; neither is set when every",
        "# one is his already. Defined for every work so a caller can pass any key;",
        "# only Machshavah books argue in this way.",
    ]
    for f in order:
        w = works[f]
        eff.append(f"kehillah_minds_pick_{f}_effect = {{")
        eff.append("\tkehillah_minds_forget_effect = yes")
        # (the tenet, its flag)
        argued = ([(own_tenet(f), f"global_var:kehillah_wk_{f}_tenet")] if authored(w)
                  else [(f"tenet:{t}", f"flag:{t}") for t in w.get("argues_for", [])] if w["genre"] == "hashkafa" else [])
        for t, flag in argued:
            there = f"exists = {t} " if authored(w) else "NOT = { has_variable = kehillah_minds_argues } " if len(argued) > 1 else ""
            eff += ["\tif = {",
                    f"\t\tlimit = {{ {there}kehillah_minds_tenet_open_trigger = {{ TENET = {t} }} }}",
                    f"\t\tset_variable = {{ name = kehillah_minds_argues value = {t} }}",
                    f"\t\tset_variable = {{ name = kehillah_minds_argues_flag value = {flag} }}", "\t}"]
        eff.append("}")
    keys = [f for f in order if authored(works[f]) or works[f]["genre"] == "hashkafa"]
    eff += ["", "# Scope: the reader whose mind a work changed ($SOURCE$, a flag): it counts",
            "# toward the work's Authoritative gate (kehillah_minds_count_effect).",
            "kehillah_minds_count_dispatch_effect = {"]
    for i, f in enumerate(keys):
        eff += [f"\t{'if' if i == 0 else 'else_if'} = {{",
                f"\t\tlimit = {{ $SOURCE$ ?= flag:{f} }}",
                f"\t\tkehillah_minds_count_effect = {{ KEY = {f} }}", "\t}"]
    eff.append("}")
    write(MINDS_EFFECTS, eff)
    write(MINDS_CUSTOM_LOC, list(HEADER) + work_name_custom_loc(order, "KehillahMindsWork", "kehillah_minds_work"))
    # 2026-12-14 study rework, stage 3: what each book pays on its first Read (C, D).
    from kehillah_book_forms import write_read_rewards, write_card_lines
    write_read_rewards(order, ROOT / "common/scripted_effects/kehillah_book_read_generated_effects.txt")
    # Stage 5 (F): the reading concepts and what the book card says a book gives.
    from kehillah_reading_traditions import FAMILY, FAMILY_NAME, SHORT_NAME
    from kehillah_mastery_methods import METHODS
    write_card_lines(ROOT, order, METHODS, SHORT_NAME, FAMILY, FAMILY_NAME,
                     {f: court_line(f, works[f]) for f in order if not authored(works[f])})


# ---------------------------------------------------------------------------
# Reviews: haskamah and cherem on books (2026-11-11,
# docs/spec/2026-11-11-reviews-and-cherem.md section 1)
# ---------------------------------------------------------------------------

def reviewable(w):
    return not w.get("canon") and w["corpus"] != "tanakh"


def write_review_files(order, works):
    trig = HEADER + [
        "# Reviews (2026-11-11). Scope: the would-be reviewer. Defined for every work so",
        "# a caller can pass any key; canon and the Tanakh are never reviewed.",
        "#   kehillah_review_can_cherem_<work>_trigger    he may pronounce a cherem on it",
        "#   kehillah_review_can_haskamah_<work>_trigger  ... and give it a haskamah (mastered)",
        "#   kehillah_review_objects_<work>_trigger      it argues against what he holds",
    ]
    for f in order:
        w = works[f]
        if not reviewable(w):
            for t in ("can_cherem", "can_haskamah", "objects", "haskamah_window"):
                trig.append(f"kehillah_review_{t}_{f}_trigger = {{ always = no }}")
            continue
        base = ["\tkehillah_review_reviewer_trigger = yes"]
        base += avail_lines(f, w, "\t")
        base += [f"\tNOT = {{ {held(f, '', 'kehillah_reviewed_works')} }}"]
        if needs_writing(w):
            base += [f"\tNOT = {{ global_var:kehillah_wk_{f}_author ?= this }}"]
        trig += [f"kehillah_review_can_cherem_{f}_trigger = {{"] + base + ["}"]
        trig += [f"kehillah_review_can_haskamah_{f}_trigger = {{",
                 f"\tkehillah_review_can_cherem_{f}_trigger = yes",
                 f"\t{held(f, '', 'kehillah_mastered_works')}",
                 f"\tkehillah_review_haskamah_window_{f}_trigger = yes", "}"]
        trig += [f"kehillah_review_haskamah_window_{f}_trigger = {{",
                 f"\tkehillah_lib_standing_{f} >= 4",
                 f"\tkehillah_lib_standing_{f} <= 7",
                 f"\tcurrent_year <= {{ value = kehillah_lib_year_{f} add = kehillah_review_haskamah_years }}", "}"]
        trig += [f"kehillah_review_objects_{f}_trigger = {{", "\tOR = {",
                 f"\t\tkehillah_lib_tenet_fit_{f} = -1",
                 f"\t\tkehillah_sefer_work_heterodox_{f}_trigger = yes", "\t}", "}"]
    keys = [f for f in order if reviewable(works[f])]
    trig += ["", "# Validate a petition's saved work again when the player responds.",
             "kehillah_review_petition_valid_trigger = {", "\tOR = {"]
    for f in keys:
        trig.append(f"\t\tAND = {{ $WORK$ ?= flag:{f} kehillah_review_can_$MODE$_{f}_trigger = yes }}")
    trig += ["\t}", "}"]
    write(REVIEW_TRIGGERS, trig)

    eff = HEADER + [
        "# Reviews (2026-11-11). Dispatchers from a work flag ($SOURCE$) to the",
        "# review effects (common/scripted_effects/kehillah_review_effects.txt).",
        "kehillah_review_haskamah_dispatch_effect = {",
    ]
    for i, f in enumerate(keys):
        eff += [f"\t{'if' if i == 0 else 'else_if'} = {{", f"\t\tlimit = {{ $SOURCE$ ?= flag:{f} }}",
                f"\t\tkehillah_review_haskamah_effect = {{ KEY = {f} }}", "\t}"]
    eff += ["}", "", "kehillah_review_cherem_dispatch_effect = {"]
    for i, f in enumerate(keys):
        eff += [f"\t{'if' if i == 0 else 'else_if'} = {{", f"\t\tlimit = {{ $SOURCE$ ?= flag:{f} }}",
                f"\t\tkehillah_review_cherem_effect = {{ KEY = {f} READ = $READ$ }}", "\t}"]
    eff += ["}", "",
            "# Scope: a reader in the Learn Torah scheme. var:kehillah_review_work is the",
            "# work he is reading (kehillah_study_current_work_id) when it argues against",
            "# what he holds and he may still pronounce a cherem on it.",
            "kehillah_review_current_objection_effect = {",
            "\tremove_variable = kehillah_review_work"]
    first = True
    for n, f in numbered(order):
        if not reviewable(works[f]):
            continue
        eff += [f"\t{'if' if first else 'else_if'} = {{",
                f"\t\tlimit = {{ var:kehillah_study_current_work_id = {n} kehillah_review_can_cherem_{f}_trigger = yes kehillah_review_objects_{f}_trigger = yes }}",
                f"\t\tset_variable = {{ name = kehillah_review_work value = flag:{f} }}", "\t}"]
        first = False
    eff.append("}")
    write(REVIEW_EFFECTS, eff)

    gui = HEADER + [
        "# Reviews (2026-11-11): the work page's Give a Haskamah and Pronounce a Cherem",
        "# buttons (gui/kehillah_domicile_library.gui). Scope: the player.",
    ]
    for f in order:
        w = works[f]
        if not reviewable(w):
            for t in ("haskamah", "cherem"):
                gui += [f"kehillah_review_{t}_{f} = {{", "\tscope = character",
                        "\tis_shown = { always = no }", "\teffect = { }", "}"]
            continue
        gui += [
            f"kehillah_review_haskamah_{f} = {{", "\tscope = character",
            "\tis_shown = { kehillah_review_reviewer_trigger = yes }",
            "\tis_valid = {",
            f"\t\tcustom_description = {{ text = KEHILLAH_REVIEW_REQ_NOT_REVIEWED NOT = {{ {held(f, '', 'kehillah_reviewed_works')} }} }}",
            f"\t\tcustom_description = {{ text = KEHILLAH_REVIEW_REQ_MASTERED {held(f, '', 'kehillah_mastered_works')} }}",
            f"\t\tcustom_description = {{ text = KEHILLAH_REVIEW_REQ_WINDOW kehillah_review_haskamah_window_{f}_trigger = yes }}",
            f"\t\tkehillah_review_can_haskamah_{f}_trigger = yes",
            "\t}",
            "\teffect = {",
            f"\t\tset_variable = {{ name = kehillah_review_work value = flag:{f} }}",
            "\t\ttrigger_event = kehillah_review.0001",
            "\t}",
            "}",
            f"kehillah_review_cherem_{f} = {{", "\tscope = character",
            "\tis_shown = { kehillah_review_reviewer_trigger = yes }",
            "\tis_valid = {",
            f"\t\tcustom_description = {{ text = KEHILLAH_REVIEW_REQ_NOT_REVIEWED NOT = {{ {held(f, '', 'kehillah_reviewed_works')} }} }}",
            f"\t\tkehillah_review_can_cherem_{f}_trigger = yes",
            "\t}",
            "\teffect = {",
            f"\t\tset_variable = {{ name = kehillah_review_work value = flag:{f} }}",
            "\t\ttrigger_event = kehillah_review.0002",
            "\t}",
            "}",
        ]
    write(REVIEW_GUI, gui)
    write(REVIEW_CUSTOM_LOC, list(HEADER)
          + work_name_custom_loc(order, "KehillahReviewWork", "kehillah_review_work")
          + work_name_custom_loc(order, "KehillahReviewPetitionWork", "kehillah_review_petition_work"))


# ---------------------------------------------------------------------------
# A reviewer's stance on a book (2026-11-11, Daniel: "consider using vanilla
# systems for tenet opposition"). Built from vanilla's own measures: his rite's
# status of each tenet the book argues for, his personal tenets, and the 1.20
# spiritual-fulfillment fit of the tenet with his virtues and sins
# (expected_tenet_fulfillment_change), which is how rival tenets clash; then
# faith hostility for a book of the other tradition, and the author.
# ---------------------------------------------------------------------------

def stance_for_lines(t, ind):
    """t: tenet:<id>, or what holds a tenet."""
    fit = f'"expected_tenet_fulfillment_change({t})"'
    return [
        f"{ind}if = {{ limit = {{ rite ?= {{ has_tenet_status = {{ tenet = {t} status = core }} }} }} add = kehillah_review_stance_core }}",
        f"{ind}else_if = {{ limit = {{ rite ?= {{ has_tenet_status = {{ tenet = {t} status = permitted }} }} }} add = kehillah_review_stance_permitted }}",
        f"{ind}else_if = {{ limit = {{ rite ?= {{ has_tenet_status = {{ tenet = {t} status = prohibited }} }} }} add = kehillah_review_stance_prohibited }}",
        f"{ind}if = {{ limit = {{ has_personal_tenet = {t} }} add = kehillah_review_stance_personal }}",
        f"{ind}else_if = {{ limit = {{ is_target_in_variable_list = {{ name = kehillah_leanings target = {t} }} }} add = kehillah_review_stance_leaning }}",
        f"{ind}if = {{ limit = {{ {fit} > 10 }} add = kehillah_review_stance_fits_well }}",
        f"{ind}else_if = {{ limit = {{ {fit} > 0 }} add = kehillah_review_stance_fits }}",
        f"{ind}else_if = {{ limit = {{ {fit} < -10 }} add = kehillah_review_stance_clashes_badly }}",
        f"{ind}else_if = {{ limit = {{ {fit} < 0 }} add = kehillah_review_stance_clashes }}",
    ]



def write_cherem_files(order, works):
    """Teshuvah (2026-11-11): the penitent gives up every book in his library
    that his rite has Banned or put under Anathema."""
    keys = [f for f in order if reviewable(works[f])]

    def forbidden(f):
        return (f"{held(f)} scope:kehillah_cherem_penitent = {{ kehillah_lib_standing_{f} <= 1 }}")

    trig = list(HEADER) + [
        "# Title scope: a library; scope:kehillah_cherem_penitent its holder. It",
        "# holds a book his rite has Banned (1) or put under Anathema (0).",
        "kehillah_cherem_library_holds_forbidden_trigger = {",
        "\tOR = {",
    ]
    trig += [f"\t\tAND = {{ {forbidden(f)} }}" for f in keys]
    trig += ["\t}", "}"]
    write(CHEREM_TRIGGERS, trig)

    eff = list(HEADER) + [
        "# Title scope: a library; scope:kehillah_cherem_penitent its holder, who",
        "# does teshuvah. Every book his rite has Banned or put under Anathema leaves",
        "# the library for good (not to the ransom pool).",
        "kehillah_cherem_surrender_forbidden_effect = {",
    ]
    for f in keys:
        eff += ["\tif = {",
                f"\t\tlimit = {{ {forbidden(f)} }}",
                f"\t\tremove_list_variable = {{ name = kehillah_library_works target = flag:{f} }}",
                "\t}"]
    eff.append("}")
    write(CHEREM_EFFECTS, eff)

    # 2026-11-11: a judge of a teshuvah opposes the book that brought the ban
    # (the reviews' stance, at kehillah_teshuvah_zeal_stance or below).
    trig += ["", "# Scope: a judge; scope:kehillah_teshuvah_penitent.var:kehillah_cherem_cause_work",
             "# names the book that brought the ban.",
             "kehillah_cherem_judge_opposes_cause_trigger = {", "	OR = {"]
    for f in keys:
        trig.append(f"		AND = {{ scope:kehillah_teshuvah_penitent.var:kehillah_cherem_cause_work ?= flag:{f} "
                    f"kehillah_review_stance_{f}_value <= kehillah_teshuvah_zeal_stance }}")
    trig += ["	}", "}"]
    write(CHEREM_TRIGGERS, trig)

def write_stance_values(order, works):
    out = HEADER + [
        "# A reviewer's stance on each work (2026-11-11), -100 to 100. Scope: the",
        "# reviewer. Terms in common/script_values/kehillah_review_values.txt.",
    ]
    tradition_faith = {"rabbanite": "faith:rabbinic_faith", "karaite": "faith:karaism"}
    for f in order:
        w = works[f]
        out.append(f"kehillah_review_stance_{f}_value = {{")
        out.append("\tvalue = 0")
        if reviewable(w):
            if authored(w):
                out += [f"\tif = {{ limit = {{ exists = {own_tenet(f)} }}", *stance_for_lines(own_tenet(f), "\t\t"), "\t}"]
            out += [f"\tadd = kehillah_review_stance_of_{t}" for t in w.get("argues_for", [])]
            for t in w.get("argues_against", []):
                out += [f"\tif = {{ limit = {{ rite ?= {{ has_tenet_status = {{ tenet = {t} status = core }} }} }} add = kehillah_review_stance_against_core }}",
                        f"\tif = {{ limit = {{ has_personal_tenet = {t} }} add = kehillah_review_stance_against_personal }}"]
            tf = tradition_faith.get(w.get("tradition", ""))
            if tf and not authored(w):
                out += [f"\tif = {{ limit = {{ faith = {{ faith_hostility_level = {{ target = {tf} value >= 1 }} }} }} add = kehillah_review_stance_hostile_faith }}",
                        f"\tif = {{ limit = {{ faith = {{ faith_hostility_level = {{ target = {tf} value >= 2 }} }} }} add = kehillah_review_stance_hostile_faith }}",
                        f"\tif = {{ limit = {{ faith = {{ faith_hostility_level = {{ target = {tf} value >= 3 }} }} }} add = kehillah_review_stance_hostile_faith }}"]
            if needs_writing(w):
                a = f"global_var:kehillah_wk_{f}_author"
                out += [f"\tif = {{ limit = {{ exists = {a} {a} = {{ is_alive = yes }} NOT = {{ {a} = this }} }}",
                        f"\t\tif = {{ limit = {{ has_relation_rival = {a} }} add = kehillah_review_stance_rival }}",
                        f"\t\telse_if = {{ limit = {{ has_relation_friend = {a} }} add = kehillah_review_stance_friend }}",
                        f"\t\tif = {{ limit = {{ opinion = {{ target = {a} value >= 40 }} }} add = kehillah_review_stance_likes_author }}",
                        f"\t\telse_if = {{ limit = {{ opinion = {{ target = {a} value <= -40 }} }} add = kehillah_review_stance_dislikes_author }}",
                        "\t}"]
            out += ["\tif = { limit = { has_trait = zealous } multiply = kehillah_review_stance_zealous_mult }",
                    "\tmin = -100", "\tmax = 100"]
        out.append("}")
    # 2026-12-23: written once per tenet, like the ceilings (kehillah_lib_ceiling_of_<tenet>).
    out += ["", "# One tenet's share of a reviewer's stance on a book that argues for it. Scope: the reviewer."]
    for t in argued_tenets(order, works):
        out += [f"kehillah_review_stance_of_{t} = {{", "\tvalue = 0", *stance_for_lines(f"tenet:{t}", "\t"), "}"]
    write(STANCE_VALUES, out)

    # Dispatchers and the yearly pass, appended to the review effects.
    keys = [f for f in order if reviewable(works[f])]
    eff = list(HEADER) + [
        "# AI reviews (2026-11-11). Dispatchers from a work flag ($SOURCE$).",
    ]
    for name, call in (
            ("kehillah_review_pick_approver_dispatch_effect", "kehillah_review_pick_approver_effect = {{ KEY = {k} }}"),
            ("kehillah_review_approver_reads_dispatch_effect", "kehillah_review_approver_reads_effect = {{ KEY = {k} }}"),
            ("kehillah_review_approver_decides_dispatch_effect", "kehillah_review_approver_decides_effect = {{ KEY = {k} }}"),
            ("kehillah_review_ai_reading_dispatch_effect", "kehillah_review_ai_reading_effect = {{ KEY = {k} }}"),
            # 2026-11-11 cherem track: teshuvah renounces the book that caused it.
            ("kehillah_cherem_renounce_dispatch_effect", "kehillah_cherem_renounce_effect = {{ KEY = {k} }}")):
        eff += ["", f"{name} = {{"]
        for i, f in enumerate(keys):
            eff += [f"\t{'if' if i == 0 else 'else_if'} = {{", f"\t\tlimit = {{ $SOURCE$ ?= flag:{f} }}",
                    f"\t\t{call.format(k=f)}", "\t}"]
        eff.append("}")
    eff += ["", "# Scope: none. Yearly: a book written in the last 50 years may draw a cherem",
            "# from a scholar who has not read it but opposes what it argues for",
            "# (kehillah_review_unread_effect), at most kehillah_review_unread_cap a year.",
            "kehillah_review_yearly_unread_effect = {",
            "\tset_global_variable = { name = kehillah_review_unread_this_year value = 0 }"]
    for f in keys:
        if not needs_writing(works[f]):
            continue
        eff += ["\tif = {",
                f"\t\tlimit = {{ has_global_variable = kehillah_wk_{f}_written current_year <= {{ value = kehillah_lib_year_{f} add = kehillah_review_haskamah_years }} "
                "global_var:kehillah_review_unread_this_year < kehillah_review_unread_cap }",
                f"\t\tkehillah_review_unread_effect = {{ KEY = {f} }}", "\t}"]
    eff.append("}")
    write(REVIEW_AI_EFFECTS, eff)


if __name__ == "__main__":
    order, works = load()
    if "--coverage" in sys.argv:
        coverage_report(order, works)
        raise SystemExit
    write_author_cache()
    write_values(order, works)
    write_standing_values(order, works)
    write_triggers(order, works)
    write_study_effects(order, works)
    write_study_gui(order, works)
    write_readers_gui(order)
    write_card_loc(order, works)
    write_actions_gui(order, works)
    write_loc(order, works)
    write_prose_loc(order, works)
    write_commentary_index(order, works)
    write_commentary_uses(works)
    write_authored_custom_loc(order, works)
    write_acquisition_effects(order, works)
    write_catalog_list_effects(order, works)
    write_acquisition_gui(order, works)
    write_acquisition_custom_loc(order)
    write_missing_foundation_files(order)
    write_journey_gui(order)
    write_journey_effects(order, works)
    write_journey_custom_loc(order)
    write_study_custom_loc(order, works)
    write_shelf_values(order, works)
    # Book portraits are visual metadata; keep them in step with new catalog works.
    from kehillah_generate_sefer_portraits import write_portrait_values
    write_portrait_values(order, works)
    write_shelf_effects(order, works)
    write_ledger_loc(order, works)
    write_language_files(order, works)
    cores = {f for f in order if is_core(f) and f in profiles_for(works, commentary_targets)}
    write_methods(ROOT, write, HEADER, profiles_for(works, commentary_targets), order, works)
    write_citation_files(order, works)
    from kehillah_generate_argument_panel_loc import generate as generate_argument_panel_loc
    generate_argument_panel_loc()
    write_sermon_files(order, works)
    write_minds_files(order, works)
    write_review_files(order, works)
    write_stance_values(order, works)
    write_cherem_files(order, works)
    # 2026-12-15 study rework, stage 5 part 2 (F2 blocks 3-4): read back the chance chain and the
    # slot values written above, so these run last.
    from kehillah_track_chance import track_profiles, write_track_chances, write_track_slots
    from kehillah_chance_hovers import write_hovers
    from kehillah_mastery_methods import METHODS
    write_track_chances(ROOT, METHODS)
    write_hovers(ROOT, write, HEADER, order, works, cores, track_profiles(ROOT, METHODS))
    write_track_slots(ROOT, METHODS)
    from kehillah_study_option_tooltips import generate as generate_study_option_tooltips
    generate_study_option_tooltips(ROOT)
    from kehillah_study_flow import generate as generate_study_flow
    from kehillah_study_guidance import generate as generate_study_guidance
    from kehillah_study_narrative import apply as apply_study_narrative
    generate_study_flow(ROOT)
    generate_study_guidance()
    apply_study_narrative(ROOT)
    print(f"{len(order)} works -> catalog, standing, study, triggers, GUI and loc")
