"""What depth gives you to keep (docs/spec/2026-12-14-study-rework.md, stage 3: E, E2).

E2: each reading family gives one lasting character modifier, by the reader's total pips
(depth) in that family's tracks across the core texts: level I at 3 pips, II at 8, III at 15
(Exposition 3/7/12 and Esoteric 2/5/8, below).
  Analysis   Peshat, Remez, Iyyun                       +1/+2/+3 Learning
  Law        Pesak (and Tradition, on the Orit)         +1/+2/+3 Stewardship
  Preaching  Aggadah (and Devotion, Orit)               +1/+2/+3 Diplomacy
  Exposition Midrash                                    +5/10/15% monthly Piety
  Esoteric   Sod                                        +10/20/30% stress loss, +2 Intrigue at III

Also generated here: kehillah_study_depth_method_favoured_trigger (E: x1.5 Piety on a step in
a favoured reading). The modifiers go to common/modifiers/kehillah_reading_family_modifiers.txt.
"""
import os

from kehillah_book_forms import is_target

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MODIFIERS = os.path.join(ROOT, "common", "modifiers", "kehillah_reading_family_modifiers.txt")

# The thresholds are tunables (kehillah_reading_family_<family>_level_<n>, in
# common/script_values/kehillah_study_bonus_values.txt). The spec's 3/8/15 hold for Analysis,
# Law and Preaching; Midrash and Sod have too few tracks to reach 15 (Torah 5 + Prophets 4 + Writings
# 4 = 13 for Midrash, Torah 5 + Prophets 4 = 9 for Sod), so theirs are scaled to what they hold.
FAMILIES = {
    "analysis": (("pshat", "remez", "iyyun"), "learning_positive",
                 [{"learning": 1}, {"learning": 2}, {"learning": 3}]),
    "law": (("pesak", "tradition"), "stewardship_positive",
            [{"stewardship": 1}, {"stewardship": 2}, {"stewardship": 3}]),
    "preaching": (("aggadah", "devotion"), "diplomacy_positive",
                  [{"diplomacy": 1}, {"diplomacy": 2}, {"diplomacy": 3}]),
    "exposition": (("midrash",), "piety_positive",
                   [{"monthly_piety_gain_mult": "0.05"}, {"monthly_piety_gain_mult": "0.1"},
                    {"monthly_piety_gain_mult": "0.15"}]),
    "esoteric": (("esoteric",), "intrigue_positive",
                 [{"stress_loss_mult": "0.1"}, {"stress_loss_mult": "0.2"},
                  {"stress_loss_mult": "0.3", "intrigue": 2}]),
}
NAMES = {"analysis": "Analysis", "law": "Law", "preaching": "Preaching",
         "exposition": "Exposition", "esoteric": "Esoteric"}
ROMAN = ("I", "II", "III")
# The Orit's Tradition and Devotion tracks count for Law and Preaching only there (E2).
ORIT_ONLY = {"tradition", "devotion"}


