"""What a Bet Din case is about, and what a book covers (2026-12-21, stage 6).

docs/spec/2026-12-14-bet-din-topics.md. TOPICS, DOMAINS and CASE_TOPICS are the only place these are
kept; scripts/kehillah_library_catalog.py writes the coverage triggers, the picker and the text from
them. A new case needs a line in CASE_TOPICS (scripts/test_kehillah_din_topics.py fails without it).
"""

SEDARIM = ("zeraim", "moed", "nashim", "nezikin", "kodashim", "tahorot")

DOMAINS = {
    "calendar": "Sabbath and calendar",
    "prayer": "Prayer and sacred objects",
    "food": "Food",
    "land": "Land and gifts",
    "purity": "Purity",
    "family": "Family",
    "civil": "Civil law",
    "community": "The court and the community",
}

# id, name, domain, the orders of the Mishnah it lives in (none: no Talmud volume covers it), and where.
TOPICS = (
    ("shabbat", "Shabbat", "calendar", ("moed",), "Moed (Shabbat, Eruvin)"),
    ("pesach", "Passover", "calendar", ("moed",), "Moed (Pesachim)"),
    ("festivals", "Festivals", "calendar", ("moed",), "Moed (Sukkah, Beitzah, Megillah, Moed Katan)"),
    ("high_holy_days", "High Holy Days", "calendar", ("moed",), "Moed (Rosh Hashanah, Yoma)"),
    ("fasts", "Fasts", "calendar", ("moed",), "Moed (Taanit)"),
    ("prayer", "Prayer", "prayer", ("zeraim", "moed"), "Zeraim (Berakhot), Moed (Megillah)"),
    ("scribal", "Sacred Scrolls", "prayer", ("moed", "kodashim"), "Kodashim (Menachot), Moed (Megillah, Shabbat)"),
    ("synagogue", "Synagogues", "prayer", ("moed",), "Moed (Megillah ch. 3)"),
    ("schools", "Education", "prayer", ("nezikin",), "Nezikin (Bava Batra 21)"),
    ("kashrut", "Kashrut", "food", ("kodashim",), "Kodashim (Hullin)"),
    ("gentile_wine", "Wine", "food", ("nezikin",), "Nezikin (Avodah Zarah)"),
    ("tithes", "Tithes", "land", ("zeraim",), "Zeraim"),
    ("charity", "Communal Funds", "land", ("zeraim", "nezikin"), "Zeraim (Peah), Nezikin (Bava Batra 8–11)"),
    ("niddah", "Mikvah", "purity", ("tahorot",), "Tahorot (Niddah, Mikvaot)"),
    ("impurity", "Impurity", "purity", ("tahorot",), "Tahorot (Oholot)"),
    ("marriage", "Marriage", "family", ("nashim",), "Nashim (Kiddushin, Ketubot)"),
    ("divorce", "Divorce", "family", ("nashim",), "Nashim (Gittin, Yevamot)"),
    ("lineage", "Lineage", "family", ("nashim",), "Nashim (Kiddushin 4, Yevamot)"),
    ("maintenance", "Family Support", "family", ("nashim",), "Nashim (Ketubot)"),
    ("inheritance", "Inheritance", "family", ("nezikin",), "Nezikin (Bava Batra 8–9)"),
    ("converts", "Conversion", "family", ("nashim",), "Nashim (Yevamot)"),
    ("loans", "Loans", "civil", ("nezikin",), "Nezikin (Bava Metzia 5, Bava Batra 10)"),
    ("trade", "Trade", "civil", ("nezikin",), "Nezikin (Bava Metzia 4, Bava Batra 5)"),
    ("damages", "Damages", "civil", ("nezikin",), "Nezikin (Bava Kamma)"),
    ("property", "Lost Property", "civil", ("nezikin",), "Nezikin (Bava Metzia 1–3)"),
    ("neighbours", "Neighbors", "civil", ("nezikin",), "Nezikin (Bava Batra 1–2)"),
    ("wages", "Wages", "civil", ("nezikin",), "Nezikin (Bava Metzia 7, 9)"),
    ("oaths", "Oaths", "community", ("nashim", "nezikin"), "Nezikin (Shevuot), Nashim (Nedarim)"),
    ("witnesses", "Witnesses", "community", ("nezikin",), "Nezikin (Sanhedrin 3, Makkot, Bava Batra 10)"),
    ("procedure", "Judges", "community", ("nezikin",), "Nezikin (Sanhedrin)"),
    ("taxes", "Taxes", "community", (), ""),
    ("offices", "Communal Offices", "community", (), ""),
    ("cherem", "Bans", "community", ("moed",), "Moed (Moed Katan 15–17)"),
    ("captives", "Captives", "community", ("nashim", "nezikin"), "Nashim (Gittin 45), Nezikin (Bava Batra 8)"),
    ("kingdom", "Law of the Land", "community", (), ""),
    ("sorcery", "Sorcery", "community", ("moed", "nezikin"), "Nezikin (Sanhedrin 7, Avodah Zarah), Moed (Shabbat 6)"),
)

