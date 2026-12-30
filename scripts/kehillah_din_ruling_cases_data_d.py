"""Bet Din cases 67, 72, 75, 76, 115, 116 and 117, from the "Forty Bet Din cases" doc ("Eleven more").

2026-12-22, the ruling rework, phase 6. Fields: see kehillah_din_ruling_cases_data.py, and the generator for
cast, extras and desc variants. Each case is cast as the doc's "Cast:" line says (casting effects and the gains
and costs the shared outcome effects do not cover are in
common/scripted_effects/kehillah_din_ruling_cases_extra_d_effects.txt; triggers in
common/scripted_triggers/kehillah_din_casting_extra_d_triggers.txt).

What the casting guarantees, and so what the text may say:
  67  a: the Chazzan if forty or older, else an older man of the court, else a new man (always a man, forty+).
      b: the Gabbai of the Synagogue if there is one, else anyone (sex not known).
  72  a: the Master Baker, else a new householder (called "the baker"; sex not known).
      b: of another household than a (sex not known).
  75  a, b: of two households (sex not known).
  76  a: someone who came from another community, else a new refugee man of fifty (sex not known).
      b: the Gabbai of the Synagogue, else an elder of fifty or more, else a new old man (sex not known).
  115 a: the Shochet, else a new butcher (called "the shochet"; sex not known).
      b: an old kohen of the court, else a new kohen of about seventy (a man, a kohen, old).
  116 a: the Gabbai of the Chevra Kadisha, else a new man for it (called the burial society's gabbai).
      b: an old kohen, as in 115. The dead man is a stranger, not cast.
  117 b: an unmarried kohen, else a new young kohen (a man, a kohen). Extra "bride": an unmarried woman whose
      father is dead or unknown, else a new young woman. a: her cousin if she has one, else someone of another
      household (sex not known).
"""

A = "[kbd_litigant_a.GetFirstName]"
B = "[kbd_litigant_b.GetFirstName]"
L = "[kbd_bride.GetFirstName]"
A_HIS = "[kbd_litigant_a.GetHerHis]"
A_SHE = "[kbd_litigant_a.GetSheHe]"
B_HIS = "[kbd_litigant_b.GetHerHis]"
B_SHE = "[kbd_litigant_b.GetSheHe]"


def variants(conds, text):
    """Desc variants for every combination of conds (trigger strings), most specific first.

    text(flags) gives the text for a tuple of booleans, one per cond. With first_valid, a combination's trigger
    needs only its true conds: any combination with more of them true came earlier."""
    n = len(conds)
    out = []
    for m in range((1 << n) - 1, -1, -1):
        flags = tuple(bool(m & (1 << (n - 1 - i))) for i in range(n))
        trig = " ".join(c for c, f in zip(conds, flags) if f) or None
        out.append((trig, text(flags)))
    return out


A_CHAZZAN = "scope:kbd_litigant_a ?= { has_court_position = kehillah_office_chazzan_position }"
B_GABBAI = "scope:kbd_litigant_b ?= { has_court_position = kehillah_office_synagogue_gabbai_position }"
A_COUSIN = "scope:kbd_litigant_a ?= { is_cousin_of = scope:kbd_bride }"
BRIDE_MOTHER_DEAD = "scope:kbd_bride ?= { mother ?= { is_alive = no } }"


def desc67(f):
    chazzan, gabbai = f
    a = f"{A}, the chazzan," if chazzan else A
    b = f"{B}, the gabbai of the synagogue," if gabbai else B
    return (f"On the first day of Rosh Hashanah, {a} blew the [kehillah_shofar|E] for the congregation, as he has for twenty "
            f"years. Afterwards {b} held the horn up to the window and showed the court a crack along its length, "
            f"stopped with pitch. {B} says that {A} knew, and that the town did not hear a shofar this year. {A} "
            "says that the crack is old, that the sound was clear, and that the second day is tomorrow.\n\n"
            "The court must decide whether the horn may be blown again.")


