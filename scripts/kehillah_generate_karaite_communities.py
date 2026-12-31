"""Generate the dated Karaite roster; see docs/implementation/2026-11-15-karaite-community-seats.md.

Run scripts/kehillah_fathers.py after it: that puts back the leaders' fathers."""
from pathlib import Path
from kehillah_community_arms import community_arms

ROOT = Path(__file__).resolve().parent.parent
GOV = "government = kehillah_government succession_laws = { kehillah_appointment_succession_law }"
# key, county, name, start dates, founded (approx), culture, representative names
SEATS = [
    ("nahavand_karaites", "c_nihawand", "Nahavand", (867, 1066), 850, "radhanite", ("Binyamin", "Yosef")),
    ("qumis_karaites", "c_damghan", "Qumis", (867,), 850, "radhanite", ("Shlomo",)),
    ("tustar_karaites", "c_tustar", "Tustar", (1066, 1178), 1000, "radhanite", ("Yitzhak", "Moshe")),
    ("ramla_karaites", "c_jaffa", "Ramla", (1066,), 720, "mustarab", ("Yosef",)),
    ("gharbiya_karaites", "c_al-gharbiya", "al-Gharbiya", (1066, 1178), 1000, "mustarab", ("Natan", "Aharon")),
    ("talavera_karaites", "c_malagon", "Talavera", (1066,), 1030, "sephardi", ("Yehuda",)),
    ("cyprus_karaites", "c_famagusta", "Cyprus", (1178,), 1100, "romaniote", ("Shlomo",)),
    ("attaleia_karaites", "c_lycia", "Attaleia", (1178,), 1000, "romaniote", ("Eliyahu",)),
    ("ascalon_karaites", "c_ghazza", "Ascalon", (1178,), 1000, "mustarab", ("Avraham",)),
    ("trebizond_karaites", "c_trebizond", "Trebizond", (1178,), 1150, "romaniote", ("Aharon",)),
    # 2026-11-28: Ibn Daud's Werejlan, "one city in the Maghreb, in the desert" (Epilogue 38-39).
    # Keep new seats at the end: leader IDs are assigned in table order.
    ("wargla_karaites", "c_wargla", "Ouargla", (1066, 1178), 1000, "maaravi", ("Yaakov", "Shmuel")),
    # 2026-12-28: new holders of these seats go in EXTRA, with ids of their own.
]
# Holders beside the seat's own, by title: (start, id, name, rite, culture). These two towns had
# Rabbanites before the Karaites the table seats there.
EXTRA = {
    "ramla_karaites": [(867, 9001393, "Shmuel", "rabbinism", "mustarab")],
    "attaleia_karaites": [(1066, 9001394, "Avraham", "rabbinism", "romaniote")],
    # 2026-12-31: Benjamin's first head of Ascalon's 200 Rabbanites, beside 40 Karaites.
    "ascalon_karaites": [(1178, 9001406, "Tzemach", "rabbinism", "mustarab")],
}
# Seats whose Karaite is no longer the leader but the first man of a minority: (title, start) -> the
# leader at whose court he lives. kehillah_seed_historical_courtiers_effect gives him his place there.
MINORITY = {("ascalon_karaites", 1178): 9001406}
DESC = {
    "ramla_karaites": "A community of the Muslim capital of Palestine. Rabbanites, Karaites and smaller sects all lived here.",
    "attaleia_karaites": "A community of the chief Byzantine harbour of the south coast. Jews of Attaleia taken by pirates were ransomed in Alexandria in the eleventh century.",
    "ascalon_karaites": "A community of the harbour on the border of Egypt. Binyamin of Tudela counts two hundred Rabbanites and forty Karaites, and beside them three hundred Samaritans.",
    "wargla_karaites": "A Karaite community of an oasis deep in the Sahara. Ibn Daud, who wrote in 1161, calls it Werejlan and knows no other Karaite town in the Maghreb. It lies far from the cities where the Almohads forced the Jews to convert or flee.",
}
# A seat whose generated leader gives way to a man written elsewhere: (title, start) -> (id, end, comment).
WRITTEN = {("gharbiya_karaites", 1066): (9000636, "1068.1.1", " # Estimated end of Hezekiah's tenure. His local successor is uncertain.")}


