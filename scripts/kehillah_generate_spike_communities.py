"""Generate the 2026-11-15 roster additions from the Ibn Daud / Benjamin spike.

Edit the tables here, then run:
    python -I scripts/kehillah_generate_spike_communities.py
and after it scripts/kehillah_fathers.py, which puts back the leaders' fathers.
It rewrites five files (landed titles, title history, leaders, coats of arms,
English localization) and the wiring effects file. Design and sources:
docs/research/2026-11-14-sefer-haqabbalah-and-benjamin-community-spike.md and
docs/implementation/2026-11-15-spike-roster-communities.md.
"""
from pathlib import Path
from kehillah_community_arms import community_arms

ROOT = Path(__file__).resolve().parent.parent

# key, county, rgb, coa colour, display name, adjective, founded (approx), description
COMMUNITIES = [
    ("saragossa", "c_zaragoza", (170, 110, 60), "red", "Saragossa", "Saragossan Jewish", 839,
     "The great Jewish community of the Ebro, home of Ibn Gabirol, Ibn Janah and Bahya ibn Paquda."),
    ("seville", "c_sevilla", (190, 140, 60), "yellow", "Seville", "Sevillian Jewish", 900,
     "A wealthy Andalusi community at the court of the Abbadid kings."),
    ("malaga", "c_malaga", (180, 120, 70), "blue", "Malaga", "Malagan Jewish", 900,
     "A port community of the Zirid kingdom, where Shmuel ha-Nagid once kept a spice shop and Ibn Gabirol was born."),
    ("denia", "c_denia", (150, 120, 80), "blue_light", "Denia", "Denian Jewish", 1000,
     "A taifa port whose Jewish community later took Yitzhak ben Reuven al-Bargeloni as its judge."),
    ("barcelona", "c_barcelona", (160, 70, 70), "yellow", "Barcelona", "Barcelonan Jewish", 860,
     "A Catalan community under the counts of Barcelona, its sages known as far as Binyamin of Tudela's travels."),
    ("gerona", "c_girona", (140, 80, 80), "red", "Gerona", "Geronese Jewish", 890,
     "A small Catalan congregation in the shadow of the cathedral."),
    ("tudela", "c_tudela", (150, 100, 70), "green", "Tudela", "Tudelan Jewish", 900,
     "A community on the Ebro frontier, the home of Binyamin of Tudela."),
    ("huesca", "c_huesca", (140, 100, 90), "brown", "Huesca", "Oscan Jewish", 900,
     "A community of the upper Ebro valley, old in the Muslim north and kept by the kings of Aragon."),
    ("calatayud", "c_calatayud", (150, 110, 90), "black", "Calatayud", "Calatayud Jewish", 1000,
     "A community of the Jalon valley in the kingdom of Aragon."),
    ("tarragona", "c_tarragona", (130, 90, 90), "blue_light", "Tarragona", "Tarragonan Jewish", 1130,
     "A small community in the resettled Catalan port."),
    ("leon", "c_leon", (120, 70, 110), "purple", "León", "Leonese Jewish", 905,
     "A community of the royal city of León, traders and tax-farmers to its kings."),
    ("burgos", "c_burgos", (130, 80, 100), "purple", "Burgos", "Burgalese Jewish", 1000,
     "A Castilian community at the head of the road to Santiago."),
    ("otranto", "c_lecce", (90, 110, 160), "blue", "Otranto", "Otrantine Jewish", 900,
     "The Apulian seat of learning: 'from Bari goes forth Torah, and the word of the Lord from Otranto.'"),
    ("thebes", "c_attica", (100, 110, 170), "purple", "Thebes", "Theban Jewish", 900,
     "The largest Jewish community of Byzantine Greece, renowned for its silk and purple dyers."),
    ("salonica", "c_thessalonika", (90, 120, 170), "blue", "Salonica", "Salonican Jewish", 50,
     "An ancient Macedonian community of silk-weavers."),
    ("djerba", "c_djerba", (170, 140, 90), "green", "Djerba", "Djerban Jewish", 500,
     "An island community that by its own tradition dates from the First Temple."),
    ("qala_hammad", "c_satif", (160, 120, 90), "brown", "Qalaa Bhammad", "Hammadid Jewish", 1010,
     "The community of the Hammadid capital, where Yitzhak Alfasi was born."),
    ("tyre", "c_acre", (80, 120, 140), "blue_light", "Tyre", "Tyrian Jewish", 300,
     "A coastal community of glass-makers and shipowners on the road from the Land of Israel to Syria."),
    ("salerno", "c_salerno", (110, 100, 150), "red", "Salerno", "Salernitan Jewish", 860,
     "The largest Jewish community of southern Italy, beside the famous school of medicine."),
    ("marseille", "c_provence", (90, 130, 140), "green", "Marseille", "Massiliot Jewish", 576,
     "A Provencal port with two congregations, an upper house of study and a lower congregation."),
    ("regensburg", "c_regensburg", (120, 100, 140), "black", "Regensburg", "Regensburg Jewish", 1020,
     "A Danube community of long-distance traders, open to the east."),
    ("mosul", "c_mosul", (120, 130, 90), "green", "Mosul", "Mosuli Jewish", 700,
     "A great Mesopotamian community led by a nasi of the House of David."),
    ("aleppo", "c_aleppo", (130, 120, 80), "yellow", "Aleppo", "Aleppine Jewish", 700,
     "A large Syrian community on the caravan road to the Euphrates."),
    ("hamadan", "c_hamadan", (110, 140, 100), "blue_light", "Hamadan", "Hamadani Jewish", 600,
     "A Persian community that keeps the tomb of Mordecai and Esther."),
    # 2026-11-28 (Daniel): places from Ibn Daud's Epilogue and chapter VII missing from the
    # map. See docs/implementation/2026-11-28-ibn-daud-epilogue-communities.md.
    ("sijilmasa", "c_sijilmasa", (180, 130, 80), "yellow", "Sijilmasa", "Sijilmasi Jewish", 800,
     "A desert caravan city on the gold road, named by Ibn Daud as the far edge of the Andalusi nasi's jurisdiction."),
    ("sale", "c_gharb", (170, 135, 95), "blue", "Salé", "Salawi Jewish", 1000,
     "An Atlantic port of the Maghreb, which Ibn Daud names as the westernmost of the Rabbanite communities."),
    ("almeria", "c_almeria", (175, 125, 85), "green", "Almería", "Almerian Jewish", 900,
     "A taifa port beside old Pechina, one of the Andalusi communities Saadia Gaon addressed by name."),
    ("calatrava", "c_calatrava", (150, 95, 75), "red", "Calatrava", "Calatravan Jewish", 1147,
     "The frontier fortress that Ibn Daud calls the city of refuge for the exiles, where Judah ibn Ezra received the refugees from the Almohads."),
    ("norwich", "c_norfolk", (120, 90, 120), "blue", "Norwich", "Norwich Jewish", 1135,
     "An East Anglian community of moneylenders under the king's protection."),
    ("lincoln", "c_lincolnshire", (115, 85, 125), "red", "Lincoln", "Lincoln Jewish", 1150,
     "A cathedral-city community, home of Aharon of Lincoln, the richest Jew in England."),
    ("oxford", "c_oxfordshire", (110, 95, 130), "green", "Oxford", "Oxford Jewish", 1141,
     "A community of the Thames valley, settled in the town's Great Jewry by the time of the Anarchy."),
    ("winchester", "c_hampton", (125, 95, 115), "purple", "Winchester", "Winchester Jewish", 1148,
     "A community of the old royal city of Wessex and its treasury."),
    ("gloucester", "c_gloucestershire", (110, 90, 110), "yellow", "Gloucester", "Gloucester Jewish", 1159,
     "A Severn community among the earliest outside London to pay the king's tallage."),
    ("cambridge", "c_cambridgeshire", (120, 100, 120), "blue_light", "Cambridge", "Cambridge Jewish", 1159,
     "A small community by the market of the fen town."),
    ("northampton", "c_northamptonshire", (115, 100, 110), "black", "Northampton", "Northampton Jewish", 1159,
     "A Midland community at the crossroads of the royal roads."),
    ("bury", "c_suffolk", (125, 105, 115), "brown", "Bury St Edmunds", "Bury Jewish", 1170,
     "A community living under the abbey of St Edmund, lending to the monks."),
    # 2026-11-29 (Daniel): Jaen, home of the Ibn Shaprut family, in 867 and 1066. Founding
    # year approximate; no record before Hasdai's grandfather Ezra. Lost to the Almohads in 1169.
    ("jaen", "c_andujar", (165, 115, 75), "green", "Jaén", "Jiennense Jewish", 850,
     "A small Andalusi community in the olive country, the home of the Ibn Shaprut family, where Hasdai's father is said to have built a synagogue."),
    # 2026-12-08 (Daniel): the eastern gaps. Founding years are approximate anchors.
    ("basra", "c_basra", (115, 125, 95), "red", "Basra", "Basran Jewish", 640,
     "A trading community at the head of the Gulf, which Binyamin of Tudela counts among the large communities of Babylonia."),
    ("samarkand", "c_samarkand", (95, 130, 150), "blue", "Samarkand", "Samarkandi Jewish", 700,
     "A community of the great Sogdian caravan city, where Binyamin of Tudela reports many Jews under a nasi."),
    # 2026-12-27 (Daniel): 867 felt sparse. New seats for that start only; sources in
    # docs/implementation/2026-12-27-daniels-notes.md.
    ("lyon", "c_lyon", (130, 95, 140), "purple", "Lyon", "Lyonnais Jewish", 820,
     "A community of merchants on the Rhone, under the emperor's own protection. Its archbishops wrote to him against it for thirty years."),
    ("tahert", "c_tahert", (170, 125, 85), "green", "Tahert", "Taherti Jewish", 800,
     "A community of the Rustamid capital in the central Maghreb, where Yehuda ibn Quraysh compared the words of Hebrew, Aramaic and Arabic."),
    ("kollam", "c_venadu", (90, 140, 120), "blue", "Kollam", "Kollam Jewish", 849,
     "Traders of the Malabar coast. Jews signed the copper plates of 849 as witnesses, in Hebrew letters."),
    ("khanfu", "c_guangzhou", (120, 70, 80), "red", "Khanfu", "Khanfu Jewish", 800,
     "Merchants from Persia and Iraq in the great harbour of southern China, whom Arab travelers call Khanfu."),
    # 2026-12-28 (Daniel): more communities at all three starts. Founding years are approximate
    # anchors. Sources in docs/scenarios/2026-12-28-more-communities.md.
    ("wasit", "c_wasit", (110, 130, 90), "green", "Wasit", "Wasiti Jewish", 703,
     "A community of the garrison city between Kufa and Basra. It paid a hundred and fifty gold dinars a year to the academy of Sura."),
    ("nisibis", "c_nasibin", (125, 115, 90), "red", "Nisibis", "Nisibene Jewish", 100,
     "The town of the sage Yehuda ben Batyra, whose synagogue was still shown to travelers. Binyamin of Tudela counts a thousand Jews."),
    ("nishapur", "c_nishapur", (95, 135, 125), "green", "Nishapur", "Nishapuri Jewish", 700,
     "A merchant community of Khurasan, a province where the geographer al-Maqdisi saw many Jews and few Christians."),
    ("merv", "c_merv", (100, 120, 140), "blue", "Merv", "Marwazi Jewish", 600,
     "A community of the oasis on the road to Samarkand. About 720 a Jew named Akiva collected its poll tax."),
    ("siraf", "c_irahistan", (90, 130, 140), "blue", "Siraf", "Sirafi Jewish", 800,
     "Merchants of the great Persian harbour of the Gulf, where the ships for India and China were loaded."),
    ("tiflis", "c_tbilisi", (130, 95, 85), "red", "Tiflis", "Tiflisi Jewish", 700,
     "A community of the Muslim emirs' city on the Kura. In the ninth century Musa of Tiflis, who had come from Iraq, led a sect of his own here."),
    ("derbent", "c_derbent", (105, 115, 130), "black", "Derbent", "Derbendi Jewish", 970,
     "A community at the wall between the Caucasus and the Caspian, where Jews of Khazaria found refuge after the Rus destroyed their cities."),
    ("gabes", "c_gabes", (175, 135, 85), "green", "Gabès", "Gabesian Jewish", 750,
     "An oasis community on the Tunisian coast. The Ibn Jama family led its academy, which wrote to the Geonim of Babylonia."),
    ("venosa", "c_apulia", (130, 90, 110), "purple", "Venosa", "Venosan Jewish", 300,
     "An old community of the Apulian border, with catacombs of the Roman age and Hebrew gravestones of the ninth century."),
    ("trani", "c_apulia", (100, 115, 155), "blue", "Trani", "Tranese Jewish", 1000,
     "A community of an Apulian harbour from which pilgrims sailed to Jerusalem. Binyamin of Tudela counts two hundred Jews."),
    ("taranto", "c_taranto", (110, 105, 160), "purple", "Taranto", "Tarantine Jewish", 300,
     "A community of the Greek-speaking port on the gulf, with Jewish gravestones from the Roman age onward. Binyamin of Tudela counts three hundred Jews."),
    ("capua", "c_capua", (125, 95, 140), "black", "Capua", "Capuan Jewish", 950,
     "A community of the princes' city, where Shmuel ben Chananel of the family of Ahimaaz had charge of the treasury and the mint."),
    ("naples", "c_napoli", (105, 95, 155), "blue", "Naples", "Neapolitan Jewish", 400,
     "A port community whose Jews helped to defend the city against Belisarius in 536. Binyamin of Tudela counts five hundred Jews."),
    ("benevento", "c_benevento", (135, 90, 130), "red", "Benevento", "Beneventan Jewish", 950,
     "A community of the old Lombard capital. In 1065 Pope Alexander II rebuked its prince for baptizing Jews by force."),
    ("messina", "c_messina", (95, 125, 150), "green", "Messina", "Messinese Jewish", 550,
     "A community of the port on the strait, in a town that Binyamin of Tudela calls the gathering place of pilgrims to Jerusalem. He counts two hundred Jews."),
    ("corinth", "c_korinthos", (110, 100, 165), "purple", "Corinth", "Corinthian Jewish", 50,
     "A community of silk workers. The Normans of Sicily carried off some of them in 1147; Binyamin of Tudela still counts three hundred Jews."),
    ("chalcis", "c_euboea", (90, 115, 165), "red", "Chalcis", "Chalcidian Jewish", 1100,
     "A community of the port on the narrow strait of Euboea, which Binyamin of Tudela calls Egripo. He counts two hundred Jews."),
    ("halmyros", "c_demetrias", (100, 125, 160), "blue", "Halmyros", "Halmyrote Jewish", 1100,
     "A community of the harbour where the merchants of Venice, Pisa and Genoa traded in Thessaly. Binyamin of Tudela counts four hundred Jews."),
    ("chios", "c_chios", (95, 130, 155), "green", "Chios", "Chian Jewish", 1000,
     "An island community of the mastic trade. In 1049 the emperor gave the taxes of its fifteen families to the monastery of Nea Moni."),
    ("rhodes", "c_rhodos", (100, 110, 175), "purple", "Rhodes", "Rhodian Jewish", 100,
     "An island community on the sea road from Constantinople to the Levant. Binyamin of Tudela counts four hundred Jews."),
    ("nicaea", "c_nikaea", (120, 95, 155), "purple", "Nicaea", "Nicaean Jewish", 700,
     "A community of the walled city in Bithynia. A monk born a Jew was sent to preach to it in the ninth century."),
    ("seleucia", "c_seleucia", (110, 120, 145), "blue", "Seleucia", "Seleucian Jewish", 1100,
     "A community on the Cilician coast. A Jewish physician from Egypt settled here and wrote home in 1137."),
    # 2026-12-31 (Daniel): gaps in the 1178 map. Founding years are approximate anchors.
    # Sources in docs/implementation/2026-12-31-the-1178-map.md.
    ("trier", "c_trier", (135, 80, 75), "black", "Trier", "Trier Jewish", 1000,
     "A community of the old Roman city on the Moselle. In 1066 its archbishop ordered the Jews to be baptized or leave, but he fell dead at the altar."),
    ("metz", "c_metz", (125, 85, 95), "red", "Metz", "Metz Jewish", 888,
     "One of the oldest communities of Lorraine, and the birthplace, by tradition, of Rabbenu Gershom, the Light of the Exile."),
    ("wurzburg", "c_wurzburg", (145, 90, 80), "red", "Würzburg", "Würzburg Jewish", 1100,
     "A community on the Main, begun by Jews who came after the First Crusade. The crusaders of 1147 killed some twenty of its people."),
    ("frankfurt", "c_frankfurt", (150, 95, 70), "red", "Frankfurt", "Frankfurt Jewish", 1150,
     "A young community beside the emperor's palace on the Main, in a town whose fairs Jewish merchants had long visited."),
    ("arles", "c_arles", (125, 100, 150), "purple", "Arles", "Arlesian Jewish", 500,
     "An old community of the Rhone delta. Binyamin of Tudela counts two hundred Jews."),
    ("verona", "c_verona", (115, 100, 140), "black", "Verona", "Veronese Jewish", 1130,
     "A community on the road from Italy to the German lands. A bishop drove the Jews out in the tenth century, and others came back in the twelfth."),
    ("aden", "c_mandab", (95, 125, 115), "blue", "Aden", "Adeni Jewish", 1000,
     "Merchants of the harbour where the ships from India unload their pepper. The Jewish traders of Egypt and of Malabar write to one another through their agents here."),
    ("qus", "c_qus", (140, 125, 75), "green", "Qus", "Qusi Jewish", 1000,
     "A community of Upper Egypt, where the goods of India come in by caravan from the Red Sea to the Nile. Binyamin of Tudela counts three hundred Jews."),
]