def desc76(f):
    (gabbai,) = f
    b = f"{B}, the gabbai of the synagogue, speaks" if gabbai else f"{B} speaks"
    return ("The refugees came after their town was burned, and they pray in this synagogue now. They ask how the "
            "Ninth of Av will be kept. In their old town they sat on the floor until noon and sang the laments "
            "of their own poet. Here the congregation sits on low benches and reads the laments of this town. "
            f"{b} for the elders: one synagogue keeps one custom. {A}, who came with them, speaks for the "
            "refugees, whose synagogue is ashes, and whose poet’s laments are all they carried out.\n\n"
            "The court must decide whose custom the fast keeps.")


def desc117(f):
    cousin, mother_dead = f
    a = f"{A}, {L}’s cousin," if cousin else A
    she = "she" if cousin else L
    m = "Her family say" if mother_dead else "Her mother says"
    return (f"{B} is a [kehillah_kohen_lower|E], a priest of the line of Aaron, and may not marry a divorced woman. He is betrothed "
            f"to {L}. Now {a} has told the court that {she} was divorced as a child. When she was ten, her father "
            "promised her to a boy in his town, and when the match was broken a scribe wrote a bill of divorce, "
            f"to be safe. {m} that there was never a betrothal, only two fathers’ words over wine, and that the "
            "scribe wrote the bill to quiet a gossip. Her father, who could have sworn to it, is dead.\n\n"
            f"The court must decide whether {B} may marry {L}.")


def hidden(line):
    """A cast line, kept out of the event's list of what happened."""
    return f"hidden_effect = {{ {line} }}"


OLD_KOHEN_B = ("kehillah_din_d_cast_match_or_create_effect = { ROLE = b OTHER = a "
               "TRIGGER = kehillah_din_d_old_kohen_man_trigger FEMALE = 0 AGE_MIN = 66 AGE_MAX = 74 }")
MAKE_KOHEN_B = "kehillah_din_d_cast_make_kohen_effect = { ROLE = b }"

