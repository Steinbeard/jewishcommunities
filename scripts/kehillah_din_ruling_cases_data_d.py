"""Bet Din cases 67, 72, 75, 76, 115, 116 and 117, from the "Forty Bet Din cases" doc ("Eleven more").

2026-12-22, the ruling rework, phase 6. Fields: see kehillah_din_ruling_cases_data.py. Gains and costs the
shared outcome effects do not cover (the careful families; the elders and the refugees) are in
common/scripted_effects/kehillah_din_ruling_cases_extra_d_effects.txt.
"""

A = "[kbd_litigant_a.GetFirstName]"
B = "[kbd_litigant_b.GetFirstName]"

CASES = [
    dict(
        n=67, file="events/kehillah_bet_din_cracked_shofar_events.txt", base="067",
        title="The Cracked Shofar",
        desc=(f"On the first day of Rosh Hashanah, {A} blew the shofar for the congregation. Afterwards {B} held "
              f"the horn up to the window and showed the court a crack along its length, stopped with pitch. {B} "
              f"says that {A} knew, and that the town did not hear a shofar this year. {A} says that the crack is "
              f"old, that the sound was clear, and that the second day is tomorrow.\n\n"
              "The court must decide whether the horn may be blown again."),
        answers=[
            dict(line=f"“The horn is unfit. Tomorrow a whole horn is blown, and {A} does not blow it.”",
                 flavor="A horn is borrowed from the next town, and another man blows.",
                 skill="learning", plus=["zealous", "just"], minus=["compassionate"],
                 outcome=f"The horn is ruled unfit. A whole horn is borrowed from the next town, and another man blows it in {A}’s place.",
                 gain=["kehillah_din_gain_piety_effect = { SIZE = minor }",
                       "kehillah_din_gain_opinion_effect = { WHO = scope:kbd_litigant_b }"],
                 cost=["kehillah_din_cost_shame_effect = { WHO = scope:kbd_litigant_a }"]),
            dict(line=f"“The sound was clear, so the horn is fit. {A} blows tomorrow.”",
                 flavor=f"{A} blows, and the congregation listens closely.",
                 skill="diplomacy", plus=["trusting", "content"], minus=["zealous"],
                 outcome=f"The horn is ruled fit. {A} blows it again on the second day, and the congregation listens closely.",
                 gain=["kehillah_din_gain_opinion_effect = { WHO = scope:kbd_litigant_a }",
                       "kehillah_din_gain_pillar_effect = { PILLAR = stability SIZE = minor }"],
                 cost=["kehillah_din_cost_opinion_effect = { WHO = scope:kbd_litigant_b }"]),
            dict(line=f"“The community buys a new horn tonight, and {A} blows it.”",
                 flavor="A rider leaves before dark to buy one.",
                 skill="stewardship", plus=["generous", "diligent"], minus=["greedy"],
                 outcome=f"A rider leaves before dark to buy a new horn, and on the second day {A} blows it.",
                 gain=["kehillah_din_gain_pillar_effect = { PILLAR = stability SIZE = minor }"],
                 cost=["kehillah_din_cost_gold_effect = { SIZE = minor }"]),
        ],
    ),
    dict(
        n=72, file="events/kehillah_bet_din_paschal_oven_events.txt", base="072",
        title="The Paschal Oven",
        desc=(f"The town’s matzah is baked in {A}’s oven, as it is every year. This year {B} says that the oven "
              "was never heated until it glowed after the winter’s bread, so crumbs of leaven may still be burnt "
              f"into its walls. {A} says that it was swept and fired all morning. The first seder is tonight, and "
              "every family’s matzah came out of that oven.\n\n"
              "The court must decide whether the matzah may be eaten."),
        answers=[
            dict(line="“The oven was not made fit. The matzah is given away, and the community bakes again before dark.”",
                 flavor="Every household kneads through the afternoon, and the seder starts late.",
                 skill="learning", plus=["zealous", "diligent"], minus=["lazy"],
                 outcome="The oven is ruled unfit, and the matzah is given away. Every household kneads through the afternoon, and the seder starts late.",
                 gain=["kehillah_din_gain_piety_effect = { SIZE = minor }",
                       "kehillah_din_gain_opinion_effect = { WHO = scope:kbd_litigant_b }"],
                 cost=["kehillah_din_cost_gold_effect = { SIZE = minor }",
                       "kehillah_din_cost_pillar_effect = { PILLAR = stability SIZE = minor }"]),
            dict(line=f"“{A} fired it all morning. The matzah is fit.”",
                 flavor="The baskets go home as they are.",
                 skill="diplomacy", plus=["trusting", "content"], minus=["paranoid"],
                 outcome=f"The matzah from {A}’s oven is ruled fit. The baskets go home as they are, and the seder starts on time.",
                 gain=["kehillah_din_gain_opinion_effect = { WHO = scope:kbd_litigant_a }",
                       "kehillah_din_gain_pillar_effect = { PILLAR = stability SIZE = minor }"],
                 cost=["kehillah_din_cost_opinion_effect = { WHO = scope:kbd_litigant_b }",
                       "kehillah_din_case72_careful_families_cost_effect = yes"]),
            dict(line=f"“It is baked again, and {A} pays for the flour and the wood.”",
                 flavor=f"{A} counts out the coins in front of the court.",
                 skill="stewardship", plus=["just", "stubborn"], minus=["forgiving"],
                 outcome=f"The matzah is baked again, and {A} pays for the flour and the wood, counting out the coins in front of the court.",
                 gain=["kehillah_din_gain_opinion_effect = { WHO = scope:kbd_litigant_b }"],
                 cost=["kehillah_din_cost_opinion_effect = { WHO = scope:kbd_litigant_a }",
                       "kehillah_din_cost_household_effect = { WHO = scope:kbd_litigant_a }"]),
        ],
    ),
    dict(
        n=75, file="events/kehillah_bet_din_festival_charity_events.txt", base="075",
        title="The Sukkah in the Courtyard",
        desc=(f"{A} built a sukkah in the courtyard that the two households share, against {B}’s wall and across "
              f"{B}’s door. The festival begins at sunset. {B} says that half the courtyard belongs to that "
              "household, and that there is no way in or out now but through the branches. "
              f"{A} says that there is nowhere else to build, and that {B} has no sukkah at all.\n\n"
              "The court must decide whether the sukkah stands."),
        answers=[
            dict(line="“Ground cannot be stolen. The sukkah stands for the seven days, and then it comes down.”",
                 flavor=f"{B} goes in and out through the branches all week.",
                 skill="learning", plus=["just", "diligent"], minus=["forgiving"],
                 outcome=f"The sukkah stands for the seven days. {B} goes in and out through the branches all week.",
                 gain=["kehillah_din_gain_piety_effect = { SIZE = minor }",
                       "kehillah_din_gain_opinion_effect = { WHO = scope:kbd_litigant_a }"],
                 cost=["kehillah_din_cost_opinion_effect = { WHO = scope:kbd_litigant_b }"]),
            dict(line=f"“Both households eat in it, and {B}’s door is cleared.”",
                 flavor=f"{A} moves one wall back an arm’s length, and {B} brings a table.",
                 skill="diplomacy", plus=["gregarious", "forgiving"], minus=["shy"],
                 outcome=f"{A} moves one wall back an arm’s length, {B} brings a table, and both households keep the festival under one roof of branches.",
                 gain=["kehillah_din_gain_pillar_effect = { PILLAR = stability SIZE = minor }",
                       "kehillah_din_gain_opinion_effect = { WHO = scope:kbd_litigant_a }",
                       "kehillah_din_gain_opinion_effect = { WHO = scope:kbd_litigant_b }"],
                 cost=["kehillah_din_cost_opinion_small_effect = { WHO = scope:kbd_litigant_a }",
                       "kehillah_din_cost_opinion_small_effect = { WHO = scope:kbd_litigant_b }"]),
            dict(line=f"“It stands, and {A} pays {B} for the use of that half.”",
                 flavor="The price is set before sunset.",
                 skill="stewardship", plus=["just", "greedy"], minus=["generous"],
                 outcome=f"The sukkah stands, and {A} pays {B} for the use of the courtyard, at a price set before sunset.",
                 gain=["kehillah_din_gain_opinion_effect = { WHO = scope:kbd_litigant_b }"],
                 cost=["kehillah_din_cost_opinion_effect = { WHO = scope:kbd_litigant_a }",
                       "kehillah_din_cost_household_effect = { WHO = scope:kbd_litigant_a }"]),
        ],
    ),
    dict(
        n=76, file="events/kehillah_bet_din_fast_day_custom_events.txt", base="076",
        title="Two Customs for One Fast",
        desc=("The refugees came in spring, after their town was burned, and they pray in this synagogue now. The "
              "Ninth of Av is a week away. In their old town they sat on the floor until noon and sang the laments "
              "of their own poet. Here the congregation sits on low benches and reads the laments of this town. "
              f"{B} speaks for the elders: one synagogue keeps one custom. {A} speaks for the refugees, whose "
              "synagogue is ashes, and whose poet’s laments are all they carried out.\n\n"
              "The court must decide whose custom the fast keeps."),
        answers=[
            dict(line="“In this town, the town’s custom. They read with us.”",
                 flavor="The refugees sit on the benches, and say nothing.",
                 skill="learning", plus=["stubborn", "just"], minus=["compassionate"],
                 outcome=f"The fast keeps the town’s custom. The refugees sit on the benches beside {B}, and say nothing.",
                 gain=["kehillah_din_gain_pillar_effect = { PILLAR = stability SIZE = minor }",
                       "kehillah_din_case76_elders_gain_effect = yes",
                       "kehillah_din_gain_opinion_effect = { WHO = scope:kbd_litigant_b }"],
                 cost=["kehillah_din_case76_refugees_cost_effect = yes",
                       "kehillah_din_cost_opinion_effect = { WHO = scope:kbd_litigant_a }"]),
            dict(line="“Both laments are read, theirs after ours.”",
                 flavor="The service runs past noon.",
                 skill="diplomacy", plus=["compassionate", "patient"], minus=["impatient"],
                 outcome=f"Both laments are read, the town’s and then the refugees’, with {A} beside their reader. The service runs past noon.",
                 gain=["kehillah_din_gain_pillar_effect = { PILLAR = greatness SIZE = minor }",
                       "kehillah_din_case76_refugees_gain_effect = yes",
                       "kehillah_din_gain_opinion_effect = { WHO = scope:kbd_litigant_a }"],
                 cost=["kehillah_din_case76_elders_cost_effect = yes",
                       "kehillah_din_cost_opinion_effect = { WHO = scope:kbd_litigant_b }"]),
            dict(line="“They keep their custom in the study house, with their own reader.”",
                 flavor="Lamps and a reader are paid for from the chest.",
                 skill="stewardship", plus=["generous", "diligent"], minus=["stubborn"],
                 outcome=f"The refugees keep their fast in the study house, with lamps and a reader paid for from the chest. {A} and {B} each keep their own way, in two rooms.",
                 gain=["kehillah_din_case76_elders_gain_effect = yes",
                       "kehillah_din_case76_refugees_gain_effect = yes"],
                 cost=["kehillah_din_cost_gold_effect = { SIZE = minor }",
                       "kehillah_din_cost_pillar_effect = { PILLAR = stability SIZE = minor }"]),
        ],
    ),
    dict(
        n=115, file="events/kehillah_bet_din_priest_portion_events.txt", base="0115",
        title="The Priest’s Portion",
        desc=(f"{B} speaks for the kohanim of this town, of the line of Aaron. Whenever a cow is slaughtered they "
              "ask the shochet for the foreleg, the cheeks and the maw, which the Torah gives to the priests. "
              f"{A}, who slaughters for the town, says that nobody here has given them in living memory, and that "
              "the butchers set their prices without them. The kohanim have gone without for as long as anyone "
              f"remembers. {B} says that they will not go without any longer.\n\n"
              "The court must decide whether the priest’s portions are given."),
        answers=[
            dict(line="“The portions are given, here as in every land.”",
                 flavor="From now on, the shochet sets aside the three cuts for the kohanim.",
                 skill="learning", plus=["zealous", "just"], minus=["greedy"],
                 outcome=f"The portions are given. From now on {A} sets aside the foreleg, the cheeks and the maw, and the butchers raise their prices.",
                 gain=["kehillah_din_gain_piety_effect = { SIZE = minor }",
                       "kehillah_din_gain_opinion_effect = { WHO = scope:kbd_litigant_b }"],
                 cost=["kehillah_din_cost_pillar_effect = { PILLAR = prosperity SIZE = minor }"]),
            dict(line="“The custom here is not to give them, and it stands.”",
                 flavor=f"{B} goes home with nothing.",
                 skill="diplomacy", plus=["content", "cynical"], minus=["zealous"],
                 outcome=f"The custom stands, and the portions are not given. {B} goes home with nothing, and the butchers keep their prices.",
                 gain=["kehillah_din_gain_opinion_effect = { WHO = scope:kbd_litigant_a }"],
                 cost=["kehillah_din_cost_opinion_effect = { WHO = scope:kbd_litigant_b }"]),
            dict(line="“The community buys the portions from the butchers, and gives them to the kohanim.”",
                 flavor="The butchers are paid from the chest.",
                 skill="stewardship", plus=["generous", "patient"], minus=["greedy"],
                 outcome=f"The community buys the portions, and {B} carries them home for the kohanim. The butchers are paid from the chest, and their prices hold.",
                 gain=["kehillah_din_gain_opinion_effect = { WHO = scope:kbd_litigant_b }"],
                 cost=["kehillah_din_cost_gold_effect = { SIZE = minor }"]),
        ],
        loc={"kehillah_bet_din.01154.t": "The Court Records Its Ruling"},
    ),
    dict(
        n=116, file="events/kehillah_bet_din_funeral_priest_window_events.txt", base="0116",
        title="The Funeral Under the Priest’s Window",
        desc=("A poor stranger died last night, with no family in the town. The burial society must carry him to "
              f"the cemetery outside the walls, and {A} speaks for it. The only short way runs under {B}’s house, "
              f"whose upper floor reaches across the lane, and a kohen lodges in its upper rooms. {B} says that if "
              "the body passes under the roof, its impurity enters the house, and the kohen may not stay there. "
              "The long way goes through the gentile market on a fair day.\n\n"
              "The court must decide which way the body goes."),
        answers=[
            dict(line="“The short way. The kohen leaves the house for the hour.”",
                 flavor="The kohen waits at the end of the lane while the bier passes beneath the house.",
                 skill="learning", plus=["just", "compassionate"], minus=["arrogant"],
                 outcome=f"The bier goes the short way, beneath {B}’s house, while the kohen waits at the end of the lane.",
                 gain=["kehillah_din_gain_piety_effect = { SIZE = minor }",
                       "kehillah_din_gain_pillar_effect = { PILLAR = stability SIZE = minor }"],
                 cost=["kehillah_din_cost_opinion_effect = { WHO = scope:kbd_litigant_b }"]),
            dict(line="“The long way, and the court asks the market’s reeve to let it pass.”",
                 flavor="The bier crosses the fair, between the stalls.",
                 skill="diplomacy", plus=["gregarious", "brave"], minus=["craven"],
                 outcome=f"The bier goes the long way. {A} leads it across the crowded fair, between the stalls, and the dead man waits on the road.",
                 gain=["kehillah_din_gain_opinion_effect = { WHO = scope:kbd_litigant_b }"],
                 cost=["kehillah_din_cost_piety_effect = { SIZE = minor }"]),
            dict(line="“Open the boards that close the lane, and the community pays to set them back.”",
                 flavor="A carpenter climbs up before the procession leaves.",
                 skill="stewardship", plus=["diligent", "patient"], minus=["impatient"],
                 outcome=f"A carpenter opens the boards over the lane, and the bier goes the short way under the open sky. The kohen stays in {B}’s house.",
                 gain=["kehillah_din_gain_opinion_effect = { WHO = scope:kbd_litigant_b }",
                       "kehillah_din_gain_opinion_effect = { WHO = scope:kbd_litigant_a }"],
                 cost=["kehillah_din_cost_gold_effect = { SIZE = minor }"]),
        ],
        loc={"kehillah_bet_din.01164.t": "The Court Records Its Ruling"},
    ),
    dict(
        n=117, file="events/kehillah_bet_din_priest_bride_events.txt", base="0117",
        title="The Priest’s Bride",
        desc=("A young kohen of this community is betrothed to a young woman of the town. "
              f"{A} has told the court that when she was ten she was promised to a boy in her father’s town, and "
              "that when the match was broken a scribe wrote a bill of divorce, to be safe. A kohen may not marry "
              f"a divorced woman. {B}, who made the match, says that there was never a betrothal, only two "
              "fathers’ words over wine, and that the scribe wrote the bill to quiet a gossip. The bride’s father, "
              "who could have sworn to it, is dead.\n\n"
              "The court must decide whether the kohen may marry her."),
        answers=[
            dict(line="“There was a bill of divorce. A kohen may not marry her.”",
                 flavor="The betrothal is ended, and the bride is free to marry another man.",
                 skill="learning", plus=["zealous", "stubborn"], minus=["compassionate"],
                 outcome=f"The betrothal is ended, and the bride is free to marry another man. {B}, who made the match, is shamed before the congregation.",
                 gain=["kehillah_din_gain_piety_effect = { SIZE = minor }",
                       "kehillah_din_gain_opinion_effect = { WHO = scope:kbd_litigant_a }"],
                 cost=["kehillah_din_cost_shame_effect = { WHO = scope:kbd_litigant_b }"]),
            dict(line="“There was no betrothal, so there was no divorce. They marry.”",
                 flavor="The wedding is set for the new month.",
                 skill="diplomacy", plus=["compassionate", "trusting"], minus=["zealous"],
                 outcome=f"The wedding is set for the new month, and {B} thanks the court. Some say that it bent the law for a kohen.",
                 gain=["kehillah_din_gain_opinion_effect = { WHO = scope:kbd_litigant_b }"],
                 cost=["kehillah_din_cost_piety_effect = { SIZE = minor }"]),
            dict(line="“Write to her father’s town for the witnesses. The wedding waits until they answer.”",
                 flavor="A messenger leaves with a letter under the court’s seal.",
                 skill="stewardship", plus=["patient", "diligent"], minus=["impatient"],
                 outcome=f"A messenger leaves for the bride’s father’s town with a letter under the court’s seal. Nobody is shamed today, but {B} and the couple resent the wait.",
                 gain=["kehillah_din_gain_pillar_effect = { PILLAR = stability SIZE = minor }"],
                 cost=["kehillah_din_cost_gold_effect = { SIZE = minor }",
                       "kehillah_din_cost_opinion_small_effect = { WHO = scope:kbd_litigant_b }"]),
        ],
        loc={"kehillah_bet_din.01174.t": "The Court Records Its Ruling"},
    ),
]
