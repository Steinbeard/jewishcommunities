"""The doc's Bet Din cases 47, 66, 69, 74, 100 and 114, as the game runs them (2026-12-22, the ruling rework,
phase 6, with casting). Fields as in kehillah_din_ruling_cases_data.py, plus cast, extras, draw and desc variants.
Casting and consequences not in the toolkit or kehillah_din_outcome_effects.txt are in
common/scripted_effects/kehillah_din_ruling_cases_extra_c_effects.txt and
common/scripted_triggers/kehillah_din_casting_extra_c_triggers.txt.

What the casting guarantees, and so what the text may say:
  47  Reuven: the Gabbai of the Synagogue, else a householder, else new (the text calls him the gabbai only
      when he holds the post). Shimon: the Shammash, else anyone (named so only when he holds it). The
      carter: a real gentile man of the host's faith in the county, else a new one; named.
  66  Reuven: the Vintner, else a merchant, else new (called the vintner only when he holds the post).
      Shimon: of another household.
  69  Reuven: always a new man, a cantor who has just arrived. (The doc's "your Chazzan, if appointed within
      the last year" cannot be read: the game keeps no date of appointment.) Shimon: a merchant, else a new
      man. The other town: a real Kehillah of this faith in the region, named; else the case is not drawn.
  74  Reuven: the Sofer, else a new man who stands for the scribe. Shimon: the Gabbai of the Synagogue (named
      so), else anyone.
  100 Reuven and Shimon: of different households, neither playable (the docket never casts a playable
      character). The lord: the holder of the community's county, else its liege, named; else not drawn.
  114 Reuven: a new man of another culture, the convert. Dinah: an unmarried woman of a household (real or
      new), kept as scope:kbd_bride. Shimon: her brother or uncle, else an elder man of her household, else a
      new man of her household: always her kinsman, and a man.
"""

A = "[kbd_litigant_a.GetFirstName]"
B = "[kbd_litigant_b.GetFirstName]"
A_HE = "[kbd_litigant_a.GetSheHe]"
A_HE_U = "[kbd_litigant_a.GetSheHe|U]"
A_HIM = "[kbd_litigant_a.GetHerHim]"
A_HIS = "[kbd_litigant_a.GetHerHis]"
CARTER = "[kbd_carter.GetFirstName]"
TOWN = "[kbd_othertown.GetDomicile.GetLocation.GetBaronyNameExplicitlyNoTooltip]"
LORD = "[kbd_lord.GetTitledFirstName]"
DINAH = "[kbd_bride.GetFirstName]"

A_GABBAI = "scope:kbd_litigant_a = { has_court_position = kehillah_office_synagogue_gabbai_position }"
B_SHAMMASH = "scope:kbd_litigant_b = { has_court_position = kehillah_office_shammash_position }"
A_VINTNER = "scope:kbd_litigant_a = { has_court_position = kehillah_business_winery_position }"
B_GABBAI = "scope:kbd_litigant_b = { has_court_position = kehillah_office_synagogue_gabbai_position }"
B_BROTHER = "scope:kbd_litigant_b = { is_sibling_of = scope:kbd_bride }"
B_UNCLE = "scope:kbd_litigant_b = { is_uncle_or_aunt_of = scope:kbd_bride }"


def desc47(a_seller, b_says):
    return ("At Passover the community moved into its new synagogue. Last week " + a_seller + " sold the old building "
            "to " + CARTER + ", a gentile carter, who means to stable his horses in it, and the money is already in "
            "the new building’s fund. " + b_says + " that nobody asked the community, and that a house where the "
            "Torah was read cannot hold horses. " + CARTER + " has paid, and holds the key.\n\n"
            "The court must decide whether the sale stands.")


A47_POST = A + ", the gabbai,"
A47_ELSE = A + ", who keeps the synagogue’s accounts,"
B47_POST = B + ", the shammash, says"
B47_ELSE = B + " says"


def desc66(a_who):
    return (a_who + " brought forty jars of wine up the river for the festival. " + B + " watched a gentile porter "
            "at the dock pull the stoppers from some of the jars and smell the wine, and says that wine handled so "
            "is forbidden. " + A + " says that the porter only tested the seals. Nobody marked which jars he "
            "touched. The festival begins in three days, and there is no other wine in town.\n\n"
            "The court must decide whether the wine may be drunk.")


