"""Names made of initials, as Rashi and the Rambam have them (Daniel, 2026-12-28).

Writes the nicknames, their texts, the letters of names and the draw. An author is given one when a book of
his becomes Celebrated: common/scripted_effects/kehillah_acronym_effects.txt. Run it after a change here;
--check only compares. A nickname is a fixed definition, so that it stays with him after his death.

The first rule is the usual one: Rabbi Moshe Ben Maimon. The others are rarer, for variety and for men whose
father has no letter here: Rabbi Shlomo Yitzhaki, Rabbenu Nissim, Morenu Ha-Rav Rabbi Meir, Rabbi Zerachya
Ha-Levi.
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
# Men's names by their first Hebrew letter as it is heard: alef and ayin are one, so are tet and tav, het and
# he, kaf and kuf, samekh and sin. All names of our lists, and those men have in the history files.
LETTERS = {
    "a": """Abaye Amittai Arus Ahai Ammar Ammi Aziz Abba_Mari Adam Aharon Ahimaaz Akabon Akiva Amos Amram Anan Anatoli Angelo Anshel Asher Astruc Avraham Avtalyon Azarya
            Efraim Elazar Elchanan Eli Elia Eliezer Elisha Eliyahu Elyakim Ezra Immanuel Itamar Iyov Ovadya Oved Ulla Uri Uriel Uziel
            Aaron Abraham Abba Amunah Asa Azariah Eldad Eleazar ElAzar EliEzer Elijah Eliyyahu Elyasaf Ephraim Efrayim Esaw Ithiel Obadiah Ovadyah Ezekiel""",
    "b": "Baboi Bundar Bahman Bahya Baruch Bezalel Binyamin Boaz Bonastruc Bonaventura Bondia Bonfiglio Benjamin Berekhya Bulan Barhun",
    "d": "Dan Daniel David Dosa Dov Dawid Daniyyel Daryawesh",
    "f": "Faraj Farrukh Feivel Paltiel Paltoi Papa Pinchas Fakhr",
    "g": "Gad Gavriel Gershom Gershon Gidon Gimpel Guri Gamaliel",
    "h": """Chagai Hilai Hasan Chanan Chananel Chananya Chanina Chanoch Chanokh Chanukah Chisda Chisdai Chiya Chizkiyahu Chofni Hai Hasdai Herakles Hillel
            Hirsch Hoshea Huna Hushiel Chaim Chelbo Chushiel Halfon Hananeel Hanukkah Hassun Hayyim Hezekiah Hibbat""",
    "k": "Kalev Kimoi Kalman Kalonymos Kehat Kohen_Tzedek Kuti Consiglio Conso Kahana Kafnai Khalaf Qalonimus Kisa",
    "l": "Labrat Leib Leon Levi",
    "m": """Machir Mahli Mebasser Maimon Malachi Mali Matityahu Matzliach Meir Menachem Menashe Meshulam Meshullam Micha Michael Mihran Mishael Mnason
            Mordechai Moshe Mubchar Mukhtar Musa Manasseh Mattan Mattityahu Menahem Menashsheh Mevorakh Moses Madmun Mahdhdhib""",
    "n": """Nachshon Nadiv Naftali Natan Natronai Nechemya Nechunya Netanel Netaniel Netira Nissim Noach Nahray Nechemyah Nehorai Nisi""",
    "r": "Rav Rava Ravrevai Refael Reuven Ruzbih Reuel Ravi",
    "s": "Saadia Sahl Salman Sar_Shalom Simcha Susskind Saadiah Salih Seraiah",
    "sh": """Shabbetai Sheshna Shallum Shammai Shaul Shealtiel Shefatya Shelachya Shem Shem_Tov Shemarya Shemaya Sherira Sheshet Shet Shilo Shimon
             Shimshon Shlomo Shmuel Shalom ShaUl Shelomoh ShemaYah Shemaryah ShemuEl Shneur Simeon""",
    "t": "Tahor Tarfon Todros Toviya",
    "tz": "Tzadok Tzemach Zvi",
    "v": "Vidal Vitale",
    "y": """Yaakov Yahya Yair Yakar Yechezkel Yechiel Yedaya Yefet Yehonatan Yehosef Yehoshua Yehoyakim Yehuda Yehudai Yekutiel Yeshayahu
            Yeshua Yirmiyahu Yishai Yishmael Yisrael Yissachar Yitzhak Yoav Yochanan Yoel Yom_Tov Yonah Yosef Yossi
            Isaac Joseph YechiEl Yehudah Yekuthiel Yitzchak Yusuf Yadon Yavdi""",
    "z": "Zakkai Zalman Zecharya Zelig Zerach Zerachya Zerubavel Zev Zevulun Zutra Zachariah Zebulun Zakkar",
}
# Men of the history files who go by a text of their own.
NAMED = {
    "a": "davidic_name_mar_ukba gaon_name_aaron_ben_moses gaon_name_abiathar gaon_name_azariah_ha_levi record_asher_ben_nehemiah", "f": "petahiah_name",
    "h": "davidic_name_hisdai davidic_name_hodaya", "m": "gaon_name_malka gaon_name_moses_ha_levi_ben_nethanel", "s": "gaon_name_sar_shalom_ha_levi", "sh": "author_kayyara gaon_name_solomon",
    "tz": "davidic_name_tzemah gaon_name_zemah_ben_josiah", "y": "davidic_name_jehoshaphat davidic_name_josiah sefer_author_isaac_siponto",
}
LETTERS = {letter: names.split() + [f"kehillah_{n}" for n in NAMED.get(letter, "").split()] for letter, names in LETTERS.items()}
# His own letter with the R of Rabbi before it, and the letter that ends it. An R of his own makes no word.
OPENS = {**{c: f"Ra{c}" for c in LETTERS if c not in "ary"}, "a": "Ra'a", "y": "Ri"}
ENDS = {c: c for c in LETTERS} | {"a": "", "b": "v", "y": "i"}
# Taken by the men themselves; or a word nobody would be called by (Rasha: wicked. Ra'av: famine. Riv: a quarrel.
# Rabbi, Rabban, Rabbah: a title or a sage of the Talmud. Ragbag, Ratbag: English).
KEPT = {"Rashi", "Rambam"}
UNFIT = {"Rasha", "Rashah", "Ra'av", "Ra'ash", "Ra'a", "Rahav", "Riv", "Rir", "Ria", "Rii", "Rig", "Rata", "Radar", "Rabat", "Rafah", "Raki",
         "Rabbi", "Rabban", "Rabba", "Rabbah", "Raba", "Rava", "Ragbag", "Ratbag"}


def ben(a, b):
    """Moshe ben Maimon: Rambam. Shlomo ben Aderet: Rashba. Avraham ben David: Ra'avad. Yitzhak ben Sheshet: Rivash."""
    return (OPENS[a] + ("v" if a in "ay" else "b")) + ("i" if b == "y" else "a" + ENDS[b])


