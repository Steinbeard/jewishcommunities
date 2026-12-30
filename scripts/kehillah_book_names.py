"""What a book written in play can be called, and the check that no two are called the same (2026-12-28).

Used by kehillah_writing_sparks.py. The openings that go before an author's name (PATTERNS, and
PATTERNS_OF_KIND for some kinds of book) and the titles picked by hand (PHRASES) stand in kehillah_writing_niches.py. Here are the titles put together
from two words, as most Hebrew titles were: a word from HEADS ("Gates of") and one from the TAILS of
the book's kind ("Understanding"): Sha'arei Binah. docs/implementation/2026-12-24-books-as-objects.md
"""
from __future__ import annotations
import json, re, unicodedata
from pathlib import Path
import kehillah_book_subjects as subjects
import kehillah_writing_niches as N

ROOT = Path(__file__).resolve().parents[1]
# id: (Hebrew, English). GetFlagName translates a flag that shares its name with one of the game's texts, so
# every id has a prefix no text begins with.
HEADS = {
    "hd_or": ("Or", "Light of"), "hd_ner": ("Ner", "Lamp of"), "hd_menorat": ("Menorat", "Candelabrum of"),
    "hd_shaarei": ("Sha'arei", "Gates of"), "hd_derekh": ("Derekh", "Way of"), "hd_netivot": ("Netivot", "Paths of"),
    "hd_orhot": ("Orhot", "Roads of"), "hd_keter": ("Keter", "Crown of"), "hd_ateret": ("Ateret", "Diadem of"),
    "hd_beer": ("Be'er", "Well of"), "hd_maayan": ("Ma'ayan", "Spring of"), "hd_mekor": ("Mekor", "Source of"),
    "hd_ohel": ("Ohel", "Tent of"), "hd_heikhal": ("Heikhal", "Palace of"), "hd_mishkan": ("Mishkan", "Dwelling of"),
    "hd_migdal": ("Migdal", "Tower of"), "hd_otzar": ("Otzar", "Treasury of"), "hd_ginzei": ("Ginzei", "Hidden Treasures of"),
    "hd_yesod": ("Yesod", "Foundation of"), "hd_leket": ("Leket", "Gleanings of"), "hd_pri": ("Pri", "Fruit of"),
    "hd_etz": ("Etz", "Tree of"), "hd_perah": ("Perah", "Flower of"), "hd_gan": ("Gan", "Garden of"),
    "hd_pardes": ("Pardes", "Orchard of"), "hd_tzeror": ("Tzeror", "Bundle of"), "hd_shulhan": ("Shulhan", "Table of"),
    "hd_minhat": ("Minhat", "Offering of"), "hd_imrei": ("Imrei", "Sayings of"), "hd_tiferet": ("Tiferet", "Glory of"),
}
# By pool (N.POOL_OF_FORM). Each goes with every head. None is a first name: "Tiferet Yisrael" would be a
# book by a man called Yisrael.
TAILS = {
    "scripture": {"tl_torah": ("ha-Torah", "the Torah"), "tl_mikra": ("ha-Mikra", "Scripture"), "tl_derash": ("ha-Derash", "Exposition"),
                  "tl_pesukim": ("ha-Pesukim", "the Verses"), "tl_horev": ("Horev", "Horeb"), "tl_berit": ("ha-Berit", "the Covenant"),
                  "tl_neviim": ("ha-Nevi'im", "the Prophets"), "tl_kedumim": ("Kedumim", "the Ancients"), "tl_daat": ("Da'at", "Knowledge"),
                  "tl_zahav": ("Zahav", "Gold"), "tl_shefer": ("Shefer", "Beauty"), "tl_sapir": ("Sapir", "Sapphire")},
    "talmud": {"tl_talmud": ("ha-Talmud", "the Talmud"), "tl_gemara": ("ha-Gemara", "the Gemara"), "tl_mishnah": ("ha-Mishnah", "the Mishnah"),
               "tl_hakhamim": ("Hakhamim", "the Sages"), "tl_zekenim": ("Zekenim", "the Elders"), "tl_iyyun": ("ha-Iyyun", "Close Study"),
               "tl_binah": ("Binah", "Understanding"), "tl_tevunah": ("Tevunah", "Discernment"), "tl_yeshivah": ("ha-Yeshivah", "the Yeshivah"),
               "tl_sofrim": ("Sofrim", "the Scribes"), "tl_tannaim": ("ha-Tanna'im", "the Tanna'im"), "tl_amoraim": ("ha-Amora'im", "the Amora'im")},
    "law": {"tl_halakhah": ("ha-Halakhah", "the Law"), "tl_din": ("ha-Din", "Judgment"), "tl_mishpat": ("Mishpat", "Justice"),
            "tl_tzedek": ("Tzedek", "Righteousness"), "tl_mitzvot": ("ha-Mitzvot", "the Commandments"), "tl_horaah": ("ha-Hora'ah", "Instruction"),
            "tl_pesak": ("ha-Pesak", "the Ruling"), "tl_yosher": ("Yosher", "Uprightness"), "tl_dayanim": ("ha-Dayanim", "the Judges"),
            "tl_hukkim": ("ha-Hukkim", "the Statutes"), "tl_edut": ("ha-Edut", "the Testimony"), "tl_mesharim": ("Mesharim", "Equity")},
    "thought": {"tl_emunah": ("ha-Emunah", "Faith"), "tl_sekhel": ("ha-Sekhel", "the Mind"), "tl_hokhmah": ("ha-Hokhmah", "Wisdom"),
                "tl_emet": ("ha-Emet", "Truth"), "tl_deot": ("ha-De'ot", "Beliefs"), "tl_nefesh": ("ha-Nefesh", "the Soul"),
                "tl_yihud": ("ha-Yihud", "the Unity"), "tl_bitahon": ("Bitahon", "Trust"), "tl_tushiyah": ("Tushiyah", "Counsel"),
                "tl_olam": ("ha-Olam", "the World"), "tl_mehkar": ("ha-Mehkar", "Inquiry"), "tl_behirah": ("ha-Behirah", "Free Choice")},
    "hidden": {"tl_sod": ("ha-Sod", "the Secret"), "tl_razim": ("ha-Razim", "the Mysteries"), "tl_merkavah": ("ha-Merkavah", "the Chariot"),
               "tl_kavod": ("ha-Kavod", "the Divine Glory"), "tl_sefirot": ("ha-Sefirot", "the Sefirot"), "tl_otiyot": ("ha-Otiyot", "the Letters"),
               "tl_elyon": ("Elyon", "the Most High"), "tl_nistar": ("ha-Nistar", "the Concealed"), "tl_yetzirah": ("ha-Yetzirah", "Creation"),
               "tl_neshamah": ("ha-Neshamah", "the Living Soul"), "tl_maalot": ("ha-Ma'alot", "the Ascents"), "tl_shekhinah": ("ha-Shekhinah", "the Divine Presence")},
    "devotion": {"tl_yirah": ("ha-Yir'ah", "Awe"), "tl_lev": ("ha-Lev", "the Heart"), "tl_tzaddikim": ("Tzaddikim", "the Righteous"),
                 "tl_yesharim": ("Yesharim", "the Upright"), "tl_hasidim": ("Hasidim", "the Pious"), "tl_musar": ("ha-Musar", "Moral Instruction"),
                 "tl_teshuvah": ("ha-Teshuvah", "Repentance"), "tl_middot": ("ha-Middot", "the Virtues"), "tl_anavah": ("Anavah", "Humility"),
                 "tl_ahavah": ("ha-Ahavah", "Love"), "tl_hesed": ("ha-Hesed", "Kindness"), "tl_taharah": ("Taharah", "Purity")},
    "poetry": {"tl_shir": ("ha-Shir", "Song"), "tl_zimrah": ("Zimrah", "Melody"), "tl_piyyut": ("ha-Piyyut", "Sacred Verse"),
               "tl_renanim": ("Renanim", "Rejoicing"), "tl_yedidut": ("Yedidut", "Affection"), "tl_shoshanim": ("Shoshanim", "Lilies"),
               "tl_besamim": ("Besamim", "Spices"), "tl_levanon": ("ha-Levanon", "Lebanon"), "tl_tziyon": ("Tziyon", "Zion"),
               "tl_tehillah": ("Tehillah", "Praise"), "tl_shahar": ("ha-Shahar", "the Dawn"), "tl_peninim": ("Peninim", "Pearls")},
    "history": {"tl_dorot": ("ha-Dorot", "the Generations"), "tl_yamim": ("ha-Yamim", "the Days"), "tl_kedem": ("Kedem", "Days of Old"),
                "tl_kabbalah": ("ha-Kabbalah", "Tradition"), "tl_zikaron": ("Zikaron", "Remembrance"), "tl_avot": ("ha-Avot", "the Fathers"),
                "tl_galut": ("ha-Galut", "the Exile"), "tl_kehillot": ("ha-Kehillot", "the Communities"), "tl_yuhasin": ("ha-Yuhasin", "Lineage"),
                "tl_demaot": ("Dema'ot", "Tears"), "tl_nehamot": ("Nehamot", "Consolations"), "tl_olamim": ("Olamim", "Ages")},
    "language": {"tl_lashon": ("ha-Lashon", "the Tongue"), "tl_dikduk": ("ha-Dikduk", "Grammar"), "tl_shorashim": ("ha-Shorashim", "Roots"),
                 "tl_millim": ("ha-Millim", "Words"), "tl_sefatayim": ("Sefatayim", "the Lips"), "tl_nikkud": ("ha-Nikkud", "the Vowel Points"),
                 "tl_teamim": ("ha-Te'amim", "the Accents"), "tl_poalim": ("ha-Po'alim", "the Verbs"), "tl_mivta": ("ha-Mivta", "Pronunciation"),
                 "tl_tzahut": ("Tzahut", "Clear Speech"), "tl_melitzah": ("ha-Melitzah", "Eloquence"), "tl_ketav": ("ha-Ketav", "Script")},
    "prayer": {"tl_tefillah": ("ha-Tefillah", "Prayer"), "tl_avodah": ("ha-Avodah", "the Service"), "tl_berakhot": ("ha-Berakhot", "the Blessings"),
               "tl_minhag": ("ha-Minhag", "Custom"), "tl_tahanunim": ("Tahanunim", "Supplications"), "tl_todah": ("Todah", "Thanksgiving"),
               "tl_moadim": ("ha-Mo'adim", "the Festivals"), "tl_shabbat": ("ha-Shabbat", "the Sabbath"), "tl_kavanah": ("ha-Kavanah", "Devotion"),
               "tl_shevah": ("Shevah", "Exaltation"), "tl_hallel": ("ha-Hallel", "Hallel"), "tl_kedushah": ("ha-Kedushah", "Holiness")},
}
# Historical books of the catalog whose Hebrew titles are of this shape (or could be read as one).
DATED = ["Sha'arei Orah", "Sha'arei Teshuvah", "Or Zarua", "Or Adonai", "Gan Eden", "Etz Hayyim", "Mekor Hayyim", "Shulhan Arukh"]
PEOPLE = [a for a, row in subjects.ABOUT.items() if row[1] == "person"]