def write(path, contents):
    (ROOT / path).write_text(contents, encoding="utf-8-sig", newline="\r\n")


def main():
    titles, history, characters, coas = [], [], [], []
    loc = ["l_english:\n"]
    register = ["kehillah_register_karaite_communities_effect = {\n"]
    seed = ["kehillah_history_seed_karaite_roster_effect = {\n"]
    cid = 9001240
    for key, county, place, dates, founded, culture, names in SEATS:
        title = f"d_kehillah_{key}"
        titles.append(f"{title} = {{\n\tlandless = yes\n\tdefinite_form = yes\n\truler_uses_title_name = no\n\tcan_be_named_after_dynasty = no\n\tno_automatic_claims = yes\n\tde_jure_drift_disabled = yes\n\tcapital = {county}\n\tcolor = {{ 102 133 157 }}\n}}\n\n")
        history.append(f"{title} = {{\n\t{founded}.1.1 = {{ effect = {{ set_variable = {{ name = kehillah_founded_year value = {founded} }} }} }}\n")
        holders = []
        for year, name in zip(dates, names):
            holders.append((year, cid, name, "karaism", culture))
            cid += 1
        for year, hid, name, rite, culture in sorted(EXTRA.get(key, []) + holders):
            birth = year - 40
            death = year + 30
            end = f"{1100 if year == 1066 else 900 if year == 867 else 1210}.1.1"
            comment = ""
            if (key, year) in WRITTEN:
                hid, end, comment = WRITTEN[key, year]
                characters.append(f"# Al-Gharbiya's 1066 nasi ({hid}) is in kehillah_exilarch_history.txt.\n")
            else:
                trait = " trait = kehillah_rabbi_trait" if rite == "rabbinism" else ""
                leader = MINORITY.get((key, year)) if rite == "karaism" else None
                court = f" {year}.1.1 = {{ employer = {leader} }}" if leader else ""
                characters.append(f'{hid} = {{ name = "{name}" rite = "{rite}" culture = "{culture}" learning = 10 trait = education_learning_3{trait} {birth}.1.1 = {{ birth = "{birth}.1.1" }} {death}.1.1 = {{ death = "{death}.1.1" }}{court} }} # representative, dates approximate\n')
                if leader:
                    continue
            history.append(f"\t{year}.{'9.15' if year == 1066 else '1.1'} = {{ liege = 0 holder = {hid} {GOV} }}\n\t{end} = {{ holder = 0 }}{comment}\n")
        history.append("}\n\n")
        coas.append(community_arms(title))
        loc.append(f' {title}:0 "Kehillah of {place}"\n {title}_adj:0 "{place} Jewish"\n {title}_desc:0 "{DESC.get(key, f'A Jewish community of {place}, whose traditions may change with its people.')}"\n')
        register.append(f"\ttitle:{title} ?= {{ kehillah_register_start_community_effect = yes }}\n")
        seed.append(f"\ttitle:{title} = {{ kehillah_history_seed_authored_title_effect = yes }}\n")
    write("common/landed_titles/kehillah_karaite_landed_titles.txt", "".join(titles))
    write("history/titles/kehillah_karaite_titles.txt", "".join(history))
    write("history/characters/kehillah_karaite_leaders.txt", "# Representative leaders; not historical identifications.\n" + "".join(characters))
    write("common/coat_of_arms/coat_of_arms/kehillah_karaite_title_coas.txt", "".join(coas))
    write("localization/english/kehillah_karaite_communities_l_english.yml", "".join(loc))
    write("common/scripted_effects/kehillah_karaite_roster_effects.txt", "".join(register) + "}\n\n" + "".join(seed) + "}\n")


if __name__ == "__main__":
    main()
