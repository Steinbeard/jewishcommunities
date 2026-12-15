"""What depth gives you to keep (docs/spec/2026-12-14-study-rework.md, stage 3: E, E2).

E2: each reading family gives one lasting character modifier, by the reader's total pips
(depth) in that family's tracks across the core texts: level I at 3 pips, II at 8, III at 15
(Exposition 3/7/12 and Esoteric 2/5/8, below).
  Analysis   Peshat, Remez, Iyyun                       +1/+2/+3 Learning
  Law        Pesak (and Tradition, on the Orit)         +1/+2/+3 Stewardship
  Preaching  Homiletics, Aggadah (and Devotion, Orit)   +1/+2/+3 Diplomacy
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
    "preaching": (("homiletics", "aggadah", "devotion"), "diplomacy_positive",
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
    from kehillah_reading_traditions import FAVOURED_BY, SHORT_NAME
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
        loc += [f' kehillah_reading_why_{base + 10}:0 "\\nOpen: your rite holds {name}, a base reading of its tradition."',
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
    loc += [' kehillah_depth_siyum_t:0 "A Siyum"',
            " kehillah_depth_siyum_d:0 \"You have studied this book through #V [GetPlayer.Custom('KehillahDepthStepReading')]#! as deeply as your rite's learning goes. Your community holds a siyum in your honour.\""]


# ---- 2026-12-15 (Daniel): lasting rewards per book, not per family ----
# Each depth track (a book read one way) gives its own modifier near its bottom. The family
# totals above stay generated so old saves can shed their modifiers; nothing adds them now.
#   max depth 4-5 (Divine, Prophetic): +1 at the second-to-last level, +2 at the last
#   max depth 3 (Foundational: the Mishnah, each Talmud order): +1 at the last level
#   max depth 2 (Authoritative): none; the book's study bonuses are its reward
# The max depth follows the book's standing in the reader's rite, so all of this is live.
TRACK_MODIFIERS = os.path.join(ROOT, "common", "modifiers", "kehillah_track_reward_modifiers.txt")
SKILL = {"learning": "Learning", "stewardship": "Stewardship", "diplomacy": "Diplomacy"}
READING_STAT = {"pshat": "learning", "remez": "learning", "iyyun": "learning", "philosophy": "learning",
                "pesak": "stewardship", "tradition": "stewardship",
                "homiletics": "diplomacy", "aggadah": "diplomacy", "devotion": "diplomacy",
                "midrash": "piety", "esoteric": "mystic", "mysticism": "mystic"}
STAT_LEVELS = {s: [{s: 1}, {s: 2}] for s in SKILL}
STAT_LEVELS["piety"] = [{"monthly_piety_gain_mult": "0.05"}, {"monthly_piety_gain_mult": "0.1"}]
STAT_LEVELS["mystic"] = [{"stress_loss_mult": "0.1", "intrigue": 1}, {"stress_loss_mult": "0.2", "intrigue": 2}]
STAT_ICON = {"learning": "skill_learning_icon", "stewardship": "skill_stewardship_icon",
             "diplomacy": "skill_diplomacy_icon", "piety": "piety_icon", "mystic": "stress_loss_icon"}
MOD_ICON = {"learning": "learning_positive", "stewardship": "stewardship_positive",
            "diplomacy": "diplomacy_positive", "piety": "piety_positive", "mystic": "intrigue_positive"}


def write_track_rewards(profiles, values, effects, loc):
    from kehillah_reading_traditions import SHORT_NAME
    values += ["", "# Character scope: how a book's depth tracks reward you (2026-12-15, per book):",
               "# 2 = +1 at the second-to-last level and +2 at the last; 1 = +1 at the last; 0 = none."]
    effects += ["", "# Reader scope: set each depth track's own reward modifier (2026-12-15, per book).",
                "# Run after every step of depth, through kehillah_reading_family_modifiers_update_effect.",
                "kehillah_track_reward_update_effect = {"]
    mods = ["﻿# GENERATED by scripts/kehillah_reading_rewards.py -- edit the generator, not this file.",
            "# Each depth track's lasting reward (docs/spec/2026-12-14-study-rework.md, E2 as revised 2026-12-15).", ""]
    for key, profile in profiles.items():
        mx = f"kehillah_reading_{key}_max_depth"
        values += [f"kehillah_track_reward_kind_{key} = {{ value = 0 if = {{ limit = {{ {mx} >= 4 }} value = 2 }} "
                   f"else_if = {{ limit = {{ {mx} >= 3 }} value = 1 }} }}",
                   f"kehillah_track_reward_first_{key} = {{ value = {mx} if = {{ limit = {{ {mx} >= 4 }} subtract = 1 }} }}"]
        for m in profile:
            stat = READING_STAT.get(m)
            if not stat:
                continue
            depth = f"kehillah_reading_{key}_{m}_depth"
            names = [f"kehillah_track_reward_{key}_{m}_{i}" for i in (1, 2)]
            values += [f"kehillah_track_reward_level_{key}_{m} = {{", "\tvalue = 0",
                       f"\tif = {{ limit = {{ kehillah_track_reward_kind_{key} = 2 {depth} >= {mx} }} value = 2 }}",
                       f"\telse_if = {{ limit = {{ kehillah_track_reward_kind_{key} >= 1 {depth} >= kehillah_track_reward_first_{key} }} value = 1 }}",
                       "}"]
            lvl = f"kehillah_track_reward_level_{key}_{m}"
            effects += [f"\tif = {{ limit = {{ {lvl} = 2 }}",
                        f"\t\tif = {{ limit = {{ NOT = {{ has_character_modifier = {names[1]} }} }} add_character_modifier = {{ modifier = {names[1]} }} }}",
                        f"\t\tif = {{ limit = {{ has_character_modifier = {names[0]} }} remove_character_modifier = {names[0]} }}",
                        "\t}", f"\telse_if = {{ limit = {{ {lvl} = 1 }}",
                        f"\t\tif = {{ limit = {{ NOT = {{ has_character_modifier = {names[0]} }} }} add_character_modifier = {{ modifier = {names[0]} }} }}",
                        f"\t\tif = {{ limit = {{ has_character_modifier = {names[1]} }} remove_character_modifier = {names[1]} }}",
                        "\t}", "\telse = {",
                        *[f"\t\tif = {{ limit = {{ has_character_modifier = {n} }} remove_character_modifier = {n} }}" for n in names],
                        "\t}"]
            for i, level in enumerate(STAT_LEVELS[stat]):
                mods += [f"{names[i]} = {{", f"\ticon = {MOD_ICON[stat]}", *[f"\t{k} = {v}" for k, v in level.items()], "}"]
                loc += [f' {names[i]}:0 "$kehillah_lib_name_{key}$: {SHORT_NAME[m]} {ROMAN[i]}"',
                        f' {names[i]}_desc:0 "Years of study in $kehillah_lib_name_{key}$, read as {SHORT_NAME[m]}, '
                        f'{"as deep as your rite goes" if i else "close to as deep as your rite goes"}."']
    effects += ["}"]
    with open(TRACK_MODIFIERS, "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(mods) + "\n")