def short(a, b):
    """Shlomo Yitzhaki: Rashi. David Kimhi: Radak. Yitzhak al-Fasi: Rif."""
    if a == "y": return "Ri" + ENDS[b]
    if a == "a": return "Ra'" + ("i" if b == "y" else "a" + ENDS[b])
    return OPENS[a] + ("i" if b == "y" else "a" + ENDS[b])


RABBENU = {"n": "Ran", "m": "Ram", "sh": "Rash", "y": "Ri", "d": "Rad", "z": "Raz", "h": "Rah", "tz": "Ratz"}  # the Ran, the Ri
MAHAR = {"m": "Maharam", "sh": "Maharash", "y": "Mahari", "a": "Mahara", "t": "Maharit", "l": "Maharal", "tz": "Maharatz",
         **{c: f"Mahara{c}" for c in "dfghknrsz"}, "b": "Maharav"}
LEVI = {"m": "Ramah", "a": "Ra'ah", "z": "Razah", "y": "Rihal", "sh": "Rashal", "tz": "Ratzah", **{c: f"Ra{c}ah" for c in "dghknst"}}


def table():
    """style -> {(his letter, his father's or None): name}. No two styles give one name."""
    out = {"ben": {(a, b): ben(a, b) for a in OPENS for b in LETTERS}, "short": {(a, b): short(a, b) for a in OPENS for b in LETTERS},
           "rabbenu": {(a, None): n for a, n in RABBENU.items()} | {("a", None): "Rosh"}, "mahar": {(a, None): n for a, n in MAHAR.items()},
           "levi": {(a, None): n for a, n in LEVI.items()}}
    seen = {}
    for style in ("ben", "rabbenu", "mahar", "levi", "short"):
        for pair, name in list(out[style].items()):
            if name in KEPT | UNFIT or seen.setdefault(slug(name), style) != style: del out[style][pair]
    return out


def slug(name): return re.sub(r"[^a-z]", "", name.lower())
def every(): return {slug(n): (n, style) for style, rows in table().items() for n in rows.values()}