def plain(title: str) -> str:
    """A title as a reader hears it: "Or Torah" and "Or ha-Torah" are one."""
    t = unicodedata.normalize("NFKD", title.lower().replace("ha-", ""))
    return re.sub(r"[^a-z]", "", t)


def composed():
    """(head, tail) -> title, for every pair."""
    return {(h, t): f"{HEADS[h][0]} {tails[t][0]}" for tails in TAILS.values() for t in tails for h in HEADS}


def barred():
    """The pairs that would repeat a title picked by hand or a historical book."""
    known = {plain(x) for x in DATED} | {plain(heb) for table in N.PHRASES.values() for heb, _ in table.values()}
    return [pair for pair, title in composed().items() if plain(title) in known]


def of_kind(pool): return [p for p, row in N.PATTERNS_OF_KIND.items() if pool in row[2]]
def of_acronym(pool): return [p for p, row in N.PATTERNS_OF_ACRONYM.items() if pool in row[2]] + of_kind(pool) + list(N.PATTERNS_BOTH)


def draw(var, ids, t):
    return [f"{t}random_list = {{"] + [f"{t}\t10 = {{ set_variable = {{ name = {var} value = flag:{i} }} }}" for i in ids] + [f"{t}}}"]


def effects(chain, one_of, forms):
    out = ["# Scope: the author, with var:kehillah_title_form; his book is in the Ledger. Sets",
           "# var:kehillah_title_pattern and var:kehillah_title_phrase to titles no book of this game has",
           "# (kehillah_title_pattern_taken_trigger, kehillah_title_phrase_taken_trigger): one that is taken is",
           "# put back and another drawn. A phrase of two words has the second in var:kehillah_title_phrase_of.",
           "# var:kehillah_title_own: his own name is free for it; var:kehillah_title_told: so is its subject.",
           "kehillah_title_offers_effect = {",
           *(f"\tremove_variable = kehillah_title_{v}" for v in ("pattern", "pattern_of", "phrase", "phrase_of", "own", "told")),
           "\tif = {", "\t\tlimit = { var:kehillah_sefer_my_latest_work ?= { kehillah_book_author_name_free_trigger = yes } }", "\t\tset_variable = kehillah_title_own", "\t}",
           "\tif = { limit = { kehillah_title_from_subject_trigger = yes } set_variable = kehillah_title_told }",
           "\twhile = {", "\t\tcount = 20", "\t\tif = {", "\t\t\tlimit = { NOT = { has_variable = kehillah_title_pattern } }",
           "\t\t\tkehillah_title_draw_pattern_effect = yes",
           "\t\t\tif = { limit = { kehillah_title_pattern_taken_trigger = yes } remove_variable = kehillah_title_pattern remove_variable = kehillah_title_pattern_of }", "\t\t}",
           "\t\tif = {", "\t\t\tlimit = { NOT = { has_variable = kehillah_title_phrase } }", "\t\t\tkehillah_title_draw_phrase_effect = yes",
           "\t\t\tif = {", "\t\t\t\tlimit = { kehillah_title_phrase_taken_trigger = yes }", "\t\t\t\tremove_variable = kehillah_title_phrase",
           "\t\t\t\tremove_variable = kehillah_title_phrase_of", "\t\t\t}", "\t\t}", "\t}", "}",
           "# One time in three an opening that suits this kind of book, else any. If he is known by his initials, half the",
           "# openings go before those: \"Hiddushei ha-Rashba\" (var:kehillah_title_pattern_of, a flag of the name).", "kehillah_title_draw_pattern_effect = {",
           *(f"\tif = {{ limit = {{ has_nickname = nick_kehillah_{nick} NOT = {{ has_variable = kehillah_rt }} }} set_variable = {{ name = kehillah_rt value = flag:rt_{n} }} }}" for nick, n in (("rashi", "rashi"), ("rambam", "rambam"), ("rt_ri", "ri"))),
           "\tif = {", "\t\tlimit = { has_variable = kehillah_rt }",
           "\t\trandom = { chance = 50 set_variable = { name = kehillah_title_pattern_of value = var:kehillah_rt } }", "\t}",
           "\tif = {", "\t\tlimit = { has_variable = kehillah_title_pattern_of }", "\t\tkehillah_title_draw_acronym_effect = yes", "\t}", "\telse = { kehillah_title_draw_name_effect = yes }", "}",
           "kehillah_title_draw_name_effect = {",
           "\trandom_list = {", "\t\t2 = {", *draw("kehillah_title_pattern", N.PATTERNS, "\t\t\t"), "\t\t}", "\t\t1 = {"]
    asks = {pool: one_of(f"var:kehillah_title_form ?= flag:{f}" for f in forms if N.POOL_OF_FORM[f] == pool) for pool in N.PHRASES}
    out += ["\t\t" + line for line in chain([(asks[pool], draw("kehillah_title_pattern", of_kind(pool), "")) for pool in asks])]
    out += ["\t\t}", "\t}", "}", "kehillah_title_draw_acronym_effect = {", *chain([(asks[pool], draw("kehillah_title_pattern", of_acronym(pool), "")) for pool in asks]), "}"]
    out += ["# One picked by hand, or two words put together.", "kehillah_title_draw_phrase_effect = {"]
    rows = []
    for pool, phrases in N.PHRASES.items():
        body = ["random_list = {", "\t1 = {", *draw("kehillah_title_phrase", phrases, "\t\t"), "\t}",
                "\t1 = {", *draw("kehillah_title_phrase_of", TAILS[pool], "\t\t"), "\t\tkehillah_title_draw_head_effect = yes", "\t}", "}"]
        rows.append((asks[pool], body))
    out += chain(rows) + ["}", "kehillah_title_draw_head_effect = {", *draw("kehillah_title_phrase", HEADS, "\t"), "}"]
    return out


