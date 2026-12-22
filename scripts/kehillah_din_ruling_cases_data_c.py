"""The doc's Bet Din cases 47, 66, 69, 74, 100 and 114, as the game runs them (2026-12-22, the ruling rework,
phase 6). Fields as in kehillah_din_ruling_cases_data.py. Effects not in kehillah_din_outcome_effects.txt are in
common/scripted_effects/kehillah_din_ruling_cases_extra_c_effects.txt.

The docket casts any adult of either sex as a party, so the parties' pronouns come from the game
(GetSheHe and the like), and nobody's post, kin or past is asserted. Case 114's convert and bride are
not parties: the doc's Reuven and Dinah are spoken for by scope:kbd_litigant_a.
"""

A = "[kbd_litigant_a.GetFirstName]"
B = "[kbd_litigant_b.GetFirstName]"
A_HE = "[kbd_litigant_a.GetSheHe]"
A_HE_U = "[kbd_litigant_a.GetSheHe|U]"
A_HIM = "[kbd_litigant_a.GetHerHim]"
A_HIS = "[kbd_litigant_a.GetHerHis]"

CASES = [
    dict(
        n=47, file="events/kehillah_bet_din_synagogue_sale_events.txt", base="047",
        title="The Old Synagogue Sold",
        desc=("At Passover the community moved into its new synagogue. Last week " + A + ", who keeps the "
              "synagogue’s accounts, sold the old building to a gentile carter, who means to stable his horses in "
              "it, and the money is already in the new building’s fund. " + B + " says that nobody asked the "
              "community, and that a house where the Torah was read cannot hold horses. The carter has paid, and "
              "holds the key.\n\n"
              "The court must decide whether the sale stands."),
        answers=[
            dict(line="“It was not sold before the town. The sale is void.”",
                 flavor="The carter gets his money back, and the old house stands empty.",
                 skill="learning", plus=["zealous", "just"], minus=["greedy"],
                 outcome="The sale is void, and " + A + " is shamed before the town. The carter gets his money back, and the old house stands empty.",
                 gain=["kehillah_din_gain_piety_effect = { SIZE = minor }",
                       "kehillah_din_gain_opinion_effect = { WHO = scope:kbd_litigant_b }"],
                 cost=["kehillah_din_case47_carter_cost_effect = yes",
                       "kehillah_din_cost_shame_effect = { WHO = scope:kbd_litigant_a }"]),
            dict(line="“The sale stands. The money builds the new house.”",
                 flavor="Next week the horses move in.",
                 skill="stewardship", plus=["greedy", "cynical"], minus=["zealous"],
                 outcome="The sale stands, and the money pays for the new synagogue. The next week the carter’s horses move into the old one, and " + B + " does not forgive it.",
                 gain=["kehillah_din_gain_pillar_effect = { PILLAR = prosperity SIZE = minor }"],
                 cost=["kehillah_din_cost_group_effect = { TEXT = c47_community LIMIT = kehillah_din_group_all_trigger }",
                       "kehillah_din_cost_opinion_effect = { WHO = scope:kbd_litigant_b }"]),
            dict(line="“Buy it back from him, and sell it for a storehouse.”",
                 flavor="The carter is paid a little for his trouble, and a cloth merchant takes the building.",
                 skill="diplomacy", plus=["generous", "gregarious"], minus=["greedy"],
                 outcome="The court buys the old synagogue back from the carter, and pays him a little for his trouble. A cloth merchant takes it for a storehouse.",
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
        desc=(A + " brought forty jars of wine up the river for the festival. " + B + " watched a gentile porter at "
              "the dock pull the stoppers from some of the jars and smell the wine, and says that wine handled so is "
              "forbidden. " + A + " says that the porter only tested the seals. Nobody marked which jars he touched. "
              "The festival begins in three days, and there is no other wine in town.\n\n"
              "The court must decide whether the wine may be drunk."),
        answers=[
            dict(line="“Every jar is poured out.”",
                 flavor="The wine runs into the river, and the festival blessings are said over bread.",
                 skill="learning", plus=["zealous", "just"], minus=["greedy"],
                 outcome="Every jar is poured into the river, and " + A + " bears the whole loss. The festival blessings are said over bread.",
                 gain=["kehillah_din_gain_piety_effect = { SIZE = minor }",
                       "kehillah_din_gain_opinion_effect = { WHO = scope:kbd_litigant_b }"],
                 cost=["kehillah_din_cost_household_effect = { WHO = scope:kbd_litigant_a }",
                       "kehillah_din_cost_opinion_effect = { WHO = scope:kbd_litigant_a }"]),
            dict(line="“Sell it to the gentiles, and buy wine with the money.”",
                 flavor="The jars go to the market, and the price buys a small cask from a Jewish vintner downriver.",
                 skill="stewardship", plus=["greedy", "cynical"], minus=["zealous"],
                 outcome="The jars are sold in the market, and the price buys a small cask from a Jewish vintner downriver. " + A + " keeps "
                         + A_HIS + " money, but some say that the court sold forbidden wine.",
                 gain=["kehillah_din_gain_pillar_effect = { PILLAR = prosperity SIZE = minor }"],
                 cost=["kehillah_din_cost_piety_effect = { SIZE = minor }"]),
            dict(line="“Whatever jar still has its seal whole is drunk. The rest are sold.”",
                 flavor="Each jar is turned in the light, one by one.",
                 skill="diplomacy", plus=["trusting", "content"], minus=["paranoid"],
                 outcome="Each jar is turned in the light, one by one. The sealed jars are drunk at the festival and the rest are sold, and " + B + " does not forgive it.",
                 gain=["kehillah_din_gain_pillar_effect = { PILLAR = greatness SIZE = minor }",
                       "kehillah_din_gain_opinion_effect = { WHO = scope:kbd_litigant_a }"],
                 cost=["kehillah_din_cost_opinion_effect = { WHO = scope:kbd_litigant_b }"]),
        ],
    ),
    dict(
        n=69, file="events/kehillah_bet_din_cantor_prior_ban_events.txt", base="069",
        title="The Cantor’s Old Ban",
        desc=("The community has hired " + A + " to lead the prayers at the coming festival. " + B + ", just back "
              "from trading in another town, says that its court banned " + A + " three years ago, and never lifted "
              "the ban. " + A + " says that the ban came from a quarrel over wages, and that nobody there has spoken "
              "of it since. The festival begins in a week.\n\n"
              "The court must decide whether " + A + " may lead the prayers."),
        answers=[
            dict(line="“A ban there is a ban here. " + A_HE_U + " does not lead us until they release " + A_HIM + ".”",
                 flavor="Another man leads, and " + A + " sits apart.",
                 skill="learning", plus=["just", "stubborn"], minus=["forgiving"],
                 outcome=A + " may not lead the prayers until the other town’s court releases " + A_HIM + ". A lesser cantor leads the festival, and "
                         + A + " sits apart.",
                 gain=["kehillah_din_gain_pillar_effect = { PILLAR = stability SIZE = minor }",
                       "kehillah_din_case69_other_court_gain_effect = yes"],
                 cost=["kehillah_din_cost_pillar_effect = { PILLAR = greatness SIZE = minor }",
                       "kehillah_din_cost_opinion_effect = { WHO = scope:kbd_litigant_a }"]),
            dict(line="“A ban lasts thirty days, and theirs was never renewed. " + A_HE_U + " leads.”",
                 flavor=A + " leads the festival prayers.",
                 skill="diplomacy", plus=["forgiving", "trusting"], minus=["vengeful"],
                 outcome=A + " leads the festival prayers, and the other town hears that this court took no notice of its ban.",
                 gain=["kehillah_din_gain_opinion_effect = { WHO = scope:kbd_litigant_a }",
                       "kehillah_din_gain_pillar_effect = { PILLAR = greatness SIZE = minor }"],
                 cost=["kehillah_din_case69_other_court_cost_effect = yes"]),
            dict(line="“" + A_HE_U + " leads, and we write to them for " + A_HIS + " release.”",
                 flavor="A messenger leaves before the court rises, with a letter and a gift.",
                 skill="stewardship", plus=["patient", "generous"], minus=["greedy"],
                 outcome=A + " leads the festival prayers, and a messenger carries the court’s letter and a gift to the other town.",
                 gain=["kehillah_din_case69_other_court_gain_effect = yes"],
                 cost=["kehillah_din_cost_gold_effect = { SIZE = minor }"]),
        ],
    ),
    dict(
        n=74, file="events/kehillah_bet_din_scribes_name_events.txt", base="074",
        title="The Scribe’s Mistake in the Name",
        desc=(A + ", a scribe, spent a year writing a new Torah scroll for the community, and was paid half in "
              "advance. At its first reading, the reader found the Name of God misspelled in the third column. A "
              "wrong letter anywhere else can be scraped away and written again. The Name may never be erased. "
              + B + ", who keeps the fund that paid for the scroll, wants the money back. " + A + " offers to write "
              "the sheet again, but asks to be paid for it.\n\n"
              "The court must decide who pays for the spoiled sheet."),
        answers=[
            dict(line="“" + A_HE_U + " spoiled it, so " + A_HE + " replaces it, at " + A_HIS + " own cost.”",
                 flavor=A + " writes the sheet again, unpaid, and the spoiled one is buried.",
                 skill="learning", plus=["just", "diligent"], minus=["compassionate"],
                 outcome=A + " works a month for nothing to write the sheet again, and the spoiled one is buried. The scroll is right.",
                 gain=["kehillah_din_gain_pillar_effect = { PILLAR = greatness SIZE = minor }"],
                 cost=["kehillah_din_cost_opinion_effect = { WHO = scope:kbd_litigant_a }",
                       "kehillah_din_cost_household_effect = { WHO = scope:kbd_litigant_a }"]),
            dict(line="“The sheet is written again, and the fund pays for the parchment.”",
                 flavor=A + " starts work the next morning.",
                 skill="diplomacy", plus=["forgiving", "generous"], minus=["greedy"],
                 outcome="The fund pays for new parchment, and " + A + " starts work the next morning. The scroll is soon finished.",
                 gain=["kehillah_din_gain_opinion_effect = { WHO = scope:kbd_litigant_a }"],
                 cost=["kehillah_din_cost_gold_effect = { SIZE = minor }"]),
            dict(line="“" + A_HE_U + " returns what " + A_HE + " was paid. Another scribe will finish it.”",
                 flavor=A + " counts out the coins before the court.",
                 skill="stewardship", plus=["greedy", "impatient"], minus=["forgiving"],
                 outcome=A + " counts out the coins before the court, and the fund has its gold back. The scroll waits for a new scribe.",
                 gain=["kehillah_din_gain_gold_effect = { SIZE = minor }"],
                 cost=["kehillah_din_cost_shame_effect = { WHO = scope:kbd_litigant_a }",
                       "kehillah_din_cost_pillar_effect = { PILLAR = greatness SIZE = minor }"]),
        ],
    ),
    dict(
        n=100, file="events/kehillah_bet_din_merchant_qadi_events.txt", base="0100",
        title="Before the Lord’s Court",
        desc=(A + " lent " + B + " money, and " + B + " did not repay it. Twice " + A + " summoned " + B + " before "
              "this court, and twice " + B + " did not come. Then " + A + " went to the lord’s court, which gave "
              + A_HIM + " " + B + "’s cart and horses, and fined " + B + " besides. Now " + B + " stands here, and "
              "asks the court to punish " + A + " for going to the gentiles.\n\n"
              "The court must decide what " + A + " owes for it."),
        answers=[
            dict(line="“Going before them is forbidden. " + A_HE_U + " gives back what they took.”",
                 flavor="The cart and horses go back to " + B + ", and the debt stays unpaid.",
                 skill="learning", plus=["zealous", "brave"], minus=["craven"],
                 outcome="The cart and horses go back to " + B + ", and the debt stays unpaid. This court’s authority stands, and the lord hears of it.",
                 gain=["kehillah_din_gain_pillar_effect = { PILLAR = greatness SIZE = minor }",
                       "kehillah_din_gain_pillar_effect = { PILLAR = stability SIZE = minor }"],
                 cost=["kehillah_din_cost_opinion_effect = { WHO = scope:kbd_litigant_a }",
                       "kehillah_din_cost_lord_effect = yes"]),
            dict(line="“" + B + " refused this court twice. " + A + " keeps what the lord gave " + A_HIM + ".”",
                 flavor=A + " keeps the cart and horses.",
                 skill="stewardship", plus=["just", "impatient"], minus=["forgiving"],
                 outcome=A + " keeps the cart and horses, and the town learns that debts here are paid.",
                 gain=["kehillah_din_gain_opinion_effect = { WHO = scope:kbd_litigant_a }",
                       "kehillah_din_gain_pillar_effect = { PILLAR = prosperity SIZE = minor }"],
                 cost=["kehillah_din_cost_opinion_effect = { WHO = scope:kbd_litigant_b }",
                       "kehillah_din_cost_strict_effect = yes"]),
            dict(line="“" + A + " keeps what " + A_HE + " was owed. The rest goes back.”",
                 flavor="The cart is sold, and " + B + " gets the rest of the price.",
                 skill="diplomacy", plus=["forgiving", "calm"], minus=["wrathful"],
                 outcome="The cart is sold. " + A + " takes what " + A_HE + " was owed, and " + B + " gets the rest of the price.",
                 gain=["kehillah_din_gain_pillar_effect = { PILLAR = stability SIZE = minor }"],
                 cost=["kehillah_din_cost_opinion_small_effect = { WHO = scope:kbd_litigant_a }",
                       "kehillah_din_cost_opinion_small_effect = { WHO = scope:kbd_litigant_b }"]),
        ],
    ),
    dict(
        n=114, file="events/kehillah_bet_din_convert_betrothal_events.txt", base="0114",
        title="The Convert’s Betrothal",
        desc=("A man who became a Jew two years ago in another town has lived here as one ever since. Now he is "
              "betrothed to a woman of this community. " + A + " vouches for him, and asks the court to let them "
              "marry. " + B + " speaks for her family, and says that he knew her before he converted, and did it "
              "only to marry her. " + B + " also says that nobody can prove three judges took him in. He has no "
              "letter from that court.\n\n"
              "The court must decide whether he may marry as a Jew."),
        answers=[
            dict(line="“He has lived as a Jew for two years. He is one. Let them marry.”",
                 flavor="The wedding goes ahead.",
                 skill="diplomacy", plus=["trusting", "compassionate"], minus=["paranoid"],
                 outcome="The court holds that the convert is a Jew, as " + A + " said, and the wedding goes ahead. " + B + " does not forgive it.",
                 gain=["kehillah_din_gain_pillar_effect = { PILLAR = greatness SIZE = minor }",
                       "kehillah_din_gain_opinion_effect = { WHO = scope:kbd_litigant_a }"],
                 cost=["kehillah_din_cost_opinion_effect = { WHO = scope:kbd_litigant_b }"]),
            dict(line="“Without three judges, nothing was done. Let him immerse again, before us.”",
                 flavor="The convert goes to the mikvah before this court, and marries after.",
                 skill="stewardship", plus=["patient", "diligent"], minus=["trusting"],
                 outcome="The convert immerses again before this court, and the wedding goes ahead with no doubt left. Everyone saw that "
                         + A + "’s word was not enough.",
                 gain=["kehillah_din_gain_pillar_effect = { PILLAR = stability SIZE = minor }"],
                 cost=["kehillah_din_cost_shame_effect = { WHO = scope:kbd_litigant_a }"]),
            dict(line="“He came for her sake. The betrothal is undone.”",
                 flavor="He may stay in the community, but not as her husband.",
                 skill="learning", plus=["zealous", "stubborn"], minus=["compassionate"],
                 outcome="The betrothal is undone. The convert may stay in the community, but not as her husband, and " + A + " does not forgive it.",
                 gain=["kehillah_din_gain_strict_effect = yes",
                       "kehillah_din_gain_opinion_effect = { WHO = scope:kbd_litigant_b }"],
                 cost=["kehillah_din_cost_opinion_effect = { WHO = scope:kbd_litigant_a }"]),
        ],
    ),
]