# What each topic covers, for its tooltip (2026-12-22: the names were shortened, so the tooltip says the rest).
TOPIC_COVERS = {
    "shabbat": "What may be done on the Sabbath, and the eruv that lets a neighborhood carry on it.",
    "pesach": "Clearing out leaven, baking matzah, and the seder.",
    "festivals": "Sukkot, Shavuot, Purim and the days between: the sukkah, the festival table, and what work may be done.",
    "high_holy_days": "Rosh Hashanah and Yom Kippur: the shofar, the great fast and its prayers.",
    "fasts": "The Ninth of Av, the other fixed fasts, and fasts called in time of trouble.",
    "prayer": "The order of the prayers, who may lead them, and how the Torah is read in public.",
    "scribal": "Torah scrolls, mezuzot and tefillin: how they are written, and when they are unfit.",
    "synagogue": "Building, sharing and selling a synagogue, its seats and its furnishings.",
    "schools": "Schools, teachers and their pay, and a father’s duty to have his children taught.",
    "kashrut": "Slaughter, defects in the animal, and foods that may not be eaten or mixed.",
    "gentile_wine": "Wine that a gentile has made or handled.",
    "tithes": "Tithes, the gifts owed to the priests, and the laws of the Land of Israel’s fields.",
    "charity": "The charity chest, gifts left for a purpose, and who may be helped from them.",
    "niddah": "The ritual bath and its water, and the times when husband and wife must part.",
    "impurity": "The impurity of the dead, and how the priests must keep from it.",
    "marriage": "Betrothal, weddings, dowries, and the ketubah a husband owes his wife.",
    "divorce": "Bills of divorce, husbands who will not give one, and the agunah, whose husband has vanished.",
    "lineage": "Whom a person may marry by birth, the mamzer, and the descent of the priests.",
    "maintenance": "What is owed to wives, widows and children for their keep, and who raises a child.",
    "inheritance": "Who inherits, how an estate is divided, wills, and the care of orphans’ property.",
    "converts": "How a convert is received, and those who leave the faith or come back to it.",
    "loans": "Debts, pledges and guarantors, and the ban on interest between Jews.",
    "trade": "Sales, leases and partnerships, fair prices, and goods with a hidden flaw.",
    "damages": "Harm done to a person or to property, and what must be paid for it.",
    "property": "Things found, things left in another’s keeping, and goods with no owner.",
    "neighbours": "Shared courtyards, walls and wells, and trades that trouble the people next door.",
    "wages": "What is owed to hired workers, and what they owe in return.",
    "oaths": "Oaths sworn in court, private vows, and how a vow is released.",
    "witnesses": "Who may testify, how testimony is tested, and the deeds that witnesses sign.",
    "procedure": "Who may judge, how a court is made up, and appeals from one court to another.",
    "taxes": "How the community’s taxes are shared out, and who is excused from them.",
    "offices": "Choosing and removing the community’s officers, and what they may do in its name.",
    "cherem": "Placing a person under the ban, how long it lasts, and who may lift it.",
    "captives": "Ransoming captives: who comes first, and how much may be paid.",
    "kingdom": "The ruler’s law and the gentile courts, and when a Jew is bound by them.",
    "sorcery": "Sorcery, amulets, omens and idolatry.",
}