CASES = [
    dict(
        n=67, file="events/kehillah_bet_din_cracked_shofar_events.txt", base="067",
        title="The Cracked Shofar",
        cast=[hidden("kehillah_din_d_cast_post_match_or_create_effect = { ROLE = a OTHER = b "
                     "POSITION = kehillah_office_chazzan_position POST_TRIGGER = kehillah_din_case67_older_man_trigger "
                     "TRIGGER = kehillah_din_case67_older_man_trigger FEMALE = 0 AGE_MIN = 45 AGE_MAX = 65 }"),
              hidden("kehillah_din_d_cast_post_effect = { ROLE = b OTHER = a "
                     "POSITION = kehillah_office_synagogue_gabbai_position TRIGGER = kehillah_din_group_all_trigger }")],
        desc=variants([A_CHAZZAN, B_GABBAI], desc67),
        answers=[
            dict(line=f"“The horn is unfit. Tomorrow a whole horn is blown, and {A} does not blow it.”",
                 flavor="A horn is borrowed from another house in the quarter, and a younger man blows.",
                 skill="learning", way="law", topic="high_holy_days", plus=["zealous", "just"], minus=["compassionate"],
                 outcome=f"The horn is ruled unfit. A whole horn is borrowed from another house in the quarter, and a younger man blows it in {A}’s place.",
                 gain=["kehillah_din_gain_piety_effect = { SIZE = minor }",
                       "kehillah_din_gain_opinion_effect = { WHO = scope:kbd_litigant_b }"],
                 cost=["kehillah_din_cost_shame_effect = { WHO = scope:kbd_litigant_a }"]),
            dict(line=f"“The sound was clear, so the horn is fit. {A} blows tomorrow.”",
                 flavor=f"{A} blows, and the congregation listens closely.",
                 skill="diplomacy", way="law", topic="high_holy_days", plus=["trusting", "content"], minus=["zealous"],
                 outcome=f"The horn is ruled fit. {A} blows it again on the second day, and the congregation listens closely.",
                 gain=["kehillah_din_gain_opinion_effect = { WHO = scope:kbd_litigant_a }",
                       "kehillah_din_gain_pillar_effect = { PILLAR = stability SIZE = minor }"],
                 cost=["kehillah_din_cost_opinion_effect = { WHO = scope:kbd_litigant_b }"]),
            dict(line=f"“Find a whole horn in the quarter tonight, and {A} blows it.”",
                 flavor="A family gives up its own horn, and is paid when the festival is over.",
                 # way: a borrowed horn, paid for by the chest
                 skill="stewardship", way="arrangement", topic="high_holy_days", plus=["generous", "diligent"], minus=["greedy"],
                 outcome=f"A family of the quarter gives up its own horn, and on the second day {A} blows it. The community pays the family when the festival is over.",
                 gain=["kehillah_din_gain_pillar_effect = { PILLAR = stability SIZE = minor }"],
                 cost=["kehillah_din_cost_gold_effect = { SIZE = minor }"]),
        ],
    ),
    dict(
        n=72, file="events/kehillah_bet_din_paschal_oven_events.txt", base="072",
        title="The Paschal Oven",
        cast=[hidden("kehillah_din_cast_post_or_create_effect = { ROLE = a OTHER = b "
                     "POSITION = kehillah_office_master_baker_position FEMALE = 0 }"),
              hidden("kehillah_din_d_cast_b_other_house_effect = yes")],
        desc=(f"The town’s [kehillah_matzah|E] is baked in the oven of {A}, the baker, as it is every year. This year {B} says "
              "that the oven was never heated until it glowed after the winter’s bread, so crumbs of leaven may "
              f"still be burnt into its walls. {A} says that {A_SHE} swept it and fired it all morning. The first "
              "seder is tonight, and every family’s matzah came out of that oven.\n\n"
              "The court must decide whether the matzah may be eaten."),
        answers=[
            dict(line="“The oven was not made fit. The matzah is given away, and the community bakes again before dark.”",
                 flavor="Every household kneads through the afternoon, and the seder starts late.",
                 # way: the plain rule: an oven used for leaven must glow
                 skill="learning", way="law", topic="pesach", plus=["zealous", "diligent"], minus=["lazy"],
                 outcome="The oven is ruled unfit, and the matzah is given away. Every household kneads through the afternoon, and the seder starts late.",
                 gain=["kehillah_din_gain_piety_effect = { SIZE = minor }",
                       "kehillah_din_gain_opinion_effect = { WHO = scope:kbd_litigant_b }"],
                 cost=["kehillah_din_cost_gold_effect = { SIZE = minor }",
                       "kehillah_din_cost_pillar_effect = { PILLAR = stability SIZE = minor }"]),
            dict(line=f"“{A} fired it all morning. The matzah is fit.”",
                 flavor="The baskets go home as they are.",
                 skill="diplomacy", way="reading", topic="pesach", plus=["trusting", "content"], minus=["paranoid"],
                 outcome=f"The matzah from {A}’s oven is ruled fit. The baskets go home as they are, and the seder starts on time.",
                 gain=["kehillah_din_gain_opinion_effect = { WHO = scope:kbd_litigant_a }",
                       "kehillah_din_gain_pillar_effect = { PILLAR = stability SIZE = minor }"],
                 cost=["kehillah_din_cost_opinion_effect = { WHO = scope:kbd_litigant_b }",
                       "kehillah_din_case72_careful_families_cost_effect = yes"]),
            dict(line=f"“It is baked again, and {A} pays for the flour and the wood.”",
                 flavor=f"{A} counts out {A_HIS} coins in front of the court.",
                 # damages: the baker pays for what he spoiled
                 # way: a second baking, at the baker's cost
                 skill="stewardship", way="arrangement", topic="damages", plus=["just", "stubborn"], minus=["forgiving"],
                 outcome=f"The matzah is baked again, and {A} pays for the flour and the wood, counting out {A_HIS} coins in front of the court.",
                 gain=["kehillah_din_gain_opinion_effect = { WHO = scope:kbd_litigant_b }"],
                 cost=["kehillah_din_cost_opinion_effect = { WHO = scope:kbd_litigant_a }",
                       "kehillah_din_cost_household_effect = { WHO = scope:kbd_litigant_a }"]),
        ],
    ),
    dict(
        n=75, file="events/kehillah_bet_din_festival_charity_events.txt", base="075",
        title="The Sukkah in the Courtyard",
        cast=[hidden("kehillah_din_d_cast_b_other_house_effect = yes")],
        desc=(f"{A} built {A_HIS} sukkah in the courtyard that {A_SHE} shares with {B}, against {B}’s wall and "
              f"across {B}’s door. The festival begins at sunset. {B} says that half the courtyard belongs to {B_HIS} "
              f"household, and that {B_SHE} must climb through the branches to reach {B_HIS} own house. {A} says that there is "
              f"nowhere else to build, and that {B} has no sukkah of {B_HIS} own.\n\n"
              "The court must decide whether the sukkah stands."),
        answers=[
            dict(line="“Ground cannot be stolen. The sukkah stands for the seven days, and then it comes down.”",
                 flavor=f"{B} goes in and out through the branches all week.",
                 # festivals: whether a sukkah on another's ground is fit (Sukkah 31a)
                 # way: the answer is its innovative passage: ground cannot be stolen
                 skill="learning", way="reading", topic="festivals", plus=["just", "diligent"], minus=["forgiving"],
                 outcome=f"The sukkah stands for the seven days. {B} goes in and out through the branches all week.",
                 gain=["kehillah_din_gain_piety_effect = { SIZE = minor }",
                       "kehillah_din_gain_opinion_effect = { WHO = scope:kbd_litigant_a }"],
                 cost=["kehillah_din_cost_opinion_effect = { WHO = scope:kbd_litigant_b }"]),
            dict(line=f"“Both households eat in it, and {B}’s door is cleared.”",
                 flavor=f"{A} moves one wall back an arm’s length, and {B} brings {B_HIS} table.",
                 # way: a compromise between neighbours
                 skill="diplomacy", way="arrangement", topic="neighbours", plus=["gregarious", "forgiving"], minus=["shy"],
                 outcome=f"{A} moves one wall back an arm’s length, {B} brings {B_HIS} table, and both households keep the festival under one roof of branches.",
                 gain=["kehillah_din_gain_pillar_effect = { PILLAR = stability SIZE = minor }",
                       "kehillah_din_gain_opinion_effect = { WHO = scope:kbd_litigant_a }",
                       "kehillah_din_gain_opinion_effect = { WHO = scope:kbd_litigant_b }"],
                 cost=["kehillah_din_cost_opinion_small_effect = { WHO = scope:kbd_litigant_a }",
                       "kehillah_din_cost_opinion_small_effect = { WHO = scope:kbd_litigant_b }"]),
            dict(line=f"“It stands, and {A} pays {B} for the use of {B_HIS} half.”",
                 flavor="The price is set before sunset.",
                 # way: a payment for the ground
                 skill="stewardship", way="arrangement", topic="neighbours", plus=["just", "greedy"], minus=["generous"],
                 outcome=f"The sukkah stands, and {A} pays {B} for the use of {B_HIS} half of the courtyard, at a price set before sunset.",
                 gain=["kehillah_din_gain_opinion_effect = { WHO = scope:kbd_litigant_b }"],
                 cost=["kehillah_din_cost_opinion_effect = { WHO = scope:kbd_litigant_a }",
                       "kehillah_din_case75_price_paid_effect = yes"]),
        ],
    ),
    dict(
        n=76, file="events/kehillah_bet_din_fast_day_custom_events.txt", base="076",
        title="Two Customs for One Fast",
        cast=[hidden("kehillah_din_case76_cast_refugee_effect = yes"),
              hidden("kehillah_din_d_cast_post_match_or_create_effect = { ROLE = b OTHER = a "
                     "POSITION = kehillah_office_synagogue_gabbai_position POST_TRIGGER = kehillah_din_group_all_trigger "
                     "TRIGGER = kehillah_din_case76_elder_trigger FEMALE = 0 AGE_MIN = 55 AGE_MAX = 70 }")],
        desc=variants([B_GABBAI], desc76),
        answers=[
            dict(line="“In this town, the town’s custom. They read with us.”",
                 flavor="The refugees sit on the benches, and say nothing.",
                 # way: the plain rule: the custom of the place
                 skill="learning", way="law", topic="fasts", plus=["stubborn", "just"], minus=["compassionate"],
                 outcome=f"The fast keeps the town’s custom. The refugees sit on the benches beside {B}, and say nothing.",
                 gain=["kehillah_din_gain_pillar_effect = { PILLAR = stability SIZE = minor }",
                       "kehillah_din_case76_elders_gain_effect = yes",
                       "kehillah_din_gain_opinion_effect = { WHO = scope:kbd_litigant_b }"],
                 cost=["kehillah_din_case76_refugees_cost_effect = yes",
                       "kehillah_din_cost_opinion_effect = { WHO = scope:kbd_litigant_a }"]),
            dict(line="“Both laments are read, theirs after ours.”",
                 flavor="The service runs past noon.",
                 skill="diplomacy", way="law", topic="prayer", plus=["compassionate", "patient"], minus=["impatient"],
                 outcome=f"Both laments are read, the town’s and then the refugees’, with {A} beside their reader. The service runs past noon.",
                 gain=["kehillah_din_gain_prestige_effect = { SIZE = minor }",
                       "kehillah_din_case76_refugees_gain_effect = yes",
                       "kehillah_din_gain_opinion_effect = { WHO = scope:kbd_litigant_a }"],
                 cost=["kehillah_din_case76_elders_cost_effect = yes",
                       "kehillah_din_cost_opinion_effect = { WHO = scope:kbd_litigant_b }"]),
            dict(line="“They keep their custom in the study house, with their own reader.”",
                 flavor="Lamps and a reader are paid for from the chest.",
                 # synagogue: a second place of prayer, and who pays for it
                 # way: another room and a reader, paid for from the chest
                 skill="stewardship", way="arrangement", topic="synagogue", plus=["generous", "diligent"], minus=["stubborn"],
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
        cast=[hidden("kehillah_din_cast_post_or_create_effect = { ROLE = a OTHER = b "
                     "POSITION = shochet_kehillah_position FEMALE = 0 }"),
              hidden(OLD_KOHEN_B),
              hidden(MAKE_KOHEN_B)],
        desc=(f"{B} is a [kehillah_kohen_lower|E], of the line of Aaron. Whenever a cow is slaughtered he asks the [kehillah_shochet|E] for the "
              f"foreleg, the cheeks and the maw, which the Torah gives to the priests. {A}, the shochet, says that "
              "nobody here has given them in living memory, and that the butchers set their prices without them. "
              f"{B} has gone without for thirty years. He says that he will not go without any longer.\n\n"
              "The court must decide whether the priest’s portions are given."),
        answers=[
            dict(line="“The portions are given, here as in every land.”",
                 flavor=f"From now on, the shochet sets aside the three cuts for {B}.",
                 # kashrut: a gift taken from every slaughtered animal; its law is in Hullin (130a)
                 skill="learning", way="law", topic="kashrut", plus=["zealous", "just"], minus=["greedy"],
                 outcome=f"The portions are given. From now on {A} sets aside the foreleg, the cheeks and the maw for {B}, and the butchers raise their prices.",
                 gain=["kehillah_din_gain_piety_effect = { SIZE = minor }",
                       "kehillah_din_gain_opinion_effect = { WHO = scope:kbd_litigant_b }"],
                 cost=["kehillah_din_cost_earnings_effect = { SIZE = minor }"]),
            dict(line="“The custom here is not to give them, and it stands.”",
                 flavor=f"{B} goes home with nothing.",
                 # way: holds a local custom against the plain law
                 skill="diplomacy", way="reading", topic="tithes", plus=["content", "cynical"], minus=["zealous"],
                 outcome=f"The custom stands, and the portions are not given. {B} goes home with nothing, and {A} and the butchers keep their prices.",
                 gain=["kehillah_din_gain_opinion_effect = { WHO = scope:kbd_litigant_a }"],
                 cost=["kehillah_din_cost_opinion_effect = { WHO = scope:kbd_litigant_b }"]),
            dict(line=f"“The community buys the portions from the butchers, and gives them to {B}.”",
                 flavor="The butchers are paid from the chest.",
                 # charity: the community buys them for him
                 # way: the community buys the portions
                 skill="stewardship", way="arrangement", topic="charity", plus=["generous", "patient"], minus=["greedy"],
                 outcome=f"The community buys the portions, and {B} carries them home. The butchers are paid from the chest, and their prices hold.",
                 gain=["kehillah_din_gain_opinion_effect = { WHO = scope:kbd_litigant_b }"],
                 cost=["kehillah_din_cost_gold_effect = { SIZE = minor }"]),
        ],
        loc={"kehillah_bet_din.01154.t": "The Court Records Its Ruling"},
    ),
    dict(
        n=116, file="events/kehillah_bet_din_funeral_priest_window_events.txt", base="0116",
        title="The Funeral Under the Priest’s Window",
        cast=[hidden("kehillah_din_cast_post_or_create_effect = { ROLE = a OTHER = b "
                     "POSITION = kehillah_office_chevra_kadisha_position FEMALE = 0 }"),
              hidden(OLD_KOHEN_B),
              hidden(MAKE_KOHEN_B)],
        desc=("A poor stranger died last night, with no family in the town. The burial society must carry him to "
              f"the cemetery outside the walls, and {A}, its gabbai, speaks for it. The only short way runs under "
              f"{B}’s house, whose upper floor reaches across the lane. {B} is a [kehillah_kohen_lower|E]. He says that if the body "
              "passes under his roof, its impurity enters his house, and he may not stay there. The long way goes "
              "through the gentile market, and this is the day of the fair.\n\n"
              "The court must decide which way the body goes."),
        answers=[
            dict(line=f"“The short way. {B} leaves his house for the hour.”",
                 flavor=f"{B} waits at the end of the lane while the bier passes beneath his rooms.",
                 # way: the plain rule: human dignity sets the ban aside
                 skill="learning", way="law", topic="impurity", plus=["just", "compassionate"], minus=["arrogant"],
                 flow=dict(
                     outcome=f"The bier went the short way, and {B} waited at the end of the lane.",
                     agrees=["An hour at the end of the lane. I have waited longer for a loaf.",
                             "Yes. And let us be quick. The man has been lying there since last night."],
                     objects=["He is an old man, and you would put him out of his own door like a cat.",
                              "Today it is an hour. People will go on dying, and that will still be the short way."],
                     won="An hour, then. But one of us goes and sits with him.",
                     held="It is his house. I come back to that each time.",
                     soured="You would not say it so easily if it were your door.",
                     arrange=dict(skill="diplomacy", price="name", label="Go and ask him myself.",
                                  tip="You go to the kohen’s door and ask, with the whole lane looking on",
                                  yes=f"I went to {B}’s door and asked, with the whole lane looking on. He reached for his coat, and JUDGE had nothing more to say.",
                                  no=f"I went to {B}’s door and asked, with the whole lane looking on. JUDGE said that nobody could have refused me to my face."),
                     party=dict(who="b", winner="a",
                                accept=f"{B} walked behind the bier as far as the gate.",
                                peace=f"{A} came back afterward to tell {B} where the stranger lies.",
                                more=f"{B} sent money for the shroud, though nobody had asked him.",
                                grief=f"{B} resents being turned out.",
                                effect="kehillah_din_cost_opinion_effect = { WHO = scope:kbd_litigant_b }")),
                 outcome=f"The bier goes the short way, and {B} waits at the end of the lane while it passes beneath his rooms.",
                 gain=["kehillah_din_gain_piety_effect = { SIZE = minor }",
                       "kehillah_din_gain_pillar_effect = { PILLAR = stability SIZE = minor }"],
                 cost=["kehillah_din_cost_opinion_effect = { WHO = scope:kbd_litigant_b }"]),
            dict(line="“The long way, and the court asks the market’s warden to let it pass.”",
                 flavor="The bier crosses the fair, between the stalls.",
                 # way: another road, and a word with the warden
                 skill="diplomacy", way="arrangement", topic="impurity", plus=["gregarious", "brave"], minus=["craven"],
                 flow=dict(
                     outcome="The bier crossed the crowded fair, and the dead man came late to his grave.",
                     agrees=["The stranger is in no hurry any more. Go around.",
                             "I know the warden. He will grumble, and then he will clear the middle row."],
                     objects=["Past the pie-sellers and the man with the bear? He had nobody in the world, and that is his funeral?",
                              "It will be dark before they reach the wall. All this to spare someone an hour in the lane."],
                     won="If the warden can keep them quiet. Then yes, the long way.",
                     held="I would be ashamed to walk behind it. So, no.",
                     soured="You have told me what suits the man in the house. I was waiting to hear about the dead one.",
                     arrange=dict(skill="stewardship", price="chest", label="Buy an hour of quiet.",
                                  tip="The chest pays the stallholders to shut for an hour",
                                  yes="The chest paid the stallholders to shut for an hour. JUDGE watched the first awning come down, and agreed.",
                                  no="The chest paid the stallholders to shut for an hour. JUDGE said that they would only have more time to stare."),
                     party=dict(who="a", winner="b",
                                accept=f"{A} said that he had seen worse funerals for richer men.",
                                peace=f"{B} came down as near as he was allowed, and thanked {A} for the trouble.",
                                more=f"{A} kept the whole society walking behind the bier to the end, as they do for one of their own.",
                                grief=f"{A} is ashamed of the delay.",
                                effect="kehillah_din_cost_opinion_small_effect = { WHO = scope:kbd_litigant_a }")),
                 outcome=f"The bier goes the long way. {A} leads it across the crowded fair, between the stalls, and the dead man comes late to his grave.",
                 gain=["kehillah_din_gain_opinion_effect = { WHO = scope:kbd_litigant_b }"],
                 cost=["kehillah_din_cost_piety_effect = { SIZE = minor }"]),
            dict(line="“Take up the boards over the lane, and the community pays to lay them again.”",
                 flavor=f"A carpenter climbs up before the procession leaves. Under the open sky, no impurity enters {B}’s house.",
                 # neighbours: the house's floor over a shared lane
                 # way: a carpenter, paid by the community
                 skill="stewardship", way="arrangement", topic="neighbours", plus=["diligent", "patient"], minus=["impatient"],
                 flow=dict(
                     outcome="A carpenter opened the boards, and the bier went the short way under the open sky. The chest paid.",
                     agrees=["Take them up. They were half rotten anyway.",
                             "That is the first sensible thing I have heard today. Has anyone got a ladder?"],
                     objects=["For one old man’s lane? By the holidays every kohen with an upper floor will be here about his boards.",
                              "We have a bier waiting, and you are sending for a carpenter."],
                     won="This once. And write down that it was this once.",
                     held="It is clever. I do not want to pay for clever.",
                     soured="So the chest mends roofs now. Good to know. I am against it.",
                     arrange=dict(skill="stewardship", price="purse", label="Pay the carpenter myself.",
                                  tip="You pay for the work from your own purse, beside what the chest pays",
                                  yes="I said that I would pay the carpenter out of my own purse. JUDGE said that there was nothing left to argue about, then.",
                                  no="I said that I would pay the carpenter out of my own purse. JUDGE said that next time it would not be my purse."),
                     party=dict(who="keeper", winner="b",
                                accept="KEEPER held the ladder.",
                                peace=f"{B} called his thanks down from the window, and {A} lifted a hand.",
                                more="KEEPER found old planks behind the storehouse, and nobody had to buy any.",
                                grief="KEEPER has kept the carpenter’s bill, and shows it to people.",
                                effect="kehillah_din_cost_opinion_small_effect = { WHO = scope:kbd_flow_keeper }")),
                 outcome=f"A carpenter opens the boards over the lane, and the bier goes the short way under the open sky. {B} stays at home.",
                 gain=["kehillah_din_gain_opinion_effect = { WHO = scope:kbd_litigant_b }",
                       "kehillah_din_gain_opinion_effect = { WHO = scope:kbd_litigant_a }"],
                 cost=["kehillah_din_cost_gold_effect = { SIZE = minor }"]),
        ],
        loc={"kehillah_bet_din.01164.t": "The Court Records Its Ruling"},
    ),
    dict(
        n=117, file="events/kehillah_bet_din_priest_bride_events.txt", base="0117",
        title="The Priest’s Bride",
        extras=["bride"],
        cast=[hidden("kehillah_din_d_cast_match_or_create_effect = { ROLE = b OTHER = a "
                     "TRIGGER = kehillah_din_case117_groom_trigger FEMALE = 0 AGE_MIN = 18 AGE_MAX = 30 }"),
              hidden(MAKE_KOHEN_B),
              hidden("kehillah_din_case117_cast_bride_effect = yes"),
              hidden("kehillah_din_case117_cast_cousin_effect = yes")],
        desc=variants([A_COUSIN, BRIDE_MOTHER_DEAD], desc117),
        answers=[
            dict(line="“There was a bill of divorce. A kohen may not marry her.”",
                 flavor=f"The betrothal is ended, and {L} is free to marry another man.",
                 # way: the plain rule: a divorced woman is forbidden to a kohen
                 skill="learning", way="law", topic="lineage", plus=["zealous", "stubborn"], minus=["compassionate"],
                 outcome=f"The betrothal is ended, and {L} is free to marry another man. She is shamed before the congregation, and {B} goes home alone.",
                 gain=["kehillah_din_gain_piety_effect = { SIZE = minor }",
                       "kehillah_din_gain_opinion_effect = { WHO = scope:kbd_litigant_a }"],
                 cost=["kehillah_din_cost_shame_effect = { WHO = scope:kbd_bride }",
                       "kehillah_din_cost_opinion_effect = { WHO = scope:kbd_litigant_b }"]),
            dict(line="“There was no betrothal, so there was no divorce. They marry.”",
                 flavor="The wedding is set for the new month.",
                 # marriage: whether there ever was a betrothal
                 skill="diplomacy", way="reading", topic="marriage", plus=["compassionate", "trusting"], minus=["zealous"],
                 outcome=f"{B} and {L} are married, and both thank the court. Some say that it bent the law for a kohen.",
                 gain=["kehillah_din_gain_opinion_effect = { WHO = scope:kbd_litigant_b }",
                       "kehillah_din_gain_opinion_effect = { WHO = scope:kbd_bride }",
                       "kehillah_din_case117_marry_effect = yes"],
                 cost=["kehillah_din_cost_piety_effect = { SIZE = minor }"]),
            dict(line="“Write to her father’s town for the witnesses. The wedding waits until they answer.”",
                 flavor="A messenger leaves with a letter under the court’s seal.",
                 # witnesses: nothing is ruled until the witnesses are heard
                 # way: a letter for witnesses, and a delay
                 skill="stewardship", way="arrangement", topic="witnesses", plus=["patient", "diligent"], minus=["impatient"],
                 outcome=f"A messenger leaves for the town of {L}’s father with a letter under the court’s seal. Nobody is shamed today, but {B} and {L} resent the wait.",
                 gain=["kehillah_din_gain_pillar_effect = { PILLAR = stability SIZE = minor }"],
                 cost=["kehillah_din_cost_gold_effect = { SIZE = minor }",
                       "kehillah_din_cost_opinion_small_effect = { WHO = scope:kbd_litigant_b }",
                       "kehillah_din_cost_opinion_small_effect = { WHO = scope:kbd_bride }"]),
        ],
        loc={"kehillah_bet_din.01174.t": "The Court Records Its Ruling"},
    ),
]
