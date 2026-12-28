"""Writes the rules that turn an old save's numbered books into objects:
    python scripts/kehillah_books_from_slots.py
Until 2026-12-24 a book written in play took one of 100 places, work_authored_01 to _100. A save from
then has facts, standings and lists under those names. Then the tenets those books argue for, which
until 2026-12-25 were numbers. docs/implementation/2026-12-24-books-as-objects.md
"""
from pathlib import Path
from kehillah_library_catalog import TENET_INDEX
from kehillah_writing_niches import THESES
OUT = Path(__file__).resolve().parents[1] / "common/scripted_effects/kehillah_books_from_slots_generated_effects.txt"
SLOTS = [f"work_authored_{n:02d}" for n in range(1, 101)]
FIRST_ID = 44  # the number of work_authored_01 in the study rules; the others followed it
FACTS = """written author year genre kind form style niche track branch on guide_on guide_depth depth size seder topic_1 topic_2
about subject place reading tenet_a tenet_b tk lang lang_prestige lang_culture manuscript masters approbations taught citations
commentaries minds preached endorsed burned""".split()
JUDGES = ("haskamot", "cherems")
RITE = [("standing", ""), ("reception", ""), ("ceiling", ""), ("low_years", ""), ("recent", " years = 10"), ("recent_year", " years = 10"),
        ("touched", " days = 3650"), ("anathema", " years = kehillah_anathema_years")]
READER_MAPS = ("ledger_watch", "mastered_at")
WAYS = "aggadah devotion esoteric homiletics iyyun midrash mysticism pesak philosophy pshat remez tradition typed_first".split()
READER_LISTS = [f"kehillah_{x}_works" for x in ("mastered", "studied", "written", "reviewed", "cherem", "haskamah", "cited", "preached")] + \
    ["kehillah_written_counted", "kehillah_ledger_watched"] + [f"kehillah_mastery_{w}_works" for w in WAYS]
READER_VARS = """study_current_work study_pending_work sefer_my_latest_work sefer_last_read_authored commentary_work review_work
review_petition_work review_cherem_last_petition cherem_cause_work minds_work mk_active established_talmud_whole established_law_code""".split()
LIBRARY_LISTS = [f"kehillah_{x}" for x in ("library_works", "library_worn", "library_fragile", "library_genizah", "library_spoiled", "mended_this_year")]
NEW = "global_var:kehillah_slot_$SLOT$"
def lines(tab, xs): return "\n".join("\t" * tab + x for x in xs)
def swap_list(l):
    return (f"if = {{ limit = {{ is_target_in_variable_list = {{ name = {l} target = flag:$SLOT$ }} }} "
            f"remove_list_variable = {{ name = {l} target = flag:$SLOT$ }} add_to_variable_list = {{ name = {l} target = {NEW} }} }}")
def swap_var(v): return f"if = {{ limit = {{ has_variable = {v} NOT = {{ kehillah_is_book_trigger = {{ BOOK = var:{v} }} }} var:{v} = flag:$SLOT$ }} set_variable = {{ name = {v} value = {NEW} }} }}"
def to_map(m, tail=""):
    old = f"kehillah_{m}_$SLOT$"
    return (f"if = {{ limit = {{ has_variable = {old} }} set_local_variable = {{ name = kehillah_bk_new value = var:{old} }} "
            f"add_to_variable_map = {{ name = kehillah_{m} key = {NEW} value = local_var:kehillah_bk_new{tail} }} remove_variable = {old} }}")
fact = lambda f: (f"if = {{ limit = {{ has_global_variable = kehillah_wk_$SLOT$_{f} }} scope:kehillah_bk = {{ set_variable = {{ name = kehillah_bk_{f} "
                  f"value = global_var:kehillah_wk_$SLOT$_{f} }} }} remove_global_variable = kehillah_wk_$SLOT$_{f} }}")
judge = lambda j: (f"every_in_global_list = {{ variable = kehillah_wk_$SLOT$_{j} save_temporary_scope_as = kehillah_bk_judge "
                   f"scope:kehillah_bk = {{ add_to_variable_list = {{ name = kehillah_bk_{j} target = scope:kehillah_bk_judge }} }} }}")
# Until 2026-12-25 a work of thought was of a kind <form>_<tenet>, for 34 pairs, and a book held its tenet
# as a number. A disputation left no mark on its writer: he may argue for one tenet in as many as he likes.
PAIRS = [(form, t) for form, ts in THESES.items() for t in ts]
WROTE = [(form, t) for form, t in PAIRS if form != "disputation"]
LEANED = list(dict.fromkeys(TENET_INDEX))
IDEAS = ("kehillah_writing", "kehillah_spark_hashkafa_1", "kehillah_spark_hashkafa_2")
def book_tenet(i, t):
    return (f"{'else_' if i > 1 else ''}if = {{ limit = {{ var:kehillah_bk_tenet_a = {i} }} set_variable = {{ name = kehillah_bk_tenet value = flag:{t} }} "
            f"set_variable = {{ name = kehillah_bk_argues value = tenet:{t} }} }}")