def write_rewards(methods, profiles, values, triggers, effects, loc):
    ids = {m: n for m, (n, _) in methods.items()}

    # ---- E: is the reading of this depth step favoured? ----
    triggers += ["", "# Reader scope: the reading of the depth step just taken (var:kehillah_study_depth_method)",
                 "# is favoured by a tenet, the rite's or his own (study rework E).",
                 "kehillah_study_depth_method_favoured_trigger = {", "\tOR = {"]
    triggers += [f"\t\tAND = {{ var:kehillah_study_depth_method ?= {n} kehillah_reading_favoured_{m}_trigger = yes }}"
                 for m, n in ids.items()]
    triggers += ["\t}", "}"]

    # ---- Stage 4 (H): a reader's strength in each reading, his pips in its tracks ----
    values += ["", "# Character scope: total depth in one reading's core tracks; a rebbe teaches his strongest (H)."]
    for m in ids:
        parts = [f"kehillah_reading_{key}_{m}_depth" for key, profile in profiles.items() if is_target(key) and m in profile]
        values += [f"kehillah_reading_strength_{m} = {{", "\tvalue = 0", *[f"\tadd = {p}" for p in parts], "}"]

    # ---- Stage 5 (F2): why a reading is open, for the track tooltip ----
    # kehillah_reading_why_id_<id> (character scope): 0 not open; 1+i the rite holds tenet i of
    # FAVOURED_BY[m]; 10 the rite holds it as a base reading; 20+i he holds tenet i himself;
    # 30 learned from a teacher, 31 from a book, 32 learned otherwise (a sacred text, a save).
    # The tooltip reads kehillah_reading_why_<id * 100 + code>.
    from kehillah_reading_traditions import FAVOURED_BY, GENRE_OF, SHORT_NAME
    values += ["", "# Character scope: why a reading is open to him, for the track tooltip (study rework F2).",
               "kehillah_reading_why_id_0 = { value = 0 }"]
    effects += ["", "# Reader scope: note where he learned reading ID (KIND = book or teacher), for the track",
                "# tooltip (study rework F2).", "kehillah_reading_note_source_effect = {"]
    for m, n in ids.items():
        tenets = FAVOURED_BY.get(m, ())
        values += [f"kehillah_reading_why_id_{n} = {{", "\tvalue = 0", f"\tif = {{ limit = {{ kehillah_reading_known_{m}_trigger = yes }}"]
        chain = "if"
        for i, tenet in enumerate(tenets):
            values += [f"\t\t{chain} = {{ limit = {{ rite ?= {{ rite_has_tenet = {tenet} }} kehillah_reading_rite_state_{m} >= 3 }} value = {1 + i} }}"]
            chain = "else_if"
        values += [f"\t\t{chain} = {{ limit = {{ kehillah_reading_rite_state_{m} >= 2 }} value = 10 }}"]
        for i, tenet in enumerate(tenets):
            values += [f"\t\telse_if = {{ limit = {{ has_personal_tenet = {tenet} }} value = {20 + i} }}"]
        values += [f"\t\telse_if = {{ limit = {{ has_variable = kehillah_reading_teacher_{m} }} value = 30 }}",
                   f"\t\telse_if = {{ limit = {{ has_variable = kehillah_reading_book_{m} }} value = 31 }}",
                   "\t\telse = { value = 32 }", "\t}", "}"]
        effects += [f"\t{'if' if n == 1 else 'else_if'} = {{ limit = {{ $ID$ = {n} }} set_variable = {{ name = kehillah_reading_$KIND$_{m} value = $SOURCE$ }} }}"]
        name = f"[kehillah_reading_{m}|E]"
        base = n * 100
        loc += [f' kehillah_reading_why_{base}:0 ""']
        for i, tenet in enumerate(tenets):
            link = f"[GetTenetType('{tenet}').GetName( GetPlayer.GetRite )]"
            loc += [f' kehillah_reading_why_{base + 1 + i}:0 "\\nOpen: your rite holds {link}, which favours {name}."',
                    f' kehillah_reading_why_{base + 20 + i}:0 "\\nOpen: you hold {link}, which favours {name}."']
        loc += [f' kehillah_reading_why_{base + 10}:0 "\\nOpen: [GetPlayer.GetRite.GetName] holds {name} as its base reading in [kehillah_{GENRE_OF[m]}|E]."',
                # 2026-12-15 (F2 block 2): the teacher and the book by name.
                f' kehillah_reading_why_{base + 30}:0 "\\nOpen: you learned {name} from [GetPlayer.MakeScope.Var(\'kehillah_reading_teacher_{m}\').GetCharacter.GetTitledFirstName]."',
                f' kehillah_reading_why_{base + 31}:0 "\\nOpen: you learned {name} from #italic [Localize( Concatenate( \'kehillah_lib_name_\', GetPlayer.MakeScope.Var(\'kehillah_reading_book_{m}\').GetFlagName ) )]#!."',
                f' kehillah_reading_why_{base + 32}:0 "\\nOpen: you have learned {name}."']
    effects += ["}"]
    loc += [' kehillah_reading_why_0:0 ""']

    # ---- E2: pips per family, and the modifier ----
    values += ["", "# Reader scope: total depth in each reading family's core tracks (study rework E2)."]
    effects += ["", "# Reader scope: set the reading-family modifiers from the reader's pips (study rework E2).",
                "# Run after every step of depth (kehillah_depth_step_effect).",
                "kehillah_reading_family_modifiers_update_effect = {"]
    mods = ["﻿# GENERATED by scripts/kehillah_reading_rewards.py -- edit the generator, not this file.",
            "# The reading-family modifiers (docs/spec/2026-12-14-study-rework.md, E2).", ""]
    for fam, (readings, icon, levels) in FAMILIES.items():
        parts = [f"kehillah_reading_{key}_{m}_depth" for key, profile in profiles.items() if is_target(key)
                 for m in profile if m in readings and (m not in ORIT_ONLY or key == "work_orit")]
        values += [f"kehillah_reading_family_pips_{fam} = {{", "\tvalue = 0", *[f"\tadd = {p}" for p in parts], "}"]
        names = [f"kehillah_reading_family_{fam}_{i}" for i in (1, 2, 3)]
        # 2026-12-15 (Daniel): the family modifiers are retired for per-book ones
        # (write_track_rewards); this only removes them from characters who had them.
        effects += [f"\t# {NAMES[fam]} (retired)",
                    *[f"\tif = {{ limit = {{ has_character_modifier = {n} }} remove_character_modifier = {n} }}" for n in names]]
        for i, level in enumerate(levels, start=1):
            mods += [f"kehillah_reading_family_{fam}_{i} = {{", f"\ticon = {icon}",
                     *[f"\t{k} = {v}" for k, v in level.items()], "}"]
            loc += [f' kehillah_reading_family_{fam}_{i}:0 "{NAMES[fam]} {ROMAN[i - 1]}"',
                    f' kehillah_reading_family_{fam}_{i}_desc:0 "Years spent deep in the core texts, in the readings of the '
                    f'{NAMES[fam]} [kehillah_reading_family|E]."']
    effects += ["\tkehillah_track_reward_update_effect = yes", "}"]
    with open(MODIFIERS, "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(mods) + "\n")

    write_track_rewards(profiles, values, effects, loc)

    # ---- E: completing a track (the siyum toast) ----
    loc += [' kehillah_depth_siyum_t:0 "Siyum Held"',
            " kehillah_depth_siyum_d:0 \"You completed the #V [GetPlayer.Custom('KehillahDepthStepReading')]#! reading track for #italic [Localize(Concatenate('kehillah_lib_name_', SCOPE.GetFlagName('kehillah_siyum_work')))]#!.\""]


# ---- 2026-12-15 (Daniel): lasting rewards per book, at every level ----
# Each depth track (a book read one way) gives its own modifier, one at a time, by state:
#   lower levels: +5% lifestyle XP per level in the reading's skill (XP_SKILL);
#   the last levels: the flat reward (READING_STAT), keeping the XP at its highest.
# How many last levels pay the flat reward follows the book's deepest level in your rite:
#   5 or 4 (Divine, Prophetic): two (+1 then +2); 3 (Foundational): one (+1); 2 (Authoritative): none.
# The state code is XP tier * 10 + flat level: 10, 20, 30, 21, 22, 31, 32. The max depth follows
# the book's standing in the reader's rite, so every code exists for every track.
# 2026-12-30 (Daniel): the lasting reward is no longer one modifier per book and reading. BOONS
# below adds every track into one modifier per gift, scaled, with the books named in its breakdown.
# The per-track modifiers stay defined for two things only: the study-result window shows what this
# level gave (kehillah_study_completion.py), and older saves shed them once
# (kehillah_track_reward_merge_save_effect). Nothing grants them.
# The family totals above stay generated so old saves can shed their modifiers.
TRACK_MODIFIERS = os.path.join(ROOT, "common", "modifiers", "kehillah_track_reward_modifiers.txt")
SKILL = {"learning": "Learning", "stewardship": "Stewardship", "diplomacy": "Diplomacy"}
READING_STAT = {"pshat": "learning", "remez": "learning", "iyyun": "learning", "philosophy": "learning",
                "pesak": "stewardship", "tradition": "stewardship",
                "aggadah": "diplomacy", "devotion": "diplomacy",
                "midrash": "piety", "esoteric": "mystic", "mysticism": "mystic"}
XP_SKILL = {"pshat": "learning", "remez": "learning", "iyyun": "learning", "philosophy": "learning",
            "midrash": "learning", "pesak": "stewardship", "tradition": "stewardship",
            "aggadah": "diplomacy", "devotion": "diplomacy",
            "esoteric": "intrigue", "mysticism": "intrigue"}
# Percent, in every lifestyle: 5 in one skill before the books shared one modifier (2026-12-30).
XP_STEP = 3
STAT_LEVELS = {s: [{s: 1}, {s: 2}] for s in SKILL}
STAT_LEVELS["piety"] = [{"monthly_piety_gain_mult": "0.05"}, {"monthly_piety_gain_mult": "0.1"}]
STAT_LEVELS["mystic"] = [{"stress_loss_mult": "0.1", "intrigue": 1}, {"stress_loss_mult": "0.2", "intrigue": 2}]
STAT_ICON = {"learning": "skill_learning_icon", "stewardship": "skill_stewardship_icon",
             "diplomacy": "skill_diplomacy_icon", "piety": "piety_icon", "mystic": "stress_loss_icon",
             "intrigue": "skill_intrigue_icon"}
MOD_ICON = {"learning": "learning_positive", "stewardship": "stewardship_positive",
            "diplomacy": "diplomacy_positive", "piety": "piety_positive", "mystic": "intrigue_positive",
            "intrigue": "intrigue_positive"}
CODES = (10, 20, 30, 21, 22, 31, 32)

# READING_STAT's gifts, then the XP: (name, what its scale line says).
BOONS = {"learning": ("Deep Study: Learning", "Each step toward mastery that teaches Learning"),
         "stewardship": ("Deep Study: Stewardship", "Each step toward mastery that teaches Stewardship"),
         "diplomacy": ("Deep Study: Diplomacy", "Each step toward mastery that teaches Diplomacy"),
         "piety": ("Deep Study: Piety", "Each step toward mastery in Midrash"),
         "mystic": ("Deep Study: Hidden Things", "Each step toward mastery in the hidden readings"),
         "experience": ("Habits of Study", "Each level of study")}


def write_boons(parts, mods, values, effects, loc):
    """One scaled modifier per gift. PARTS: gift -> [(value name, the track's name)]."""
    mods += ["", "# What a reader keeps from all his books, added up (2026-12-30). These are the ones granted."]
    values += ["", "# Character scope: the steps that count for each lasting gift, book by book."]
    effects += ["", "# Reader scope: measure his lasting gifts again. A scale is read when the modifier is given,",
                "# so each is taken off first. Run after every step of depth.", "kehillah_track_reward_update_effect = {"]
    for boon, (name, line) in BOONS.items():
        mod, value = f"kehillah_study_boon_{boon}_modifier", f"kehillah_study_boon_{boon}_value"
        body = {"monthly_lifestyle_xp_gain_mult": f"{XP_STEP / 100:g}"} if boon == "experience" else STAT_LEVELS[boon][0]
        mods += [f"{mod} = {{", f"\ticon = {MOD_ICON['learning' if boon == 'experience' else boon]}",
                 *[f"\t{k} = {v}" for k, v in body.items()],
                 "\tscale = {", f"\t\tvalue = {value}", f"\t\tdesc = kehillah_study_boon_{boon}_scale_desc",
                 "\t\tdisplay_mode = scaled", "\t}", "}"]
        values += [f"{value} = {{", "\tvalue = 0",
                   *[f"\tif = {{ limit = {{ {v} > 0 }} add = {{ value = {v} desc = {track} }} }}" for v, track in parts[boon]], "}"]
        effects += [f"\tif = {{ limit = {{ has_character_modifier = {mod} }} remove_character_modifier = {mod} }}",
                    f"\tif = {{ limit = {{ {value} > 0 }} add_character_modifier = {mod} }}"]
        loc += [f' {mod}:0 "{name}"', f' {mod}_desc:0 "What stays with a reader after years with the same books."',
                f' kehillah_study_boon_{boon}_scale_desc:0 "\\t#weak {line}#!"']
    effects += ["}"]

# The card's summary: one number per stat and book, earned so far and the most it can give.
# (key, unit after the number, words) -- in the order the card lists them.
SUMMARY = [("learning", "", "Learning"), ("stewardship", "", "Stewardship"), ("diplomacy", "", "Diplomacy"),
           ("intrigue", "", "Intrigue"), ("piety", "%", "monthly Piety"), ("stress", "%", "Stress loss"),
           ("xp_learning", "%", "Learning XP"), ("xp_stewardship", "%", "Stewardship XP"),
           ("xp_diplomacy", "%", "Diplomacy XP"), ("xp_intrigue", "%", "Intrigue XP")]


# 2026-12-15 (Daniel's polish): the card lists each skill once, its flat bonus and its XP together,
# then Piety and Stress loss. (group, flat key or None, XP key or None, icon, word)
GROUPS = [("learning", "learning", "xp_learning", "skill_learning_icon", "Learning"),
          ("stewardship", "stewardship", "xp_stewardship", "skill_stewardship_icon", "Stewardship"),
          ("diplomacy", "diplomacy", "xp_diplomacy", "skill_diplomacy_icon", "Diplomacy"),
          ("intrigue", "intrigue", "xp_intrigue", "skill_intrigue_icon", "Intrigue"),
          ("piety", "piety", None, "piety_icon", "Piety"),
          ("stress", "stress", None, "stress_loss_icon", "Stress loss")]


def summary_parts(m, level, xp, kind):
    """[(summary key, script-value expression)] for one track. LEVEL is the flat level (0-2), XP the
    XP tier, KIND the number of flat levels: each a value name or a number."""
    stat = READING_STAT[m]
    out = [(f"xp_{XP_SKILL[m]}", f"{{ value = {xp} multiply = {XP_STEP} }}")]
    if stat in SKILL:
        out.append((stat, level))
    elif stat == "piety":
        out.append(("piety", f"{{ value = {level} multiply = 5 }}"))
    else:
        out += [("stress", f"{{ value = {level} multiply = 10 }}"), ("intrigue", level)]
    return out


def write_track_rewards(profiles, values, effects, loc):
    from kehillah_reading_traditions import SHORT_NAME
    values += ["", "# Character scope: a book's depth tracks and their rewards (2026-12-15, per book, every level).",
               "# kind: how many last levels pay the flat reward (2, 1, 0); xpcap: the levels below them."]
    boon_parts = {b: [] for b in BOONS}
    effects += ["", "# Character scope, once per save made before 2026-12-30: the modifiers books gave one by one",
                "# make way for the merged ones (kehillah_sefer_migrate_save_effect).",
                "kehillah_track_reward_merge_save_effect = {"]
    mods = ["﻿# GENERATED by scripts/kehillah_reading_rewards.py -- edit the generator, not this file.",
            "# The per-track ones are for display and for old saves; the merged ones are at the end",
            "# (docs/implementation/2026-12-30-merged-modifiers.md).", ""]
    for key, profile in profiles.items():
        mx = f"kehillah_reading_{key}_max_depth"
        kind, xpcap = f"kehillah_track_reward_kind_{key}", f"kehillah_track_reward_xpcap_{key}"
        values += [f"{kind} = {{ value = 0 if = {{ limit = {{ {mx} >= 4 }} value = 2 }} "
                   f"else_if = {{ limit = {{ {mx} >= 3 }} value = 1 }} }}",
                   f"kehillah_track_reward_first_{key} = {{ value = {mx} if = {{ limit = {{ {mx} >= 4 }} subtract = 1 }} }}",
                   f"{xpcap} = {{ value = {mx} subtract = {kind} min = 0 }}"]
        earned, total = {}, {}
        for m in profile:
            if m not in READING_STAT:
                continue
            depth = f"kehillah_reading_{key}_{m}_depth"
            level, xp, code = (f"kehillah_track_reward_level_{key}_{m}", f"kehillah_track_reward_xp_{key}_{m}",
                               f"kehillah_track_reward_code_{key}_{m}")
            values += [f"{level} = {{", "\tvalue = 0",
                       f"\tif = {{ limit = {{ {kind} = 2 {depth} >= {mx} }} value = 2 }}",
                       f"\telse_if = {{ limit = {{ {kind} >= 1 {depth} >= kehillah_track_reward_first_{key} }} value = 1 }}",
                       "}",
                       f"{xp} = {{ value = {depth} max = {xpcap} }}",
                       f"{code} = {{ value = {xp} multiply = 10 add = {level} }}"]
            for k, expr in summary_parts(m, level, xp, kind):
                earned.setdefault(k, []).append(expr)
            for k, expr in summary_parts(m, kind, xpcap, kind):
                total.setdefault(k, []).append(expr)
            names = {c: f"kehillah_track_reward_{key}_{m}_{c}" for c in CODES}
            effects += [f"\tif = {{ limit = {{ has_character_modifier = {n} }} remove_character_modifier = {n} }}" for n in names.values()]
            boon_parts[READING_STAT[m]].append((level, names[10]))
            boon_parts["experience"].append((xp, names[10]))
            stat = READING_STAT[m]
            for c in CODES:
                tier, flat = divmod(c, 10)
                body = {"monthly_lifestyle_xp_gain_mult": f"{tier * XP_STEP / 100:g}"}
                if flat:
                    body.update(STAT_LEVELS[stat][flat - 1])
                mods += [f"{names[c]} = {{", f"\ticon = {MOD_ICON[stat if flat else XP_SKILL[m]]}",
                         *[f"\t{k} = {v}" for k, v in body.items()], "}"]
                loc += [f' {names[c]}:0 "$kehillah_lib_name_{key}$: {SHORT_NAME[m]}"',
                        f' {names[c]}_desc:0 "Years of study in $kehillah_lib_name_{key}$, read as {SHORT_NAME[m]}."']
        values += summary_values(key, earned, total)
    effects += ["\tkehillah_track_reward_update_effect = yes", "}"]
    write_boons(boon_parts, mods, values, effects, loc)
    with open(TRACK_MODIFIERS, "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(mods) + "\n")


def summary_values(key, earned, total):
    """kehillah_book_rw_e_<stat>_<work> (earned), _r_ (still to earn), and _e_any_/_r_any_."""
    out = []
    for k, _unit, _words in SUMMARY:
        e = earned.get(k, [])
        t = total.get(k, [])
        out += [f"kehillah_book_rw_e_{k}_{key} = {{ value = 0 {' '.join(f'add = {x}' for x in e)} }}",
                f"kehillah_book_rw_t_{k}_{key} = {{ value = 0 {' '.join(f'add = {x}' for x in t)} }}",
                f"kehillah_book_rw_r_{k}_{key} = {{ value = kehillah_book_rw_t_{k}_{key} subtract = kehillah_book_rw_e_{k}_{key} }}"]
    for g, flat, xpk, _i, _w in GROUPS:
        for p in ("e", "r"):
            out += [f"kehillah_book_rw_{p}_g_{g}_{key} = {{ value = kehillah_book_rw_{p}_{flat}_{key}"
                    + (f" add = kehillah_book_rw_{p}_{xpk}_{key}" if xpk else "") + " }"]
    out += [f"kehillah_book_rw_e_any_{key} = {{ value = 0 {' '.join(f'add = kehillah_book_rw_e_{k}_{key}' for k, _u, _w in SUMMARY)} }}",
            f"kehillah_book_rw_r_any_{key} = {{ value = 0 {' '.join(f'add = kehillah_book_rw_r_{k}_{key}' for k, _u, _w in SUMMARY)} }}"]
    return out


def summary_zero_values(key):
    """The same values, all 0, for a book with no depth tracks."""
    return ([f"kehillah_book_rw_{p}_{k}_{key} = {{ value = 0 }}" for k, _u, _w in SUMMARY for p in ("e", "r")]
            + [f"kehillah_book_rw_{p}_g_{g}_{key} = {{ value = 0 }}" for g, *_ in GROUPS for p in ("e", "r")]
            + [f"kehillah_book_rw_e_any_{key} = {{ value = 0 }}", f"kehillah_book_rw_r_any_{key} = {{ value = 0 }}"])