# case: (primary, secondary or None)
CASE_TOPICS = {
    1: ("marriage", "maintenance"),  # A Dowry Beyond Reach
    2: ("divorce", "witnesses"),  # The Agunah's Plea
    3: ("marriage", "cherem"),  # The Second Wife
    4: ("divorce", None),  # The Recalcitrant Husband
    5: ("sorcery", "scribal"),  # A Cursed Amulet
    6: ("damages", "witnesses"),  # The Silversmiths' Quarrel
    7: ("captives", "charity"),  # A Captive's Ransom
    8: ("charity", "offices"),  # The Charity Chest
    9: ("neighbours", None),  # A Shared Courtyard
    10: ("neighbours", "schools"),  # The Schoolroom Next Door
    11: ("kashrut", "trade"),  # The Butcher's Knife
    12: ("shabbat", "neighbours"),  # The Shabbat Passage
    13: ("property", "oaths"),  # The Marked Purse
    14: ("kashrut", None),  # The Goose on the Driftwood
    15: ("niddah", "charity"),  # The Failing Mikvah
    16: ("inheritance", "maintenance"),  # The Brother and His Half-Sisters
    17: ("trade", "inheritance"),  # The Rented House of the Orphans
    18: ("charity", None),  # The Aid Refused to a Stranger
    19: ("trade", "loans"),  # The Baker's Missing Capital
    20: ("taxes", None),  # The Taxpayer Between Two Communities
    21: ("prayer", None),  # The Scholar Who Changed the Prayer Rite
    22: ("synagogue", "charity"),  # The Synagogue Roof and the Sacred Fund
    23: ("maintenance", "divorce"),  # The Child's Maintenance After Divorce
    24: ("trade", "oaths"),  # The Caravan That Returned Empty
    25: ("marriage", "loans"),  # The Wife's Property and the Creditor
    26: ("inheritance", "maintenance"),  # The Uncle Who Controls the Estate
    27: ("loans", "witnesses"),  # The Loan Written in Two Languages
    28: ("taxes", "offices"),  # The Richest Man's Tax Exemption
    29: ("offices", "charity"),  # The Election of the New Parnas
    30: ("wages", "schools"),  # The Scholar's Unpaid Salary
    31: ("synagogue", "prayer"),  # Two Congregations, One Synagogue
    32: ("charity", None),  # The Community That Refuses Its Refugees
    33: ("neighbours", "damages"),  # The Tanner and the Courtyard
    34: ("kashrut", "damages"),  # The Rumor Against the Slaughterer
    35: ("inheritance", "witnesses"),  # The Estate's Hidden Vineyard
    36: ("inheritance", "maintenance"),  # The Poor Cousin's Maintenance
    37: ("trade", "oaths"),  # The Pepper Cargo's Sea Loss
    38: ("trade", None),  # The Pearl Seller's Hidden Flaw
    39: ("trade", "kingdom"),  # The Salt Monopoly
    40: ("damages", "trade"),  # The Broken Olive Press
    41: ("neighbours", None),  # The Shared Well
    42: ("neighbours", None),  # The Smoke From the Bakery
    43: ("charity", "taxes"),  # The Poor Man's Wedding Contribution
    44: ("prayer", "schools"),  # The Reader's Disputed Accent
    45: ("taxes", None),  # The Physician's Tax Relief
    46: ("charity", None),  # The Restricted Relief Fund
    47: ("synagogue", "offices"),  # The Unauthorized Synagogue Sale
    48: ("taxes", "offices"),  # The Elders' Secret Assessment
    49: ("offices", "kingdom"),  # The Community's Traveling Envoy
    50: ("kingdom", "taxes"),  # The Ruler's Double Tax Demand
    51: ("trade", "kingdom"),  # The Exclusion of a Newcomer
    52: ("taxes", "witnesses"),  # The Communal Ledger Destroyed
    53: ("schools", "offices"),  # The Majority and the School
    54: ("offices", "inheritance"),  # The Appointment by Hereditary Claim
    55: ("charity", "offices"),  # The Rival Charitable Societies
    56: ("captives", "charity"),  # The Ransom Subscription
    57: ("kingdom", "procedure"),  # The Courtier's Sealed Privilege
    58: ("procedure", None),  # The Outsider's Appeal
    59: ("loans", "taxes"),  # The Community That Divided
    60: ("taxes", "charity"),  # The Drought Assessment
    61: ("scribal", "property"),  # The Missing Torah Scroll
    62: ("scribal", "trade"),  # The Ruined Mezuzot
    63: ("kashrut", None),  # The Ritual Slaughterer's Apprentice
    64: ("shabbat", None),  # The Community's Divided Eruv
    65: ("synagogue", "inheritance"),  # The Synagogue Seat Inherited
    66: ("gentile_wine", "festivals"),  # The Holiday Wine Scandal
    67: ("high_holy_days", None),  # The Shofar With a Crack
    68: ("shabbat", "trade"),  # The Sabbath Market Stall
    69: ("cherem", "prayer"),  # The Cantor's Prior Ban
    70: ("wages", "synagogue"),  # The Torah Reader's Wage
    71: ("kashrut", None),  # The Doubtful Fowl
    72: ("pesach", None),  # The Paschal Oven
    73: ("property", "scribal"),  # The Ownerless Prayer Book
    74: ("scribal", "wages"),  # The Scribe's Incorrect Divine Name
    75: ("festivals", "neighbours"),  # The Festival Charity Meal
    76: ("fasts", "prayer"),  # The Conflicting Fast-Day Customs
    77: ("cherem", "procedure"),  # The Rav Who Issued a Private Ban
    78: ("charity", "oaths"),  # The Widow's Public Charity Pledge
    79: ("witnesses", None),  # The Witness Who Changed His Story
    80: ("procedure", "witnesses"),  # The Judge's Brother-in-Law
    81: ("witnesses", "loans"),  # The Missing Witness Across the Border
    82: ("procedure", "witnesses"),  # The Confession Extracted in Fear
    83: ("oaths", "loans"),  # The False Oath Allegation
    84: ("witnesses", "trade"),  # The Missing Court Seal
    85: ("witnesses", None),  # The Shopkeeper's Son as Witness
    86: ("witnesses", "trade"),  # The Witness Who Cannot Hear
    87: ("procedure", None),  # The Unavailable Defendant
    88: ("procedure", None),  # The Unqualified Third Judge
    89: ("witnesses", "loans"),  # The Written Confession
    90: ("oaths", "trade"),  # The Oath to Settle Accounts
    91: ("procedure", None),  # The Two Courts' Opposing Rulings
    92: ("witnesses", "inheritance"),  # The Unopened Letter
    93: ("witnesses", None),  # The Witness Who Benefited
    94: ("procedure", "loans"),  # The Poor Litigant's Hearing
    95: ("procedure", "offices"),  # The Communal Officer on Trial
    96: ("oaths", None),  # The Oath in an Unfamiliar Language
    97: ("procedure", None),  # The Judge Who Heard One Side
    98: ("procedure", None),  # The Disputed Court Fee
    99: ("captives", None),  # The Captives from a Border Raid
    100: ("kingdom", "procedure"),  # The Merchant Before the Qadi
    101: ("kingdom", "loans"),  # The Christian Lord's Debt Claim
    102: ("converts", "marriage"),  # The Converted Husband's Property
    103: ("loans", None),  # The Refugee's Unfinished Loan
    104: ("captives", None),  # The Prisoner's Uncertain Release
    105: ("sorcery", "witnesses"),  # The Accusation of Sorcery
    106: ("maintenance", "captives"),  # The Child Returned from Captivity
    107: ("marriage", "witnesses"),  # The Refugees' Wedding Contracts
    108: ("trade", "kingdom"),  # The Sold Property After an Expulsion
    109: ("converts", "witnesses"),  # The Woman Converted Under Duress
    110: ("captives", "charity"),  # The Unredeemed Captive
    111: ("taxes", "kingdom"),  # The Widow Against the Tax Farmer
    112: ("damages", None),  # The Wounded Traveler
    113: ("kingdom", "procedure"),  # The Christian Court's Property Judgment
    114: ("converts", "marriage"),  # The Disputed Convert's Betrothal
    115: ("tithes", "kashrut"),  # The Priest's Portion
    116: ("impurity", "neighbours"),  # The Funeral Under the Priest's Window
    117: ("lineage", "marriage"),  # The Priest's Bride
}