def triggers(one_of):
    pairs = [f"AND = {{ var:kehillah_title_phrase ?= flag:{h} var:kehillah_title_phrase_of ?= flag:{t} }}" for h, t in barred()]
    out = ["# Scope: an author. The two words he drew are the title of another book we know of.", "kehillah_title_phrase_barred_trigger = {",
           "\tOR = {", *(f"\t\t{p}" for p in pairs), "\t}", "}"]
    same = {}
    for n in N.NICHES: same.setdefault(N.by_author(n), []).append(n)
    out += ["# Scope: a book; scope:kehillah_book_to_name is another. By their authors they are called alike: some kinds read",
            "# the same (\"The Commentary of Meir on Ketuvim\", in either reading).", "kehillah_book_same_kind_name_trigger = {", "\tOR = {",
            "\t\tvar:kehillah_bk_niche ?= scope:kehillah_book_to_name.var:kehillah_bk_niche"]
    for kinds in same.values():
        if len(kinds) > 1:
            asked = one_of(f"var:kehillah_bk_niche ?= flag:{k}" for k in kinds)
            out.append(f"\t\tAND = {{ {asked} scope:kehillah_book_to_name = {{ {asked} }} }}")
    out += ["\t}", "}",
            "# Scope: an author naming his book. It can be called by its subject, and no book is yet.",
            "kehillah_title_from_subject_trigger = {", "\thas_variable = kehillah_title_about", f"\t{one_of(f'var:kehillah_title_about = flag:{a}' for a in subjects.TITLED)}",
            "\tsave_temporary_scope_as = kehillah_subject_author", "\tNOR = {",
            *(f"\t\tany_in_global_list = {{ variable = {books} kehillah_book_has_subject_name_trigger = yes }}" for books in ("kehillah_books", "kehillah_books_past")),
            "\t}", "}",
            "# Scope: a book. It is called by the subject of the one scope:kehillah_subject_author is naming. Two people of",
            "# one name would give one title.", "kehillah_book_has_subject_name_trigger = {", "\tvar:kehillah_bk_style ?= 5",
            "\t# The naming event reads every line of its rules: a town is never to be compared with a faith.",
            "\ttrigger_if = {", "\t\tlimit = { var:kehillah_bk_about ?= scope:kehillah_subject_author.var:kehillah_title_about }",
            "\t\ttrigger_if = {", f"\t\t\tlimit = {{ {one_of(f'var:kehillah_bk_about ?= flag:{a}' for a in PEOPLE)} }}",
            "\t\t\tvar:kehillah_bk_subject ?= {", "\t\t\t\tOR = {", "\t\t\t\t\tthis = scope:kehillah_subject_author.var:kehillah_title_subject",
            "\t\t\t\t\thas_first_name = { character = scope:kehillah_subject_author.var:kehillah_title_subject }", "\t\t\t\t}", "\t\t\t}", "\t\t}",
            "\t\ttrigger_else = { var:kehillah_bk_subject ?= scope:kehillah_subject_author.var:kehillah_title_subject }", "\t}",
            "\ttrigger_else = { always = no }", "}"]
    return out


def loc():
    tables = [N.PATTERNS, N.PATTERNS_OF_KIND, N.PATTERNS_OF_ACRONYM, *N.PHRASES.values(), HEADS, *TAILS.values()]
    return [f' kehillah_title_{kind}_{i}:0 "{words[k]}"' for table in tables for i, words in table.items() for k, kind in enumerate("pg")]


def how_many():
    """What there is to choose from, for the build note."""
    hand = sum(map(len, N.PHRASES.values()))
    return {"openings": len(N.PATTERNS), "openings of a kind": len(N.PATTERNS_OF_KIND), "before initials": len(N.PATTERNS_OF_ACRONYM), "by hand": hand, "put together": len(composed()) - len(barred())}


if __name__ == "__main__": print(json.dumps(how_many()))