HEAD = "# Generated by scripts/kehillah_acronyms.py. Do not edit.\n"


def nicknames(): return HEAD + "".join(f"nick_kehillah_rt_{s} = {{}}\n" for s in every())


def loc():
    out = ["l_english:", " " + HEAD.strip()]
    for s, (name, style) in every().items():
        ha = style != "mahar"
        out += [f' nick_kehillah_rt_{s}:0 "{name}"', f' nick_kehillah_rt_{s}_desc:0 "$KEHILLAH_RT_{style.upper()}_DESC$"',
                f' kehillah_title_p_rt_{s}:0 "{"ha-" if ha else ""}{name}"', f' kehillah_title_g_rt_{s}:0 "{"the " if ha else ""}{name}"']
    # Two who had theirs before the game (nick_kehillah_rashi, nick_kehillah_rambam).
    return "\n".join(out + [f' kehillah_title_{k}_rt_{s}:0 "{t}"' for s, p, g in (("rashi", "Rashi", "Rashi"), ("rambam", "ha-Rambam", "the Rambam"))
                            for k, t in (("p", p), ("g", g))]) + "\n"


def triggers():
    out = [HEAD + "# Scope: a man. His name begins with this letter, in Hebrew. Read only when he is given a name of initials:", "# has_first_name is slow."]
    for letter, names in LETTERS.items():
        out += [f"kehillah_rt_letter_{letter}_trigger = {{", "\tOR = {", *(f"\t\thas_first_name = {n}" for n in names), "\t}", "}"]
    return "\n".join(out) + "\n"


def chain(rows, t):
    out = []
    for i, (cond, body) in enumerate(rows):
        body = body if isinstance(body, list) else [body]
        if len(body) == 1: out.append(f"{t}{'else_' if i else ''}if = {{ limit = {{ {cond} }} {body[0]} }}")
        else: out += [f"{t}{'else_' if i else ''}if = {{", f"{t}\tlimit = {{ {cond} }}", *(f"{t}\t{x}" for x in body), f"{t}}}"]
    return out


def take(name): return f"kehillah_acronym_take_effect = {{ N = {slug(name)} }}"


def effects():
    out = [HEAD + "# Scope: a man. Saves the letter his name begins with, and his father's (kehillah_acronym_effects.txt).", "kehillah_acronym_letters_effect = {"]
    for n in (1, 2): out.append(f"\tsave_temporary_scope_value_as = {{ name = kehillah_rt_{n} value = flag:none }}")
    out += chain([(f"kehillah_rt_letter_{c}_trigger = yes", f"save_temporary_scope_value_as = {{ name = kehillah_rt_1 value = flag:{c} }}") for c in LETTERS], "\t")
    out += ["\tfather ?= {"] + chain([(f"kehillah_rt_letter_{c}_trigger = yes", f"save_temporary_scope_value_as = {{ name = kehillah_rt_2 value = flag:{c} }}") for c in LETTERS], "\t\t") + ["\t}", "}"]
    for style, rows in table().items():
        out.append(f"kehillah_acronym_{style}_effect = {{")
        if None in {b for _, b in rows}:
            out += chain([(f"scope:kehillah_rt_1 = flag:{a}" + (" has_first_name = Asher" if n == "Rosh" else ""), take(n)) for (a, _), n in rows.items()], "\t")
        else:
            out += chain([(f"scope:kehillah_rt_1 = flag:{a}", chain([(f"scope:kehillah_rt_2 = flag:{b}", take(n)) for (x, b), n in rows.items() if x == a], ""))
                          for a in dict.fromkeys(a for a, _ in rows)], "\t")
        out.append("}")
    return "\n".join(out) + "\n"


FILES = {"common/nicknames/kehillah_acronym_generated_nicknames.txt": nicknames, "localization/english/kehillah_acronym_generated_l_english.yml": loc,
         "common/scripted_triggers/kehillah_acronym_generated_triggers.txt": triggers, "common/scripted_effects/kehillah_acronym_generated_effects.txt": effects}


def main():
    stale = []
    for name, make in FILES.items():
        path = ROOT / name; new = make().replace("\r\n", "\n")
        if path.exists() and path.read_bytes().decode("utf-8-sig").replace("\r\n", "\n") == new: continue
        stale.append(name)
        if "--check" not in sys.argv: path.write_bytes(b"\xef\xbb\xbf" + new.encode()); print("wrote", name)
    if "--check" in sys.argv and stale: sys.exit("out of date: " + ", ".join(stale))


if __name__ == "__main__": main()