# Bookmark holders. A string ID reuses an existing character; a tuple makes a new leader:
# (id, name, culture, skill, rabbi, birth, death, dynasty, note)
# 867 (added 2026-11-29): its seats end in 900, as the hand-written 867 titles do.
H867 = {
    "jaen": "9002101",        # Ezra ibn Shaprut, Hasdai's grandfather
    "basra": (9001280, "Natan", "bavlim", "stewardship", False, 825, 895, None, "representative"),
    "samarkand": (9001283, "Yosef", "radhanite", "stewardship", False, 828, 896, None, "representative"),
    # 2026-12-27
    "saragossa": (9001287, "Yitzhak", "sephardi", "stewardship", False, 822, 890, None, "representative; Bodo-Eleazar lived in this city"),
    "barcelona": (9001288, "Yehuda", "sephardi", "diplomacy", False, 826, 895, None, "Judah, called 'our faithful' by Charles the Bald, who sent gold with him to the bishop in 876-877"),
    "marseille": (9001289, "Meir", "provenci", "stewardship", False, 824, 892, None, "representative"),
    "lyon": (9001290, "David", "provenci", "diplomacy", False, 818, 888, None, "representative; the name of a Lyon merchant with an imperial charter of about 825"),
    "sijilmasa": (9001291, "Shlomo", "maaravi", "stewardship", False, 825, 893, None, "representative"),
    "djerba": (9001292, "Natan", "maaravi", "learning", True, 820, 890, None, "representative"),
    "salonica": (9001293, "Shabbetai", "romaniote", "stewardship", False, 823, 891, None, "representative"),
    "aleppo": (9001294, "Avraham", "mustarab", "stewardship", False, 821, 889, None, "representative"),
    "tyre": (9001295, "Shmuel", "mustarab", "stewardship", False, 826, 894, None, "representative"),
    "mosul": (9001296, "Chananel", "bavlim", "learning", True, 819, 888, None, "representative"),
    "hamadan": (9001297, "Ezra", "radhanite", "stewardship", False, 827, 896, None, "representative"),
    "kollam": (9001298, "Yitzhak", "kochinim", "stewardship", False, 822, 890, None, "representative; an Isaac signed the plates of 849"),
    "khanfu": (9001299, "Yosef", "radhanite", "stewardship", False, 830, 879, None, "representative"),
    "tahert": "9001300",      # Yehuda ibn Quraysh, below
    # 2026-12-28
    "wasit": (9001350, "Yechezkel", "bavlim", "stewardship", False, 824, 892, None, "representative"),
    "nisibis": (9001351, "Shimon", "bavlim", "learning", True, 820, 889, None, "representative"),
    "nishapur": (9001352, "Mishael", "radhanite", "stewardship", False, 826, 894, None, "representative"),
    "merv": (9001353, "Zecharya", "radhanite", "stewardship", False, 823, 891, None, "representative"),
    "siraf": (9001354, "Yosef", "radhanite", "stewardship", False, 828, 896, None, "representative"),
    "tiflis": (9001355, "Moshe", "bavlim", "learning", False, 810, 880, None, "Musa of Tiflis, founder of the Tiflisite sect"),
    "gabes": (9001356, "Shimon", "maaravi", "learning", True, 822, 890, None, "representative"),
    "venosa": (9001357, "Elazar", "italki", "stewardship", False, 825, 893, None, "representative"),
    "taranto": (9001358, "Daniel", "italki", "stewardship", False, 827, 895, None, "representative"),
    "salerno": (9001359, "Shlomo", "italki", "stewardship", False, 829, 896, None, "representative"),
    "nicaea": (9001360, "Shemarya", "romaniote", "stewardship", False, 824, 892, None, "representative"),
}
# Later holders of an 867 seat, (year, id or None for vacant). Replaces the default end in 900.
# Each hand-over falls on the day the previous holder dies.
H867_LATER = {
    "jaen": [(905, "9002078"),   # Isaac ibn Shaprut, Hasdai's father, d. 950
             (950, None)],       # vacant until the 1066 seat
    "khanfu": [(879, None)],     # Huang Chao's army takes the city and kills its foreign merchants
}
# The same for an 1178 seat, instead of the default end in 1210.
H1178_LATER = {
    "mosul": ["1185.1.1 = { holder = 0 } # Zakkai's estimated death. The succession is uncertain.",
              "1216.1.1 = { liege = 0 holder = 9000640 government = kehillah_government succession_laws = { kehillah_appointment_succession_law } } # Al-Harizi attests David in Mosul.",
              "1217.1.1 = { holder = 0 } # End of the modeled interval. David's death date is unknown."],
}
# Leaders with more to them than the tables hold: id -> the whole definition.
RAW_LEADERS = {
    9001355: """# Moshe of Tiflis (Abu Imran Musa al-Tiflisi). DOCUMENTED: he came from Iraq, settled in Tiflis
# in the 9th century and founded a sect there, which outlived him. ESTIMATED: both dates, and that
# he led the community. His sect was neither Rabbanite nor Karaite; the Karaite rite is the nearest
# the game has.
9001355 = {
	name = "Moshe"
	rite = "karaism"
	culture = "bavlim"
	learning = 13
	trait = education_learning_4
	trait = lifestyle_scholar
	810.1.1 = { birth = "810.1.1" }
	880.1.1 = { death = "880.1.1" }
}
""",
    9001221: """# Zakkai ha-Nasi, named by Benjamin of Tudela as Davidic. The 1178 tenure is approximate.
9001221 = {
	name = "Zakkai"
	dynasty = 9000064
	father = kehillah_mosul_hodaya
	rite = "rabbinism"
	culture = "bavlim"
	diplomacy = 10
	trait = education_diplomacy_3
	trait = kehillah_rabbi_trait
	trait = ben_david
	1115.1.1 = { birth = "1115.1.1" }
	1178.1.1 = { effect = { add_character_flag = kehillah_regional_nasi_flag } }
	1185.1.1 = { death = "1185.1.1" }
}
""",
    9001300: """# Yehuda ibn Quraysh of Tahert, grammarian and physician, author of the Risala to the Jews of
# Fez. DOCUMENTED: he lived in Tahert in the 9th century and quotes how "the Danite" spoke
# Hebrew. ESTIMATED: both dates, and that he led the community.
9001300 = {
	name = "Yehuda"
	dynasty = 9000104
	rite = "rabbinism"
	culture = "maaravi"
	learning = 14
	trait = education_learning_4
	trait = lifestyle_physician
	trait = kehillah_rabbi_trait
	trait = diligent
	trait = curious
	trait = patient
	833.1.1 = { birth = "833.1.1" }
	900.1.1 = { death = "900.1.1" }
}
""",
}
H1066 = {
    "saragossa": "9002097",   # Bahya ibn Paquda
    "seville": "9002099",     # Judah ibn Bal'am
    "barcelona": "9002086",   # Reuben, father of Isaac al-Bargeloni
    "leon": "9002081",        # Joseph ben Joab Escapat
    "burgos": "9002084",      # Isaac ibn Shalbib
    "malaga": (9001200, "Yosef", "sephardi", "stewardship", False, 1020, 1090, None, "representative"),
    "denia": (9001201, "Yaakov", "sephardi", "learning", True, 1022, 1090, None, "representative"),
    "gerona": (9001202, "Avraham", "sephardi", "stewardship", False, 1024, 1095, None, "representative"),
    "tudela": (9001203, "Shlomo", "sephardi", "stewardship", False, 1022, 1090, None, "representative"),
    "huesca": (9001204, "Yitzhak", "sephardi", "stewardship", False, 1025, 1095, None, "representative"),
    "otranto": (9001205, "Yehuda", "italki", "learning", True, 1020, 1090, None, "representative"),
    "thebes": (9001206, "Eliyahu", "romaniote", "stewardship", False, 1020, 1090, None, "representative"),
    "djerba": (9001207, "Shimon", "maaravi", "learning", True, 1022, 1090, None, "representative"),
    "qala_hammad": (9001208, "Yehuda", "maaravi", "stewardship", False, 1018, 1085, None, "representative"),
    "sijilmasa": (9001260, "Yaakov", "maaravi", "stewardship", False, 1020, 1090, None, "representative"),
    "sale": (9001261, "Yosef", "maaravi", "learning", True, 1022, 1090, None, "representative"),
    "almeria": (9001262, "Moshe", "sephardi", "stewardship", False, 1020, 1090, None, "representative"),
    "jaen": (9001272, "Shmuel", "sephardi", "stewardship", False, 1022, 1090, None, "representative"),
    "tyre": (9001286, "Yaakov", "mustarab", "learning", True, 1020, 1090, None, "representative"),
    "basra": (9001281, "Sahl", "bavlim", "stewardship", False, 1022, 1090, None, "representative"),
    "samarkand": (9001284, "Daniel", "radhanite", "stewardship", False, 1020, 1090, None, "representative"),
    # 2026-12-28
    "wasit": (9001361, "Nechemya", "bavlim", "stewardship", False, 1022, 1090, None, "representative"),
    "nisibis": (9001362, "Yosef", "bavlim", "stewardship", False, 1020, 1090, None, "representative"),
    "nishapur": (9001363, "Yeshayahu", "radhanite", "stewardship", False, 1024, 1092, None, "representative"),
    "merv": (9001364, "Gavriel", "radhanite", "stewardship", False, 1021, 1090, None, "representative"),
    "tiflis": (9001365, "Yosef", "radhanite", "stewardship", False, 1023, 1091, None, "representative"),
    "derbent": (9001366, "Yaakov", "radhanite", "stewardship", False, 1020, 1090, None, "representative"),
    "gabes": (9001367, "Moshe", "maaravi", "learning", True, 1018, 1088, None, "representative"),
    "trani": (9001368, "Yechiel", "italki", "learning", True, 1022, 1090, None, "representative"),
    "taranto": (9001369, "Yosef", "italki", "stewardship", False, 1025, 1094, None, "representative"),
    "salerno": (9001370, "Avraham", "italki", "stewardship", False, 1021, 1090, None, "representative"),
    "capua": (9001371, "Menachem", "italki", "stewardship", False, 1024, 1093, None, "representative"),
    "naples": (9001372, "Yosef", "italki", "stewardship", False, 1020, 1089, None, "representative"),
    "benevento": (9001373, "Yaakov", "italki", "stewardship", False, 1026, 1095, None, "representative"),
    "salonica": (9001374, "Natan", "romaniote", "learning", True, 1022, 1091, None, "representative"),
    "chios": (9001375, "Yosef", "romaniote", "stewardship", False, 1023, 1092, None, "representative"),
    # 2026-12-31
    "trier": (9001396, "Yosef", "ashkenazi", "learning", True, 1022, 1090, None, "representative"),
    "regensburg": (9001397, "Yitzhak", "ashkenazi", "stewardship", False, 1024, 1092, None, "representative"),
}
H1178 = {
    "thebes": (9001220, "Kuti", "romaniote", "learning", True, 1120, 1190, None, "Benjamin's chief rabbi of Thebes"),
    "mosul": (9001221, "Zakkai", "bavlim", "diplomacy", True, 1115, 1185, None, "Benjamin's 'Zakkai the Nasi' of the House of David"),
    "aleppo": (9001222, "Moshe", "mustarab", "learning", True, 1120, 1190, "9000028", "Benjamin's R. Moses el-Constantini"),
    "saragossa": (9001223, "Avraham", "sephardi", "stewardship", False, 1130, 1200, None, "representative"),
    "tudela": (9001224, "Yosef", "sephardi", "stewardship", False, 1130, 1200, None, "representative"),
    "salonica": (9001225, "Shmuel", "romaniote", "learning", True, 1120, 1190, None, "Benjamin's chief rabbi R. Samuel"),
    "tyre": (9001226, "Efraim", "mustarab", "learning", True, 1115, 1185, None, "Benjamin's R. Ephraim the Dayan"),
    "salerno": (9001227, "Yehuda", "italki", "learning", True, 1120, 1190, None, "Benjamin's R. Judah ben Isaac"),
    "marseille": (9001228, "Yitzhak", "provenci", "learning", True, 1122, 1193, None, "R. Isaac ben Abba Mari, author of the Ittur"),
    "barcelona": (9001229, "Sheshet", "sephardi", "diplomacy", False, 1131, 1209, "9000027", "Sheshet Benveniste, physician and statesman"),
    "regensburg": (9001230, "Efraim", "ashkenazi", "stewardship", False, 1125, 1195, None, "representative"),
    "hamadan": (9001231, "Mordechai", "radhanite", "stewardship", False, 1125, 1195, None, "representative"),
    "gerona": (9001232, "Yosef", "sephardi", "stewardship", False, 1130, 1200, None, "representative"),
    "huesca": (9001233, "Shlomo", "sephardi", "stewardship", False, 1130, 1200, None, "representative"),
    "leon": (9001234, "David", "sephardi", "stewardship", False, 1130, 1200, None, "representative"),
    "burgos": (9001235, "Yaakov", "sephardi", "stewardship", False, 1130, 1200, None, "representative"),
    "calatayud": (9001236, "Yitzhak", "sephardi", "stewardship", False, 1130, 1200, None, "representative"),
    "tarragona": (9001237, "Binyamin", "sephardi", "stewardship", False, 1135, 1205, None, "representative"),
    "otranto": (9001238, "Menachem", "italki", "learning", True, 1125, 1195, None, "Benjamin's R. Menachem of Otranto"),
    "djerba": (9001239, "Yosef", "maaravi", "learning", True, 1130, 1200, None, "representative"),
    "calatrava": (9001263, "Yehuda", "sephardi", "stewardship", False, 1130, 1200, None, "representative"),
    "norwich": (9001264, "Yaakov", "ashkenazi", "stewardship", False, 1130, 1200, None, "representative"),
    "lincoln": (9001265, "Aharon", "ashkenazi", "stewardship", False, 1123, 1186, None, "Aaron of Lincoln, the king's financier"),
    "oxford": (9001266, "Moshe", "ashkenazi", "learning", True, 1130, 1200, None, "representative"),
    "winchester": (9001267, "Binyamin", "ashkenazi", "stewardship", False, 1130, 1200, None, "representative"),
    "gloucester": (9001268, "Yosef", "ashkenazi", "stewardship", False, 1130, 1200, None, "representative"),
    "cambridge": (9001269, "Yitzhak", "ashkenazi", "stewardship", False, 1132, 1200, None, "representative"),
    "northampton": (9001270, "Avraham", "ashkenazi", "stewardship", False, 1130, 1200, None, "representative"),
    "bury": (9001271, "Shmuel", "ashkenazi", "stewardship", False, 1135, 1205, None, "representative"),
    "basra": (9001282, "Yosef", "bavlim", "stewardship", False, 1128, 1198, None, "representative"),
    "samarkand": (9001285, "Ovadya", "radhanite", "diplomacy", True, 1120, 1190, None, "Benjamin's R. Obadiah the Nasi"),
    # 2026-12-28
    "wasit": (9001376, "Elazar", "bavlim", "stewardship", False, 1130, 1200, None, "representative"),
    "nisibis": (9001377, "Ovadya", "bavlim", "learning", True, 1128, 1198, None, "representative"),
    "tiflis": (9001379, "David", "radhanite", "stewardship", False, 1131, 1201, None, "representative"),
    "derbent": (9001380, "Gershom", "radhanite", "stewardship", False, 1130, 1200, None, "representative"),
    "trani": (9001381, "Eliyahu", "italki", "learning", True, 1120, 1190, None, "Benjamin's R. Elijah of Trani"),
    "taranto": (9001382, "Meir", "italki", "learning", True, 1120, 1190, None, "Benjamin's R. Meir of Taranto"),
    "capua": (9001383, "Conso", "italki", "stewardship", False, 1122, 1192, None, "Benjamin's R. Conso of Capua"),
    "naples": (9001384, "Chizkiyahu", "italki", "learning", True, 1120, 1190, None, "Benjamin's R. Hezekiah of Naples"),
    "benevento": (9001385, "Qalonimus", "italki", "learning", True, 1120, 1190, None, "Benjamin's R. Kalonymus of Benevento"),
    "messina": (9001386, "Moshe", "italki", "stewardship", False, 1130, 1200, None, "representative; Benjamin names nobody here"),
    "corinth": (9001387, "Leon", "romaniote", "stewardship", False, 1120, 1190, None, "Benjamin's R. Leon of Corinth"),
    "chalcis": (9001388, "Eliyahu", "romaniote", "stewardship", False, 1120, 1190, None, "Benjamin's R. Elijah Psalteri of Egripo"),
    "halmyros": (9001389, "Shilo", "romaniote", "learning", True, 1120, 1190, None, "Benjamin's chief rabbi R. Shiloh Lombardo"),
    "chios": (9001390, "Eliyahu", "romaniote", "stewardship", False, 1122, 1192, None, "Benjamin's R. Elijah Heman of Chios"),
    "rhodes": (9001391, "Chananel", "romaniote", "stewardship", False, 1120, 1190, None, "Benjamin's R. Hannanel of Rhodes"),
    "seleucia": (9001392, "Shlomo", "romaniote", "stewardship", False, 1130, 1200, None, "representative"),
    # 2026-12-31
    "trier": (9001398, "Yaakov", "ashkenazi", "stewardship", False, 1130, 1200, None, "representative"),
    "metz": (9001399, "Shmuel", "ashkenazi", "learning", True, 1128, 1198, None, "representative"),
    "wurzburg": (9001400, "Eliezer", "ashkenazi", "learning", True, 1130, 1200, None, "representative"),
    "frankfurt": (9001401, "Shlomo", "ashkenazi", "stewardship", False, 1132, 1202, None, "representative"),
    "arles": (9001402, "Natan", "provenci", "learning", True, 1120, 1190, None, "Benjamin's chief rabbi R. Nathan of Arles"),
    "verona": (9001403, "Menachem", "italki", "stewardship", False, 1130, 1200, None, "representative"),
    "aden": (9001404, "Yosef", "teimani", "stewardship", False, 1130, 1200, None, "representative"),
    "qus": (9001405, "Shmuel", "mustarab", "stewardship", False, 1131, 1201, None, "representative; Benjamin names nobody here"),
}