def desc74(b_who):
    return (A + ", the community’s scribe, spent a year writing a new [kehillah_sefer_torah|E], and was paid half in advance. "
            "At its first reading, the reader found the Name of God misspelled in the third column. A wrong letter "
            "anywhere else can be scraped away and written again. The Name may never be erased. " + b_who + ", who "
            "keeps the fund that paid for the scroll, wants the money back. " + A + " offers to write the sheet "
            "again, but asks to be paid for it.\n\n"
            "The court must decide who pays for the spoiled sheet.")


def desc114(kin):
    return (A + " became a Jew two years ago in another town, and has lived here as one ever since. Now he is "
            "betrothed to " + DINAH + ". " + B + ", her " + kin + ", says that " + A + " knew " + DINAH + " before "
            "he converted, and did it only to marry her. A convert must also be received by three judges, and "
            + A + " has no letter to prove that he was.\n\n"
            "The court must decide whether " + A + " may marry as a Jew.")


CASES = [
    dict(
        n=47, file="events/kehillah_bet_din_synagogue_sale_events.txt", base="047",
        title="The Old Synagogue Sold",
        cast=["kehillah_din_cast_post_effect = { ROLE = a OTHER = b POSITION = kehillah_office_synagogue_gabbai_position }",
              "if = { limit = { NOT = { exists = scope:kbd_cast_pick } } kehillah_din_cast_match_or_create_effect = { ROLE = a OTHER = b TRIGGER = kehillah_din_cast_c_householder_trigger FEMALE = 0 } }",
              "kehillah_din_cast_post_effect = { ROLE = b OTHER = a POSITION = kehillah_office_shammash_position }",
              "kehillah_din_case47_cast_carter_effect = yes"],
        extras=["carter"],
        desc=[(A_GABBAI + " " + B_SHAMMASH, desc47(A47_POST, B47_POST)),
              (A_GABBAI, desc47(A47_POST, B47_ELSE)),
              (B_SHAMMASH, desc47(A47_ELSE, B47_POST)),
              (None, desc47(A47_ELSE, B47_ELSE))],
        answers=[
            dict(line="“It was not sold before the town. The sale is void.”",
                 flavor=CARTER + " gets his money back, and the old house stands empty.",
                 # way: the plain rule: it is sold before the town, or not at all
                 skill="learning", way="law", topic="synagogue", plus=["zealous", "just"], minus=["greedy"],
                 outcome="The sale is void, and " + A + " is shamed before the town. " + CARTER + " gets his money back, and the old house stands empty.",
                 gain=["kehillah_din_gain_piety_effect = { SIZE = minor }",
                       "kehillah_din_gain_opinion_effect = { WHO = scope:kbd_litigant_b }"],
                 cost=["kehillah_din_case47_carter_cost_effect = yes",
                       "kehillah_din_cost_shame_effect = { WHO = scope:kbd_litigant_a }"]),
            dict(line="“The sale stands. The money pays for the new synagogue.”",
                 flavor="Next week the horses move in.",
                 skill="stewardship", way="law", topic="synagogue", plus=["greedy", "cynical"], minus=["zealous"],
                 outcome="The sale stands, and the money pays for the new synagogue. The next week " + CARTER + "’s horses move into the old one, and " + B + " tells everyone that it is a disgrace.",
                 gain=["kehillah_din_gain_earnings_effect = { SIZE = minor }"],
                 cost=["kehillah_din_cost_group_effect = { TEXT = c47_community LIMIT = kehillah_din_group_all_trigger }",
                       "kehillah_din_cost_opinion_effect = { WHO = scope:kbd_litigant_b }"]),
            dict(line="“Buy it back from him, and sell it for a storehouse.”",
                 flavor=CARTER + " is paid a little for his trouble, and a cloth merchant takes the building.",
                 # synagogue: what a synagogue may be sold for (Megillah 27b), not which officer sold it
                 # way: buys it back and sells it again; against its passage, which only says to whom it may not be sold
                 skill="diplomacy", way="arrangement", topic="synagogue", plus=["generous", "gregarious"], minus=["greedy"],
                 outcome="The court buys the old synagogue back from " + CARTER + ", and pays him a little for his trouble. A cloth merchant takes it for a storehouse.",
                 gain=["kehillah_din_gain_opinion_effect = { WHO = scope:kbd_litigant_b }",
                       "kehillah_din_case47_carter_gain_effect = yes"],
                 cost=["kehillah_din_cost_gold_effect = { SIZE = minor }"]),
        ],
        loc={
            "kehillah_din_group_c47_community_gain_tt": "The community is satisfied",
            "kehillah_din_group_c47_community_cost_tt": "The community resents the stable",
        },
    ),
    dict(
        n=66, file="events/kehillah_bet_din_holiday_wine_events.txt", base="066",
        title="The Festival Wine at the Dock",
        cast=["kehillah_din_cast_post_effect = { ROLE = a OTHER = b POSITION = kehillah_business_winery_position }",
              "if = { limit = { NOT = { exists = scope:kbd_cast_pick } } kehillah_din_cast_match_or_create_effect = { ROLE = a OTHER = b TRIGGER = kehillah_din_cast_merchant_trigger FEMALE = 0 } }",
              "if = { limit = { kehillah_din_cast_c_parties_one_household_trigger = yes } kehillah_din_cast_match_or_create_effect = { ROLE = b OTHER = a TRIGGER = kehillah_din_cast_c_not_a_household_trigger FEMALE = 50 } }"],
        desc=[(A_VINTNER, desc66(A + ", the community’s vintner,")),
              (None, desc66(A))],
        answers=[
            dict(line="“Every jar is poured out.”",
                 flavor="The wine runs into the river, and the festival blessings are said over bread.",
                 skill="learning", way="law", topic="gentile_wine", plus=["zealous", "just"], minus=["greedy"],
                 outcome="Every jar is poured into the river, and " + A + " bears the whole loss. The festival blessings are said over bread.",
                 gain=["kehillah_din_gain_piety_effect = { SIZE = minor }",
                       "kehillah_din_gain_opinion_effect = { WHO = scope:kbd_litigant_b }"],
                 cost=["kehillah_din_cost_household_effect = { WHO = scope:kbd_litigant_a }",
                       "kehillah_din_cost_opinion_effect = { WHO = scope:kbd_litigant_a }"]),
            dict(line="“Sell it to the gentiles, and buy wine with the money.”",
                 flavor="The jars go to the market, and the price buys a small cask from a Jewish vintner downriver.",
                 # festivals: the wine is given up; what matters is wine for the festival
                 # way: a sale and a purchase
                 skill="stewardship", way="arrangement", topic="festivals", plus=["greedy", "cynical"], minus=["zealous"],
                 outcome="The jars are sold in the market, and the price buys a small cask from a Jewish vintner downriver. " + A + " keeps "
                         + A_HIS + " money, but some say that the court sold forbidden wine.",
                 gain=["kehillah_din_gain_earnings_effect = { SIZE = minor }"],
                 cost=["kehillah_din_cost_piety_effect = { SIZE = minor }"]),
            dict(line="“Whatever jar still has its seal whole is drunk. The rest are sold.”",
                 flavor="Each jar is turned in the light, one by one.",
                 # way: reasons that a whole seal proves the jar
                 skill="diplomacy", way="reading", topic="gentile_wine", plus=["trusting", "content"], minus=["paranoid"],
                 outcome="Each jar is turned in the light, one by one. The sealed jars are drunk at the festival and the rest are sold. " + B + " will not touch a cup of it.",
                 gain=["kehillah_din_gain_prestige_effect = { SIZE = minor }",
                       "kehillah_din_gain_opinion_effect = { WHO = scope:kbd_litigant_a }"],
                 cost=["kehillah_din_cost_opinion_effect = { WHO = scope:kbd_litigant_b }"]),
        ],
    ),
    dict(
        n=69, file="events/kehillah_bet_din_cantor_prior_ban_events.txt", base="069",
        title="The Cantor’s Old Ban",
        cast=["kehillah_din_cast_create_effect = { ROLE = a OTHER = b FEMALE = 0 AGE_MIN = 25 AGE_MAX = 45 }",
              "kehillah_din_cast_match_or_create_effect = { ROLE = b OTHER = a TRIGGER = kehillah_din_cast_merchant_trigger FEMALE = 0 }",
              "kehillah_din_case69_cast_other_town_effect = yes"],
        extras=["othertown"],
        draw=["kehillah_din_case69_has_other_town_trigger = yes"],
        desc=("The community has hired " + A + ", a cantor who has just arrived, to lead the prayers at the coming "
              "festival. " + B + ", just back from trading in " + TOWN + ", says that the court there banned " + A
              + " three years ago, and never released him. " + A + " says that the ban came from a quarrel over his "
              "wages, and that nobody in " + TOWN + " has spoken of it since. The festival begins in a week.\n\n"
              "The court must decide whether " + A + " may lead the prayers."),
        answers=[
            dict(line="“A ban there is a ban here. He does not lead us until they release him.”",
                 flavor="Another man leads, and " + A + " sits apart.",
                 skill="learning", way="law", topic="cherem", plus=["just", "stubborn"], minus=["forgiving"],
                 outcome=A + " may not lead the prayers until the court in " + TOWN + " releases him. A lesser cantor leads the festival, and "
                         + A + " sits apart.",
                 gain=["kehillah_din_gain_pillar_effect = { PILLAR = stability SIZE = minor }",
                       "kehillah_din_case69_other_court_gain_effect = yes"],
                 cost=["kehillah_din_cost_prestige_effect = { SIZE = minor }",
                       "kehillah_din_cost_opinion_effect = { WHO = scope:kbd_litigant_a }"]),
            dict(line="“A ban lasts thirty days, and theirs was never renewed. He leads.”",
                 flavor=A + " leads the festival prayers.",
                 skill="diplomacy", way="law", topic="cherem", plus=["forgiving", "trusting"], minus=["vengeful"],
                 outcome=A + " leads the festival prayers, and " + TOWN + " hears that this court took no notice of its ban.",
                 gain=["kehillah_din_gain_opinion_effect = { WHO = scope:kbd_litigant_a }",
                       "kehillah_din_gain_prestige_effect = { SIZE = minor }"],
                 cost=["kehillah_din_case69_other_court_cost_effect = yes"]),
            dict(line="“He leads, and we write to them for his release.”",
                 flavor="A messenger leaves the same day, with a letter and a gift.",
                 # prayer: whether he may lead, while the ban is written about
                 # way: a letter and a gift
                 skill="stewardship", way="arrangement", topic="prayer", plus=["patient", "generous"], minus=["greedy"],
                 outcome=A + " leads the festival prayers, and a messenger carries the court’s letter and a gift to " + TOWN + ".",
                 gain=["kehillah_din_case69_both_courts_gain_effect = yes"],
                 cost=["kehillah_din_cost_gold_effect = { SIZE = minor }"]),
        ],
    ),
    dict(
        n=74, file="events/kehillah_bet_din_scribes_name_events.txt", base="074",
        title="The Scribe’s Mistake in the Name",
        cast=["kehillah_din_cast_post_or_create_effect = { ROLE = a OTHER = b POSITION = sofer_kehillah_position FEMALE = 0 }",
              "kehillah_din_cast_post_effect = { ROLE = b OTHER = a POSITION = kehillah_office_synagogue_gabbai_position }"],
        desc=[(B_GABBAI, desc74(B + ", the gabbai")),
              (None, desc74(B))],
        answers=[
            dict(line="“" + A_HE_U + " spoiled it, so " + A_HE + " replaces it, at " + A_HIS + " own cost.”",
                 flavor=A + " writes the sheet again, unpaid, and the spoiled one is buried.",
                 # wages: a craftsman who spoils the work pays for it (Bava Kamma 98b)
                 # way: the plain rule for a craftsman who spoils his work
                 skill="learning", way="law", topic="wages", plus=["just", "diligent"], minus=["compassionate"],
                 outcome=A + " works a month for nothing to write the sheet again, and the spoiled one is buried. The scroll is right.",
                 gain=["kehillah_din_gain_prestige_effect = { SIZE = minor }"],
                 cost=["kehillah_din_cost_opinion_effect = { WHO = scope:kbd_litigant_a }",
                       "kehillah_din_cost_household_effect = { WHO = scope:kbd_litigant_a }"]),
            dict(line="“The sheet is written again, and the fund pays for the parchment.”",
                 flavor=A + " starts work the next morning.",
                 # scribal: how a sheet with a spoiled Name is made good
                 # way: a payment from the fund
                 skill="diplomacy", way="arrangement", topic="scribal", plus=["forgiving", "generous"], minus=["greedy"],
                 outcome="The fund pays for new parchment, and " + A + " starts work the next morning. The scroll is soon finished.",
                 gain=["kehillah_din_gain_opinion_effect = { WHO = scope:kbd_litigant_a }"],
                 cost=["kehillah_din_cost_gold_effect = { SIZE = minor }"]),
            dict(line="“" + A_HE_U + " returns what " + A_HE + " was paid. Another scribe will finish it.”",
                 flavor=A + " counts out the coins before the court.",
                 # way: the money back, and another scribe
                 skill="stewardship", way="arrangement", topic="wages", plus=["greedy", "impatient"], minus=["forgiving"],
                 outcome=A + " counts out the coins before the court, and the fund has its gold back. " + A + " is no longer the community’s scribe, and the scroll waits for a new one.",
                 gain=["kehillah_din_gain_gold_effect = { SIZE = minor }"],
                 cost=["kehillah_din_cost_shame_effect = { WHO = scope:kbd_litigant_a }",
                       "kehillah_din_case74_lose_post_effect = yes",
                       "kehillah_din_cost_prestige_effect = { SIZE = minor }"]),
        ],
    ),
    dict(
        n=100, file="events/kehillah_bet_din_merchant_qadi_events.txt", base="0100",
        title="Before the Lord’s Court",
        cast=["if = { limit = { kehillah_din_cast_c_parties_one_household_trigger = yes } kehillah_din_cast_match_or_create_effect = { ROLE = b OTHER = a TRIGGER = kehillah_din_cast_c_not_a_household_trigger FEMALE = 50 } }",
              "kehillah_din_cast_extra_lord_effect = { NAME = lord }"],
        extras=["lord"],
        draw=["kehillah_din_case100_has_lord_trigger = yes"],
        desc=(A + " lent " + B + " money, and " + B + " did not repay it. Twice " + A + " summoned " + B + " before "
              "this court, and twice " + B + " did not come. Then " + A + " went to the lord’s court, and " + LORD
              + " gave " + A_HIM + " " + B + "’s cart and horses, and fined " + B + " besides. Now " + B + " stands "
              "here, and asks the court to punish " + A + " for going to the gentiles.\n\n"
              "The court must decide what " + A + " owes for it."),
        answers=[
            dict(line="“Going to the gentiles’ court is forbidden. " + A_HE_U + " gives back what it took.”",
                 flavor="The cart and horses go back to " + B + ", and the debt stays unpaid.",
                 skill="learning", way="law", topic="kingdom", plus=["zealous", "brave"], minus=["craven"],
                 outcome="The cart and horses go back to " + B + ", and the debt stays unpaid. This court’s authority stands, but " + LORD + " is angry that [kbd_lord.GetHerHis] judgment was undone.",
                 gain=["kehillah_din_gain_prestige_effect = { SIZE = minor }",
                       "kehillah_din_gain_pillar_effect = { PILLAR = stability SIZE = minor }"],
                 cost=["kehillah_din_case100_goods_back_effect = yes",
                       "kehillah_din_cost_opinion_effect = { WHO = scope:kbd_litigant_a }",
                       "kehillah_din_case100_lord_cost_effect = yes"]),
            dict(line="“" + B + " refused this court twice. " + A + " keeps what the lord gave " + A_HIM + ".”",
                 flavor=A + " keeps the cart and horses.",
                 # procedure: a man who will not answer a summons
                 skill="stewardship", way="law", topic="procedure", plus=["just", "impatient"], minus=["forgiving"],
                 outcome=A + " keeps the cart and horses that " + LORD + " gave " + A_HIM + ", and the town learns that debts here are paid.",
                 gain=["kehillah_din_gain_opinion_effect = { WHO = scope:kbd_litigant_a }",
                       "kehillah_din_gain_earnings_effect = { SIZE = minor }"],
                 cost=["kehillah_din_cost_opinion_effect = { WHO = scope:kbd_litigant_b }",
                       "kehillah_din_cost_strict_effect = yes"]),
            dict(line="“" + A + " keeps what " + A_HE + " was owed. The rest goes back.”",
                 flavor="The cart is sold, and " + B + " gets the rest of the price.",
                 # loans: he keeps his debt and no more
                 # way: a settlement: he keeps the debt and returns the rest
                 skill="diplomacy", way="arrangement", topic="loans", plus=["forgiving", "calm"], minus=["wrathful"],
                 outcome="The cart is sold. " + A + " takes what " + A_HE + " was owed, and " + B + " gets the rest of the price.",
                 gain=["kehillah_din_gain_pillar_effect = { PILLAR = stability SIZE = minor }"],
                 cost=["kehillah_din_case100_price_rest_effect = yes",
                       "kehillah_din_cost_opinion_small_effect = { WHO = scope:kbd_litigant_a }",
                       "kehillah_din_cost_opinion_small_effect = { WHO = scope:kbd_litigant_b }"]),
        ],
    ),
    dict(
        n=114, file="events/kehillah_bet_din_convert_betrothal_events.txt", base="0114",
        title="The Convert’s Betrothal",
        cast=["kehillah_din_case114_cast_bride_effect = yes",
              "kehillah_din_case114_cast_convert_effect = yes",
              "kehillah_din_case114_cast_kinsman_effect = yes"],
        extras=["bride"],
        desc=[(B_BROTHER, desc114("brother")),
              (B_UNCLE, desc114("uncle")),
              (None, desc114("kinsman"))],
        answers=[
            dict(line="“He has lived as a Jew for two years. He is one. Let them marry.”",
                 flavor="The wedding goes ahead.",
                 # way: reads two years of living as a Jew as proof
                 skill="diplomacy", way="reading", topic="converts", plus=["trusting", "compassionate"], minus=["paranoid"],
                 outcome="The court holds that " + A + " is a Jew, and " + A + " and " + DINAH + " marry at once. " + B + " does not come to the wedding.",
                 gain=["kehillah_din_gain_prestige_effect = { SIZE = minor }",
                       "kehillah_din_gain_opinion_effect = { WHO = scope:kbd_litigant_a }",
                       "kehillah_din_case114_marry_effect = yes"],
                 cost=["kehillah_din_cost_opinion_effect = { WHO = scope:kbd_litigant_b }"]),
            dict(line="“Without three judges, nothing was done. Let him immerse again, before us.”",
                 flavor=A + " goes to the mikvah before this court, and marries after.",
                 skill="stewardship", way="law", topic="converts", plus=["patient", "diligent"], minus=["trusting"],
                 outcome=A + " immerses again before this court, and marries " + DINAH + " with no doubt left. Everyone saw that "
                         + A + "’s word was not enough.",
                 gain=["kehillah_din_gain_pillar_effect = { PILLAR = stability SIZE = minor }",
                       "kehillah_din_case114_marry_effect = yes"],
                 cost=["kehillah_din_cost_shame_effect = { WHO = scope:kbd_litigant_a }"]),
            dict(line="“He came for her sake. The betrothal is undone.”",
                 flavor=A + " may stay in the community, but not as " + DINAH + "’s husband.",
                 # marriage: the betrothal is what is undone
                 skill="learning", way="law", topic="marriage", plus=["zealous", "stubborn"], minus=["compassionate"],
                 outcome="The betrothal is undone. " + A + " may stay in the community, but not as " + DINAH + "’s husband, and both of them blame the court.",
                 gain=["kehillah_din_gain_strict_effect = yes",
                       "kehillah_din_gain_opinion_effect = { WHO = scope:kbd_litigant_b }"],
                 cost=["kehillah_din_case114_betrothal_ends_effect = yes",
                       "kehillah_din_cost_opinion_effect = { WHO = scope:kbd_litigant_a }",
                       "kehillah_din_cost_opinion_effect = { WHO = scope:kbd_bride }"]),
        ],
    ),
]
