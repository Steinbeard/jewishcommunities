"""Books written in play are objects: nothing speaks of a numbered slot, and no two books share a fact."""
import json, re, subprocess, sys, unittest
from pathlib import Path
import kehillah_books_from_slots as slots
import kehillah_open_book as book
ROOT = Path(__file__).resolve().parents[1]
MIGRATION = "kehillah_books_from_slots_generated_effects.txt"
def files(*dirs, ext): return [p for d in dirs for p in (ROOT / d).rglob("*" + ext)]
def read(p): return p.read_text(encoding="utf-8-sig")
class OpenBook(unittest.TestCase):
    def test_no_rule_text_or_window_names_a_slot(self):
        for p in files("common", "events", ext=".txt") + files("localization/english", ext=".yml") + files("gui", ext=".gui"):
            if p.name != MIGRATION: self.assertNotRegex(read(p), r"authored_\d\d", p.name)
    def test_the_catalogue_keeps_one_placeholder(self):
        data = json.loads(read(ROOT / "scripts/kehillah_library_catalog.json"))
        self.assertEqual([k for k in data["order"] if k.startswith("work_authored_")], [book.P])
        self.assertEqual([k for k in data["works"] if k.startswith("work_authored_")], [book.P])
    def test_later_works_keep_their_numbers(self):
        from kehillah_work_ids import numbered
        ids = {k: n for n, k in numbered(json.loads(read(ROOT / "scripts/kehillah_library_catalog.json"))["order"])}
        self.assertEqual((ids["work_targum_onkelos"], ids[book.P], ids["work_sifra"]), (1, 44, 144))
    def test_nothing_is_left_to_convert(self):
        runs = [subprocess.Popen([sys.executable, str(ROOT / "scripts" / s), "--check"], stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True) for s in ("kehillah_open_book.py", "kehillah_open_book_gui.py")]
        for r in runs: out = r.communicate()[0]; self.assertEqual(r.returncode, 0, out)
    def test_no_rule_rules_out_the_book_it_asks_for(self):
        for p in files("common", "events", ext=".txt"):
            if "kehillah_is_this_book" not in (t := read(p)) or p.name == "kehillah_book_object_triggers.txt": continue
            for n in book.parse(t).walk():
                if n.key != "kehillah_is_this_book_trigger": continue
                who, up = n.kids[0].val, n.up
                while up is not None:
                    for c in up.kids:
                        if c.key == "limit": self.assertNotIn(f"NOT = {{ kehillah_is_book_trigger = {{ BOOK = {who} }} }}", c.text(t), p.name)
                    self.assertNotIn(f"NOT = {{ kehillah_is_book_trigger = {{ BOOK = {who} }} }}", " ".join(c.text(t) for c in up.kids if c.key == "NOT"), p.name); up = up.up
    def test_a_name_is_never_compared_with_what_may_be_a_book(self):
        """The engine writes an error each time; kehillah_open_book_first.py asks first."""
        holders = set(json.loads(read(ROOT / "scripts/kehillah_open_book.json"))["holders"])
        self.assertTrue({"kehillah_study_current_work", "kehillah_ledger_card", "kehillah_sefer_named_work", "$WORK$"} <= holders)
    def test_no_fact_is_kept_under_the_shared_name(self):
        """Every written book's key is "-": a variable or list of that name would be one for all of them."""
        kept = re.compile(r"(?:\bvariable|\bname|(?:set|remove|has|change)_\w*variable\w*|clear_\w*list) = ([\w$]*-[\w$-]*)|\bvar:([\w$]*-[\w$-]*)")
        for p in files("common", "events", ext=".txt"):
            for a, b in kept.findall(re.sub(r"#.*", "", read(p))): self.assertEqual(a or b, "kehillah_wk_-_card", p.name)  # the one the library shows
    def test_an_old_save_is_carried_over_whole(self):
        t = read(ROOT / "common/scripted_effects" / MIGRATION)
        for s in slots.SLOTS: self.assertIn(f"kehillah_book_from_slot_effect = {{ SLOT = {s} }}", t); self.assertIn(f"kehillah_book_replace_slot_effect = {{ SLOT = {s} ID = {43 + int(s[-3:].strip('_'))} }}", t)
        rules = "\n".join(read(p) for p in files("common", "events", ext=".txt") if p.name != MIGRATION)
        moved = set(slots.FACTS) | set(slots.JUDGES) | {"card"}
        moved |= {"tenet", "argues"}  # from tenet_a, by the step after (test_kehillah_open_tenets.py)
        fresh = {"lost", "seen_at", "naming", "mk_cooldown", "new", "judge", "home", "tk_of"}  # not kept before, or gone within a course
        self.assertLessEqual(set(re.findall(r"name = kehillah_bk_([a-z]\w*)", rules)) - moved - fresh, set())
        self.assertLessEqual({m for m in re.findall(r"add_to_variable_map = \{ name = kehillah_(\w+) key = scope:kehillah_bk", rules)}
                             - {"life", *slots.READER_MAPS, *(r[0] for r in slots.RITE)}, {"ledger_dsp", "study_shelf_chances", "lib_row", "lib_shown_tier", "lib_shown_standing", *(f"lib_rib_{n}" for n in range(5))})  # rebuilt when a window opens
    def test_the_ledger_counts_kinds_of_book_only_in_future_works(self):
        """Stage 1 put this count where the list asks whether a filter is on, so no group could fold."""
        kind, uses, folds = "", 0, 0
        for l in read(ROOT / "gui/kehillah_sefarim_ledger.gui").splitlines():
            if m := re.match(r"\ttype (\w+) = ", l): kind = m[1]
            if "kehillah_niche_taken_" in l: self.assertNotIn(kind, ("kehillah_ledger_work_row", "kehillah_ledger_set_row", "kehillah_ledger_band")); self.assertNotIn("blockoverride", l); uses += 1
            if 'blockoverride "band_open"' in l: self.assertIn("Exists( 'kehillah_ledger_genre' )", l); folds += 1
        self.assertGreater(uses, 0); self.assertEqual(folds, 14)
if __name__ == "__main__": unittest.main()
