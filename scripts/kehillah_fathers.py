"""Fathers for the men who start the game without one (Daniel, 2026-12-28).

A scholar's name of initials needs his father's name (the Rambam: Moshe ben Maimon), and a father is no longer made
up for him in play. So every man of our history files who is alive at a start has a father here, unless he is a real
person whose father nobody knows: he keeps none.

Writes history/characters/kehillah_fathers.txt and the line "father = ..." of each son, in whichever file he is in.
Several of those files are generated and lose the line when they are: run this again after them.

    python scripts/kehillah_fathers.py           (--check: writes nothing, fails if something would change)
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
HISTORY = ROOT / "history" / "characters"
OUT = HISTORY / "kehillah_fathers.txt"

# The son, his father's name, birth and death, where the name is from. The names are attested; the dates are ESTIMATED.
ATTESTED = [
    # 867
    ("9000736", "Sheshna", 775, 845, "Amram bar Sheshna, Gaon of Sura"),
    ("9000737", "Tzadok", 785, 850, "Nahshon ben Zadok, Gaon of Sura"),
    ("9000738", "Chaim", 798, 856, "Zemah ben Hayyim, Gaon of Sura"),
    ("9000742", "Mishael", 826, 864, "Shalom ben Mishael, Gaon of Sura"),
    ("9000743", "Natronai", 832, 865, "Jacob ben Natronai, Gaon of Sura"),
    ("9000848", "Ravrevai", 784, 848, "Mattithiah ha-Kohen ben Ravrevay, Gaon of Pumbedita"),
    ("9000849", "Ammi", 790, 852, "Abba ben Ammi, Gaon of Pumbedita"),
    ("9000851", "David", 808, 862, "Hai ben David, Gaon of Pumbedita"),
    ("9000852", "Ahai", 806, 861, "Kimoi ben Ahai, Gaon of Pumbedita"),
    ("9001111", "Amittai", 788, 852, "Shefatiah ben Amittai of Oria, in the Chronicle of Ahimaaz"),
    ("9001112", "Mahli", 820, 864, "Eldad ben Mahli ha-Dani, as he called himself"),
    # 1066
    ("9001101", "Yaakov", 982, 1040, "Isaac ben Jacob Alfasi, the Rif"),
    ("9001345", "Ammar", 992, 1050, "Zakkar ben Ammar, nagid in Sicily"),
    ("9002038", "Avraham", 978, 1038, "Jehiel ben Abraham of Rome"),
    ("9002042", "Moshe", 986, 1046, "Shabbethai ben Moses of Rome"),
    ("9002048", "Yosef", 994, 1052, "Arus ben Yosef, Cairo Geniza"),
    ("9002049", "Amram", 968, 1030, "Eli ben Amram, head of Fustat's Palestinian congregation"),
    ("9002050", "Salman", 995, 1055, "Yaqub ben Salman al-Hariri, Cairo Geniza"),
    ("9002063", "Hasan", 990, 1052, "Bundar ben al-Hasan of Aden, Cairo Geniza"),
    ("9002079", "Yaakov", 1008, 1062, "Joseph ben Jacob ibn Sahl, dayyan of Cordoba"),
    ("9002080", "Eliyahu", 973, 1036, "Mazliah ben Elijah ibn al-Bazzaq, dayyan in Sicily"),
    ("9002093", "Aziz", 988, 1048, "Joseph ben Aziz, goldsmith of Leon"),
    ("9002096", "Faraj", 970, 1034, "Abraham ben Faraj, Cairo Geniza"),
    # 1178
    ("9001123", "Shmuel", 1088, 1150, "Isaac ben Samuel of Dampierre, the Ri; his grandfather is Simcha of Vitry"),
    ("9001124", "Shmuel", 1117, 1175, "Judah ben Samuel he-Hasid; his father is Samuel the Pious of Speyer"),
    ("9001063", "Kalonymos", 1104, 1166, "Judah ben Kalonymus of Mainz"),
    ("9001125", "David", 1093, 1155, "Abraham ben David of Posquieres, the Ra'avad"),
    ("9001126", "Shlomo", 1103, 1168, "Joseph ben Solomon ibn Shoshan of Toledo"),
    ("9001228", "Abba_Mari", 1090, 1152, "Isaac ben Abba Mari of Marseille, author of the Ittur"),
    ("9001229", "Yitzhak", 1099, 1163, "Sheshet ben Isaac Benveniste"),
    ("kehillah_mishael_al_thiqa", "Yeshayahu", 1087, 1150, "Mishael ben Isaiah ha-Levi, Cairo Geniza"),
    ("kehillah_yosef_ben_yehuda", "Yehuda", 1128, 1176, "Joseph ben Judah of Ceuta, pupil of the Rambam"),
]
# Fathers who are in our files already.
KNOWN = [
    ("9000740", "9000737", "Hai ben Nahshon, Gaon of Sura"),
    ("9000741", "9000735", "Hilai ben Natronai, Gaon of Sura"),
    ("9001227", "kehillah_sefer_author_isaac_siponto", "R. Judah ben Isaac ben Melchizedek of Salerno, whom Benjamin of Tudela met"),
]
# Fathers of fathers above: the son is an entry of this file.
GRANDFATHERS = {"9001123": "kehillah_sefer_author_simhah_vitry"}

# The son is himself made up for the game, a representative leader of a real community, and so is his father.
MADE_UP = [
    ("9000300", "Menachem", 998, 1058),  # Yosef ben Menahem of Rodom, as his own file calls him
    ("9002059", "Yitzhak", 995, 1054),  # Faraj ben Yitzhak of Isfahan, as the roster calls him
    ("9002061", "Shalom", 993, 1055),  # Saadia ben Shalom of San'a, as the roster calls him
    ("9001290", "Levi", 792, 842),  # David, spike_leaders, 867
    ("9001296", "Yehuda", 794, 842),  # Chananel, spike_leaders, 867
    ("9001113", "Moshe", 789, 851),  # Qalonimus, v51_bookmark_characters, 867
    ("9001292", "Avraham", 796, 852),  # Natan, spike_leaders, 867
    ("9001302", "Yitzhak", 786, 854),  # Machir, v51_bookmark_characters, 867
    ("9001294", "Yefet", 798, 851),  # Avraham, spike_leaders, 867
    ("9001287", "Natan", 793, 856),  # Yitzhak, spike_leaders, 867
    ("9001298", "Yosef", 797, 849),  # Yitzhak, spike_leaders, 867
    ("9001293", "Kalev", 794, 854),  # Shabbetai, spike_leaders, 867
    ("9001303", "Sheshet", 797, 845),  # Yaakov, v51_bookmark_characters, 867
    ("9001289", "Yosef", 795, 847),  # Meir, spike_leaders, 867
    ("9001301", "Yosef", 795, 843),  # Aharon, v51_bookmark_characters, 867
    ("9001280", "David", 794, 845),  # Natan, spike_leaders, 867
    ("9001291", "Chushiel", 793, 849),  # Shlomo, spike_leaders, 867
    ("9001295", "Natan", 797, 845),  # Shmuel, spike_leaders, 867
    ("9001304", "Yosef", 791, 847),  # Moshe, v51_bookmark_characters, 867
    ("9001001", "Yechiel", 804, 852),  # Yitzhak, world_bookmark_leaders, 867
    ("9001002", "Leon", 793, 846),  # Moshe, world_bookmark_leaders, 867
    ("9001003", "Chananel", 793, 856),  # Natan, world_bookmark_leaders, 867
    ("9001004", "Shabbetai", 804, 852),  # Amittai, world_bookmark_leaders, 867
    ("9001005", "Labrat", 797, 850),  # Natan, world_bookmark_leaders, 867
    ("9001006", "Natan", 802, 853),  # Elazar, world_bookmark_leaders, 867
    ("9001007", "Nechemya", 791, 861),  # Yosef, world_bookmark_leaders, 867
    ("9001008", "Avraham", 797, 845),  # Shmuel, world_bookmark_leaders, 867
    ("9001009", "Nechemya", 802, 851),  # Daniel, world_bookmark_leaders, 867
    ("9001010", "Shlomo", 792, 845),  # Binyamin, world_bookmark_leaders, 867
    ("9001012", "Ezra", 796, 845),  # Saadia, world_bookmark_leaders, 867
    ("9001013", "Ezra", 793, 843),  # Menachem, world_bookmark_leaders, 867
    ("9001240", "Yaakov", 791, 853),  # Binyamin, karaite_leaders, 867
    ("9001242", "Natan", 799, 858),  # Shlomo, karaite_leaders, 867
    ("9001297", "Moshe", 796, 856),  # Ezra, spike_leaders, 867
    ("9001283", "David", 792, 859),  # Yosef, spike_leaders, 867
    ("9001299", "Mordechai", 798, 847),  # Yosef, spike_leaders, 867
    ("9001351", "Hai", 789, 851),  # Shimon, spike_leaders, 867
    ("9001356", "Yosef", 790, 838),  # Shimon, spike_leaders, 867
    ("9001353", "Mordechai", 800, 849),  # Zecharya, spike_leaders, 867
    ("9001350", "Nechemya", 793, 857),  # Yechezkel, spike_leaders, 867
    ("9001360", "Moshe", 790, 842),  # Shemarya, spike_leaders, 867
    ("9001357", "Chananel", 802, 857),  # Elazar, spike_leaders, 867
    ("9001352", "Avraham", 795, 843),  # Mishael, spike_leaders, 867
    ("9001358", "Shlomo", 802, 854),  # Daniel, spike_leaders, 867
    ("9001393", "Yefet", 801, 857),  # Shmuel, karaite_leaders, 867
    ("9001354", "Yitzhak", 805, 854),  # Yosef, spike_leaders, 867
    ("9001359", "Yechiel", 798, 858),  # Shlomo, spike_leaders, 867
    ("9000223", "Yehuda", 980, 1038),  # Sherira, sura, 1066
    ("9001208", "Nissim", 994, 1042),  # Yehuda, spike_leaders, 1066
    ("9000213", "Shlomo", 984, 1054),  # Meshullam, lunel, 1066
    ("9000222", "Hai", 987, 1048),  # Ezra, baghdad, 1066
    ("9001200", "Yitzhak", 986, 1050),  # Yosef, spike_leaders, 1066
    ("9001205", "Amittai", 994, 1042),  # Yehuda, spike_leaders, 1066
    ("9001206", "Shabbetai", 986, 1053),  # Eliyahu, spike_leaders, 1066
    ("9001260", "Moshe", 994, 1042),  # Yaakov, spike_leaders, 1066
    ("9001262", "Baruch", 986, 1053),  # Moshe, spike_leaders, 1066
    ("9001284", "Yitzhak", 987, 1047),  # Daniel, spike_leaders, 1066
    ("9001286", "Shlomo", 988, 1053),  # Yaakov, spike_leaders, 1066
    ("9001201", "Avraham", 987, 1037),  # Yaakov, spike_leaders, 1066
    ("9001203", "Yehuda", 997, 1046),  # Shlomo, spike_leaders, 1066
    ("9001207", "Yaakov", 988, 1038),  # Shimon, spike_leaders, 1066
    ("9001261", "Yehuda", 993, 1052),  # Yosef, spike_leaders, 1066
    ("9001272", "Yonah", 987, 1048),  # Shmuel, spike_leaders, 1066
    ("9001281", "Azarya", 999, 1054),  # Sahl, spike_leaders, 1066
    ("9000217", "Nechemya", 1000, 1050),  # Natan, baghdad, 1066
    ("9001202", "Natan", 996, 1047),  # Avraham, spike_leaders, 1066
    ("9000003", "Yechiel", 989, 1050),  # Yitzhak, worms, 1066
    ("9000203", "Gershom", 990, 1042),  # Menachem, cologne, 1066
    ("9001204", "Baruch", 996, 1059),  # Yitzhak, spike_leaders, 1066
    ("9001022", "Toviya", 999, 1047),  # Yehuda, world_bookmark_leaders, 1066
    ("9001024", "Shefatya", 994, 1042),  # Shlomo, world_bookmark_leaders, 1066
    ("9001027", "Sahl", 998, 1046),  # Shmuel, world_bookmark_leaders, 1066
    ("9001028", "Ezra", 998, 1046),  # Daniel, world_bookmark_leaders, 1066
    ("9001029", "Avraham", 997, 1046),  # Binyamin, world_bookmark_leaders, 1066
    ("9001030", "Zecharya", 990, 1050),  # Yehuda, world_bookmark_leaders, 1066
    ("9001031", "Shmuel", 993, 1049),  # Saadia, world_bookmark_leaders, 1066
    ("9001241", "Moshe", 1003, 1051),  # Yosef, karaite_leaders, 1066
    ("9001243", "David", 996, 1047),  # Yitzhak, karaite_leaders, 1066
    ("9001245", "Yehuda", 1002, 1050),  # Yosef, karaite_leaders, 1066
    ("9001248", "Hasdai", 1001, 1050),  # Yehuda, karaite_leaders, 1066
    ("9001253", "Labrat", 998, 1053),  # Yaakov, karaite_leaders, 1066
    ("9000204", "Yaakov", 999, 1051),  # Avraham, prague, 1066
    ("9000214", "Yaakov", 998, 1062),  # Yehuda, toledo, 1066
    ("9000226", "Yehuda", 1002, 1050),  # Yitzhak, orleans, 1066
    ("9000202", "Kalonymos", 999, 1060),  # Yosef, paris, 1066
    ("9000211", "Moshe", 1002, 1051),  # Shimshon, beziers, 1066
    ("9000227", "Asher", 1005, 1059),  # Yaakov, rouen, 1066
    ("9000225", "Moshe", 1005, 1055),  # Yehuda, auxerre, 1066
    ("9000205", "Yekutiel", 1010, 1058),  # Dov, vienna, 1066
    ("9001367", "Nissim", 988, 1038),  # Moshe, spike_leaders, 1066
    ("9001362", "Sahl", 997, 1045),  # Yosef, spike_leaders, 1066
    ("9001366", "Moshe", 989, 1054),  # Yaakov, spike_leaders, 1066
    ("9001372", "Menachem", 984, 1054),  # Yosef, spike_leaders, 1066
    ("9001364", "Yaakov", 985, 1053),  # Gavriel, spike_leaders, 1066
    ("9001370", "Shefatya", 987, 1054),  # Avraham, spike_leaders, 1066
    ("9001361", "Azarya", 991, 1039),  # Nechemya, spike_leaders, 1066
    ("9001368", "Amittai", 997, 1049),  # Yechiel, spike_leaders, 1066
    ("9001374", "Kalev", 992, 1040),  # Natan, spike_leaders, 1066
    ("9001365", "Nechemya", 994, 1047),  # Yosef, spike_leaders, 1066
    ("9001375", "Yehuda", 993, 1042),  # Yosef, spike_leaders, 1066
    ("9001363", "Binyamin", 996, 1044),  # Yeshayahu, spike_leaders, 1066
    ("9001371", "Shabbetai", 993, 1058),  # Menachem, spike_leaders, 1066
    ("9001369", "Moshe", 997, 1045),  # Yosef, spike_leaders, 1066
    ("9001373", "Yosef", 996, 1047),  # Yaakov, spike_leaders, 1066
    ("9001394", "Shabbetai", 993, 1050),  # Avraham, karaite_leaders, 1066
    ("9001460", "Shlomo", 1086, 1138),  # Yosef, gaonim_1178, 1178
    ("9001230", "David", 1095, 1147),  # Efraim, spike_leaders, 1178
    ("9001231", "Binyamin", 1091, 1145),  # Mordechai, spike_leaders, 1178
    ("9001282", "Avraham", 1104, 1159),  # Yosef, spike_leaders, 1178
    ("9001223", "Moshe", 1103, 1157),  # Avraham, spike_leaders, 1178
    ("9001224", "Yitzhak", 1099, 1160),  # Yosef, spike_leaders, 1178
    ("9001232", "Moshe", 1107, 1162),  # Yosef, spike_leaders, 1178
    ("9001233", "Baruch", 1106, 1155),  # Shlomo, spike_leaders, 1178
    ("9001234", "Meir", 1098, 1150),  # David, spike_leaders, 1178
    ("9001235", "Ezra", 1105, 1156),  # Yaakov, spike_leaders, 1178
    ("9001236", "Yonah", 1099, 1163),  # Yitzhak, spike_leaders, 1178
    ("9001239", "Nissim", 1103, 1151),  # Yosef, spike_leaders, 1178
    ("9001263", "David", 1103, 1151),  # Yehuda, spike_leaders, 1178
    ("9001264", "Eliezer", 1102, 1151),  # Yaakov, spike_leaders, 1178
    ("9001266", "Meir", 1100, 1162),  # Moshe, spike_leaders, 1178
    ("9001267", "Shimon", 1104, 1152),  # Binyamin, spike_leaders, 1178
    ("9001268", "Gershom", 1101, 1154),  # Yosef, spike_leaders, 1178
    ("9001270", "Simcha", 1096, 1164),  # Avraham, spike_leaders, 1178
    ("9001269", "Yekutiel", 1099, 1153),  # Yitzhak, spike_leaders, 1178
    ("9001237", "Yosef", 1109, 1157),  # Binyamin, spike_leaders, 1178
    ("9001271", "Baruch", 1102, 1168),  # Shmuel, spike_leaders, 1178
    ("9001043", "Chananel", 1108, 1164),  # Avraham, world_bookmark_leaders, 1178
    ("9001044", "Paltiel", 1113, 1161),  # Yosef, world_bookmark_leaders, 1178
    ("9001045", "Azarya", 1103, 1166),  # Avraham, world_bookmark_leaders, 1178
    ("9001047", "Sahl", 1106, 1158),  # Shmuel, world_bookmark_leaders, 1178
    ("9001049", "Mordechai", 1108, 1159),  # Natan, world_bookmark_leaders, 1178
    ("9001050", "Madmun", 1103, 1161),  # Shlomo, world_bookmark_leaders, 1178
    ("9001051", "Moshe", 1109, 1165),  # Yaakov, world_bookmark_leaders, 1178
    ("9001052", "Efraim", 1115, 1163),  # Yosef, world_bookmark_leaders, 1178
    ("9001054", "Yosef", 1108, 1169),  # Shlomo, world_bookmark_leaders, 1178
    ("9001061", "Menachem", 1107, 1159),  # Eliezer, world_bookmark_leaders, 1178
    ("9001065", "Shimon", 1103, 1154),  # Moshe, world_bookmark_leaders, 1178
    ("9001066", "Meir", 1107, 1156),  # Moshe, world_bookmark_leaders, 1178
    ("9001067", "Yosef", 1104, 1158),  # Natan, world_bookmark_leaders, 1178
    ("9001068", "Kalonymos", 1102, 1171),  # Avraham, world_bookmark_leaders, 1178
    ("9001069", "Natan", 1112, 1160),  # Daniel, world_bookmark_leaders, 1178
    ("9001070", "Natan", 1106, 1167),  # Binyamin, world_bookmark_leaders, 1178
    ("9001071", "Yaakov", 1111, 1161),  # Menachem, world_bookmark_leaders, 1178
    ("9001072", "Todros", 1106, 1167),  # Aharon, world_bookmark_leaders, 1178
    ("9001073", "Yosef", 1112, 1167),  # Shlomo, world_bookmark_leaders, 1178
    ("9001244", "Ezra", 1106, 1156),  # Moshe, karaite_leaders, 1178
    ("9001247", "Avraham", 1111, 1166),  # Aharon, karaite_leaders, 1178
    ("9001249", "Yehuda", 1106, 1169),  # Shlomo, karaite_leaders, 1178
    ("9001250", "Leon", 1111, 1165),  # Eliyahu, karaite_leaders, 1178
    ("9001251", "Yosef", 1111, 1159),  # Avraham, karaite_leaders, 1178
    ("9001252", "Kalev", 1110, 1158),  # Aharon, karaite_leaders, 1178
    ("9001254", "Natan", 1109, 1157),  # Shmuel, karaite_leaders, 1178
    ("kehillah_kaifeng_yosef", "Yitzhak", 1111, 1169),  # Yosef, kaifeng_characters, 1178
    ("9001377", "Avraham", 1103, 1151),  # Ovadya, spike_leaders, 1178
    ("9001376", "David", 1098, 1147),  # Elazar, spike_leaders, 1178
    ("9001380", "Avraham", 1096, 1147),  # Gershom, spike_leaders, 1178
    ("9001386", "Paltiel", 1097, 1150),  # Moshe, spike_leaders, 1178
    ("9001392", "Mordechai", 1099, 1147),  # Shlomo, spike_leaders, 1178
    ("9001379", "Mordechai", 1099, 1151),  # David, spike_leaders, 1178
]

# Real people of these files whose father is not known, so they have none and are named by the other rules. A test
# asks that every other man alive at a start has a father.
UNKNOWN = {
    "9000592": "Natronai, Exilarch", "9000596": "Mar Ukba, Exilarch", "9000618": "Samuel of Mosul, Exilarch",
    "9000640": "David, Exilarch at Mosul", "9000739": "Malka, Gaon of Sura", "9000408": "Shimon Kayyara",
    "9001288": "Judah of Barcelona, 'our faithful'", "9001300": "Yehuda ibn Quraysh", "9002101": "Ezra ibn Shaprut",
    "9002000": "Isaac, Rashi's father", "9002008": "Samuel, father of Meir of Ramerupt", "9002011": "Nathan, the Rivan's father",
    "9002012": "Jacob ibn Ezra", "9002018": "Baruch Albalia", "9002044": "Moses Kalfo of Bari", "9002046": "Eliezer, father of Tobiah",
    "9002057": "Daniel of Bamiyan", "9002082": "Joab, father of Joseph Escapat", "9002084": "Isaac ibn Shalbib",
    "9002086": "Reuben, father of Isaac al-Bargeloni", "9002089": "Ibn Fadlan the banker", "9002098": "Joseph ibn Paquda",
    "9001220": "Kuti of Thebes", "9001221": "Zakkai ha-Nasi", "9001222": "Moses al-Constantini", "9001225": "Samuel of Salonica",
    "9001226": "Ephraim of Tyre", "9001238": "Menahem of Otranto", "9001041": "Daniel of Rome", "9001042": "Eliakim of Constantinople",
    "9001048": "Sar Shalom of Isfahan", "9001355": "Moses of Tiflis", "9001381": "Elijah of Trani", "9001382": "Meir of Taranto",
    "9001383": "Conso of Capua", "9001384": "Hezekiah of Naples", "9001385": "Kalonymus of Benevento", "9001387": "Leon of Corinth",
    "9001388": "Elijah of Egripo", "9001389": "Shiloh of Halmyros", "9001390": "Elijah of Chios", "9001391": "Hananel of Rhodes",
    "9001395": "David of Lucca",
    "9001265": "Aaron of Lincoln", "9001285": "Obadiah the Nasi",
    "maimonides_1": "the Rambam: his father Maimon is his once the game has started (kehillah_rambam_effects.txt)",
    # The high priests of the Samaritans, one after another; the lists do not say who was whose son.
    "samaritan_priesthood_eleazar_x": "Eleazar X", "samaritan_priesthood_simeon_i": "Simeon I", "samaritan_priesthood_4": "Aaron IV",
    # The name they go by has the father in it.
    "9000958": "Zemah ben Josiah", "9000966": "Aaron ben Moses", "kehillah_sefer_author_jeshua_ben_judah": "Jeshua ben Judah",
    "kehillah_sefer_author_simhah_vitry": "Simcha ben Samuel of Vitry", "kehillah_sefer_author_abraham_ibn_daud": "Abraham ibn Daud",
    "kehillah_sefer_author_samuel_ibn_tibbon": "Samuel ibn Tibbon", "kehillah_sefer_author_abraham_hayarhi": "Abraham ben Nathan ha-Yarhi",
}


def own(son): return f"kehillah_father_of_{son}"
def pairs(): return {**{r[0]: own(r[0]) for r in ATTESTED + MADE_UP}, **{r[0]: r[1] for r in KNOWN}}


def entry(text, key):
    """Start and end of the definition of a character in a history file, or None."""
    m = re.search(rf"(?m)^{re.escape(key)}\s*=\s*\{{", text)
    if not m: return None
    depth, i = 1, m.end()
    while depth:
        if text[i] == "#": i = text.index("\n", i)
        depth += {"{": 1, "}": -1}.get(text[i], 0); i += 1
    return m.start(), i


def field(body, name):
    m = re.search(rf'(?m)(?<![\w#]){name}\s*=\s*(?:"([^"]*)"|([^"\s}}]+))', re.sub(r"#[^\n]*", "", body))
    return (m[1] or m[2]) if m else None


def linked(text, key, father):
    """The file with the father's line in the son's entry, after his culture."""
    a, b = entry(text, key); body = text[a:b]; has = field(body, "father")
    if has:
        assert has == father, f"{key} has another father: {has}"
        return text
    m = re.search(r'culture\s*=\s*"?[^"\s}]+"?', body); start = body.rfind("\n", 0, m.start()) + 1
    lead = re.match(r"[ \t]*", body[start:])[0]
    new = f" father = {father}" if body[start:start + len(key)] == key else f"\n{lead}father = {father}"
    if new[0] == "\n" and body[m.end():].split("\n")[0].strip(): m = re.compile(r"[^\n]*").match(body, m.end())
    return text[:a] + body[:m.end()] + new + body[m.end():] + text[b:]


def build():
    """path -> new text, for every file that is to change or be written."""
    files = {p: p.read_bytes().decode("utf-8-sig").replace("\r\n", "\n") for p in sorted(HISTORY.glob("*.txt")) if p != OUT}
    dropped = lambda m: "" if m[1] not in pairs() else m[0]  # a son who has left the tables
    olds = files; files = {p: re.sub(r"(?:\n[ \t]*| )father = kehillah_father_of_(\w+)", dropped, t) for p, t in files.items()}
    where = {key: next((p for p, t in files.items() if entry(t, key)), None) for key in pairs()}
    assert all(where.values()), [k for k, p in where.items() if not p]
    rows = ["# GENERATED by scripts/kehillah_fathers.py: edit the tables there, not here.", "# Fathers of men who are alive at a start. All of them have died before it."]
    def father(row, note):
        son, name, birth, death = row[:4]; text = files[where[son]]; a, b = entry(text, son); body = text[a:b]
        parts = [f'name = "{name}"'] + [f"dynasty = {field(body, 'dynasty')}"] * bool(field(body, "dynasty"))
        parts += [f'rite = "{field(body, "rite")}" culture = "{field(body, "culture")}" disallow_random_traits = yes']
        parts += [f"trait = {t}" for t in ("levite", "kohen", "ben_david") if re.search(rf"trait\s*=\s*{t}\b", body)]
        if son in GRANDFATHERS: parts += [f"father = {GRANDFATHERS[son]}"]
        parts += [f'{birth}.1.1 = {{ birth = "{birth}.1.1" }} {death}.1.1 = {{ death = "{death}.1.1" }}']
        rows.append(f"{own(son)} = {{ {' '.join(parts)} }} # {note}")
    rows += ["", "# --- Attested by the son's name; dates ESTIMATED ---"]
    for row in ATTESTED: father(row, row[4])
    rows += ["", "# --- Made up, as their sons are: representative leaders of real communities ---"]
    for row in MADE_UP:
        text = files[where[row[0]]]; a, b = entry(text, row[0]); father(row, f"of {field(text[a:b], 'name')}, {where[row[0]].stem.replace('kehillah_', '')}")
    new = dict(files)
    for son, dad in pairs().items(): new[where[son]] = linked(new[where[son]], son, dad)
    return {**{p: t for p, t in new.items() if t != olds[p]}, OUT: "\n".join(rows) + "\n"}


def main():
    check, stale = "--check" in sys.argv, []
    for path, text in build().items():
        old = path.read_bytes() if path.exists() else b""
        if old.decode("utf-8-sig").replace("\r\n", "\n") == text: continue
        stale.append(path.name)
        if not check: path.write_bytes((b"\xef\xbb\xbf" if old.startswith(b"\xef\xbb\xbf") or not old else b"") + (text.replace("\n", "\r\n") if b"\r\n" in old else text).encode("utf-8"))
    print(("would change: " if check else "wrote: ") + (", ".join(stale) or "nothing"))
    return bool(check and stale)


if __name__ == "__main__":
    sys.exit(main())
