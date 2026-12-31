"""Generate the reasons a pillar's card and tooltip give (2026-12-24).

Spec: docs/spec/2026-12-24-three-pillars-three-behaviours.md, section 4.6.

Each pillar rests on a few inputs (common/script_values/
kehillah_pillar_input_values.txt). Script values cannot sort, so an effect
ranks them by size and stores the answer on the community's title; the
card and the tooltip only read variables. INPUTS below is the one list of
inputs and their words. Edit it here and rerun:

    python scripts/kehillah_pillar_reasons.py

Writes the effect, the customizable localization and the texts.
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
EFFECTS = ROOT / 'common/scripted_effects/kehillah_pillar_reasons_effects.txt'
CUSTOM = ROOT / 'common/customizable_localization/kehillah_pillar_reasons_custom_loc.txt'
LOC = ROOT / 'localization/english/kehillah_pillar_reasons_l_english.yml'

# The sizes: 1 slight (under 25, never on the card), 2 minor, 3 moderate
# (50 and over), 4 major (120 and over).
RANKS_AS_ABSENT = -60

# input key: (words when it helps, words when it hurts, extra). A list of
# words is (smallest size, text), largest size first.
INPUTS = {
    'prosperity': [
        ('trades', [(4, 'Our trades are thriving'), (1, 'Our trades give us a living')], None),
        ('work', 'Most families have work', [(3, 'Many families have no work'), (1, 'Some families have no work')]),
        ('charter', 'The charter favours our trade', 'The charter hems us in'),
        ('war', None, 'War has closed the roads'),
        ('decrees', None, "The lord's decrees keep us from trade"),
        ('debts', None, 'The community is in debt'),
        ('plunder', None, 'The Quarter was plundered'),
        ('events', 'Business is good', 'Business is poor'),
        ('savings', 'Families live on their savings', None),
        ('relief', 'The chest helps those without work', 'The chest gives less to those without work'),
    ],
    'stability': [
        ('court', [(4, 'The court keeps the peace well'), (1, 'The court keeps the peace')], None),
        ('cases', None, [(3, 'Pressure on the court is high'), (1, 'Pressure on the court is building')]),
        ('care', 'The poor and sick are cared for', [(3, 'No one tends the sick'), (1, 'Too few tend the poor and sick')]),
        ('gathering', 'Our synagogue draws us together', None),
        ('council', 'The [council|E] serves us well', None),
        # not an input of its own: the news that a seat is empty
        ('seats', None, 'Seats on the [council|E] stand empty'),
        ('families', 'The leading families stand with us', None),
        ('events', 'The community pulled together', 'The community is shaken'),
        # What weighs on it (2026-12-28). New ones go last: see 'greatness'.
        ('lord', None, [(3, 'The lord is hostile to us'), (1, 'The lord is cold to us')]),
        ('new_lord', None, 'A new lord sits on the throne'),
        ('new_leader', None, 'The leader is not yet accepted'),
        ('attack', None, 'We live with violence'),
        ('decrees', None, 'Decrees weigh on us'),
        ('crowd', None, 'The Quarter is overcrowded'),
        ('rites', None, 'Our members keep different customs'),
        ('fear', None, 'People are afraid'),
    ],
    # A record (kehillah_record_values.txt): what the community is known for.
    # KehillahRecord...: the words, with the names on hover (scripts/kehillah_record_build.py).
    'greatness': [
        ('teachers', [(3, 'We have learned [kehillah_rabbi|E]s'), (1, 'We have teachers')], None),
        ('scholars', 'Scholars work among us', None),
        ('shelf', [(3, 'Our shelves are the envy of others'), (1, 'Our shelves are well stocked')], 'Essential books are missing'),
        ('books', "[ROOT.Title.Custom('KehillahRecordBestBook')] was written here", None),
        ('yeshiva', [(3, 'Our [kehillah_yeshiva|E] is renowned'), (1, 'We have a [kehillah_yeshiva|E]')], None),
        ('rite', 'The head of our rite sits here', None),
        ('students', 'Our students lead other communities', None),
        ('followers', 'Others follow our rulings', None),
        ('rulings', "[ROOT.Title.Custom('KehillahRecordRulings')]", None),
        ('gatherings', "[ROOT.Title.Custom('KehillahRecordGatherings')]", None),
        ('stands', "[ROOT.Title.Custom('KehillahRecordStands')]", None),
        ('patrons', "[ROOT.Title.Custom('KehillahRecordPatrons')]", None),
        ('daughters', "[ROOT.Title.Custom('KehillahRecordDaughters')]", None),
        ('legacy', "[ROOT.Title.Custom('KehillahRecordLegacy')]", None),
        # not a number of its own: such a shelf counts for nothing
        ('ban', None, 'The charter forbids us our books'),
        # New ones go last: a reason's place in this list is saved with the game.
        ('tradition', "[ROOT.Title.Custom('KehillahRecordTeachers')]", None),
        ('exilarch', 'The Exilarch sits here', None),
        ('gaonate', 'A Gaon sits here', None),
        ('nagid', "[ROOT.Title.Custom('KehillahRecordNagid')]", None),
        ('sanhedrin', 'What was done here to restore the Sanhedrin', None),
    ],
}
# Values that are not simply kehillah_in_<pillar>_<input>_value.
ABSENT = {
    ('stability', 'seats'): 'kehillah_council_seats_filled_value < kehillah_council_seats',
    ('greatness', 'shelf'): ('kehillah_in_greatness_shelf_value < 1 primary_title = { kehillah_lib_foundational_missing_count_value > 0 } '
                             'NOT = { kehillah_cached_charter_text_proscribed_trigger = yes }'),
    ('greatness', 'ban'): 'kehillah_cached_charter_text_proscribed_trigger = yes',
}
# Absent ones without a value of their own.
NO_VALUE = ('seats', 'ban')
CARD_SLOTS = 3
# The tooltip lists the strongest; more would not fit.
MOST_ROWS = 9

HEAD = '# GENERATED by scripts/kehillah_pillar_reasons.py; edit that.\n'


def words(entry):
    if entry is None:
        return []
    return [(1, entry)] if isinstance(entry, str) else entry


def effects():
    o = [HEAD + '''# =====================================================================
# Why each pillar stands where it does (three pillars spec 4.6).
#
# For each pillar, on the community's title, strongest first:
#   kehillah_rs_<pillar>_<n>   which input is in place n (0 = none)
#   kehillah_rz_<pillar>_<n>   its size, 1 slight to 4 major, negative
#                              when it hurts
#   kehillah_rf_<pillar>_<1-3> the card's arrow frame (0 = no reason: the
#                              input is under 25)
# =====================================================================

# Scope: the Kehillah leader. All three pillars.
kehillah_pillar_reasons_effect = {
''']
    o += [f'\tkehillah_pillar_reasons_{p}_effect = yes\n' for p in INPUTS]
    o.append('''}

# Scope: the Kehillah leader. The quarterly call: a player's community every
# quarter, an AI community once a year, since only a passing look at the map
# reads it.
kehillah_pillar_reasons_tick_effect = {
	if = {
		limit = {
			OR = {
				is_ai = no
				primary_title ?= { NOT = { has_variable = kehillah_reasons_fresh } }
			}
		}
		kehillah_pillar_reasons_effect = yes
		primary_title ?= { set_variable = { name = kehillah_reasons_fresh value = yes days = 350 } }
	}
}

# One input: its value and its bare size.
kehillah_reason_input_effect = {
	save_temporary_scope_value_as = { name = kr_v_$N$ value = $VALUE$ }
	save_temporary_scope_value_as = { name = kr_a_$N$ value = { value = scope:kr_v_$N$ abs = yes } }
}

# One look at one input during a pass: keep it if it is the largest so far.
kehillah_reason_consider_effect = {
	if = {
		limit = { scope:kr_a_$N$ > scope:kr_best }
		save_temporary_scope_value_as = { name = kr_best value = scope:kr_a_$N$ }
		save_temporary_scope_value_as = { name = kr_signed value = scope:kr_v_$N$ }
		save_temporary_scope_value_as = { name = kr_code value = $N$ }
	}
}

# The pass is over: input $N$ is taken if it was the one kept.
kehillah_reason_take_effect = {
	if = {
		limit = { scope:kr_code = $N$ }
		save_temporary_scope_value_as = { name = kr_a_$N$ value = 0 }
	}
}

# Write place $SLOT$ of pillar $P$ from the pass that just ran. Under 1 is
# nothing at all.
kehillah_reason_write_effect = {
	save_temporary_scope_value_as = {
		name = kr_size
		value = {
			value = 0
			if = { limit = { scope:kr_best >= 1 } add = 1 }
			if = { limit = { scope:kr_best >= 25 } add = 1 }
			if = { limit = { scope:kr_best >= 50 } add = 1 }
			if = { limit = { scope:kr_best >= 120 } add = 1 }
			if = { limit = { scope:kr_signed < 0 } multiply = -1 }
		}
	}
	primary_title = {
		set_variable = { name = kehillah_rs_$P$_$SLOT$ value = scope:kr_code }
		set_variable = { name = kehillah_rz_$P$_$SLOT$ value = scope:kr_size }
	}
}

# The card's arrow for place $SLOT$: vanilla's change arrows, 1 a strong
# fall to 5 a strong rise.
kehillah_reason_frame_effect = {
	primary_title = {
		set_variable = {
			name = kehillah_rf_$P$_$SLOT$
			value = {
				value = 0
				if = { limit = { scope:kr_size >= 4 } value = 5 }
				else_if = { limit = { scope:kr_size >= 2 } value = 4 }
				else_if = { limit = { scope:kr_size <= -4 } value = 1 }
				else_if = { limit = { scope:kr_size <= -2 } value = 2 }
			}
		}
	}
}
''')
    for p, rows in INPUTS.items():
        n = min(len(rows), MOST_ROWS)
        o.append(f'\nkehillah_pillar_reasons_{p}_effect = {{\n\tif = {{\n\t\tlimit = {{ exists = primary_title }}\n')
        for i, (key, _, _) in enumerate(rows, 1):
            value = f'kehillah_in_{p}_{key}_value'
            if (p, key) in ABSENT:
                o.append(f'\t\tif = {{\n\t\t\tlimit = {{ {ABSENT[p, key]} }}\n\t\t\tkehillah_reason_input_effect = {{ N = {i} VALUE = {RANKS_AS_ABSENT} }}\n\t\t}}\n')
                fallback = '0' if key in NO_VALUE else value
                o.append(f'\t\telse = {{ kehillah_reason_input_effect = {{ N = {i} VALUE = {fallback} }} }}\n')
            else:
                o.append(f'\t\tkehillah_reason_input_effect = {{ N = {i} VALUE = {value} }}\n')
        o.append(f'\t\tkehillah_pillar_reasons_{p}_pass_effect = {{ SLOT = 1 }}\n\t\tkehillah_reason_frame_effect = {{ P = {p} SLOT = 1 }}\n')
        for s in range(2, n + 1):
            o.append(f'\t\tkehillah_pillar_reasons_{p}_pass_effect = {{ SLOT = {s} }}\n')
            if s <= CARD_SLOTS:
                o.append(f'\t\tkehillah_reason_frame_effect = {{ P = {p} SLOT = {s} }}\n')
        o.append('\t}\n}\n')
        o.append(f'kehillah_pillar_reasons_{p}_pass_effect = {{\n'
                 '\tsave_temporary_scope_value_as = { name = kr_best value = 0.99 }\n'
                 '\tsave_temporary_scope_value_as = { name = kr_signed value = 0 }\n'
                 '\tsave_temporary_scope_value_as = { name = kr_code value = 0 }\n')
        o += [f'\tkehillah_reason_consider_effect = {{ N = {i} }}\n' for i in range(1, len(rows) + 1)]
        # nothing kept: size 0
        o.append('\tif = {\n\t\tlimit = { scope:kr_code = 0 }\n\t\tsave_temporary_scope_value_as = { name = kr_best value = 0 }\n\t}\n')
        o.append(f'\tkehillah_reason_write_effect = {{ P = {p} SLOT = $SLOT$ }}\n')
        o += [f'\tkehillah_reason_take_effect = {{ N = {i} }}\n' for i in range(1, len(rows) + 1)]
        o.append('}\n')
    return ''.join(o)


def cap(p):
    return p.capitalize()


def custom():
    o = [HEAD + '''# Type landed_title: the community's title, whose variables
# kehillah_pillar_reasons_effect writes. For each place:
#   KehillahReason<Pillar><n>      the line
#   KehillahReasonRow<Pillar><n>   the tooltip's row, empty when unused
''']
    for p, rows in INPUTS.items():
        for s in range(1, min(len(rows), MOST_ROWS) + 1):
            rs, rz = f'kehillah_rs_{p}_{s}', f'kehillah_rz_{p}_{s}'
            o.append(f'\nKehillahReason{cap(p)}{s} = {{\n\ttype = landed_title\n')
            for i, (key, up, down) in enumerate(rows, 1):
                for size, _ in words(up):
                    test = f'var:{rz} > 0' if size == 1 else f'var:{rz} >= {size}'
                    o.append(f'\ttext = {{ trigger = {{ has_variable = {rs} var:{rs} = {i} {test} }} localization_key = kehillah_reason_{p}_{key}_up{size} }}\n')
                for size, _ in words(down):
                    test = f'var:{rz} < 0' if size == 1 else f'var:{rz} <= -{size}'
                    o.append(f'\ttext = {{ trigger = {{ has_variable = {rs} var:{rs} = {i} {test} }} localization_key = kehillah_reason_{p}_{key}_down{size} }}\n')
            o.append('\ttext = { trigger = { always = yes } localization_key = kehillah_reason_none fallback = yes }\n}\n')
            o.append(f'KehillahReasonRow{cap(p)}{s} = {{\n\ttype = landed_title\n')
            o.append(f'\ttext = {{ trigger = {{ NOT = {{ has_variable = {rz} }} }} localization_key = kehillah_reason_none }}\n')
            o.append(f'\ttext = {{ trigger = {{ var:{rz} = 0 }} localization_key = kehillah_reason_none }}\n')
            absent = [i for i, r in enumerate(rows, 1) if (p, r[0]) in ABSENT]
            if absent:
                either = ' '.join(f'var:{rs} = {i}' for i in absent)
                if len(absent) > 1:
                    either = f'OR = {{ {either} }}'
                o.append(f'\ttext = {{ trigger = {{ {either} var:{rz} < 0 }} localization_key = kehillah_reason_row_{p}_{s}_absent }}\n')
            for size, name in ((4, 'major'), (3, 'moderate'), (1, 'minor')):
                o.append(f'\ttext = {{ trigger = {{ var:{rz} >= {size} }} localization_key = kehillah_reason_row_{p}_{s}_up_{name} }}\n')
                o.append(f'\ttext = {{ trigger = {{ var:{rz} <= -{size} }} localization_key = kehillah_reason_row_{p}_{s}_down_{name} }}\n')
            o.append('\ttext = { trigger = { always = yes } localization_key = kehillah_reason_none fallback = yes }\n}\n')
    return ''.join(o)


def loc():
    o = ['l_english:\n ' + HEAD + ' # The reasons on the pillar cards and in their tooltips.\n kehillah_reason_none:0 ""\n']
    for p, rows in INPUTS.items():
        for key, up, down in rows:
            o += [f' kehillah_reason_{p}_{key}_up{size}:0 "{text}"\n' for size, text in words(up)]
            o += [f' kehillah_reason_{p}_{key}_down{size}:0 "{text}"\n' for size, text in words(down)]
    o.append(' # The tooltip rows.\n')
    for p, rows in INPUTS.items():
        for s in range(1, min(len(rows), MOST_ROWS) + 1):
            line = f"[ROOT.Title.Custom('KehillahReason{cap(p)}{s}')]"
            for size in ('minor', 'moderate', 'major'):
                o.append(f' kehillah_reason_row_{p}_{s}_up_{size}:0 "\\n@change_up_good_1! {line} #weak ({size})#!"\n')
                o.append(f' kehillah_reason_row_{p}_{s}_down_{size}:0 "\\n@change_down_bad_1! {line} #weak ({size})#!"\n')
            if any(q == p for q, _ in ABSENT):
                o.append(f' kehillah_reason_row_{p}_{s}_absent:0 "\\n@change_down_bad_1! {line}"\n')
    return ''.join(o)


for path, text in ((EFFECTS, effects()), (CUSTOM, custom()), (LOC, loc())):
    path.write_text(text, encoding='utf-8-sig', newline='\n')
    print(path.relative_to(ROOT), len(text) // 1024, 'KB')