TOPIC_ORDERS = {t[0]: t[3] for t in TOPICS}
TOPIC_NAMES = {t[0]: t[1] for t in TOPICS}
ALL = [t[0] for t in TOPICS]
WITH_ORDER = [t for t in ALL if TOPIC_ORDERS[t]]


def topics_of_orders(orders):
    return [t for t in ALL if set(TOPIC_ORDERS[t]) & set(orders)]


def work_topics(f, w):
    """The topics a catalog work covers. A Talmud volume: its order's. The Mishnah and the
    Tosefta: every topic with an order. A commentary with `topics_from_orders`: those orders'.
    Otherwise the catalog's `topics`, whose first entry may be "all" or "ordered" (every topic
    the Talmud treats), followed by "-topic" and "+topic"."""
    if w.get("corpus") in ("bavli", "yerushalmi"):
        return topics_of_orders([f.rsplit("_", 1)[1]])
    if f in ("work_mishnah", "work_tosefta"):
        return list(WITH_ORDER)
    base = topics_of_orders(w.get("topics_from_orders", ()))
    for entry in w.get("topics", ()):
        if entry in ("all", "ordered"):
            base = list(ALL if entry == "all" else WITH_ORDER)
        elif entry[0] == "-":
            assert entry[1:] in TOPIC_ORDERS, (f, entry)
            base = [t for t in base if t != entry[1:]]
        else:
            t = entry.lstrip("+")
            assert t in TOPIC_ORDERS, (f, entry)
            base.append(t)
    return [t for t in ALL if t in base]