ARMS_HEAD = ("# Editorial community heraldry; generated by scripts/kehillah_community_arms.py.\n"
             "# Regional styles are artistic choices, not historical arms.\n")
GOV = "government = kehillah_government succession_laws = { kehillah_appointment_succession_law }"


def holder_id(h):
    return h if isinstance(h, str) else str(h[0])


def write(path, text):
    p = ROOT / path
    p.write_text(text, encoding="utf-8-sig", newline="\r\n")
    print("wrote", path)


def main():
    head = "# GENERATED by scripts/kehillah_generate_spike_communities.py -- edit the tables there.\n"
    lt, th, coa, loc, ch = [head], [head], [ARMS_HEAD], ["l_english:\n", " # GENERATED by scripts/kehillah_generate_spike_communities.py\n"], [head]
    reg, seed = [], []
    for key, county, rgb, coacol, name, adj, founded, desc in COMMUNITIES:
        t = f"d_kehillah_{key}"
        lt.append(f"""
{t} = {{
	landless = yes
	definite_form = yes
	ruler_uses_title_name = no
	can_be_named_after_dynasty = no
	can_use_nomadic_naming = no
	no_automatic_claims = yes
	de_jure_drift_disabled = yes
	capital = {county}
	color = {{ {rgb[0]} {rgb[1]} {rgb[2]} }}
}}
""")
        lines = [f"\n{t} = {{", f"\t{founded}.1.1 = {{ effect = {{ set_variable = {{ name = kehillah_founded_year value = {founded} }} }} }}"]
        if key in H867:
            lines.append(f"	867.1.1 = {{ liege = 0 holder = {holder_id(H867[key])} {GOV} }}")
            for year, hid in H867_LATER.get(key, [(900, None)]):
                if hid:
                    lines.append(f"	{year}.1.1 = {{ liege = 0 holder = {hid} {GOV} }}")
                else:
                    lines.append(f"	{year}.1.1 = {{ holder = 0 }}")
        if key in H1066:
            lines.append(f"\t1066.9.15 = {{ liege = 0 holder = {holder_id(H1066[key])} {GOV} }}")
            lines.append("\t1100.1.1 = { holder = 0 }")
        if key in H1178:
            lines.append(f"\t1178.1.1 = {{ liege = 0 holder = {holder_id(H1178[key])} {GOV} }}")
            for line in H1178_LATER.get(key, ["1210.1.1 = { holder = 0 }"]):
                lines.append("\t" + line)
        lines.append("}")
        th.append("\n".join(lines) + "\n")
        coa.append("\n" + community_arms(t, coacol))
        cap = name[0].upper() + name[1:]
        loc.append(f' {t}:0 "Kehillah of {name}"\n {t}_adj:0 "{adj}"\n {t}_desc:0 "{desc}"\n')
        _ = cap
        reg.append(f"\ttitle:{t} ?= {{ kehillah_register_start_community_effect = yes }}")
        seed.append(f"\ttitle:{t} = {{ kehillah_history_seed_authored_title_effect = yes }}")

    for book in (H867, H1066, H1178):
        for key, h in book.items():
            if isinstance(h, str):
                continue
            cid, nm, cul, skill, rabbi, b, d, dyn, note = h
            if cid in RAW_LEADERS:
                ch.append(RAW_LEADERS[cid])
                continue
            traits = f"trait = education_{skill}_3" + (" trait = kehillah_rabbi_trait" if rabbi else "")
            dyn_s = f" dynasty = {dyn}" if dyn else ""
            ch.append(f'{cid} = {{ name = "{nm}"{dyn_s} rite = "rabbinism" culture = "{cul}" {skill} = 10 {traits} '
                      f'{b}.1.1 = {{ birth = "{b}.1.1" }} {d}.1.1 = {{ death = "{d}.1.1" }} }} # {key}: {note}; dates estimated\n')

    used = {h[0] for book in (H867, H1066, H1178) for h in book.values() if not isinstance(h, str)}
    ch += [text for cid, text in RAW_LEADERS.items() if cid not in used]

    write("common/landed_titles/kehillah_spike_landed_titles.txt", "".join(lt))
    write("history/titles/kehillah_spike_titles.txt", "".join(th))
    write("common/coat_of_arms/coat_of_arms/kehillah_spike_title_coas.txt", "".join(coa))
    write("localization/english/kehillah_spike_communities_l_english.yml", "".join(loc))
    write("history/characters/kehillah_spike_leaders.txt", "".join(ch))
    write("common/scripted_effects/kehillah_spike_roster_effects.txt", head + """
# Called from kehillah_on_actions.txt's registry block, after the older roster.
kehillah_register_spike_communities_effect = {
""" + "\n".join(reg) + """
}

# Called from kehillah_history_seed_authored_roster_effect.
kehillah_history_seed_spike_roster_effect = {
""" + "\n".join(seed) + "\n}\n")


if __name__ == "__main__":
    main()