def is_thought(v): return "OR = { " + " ".join(f"var:{v} ?= flag:{form}" for form in THESES) + " }"
carry = f"""
# The same for a save begun before a work of thought could argue for any tenet (2026-12-25).
kehillah_tenets_carry_over_effect = {{
	if = {{
		limit = {{ always = no }}
{lines(2, [f"set_variable = kehillah_wrote_{form}_{t}" for form, t in WROTE] + [f"set_variable = kehillah_leaning_{t}" for t in LEANED] + [f"set_global_variable = kehillah_niche_n_{form}_{t}" for form, t in PAIRS])}
	}}
	every_in_global_list = {{
		variable = kehillah_books
		if = {{
			limit = {{ has_variable = kehillah_bk_tenet_a NOT = {{ has_variable = kehillah_bk_argues }} }}
{lines(3, [book_tenet(i, t) for i, t in enumerate(TENET_INDEX, 1)])}
		}}
		if = {{ limit = {{ has_variable = kehillah_bk_tenet_a }} remove_variable = kehillah_bk_tenet_a }}
		if = {{ limit = {{ has_variable = kehillah_bk_tenet_b }} remove_variable = kehillah_bk_tenet_b }}
		if = {{
			limit = {{ has_variable = kehillah_bk_niche NOT = {{ var:kehillah_bk_niche = flag:super }} {is_thought("kehillah_bk_form")} }}
			set_variable = {{ name = kehillah_bk_niche value = var:kehillah_bk_form }}
		}}
	}}
{lines(1, [f"kehillah_niche_count_carry_over_effect = {{ FORM = {form} TENET = {t} }}" for form, t in PAIRS])}
	every_living_character = {{
		limit = {{
			OR = {{
{lines(4, [f"has_variable = {v}_tenet" for v in IDEAS] + ["has_variable = kehillah_inspired_sefer_niche"] + [f"has_variable = kehillah_wrote_{form}_{t}" for form, t in WROTE] + [f"has_variable = kehillah_leaning_{t}" for t in LEANED])}
			}}
		}}
{lines(2, [f"kehillah_thesis_from_save_effect = {{ V = {v} }}" for v in IDEAS])}
		if = {{
			limit = {{ has_variable = kehillah_inspired_sefer_niche NOT = {{ var:kehillah_inspired_sefer_niche = flag:super }} {is_thought("kehillah_inspired_sefer_form")} }}
			set_variable = {{ name = kehillah_inspired_sefer_niche value = var:kehillah_inspired_sefer_form }}
		}}
{lines(2, [f"if = {{ limit = {{ has_variable = kehillah_wrote_{form}_{t} }} add_to_variable_list = {{ name = kehillah_argued_{form} target = tenet:{t} }} remove_variable = kehillah_wrote_{form}_{t} }}" for form, t in WROTE])}
{lines(2, [f"if = {{ limit = {{ has_variable = kehillah_leaning_{t} }} add_to_variable_list = {{ name = kehillah_leanings target = tenet:{t} }} remove_variable = kehillah_leaning_{t} }}" for t in LEANED])}
	}}
}}
kehillah_niche_count_carry_over_effect = {{
	if = {{
		limit = {{ has_global_variable = kehillah_niche_n_$FORM$_$TENET$ }}
		if = {{
			limit = {{ NOT = {{ has_global_variable = kehillah_niche_n_$FORM$ }} }}
			set_global_variable = {{ name = kehillah_niche_n_$FORM$ value = 0 }}
		}}
		change_global_variable = {{ name = kehillah_niche_n_$FORM$ add = global_var:kehillah_niche_n_$FORM$_$TENET$ }}
		remove_global_variable = kehillah_niche_n_$FORM$_$TENET$
	}}
}}
"""
text = f"""# GENERATED by scripts/kehillah_books_from_slots.py. A save begun before books written in play were
# objects keeps them under 100 numbered names. This makes each a title and moves what readers, libraries
# and rites remember of it. Run once per save.
kehillah_books_from_slots_once_effect = {{
	# Never done: at the start of a game the engine writes a line in error.log for every name that is read
	# and nowhere set, and it stops writing that log at 100,000 lines.
	if = {{
		limit = {{ always = no }}
{lines(2, [f"kehillah_book_slot_names_effect = {{ SLOT = {s} }}" for s in SLOTS])}
	}}
	if = {{
		limit = {{ NOT = {{ has_global_variable = kehillah_books_are_objects }} }}
		set_global_variable = {{ name = kehillah_books_are_objects value = yes }}
		if = {{
			limit = {{
				OR = {{
{lines(5, [f"has_global_variable = kehillah_wk_{s}_written" for s in SLOTS])}
				}}
			}}
			kehillah_books_from_slots_effect = yes
		}}
	}}
	if = {{
		limit = {{ NOT = {{ has_global_variable = kehillah_tenets_are_open }} }}
		set_global_variable = {{ name = kehillah_tenets_are_open value = yes }}
		kehillah_tenets_carry_over_effect = yes
	}}
	if = {{
		limit = {{ NOT = {{ has_global_variable = kehillah_acronyms_are_given }} }}
		set_global_variable = {{ name = kehillah_acronyms_are_given value = yes }}
		kehillah_acronyms_carry_over_effect = yes
	}}
}}
kehillah_books_from_slots_effect = {{
	every_living_character = {{
		limit = {{
			OR = {{
{lines(4, [f"has_variable_list = {l}" for l in READER_LISTS] + [f"has_variable = kehillah_{v}" for v in READER_VARS])}
			}}
		}}
		add_to_global_variable_list = {{ name = kehillah_slot_readers target = this }}
	}}
{lines(1, [f"kehillah_book_from_slot_effect = {{ SLOT = {s} }}" for s in SLOTS])}
{lines(1, [f"kehillah_book_replace_slot_effect = {{ SLOT = {s} ID = {FIRST_ID + i} }}" for i, s in enumerate(SLOTS)])}
	every_in_global_list = {{
		variable = kehillah_books
		save_temporary_scope_as = kehillah_bk
		kehillah_book_name_effect = yes
	}}
{lines(1, [f"remove_global_variable = kehillah_slot_{s}" for s in SLOTS])}
	clear_global_variable_list = kehillah_slot_readers
}}

kehillah_book_slot_names_effect = {{
{lines(1, [f"set_global_variable = kehillah_wk_$SLOT$_{f}" for f in FACTS] + ["set_variable = { name = kehillah_study_current_work value = flag:$SLOT$ }"] + [f"add_to_global_variable_list = {{ name = kehillah_wk_$SLOT$_{j} target = flag:$SLOT$ }}" for j in JUDGES])}
{lines(1, [f"set_variable = kehillah_{m}_$SLOT$" for m in [*(r[0] for r in RITE), *READER_MAPS, "life"]])}
}}

# The book itself, its facts, and who approved or banned it.
kehillah_book_from_slot_effect = {{
	if = {{
		limit = {{ has_global_variable = kehillah_wk_$SLOT$_written }}
		create_dynamic_title = {{
			type = title_type_kehillah_sefer
			tier = county
			name = KEHILLAH_BOOK_TITLE_NEW
			save_scope_as = kehillah_book_new
		}}
		scope:kehillah_book_new = {{ save_temporary_scope_as = kehillah_bk }}
		add_to_global_variable_list = {{ name = kehillah_books target = scope:kehillah_bk }}
		set_global_variable = {{ name = kehillah_slot_$SLOT$ value = scope:kehillah_bk }}
		scope:kehillah_bk = {{ set_variable = {{ name = kehillah_bk_card value = scope:kehillah_bk }} }}
{lines(2, map(fact, FACTS))}
{lines(2, map(judge, JUDGES))}
{lines(2, [f"clear_global_variable_list = kehillah_wk_$SLOT$_{j}" for j in JUDGES])}
	}}
}}

# Everything that named it by its number.
kehillah_book_replace_slot_effect = {{
	if = {{
		limit = {{ has_global_variable = kehillah_slot_$SLOT$ }}
		every_in_global_list = {{
			variable = kehillah_books
{lines(3, [swap_var("kehillah_bk_on"), swap_var("kehillah_bk_guide_on")])}
		}}
		{NEW}.var:kehillah_bk_manuscript ?= {{ set_variable = {{ name = kehillah_artifact_work value = {NEW} }} }}
		if = {{
			limit = {{ is_target_in_global_variable_list = {{ name = kehillah_ransom_pool target = flag:$SLOT$ }} }}
			remove_list_global_variable = {{ name = kehillah_ransom_pool target = flag:$SLOT$ }}
			add_to_global_variable_list = {{ name = kehillah_ransom_pool target = {NEW} }}
		}}
		every_in_global_list = {{
			variable = kehillah_libraries
{lines(3, [*map(swap_list, LIBRARY_LISTS), to_map("life")])}
		}}
		religion:judaism_religion = {{
			every_faith = {{
				every_faith_rite = {{
{lines(5, [to_map(*r) for r in RITE])}
				}}
			}}
		}}
		every_in_global_list = {{
			variable = kehillah_slot_readers
{lines(3, [*map(swap_list, READER_LISTS), *(swap_var("kehillah_" + v) for v in READER_VARS), *map(to_map, READER_MAPS)])}
			if = {{ limit = {{ var:kehillah_study_current_work_id ?= $ID$ }} set_variable = {{ name = kehillah_study_current_work_id value = kehillah_book_work_id }} set_variable = {{ name = kehillah_study_current_work value = {NEW} }} }}
			if = {{ limit = {{ var:kehillah_study_pending_work_id ?= $ID$ }} set_variable = {{ name = kehillah_study_pending_work_id value = kehillah_book_work_id }} set_variable = {{ name = kehillah_study_pending_work value = {NEW} }} }}
		}}
	}}
}}
"""
b = b"\xef\xbb\xbf" + (text + carry).encode()
if not OUT.exists() or OUT.read_bytes() != b: OUT.write_bytes(b); print("wrote", OUT.name)