def work_orders(f, w):
    """The orders a work touches, through its topics."""
    ts = work_topics(f, w)
    if w.get("corpus") in ("bavli", "yerushalmi"):
        return [f.rsplit("_", 1)[1]]
    if w.get("topics_from_orders"):
        return list(w["topics_from_orders"])
    return [s for s in SEDARIM if any(s in TOPIC_ORDERS[t] for t in ts)]


# 2026-12-22 (Daniel): a book on nearly every matter counts for less a depth at court
# (kehillah_din_cite_*_per_depth_broad). No book covers between 20 and 28 topics.
BROAD_TOPICS = 29


def is_broad(f, w):
    return not w.get("authored") and len(work_topics(f, w)) >= BROAD_TOPICS


def topic_link(t):
    return f"#tooltip:kehillah_din_topic_tt_{t} #L $kehillah_din_topic_{t}$#!#!"


def _names(ts):
    links = [topic_link(t) for t in ts]
    return links[0] if len(links) == 1 else ", ".join(links[:-1]) + " and " + links[-1]


def court_line(f, w):
    """One line for the book card: what a judge may cite it on. Empty for a book no court cites."""
    ts = work_topics(f, w)
    if not ts:
        return ""
    cited = "$kehillah_din_broad$: cited" if is_broad(f, w) else "Cited"
    if len(ts) == len(ALL):
        return f"{cited} at court in every kind of case"
    for base, words in ((ALL, "every kind of case"), (WITH_ORDER, "every matter the Talmud treats")):
        missing = [t for t in base if t not in ts]
        extra = [t for t in ts if t not in base]
        if len(missing) <= 4 and len(ts) > 12:
            text = f"{cited} at court on {words}"
            if missing:
                text += f" but {_names(missing)}"
            if extra:
                text += f", and on {_names(extra)}"
            return text
    return f"{cited} at court on {_names(ts)}"


def topic_loc():
    out = ["l_english:", " # GENERATED by scripts/kehillah_library_catalog.py from scripts/kehillah_din_topics.py."]
    out += [f' kehillah_din_domain_{k}:0 "{v}"' for k, v in DOMAINS.items()]
    out += [' kehillah_din_broad_word:0 "Broad"',
            ' kehillah_din_broad:0 "#tooltip:kehillah_din_broad_tt #L Broad#!#!"',
            ' kehillah_din_broad_lower:0 "#tooltip:kehillah_din_broad_tt #L broad#!#!"',
            ' kehillah_din_broad_tt:0 "#T Broad#!\\nCovers nearly every matter that comes before a court. Each depth of study in it counts for less there than in a book on fewer matters."']
    for k, name, dom, orders, where in TOPICS:
        out.append(f' kehillah_din_topic_{k}:0 "{name}"')
        home = (f"The Talmud treats it in #V {where}#!." if orders else
                "No part of the Talmud treats it at length. The great codes, the responsa and books of law written since do.")
        out.append(f' kehillah_din_topic_tt_{k}:0 "#T {name}#!\\n#weak $kehillah_din_domain_{dom}$#!\\n\\n{TOPIC_COVERS[k]}\\n\\n{home}"')
        out.append(f' kehillah_din_topic_name_{k}:0 "{topic_link(k)}"')
    return out
