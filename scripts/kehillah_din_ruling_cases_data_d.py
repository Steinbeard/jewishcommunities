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
        recall="[kbd_litigant_a.GetFirstName] had blown the shofar for us that morning, as he had for twenty years. Then [kbd_litigant_b.GetFirstName] showed us a crack in the horn, stopped with pitch. The second day of the New Year was tomorrow, and it had to be blown again.",
        matter="a crack in a ram’s horn",
        desc=variants([A_CHAZZAN, B_GABBAI], desc67),
        answers=[
            dict(line=f"“The horn is unfit. Tomorrow a whole horn is blown, and {A} does not blow it.”",
                 flavor="A horn is borrowed from another house in the quarter, and a younger man blows.",
                 skill="learning", way="law", topic="high_holy_days", plus=["zealous", "just"], minus=["compassionate"],
                 flow=dict(
                     would="have a whole horn blown tomorrow, and not by [kbd_litigant_a.GetFirstName]",
                     ruled="the horn was unfit, and that a younger man should blow another",
                     outcome="On the second day a younger man stood up with a borrowed horn. It was a good clear sound, and [kbd_litigant_a.GetFirstName] heard it from the third bench.",
                     agrees=["Pitch in the crack. I saw it against the window, and so did you.",
                             "I would like to hear one tomorrow that nobody has been at with pitch."],
                     objects=["The horn is one thing. Why take it out of [kbd_litigant_a.GetFirstName]’s hands, after twenty years?",
                              "The town thinks that it heard a shofar this morning. You will send them all to bed thinking that they did not."],
                     won="Then [kbd_litigant_a.GetFirstName] chooses who blows in his place. Nobody else knows who is any good.",
                     held="[kbd_litigant_a.GetFirstName] stopped a crack with pitch. He did not steal the horn.",
                     held_hot="Change the horn, by all means. But he blows it. There is nobody else in this town who can.",
                     held_soft="[kbd_litigant_a.GetFirstName] practises for the whole month before. I hear him through the wall at night, the same call, over and over.",
                     soured="[kbd_litigant_a.GetFirstName] has blown for us for twenty years, and tomorrow he has to stand there and listen.",
                     soured_hot="Give the horn to some boy, and you will hear the difference between a crack in a horn and a mouth that cannot blow it.",
                     soured_soft="[kbd_litigant_a.GetFirstName] wiped down the horn and put it back in its cloth so carefully. I had to look at the floor.",
                     arrange=dict(skill="diplomacy", price="name", label="Go and tell him myself.",
                                  tip="You go to his house tonight, and tell him before the town hears of it",
                                  yes="I went to [kbd_litigant_a.GetFirstName]’s house that night and told him myself. He had already wrapped up the horn, and JUDGE was ready to let it rest.",
                                  no="I went to [kbd_litigant_a.GetFirstName]’s house that night and told him myself. He thanked me, and asked who it was to be. When JUDGE heard that, there was no more hope of a vote."),
                     party=dict(who="a", winner="b",
                                accept="[kbd_litigant_a.GetFirstName] had shown the younger man how to set his lip, the night before.",
                                peace=f"On the way out {B} told him that nobody had ever held the last note as he did.",
                                more="[kbd_litigant_a.GetFirstName] is teaching two boys to blow, in the storehouse, with the door shut.",
                                grief="[kbd_litigant_a.GetFirstName] stood for the blowing with his hands in his sleeves, and went home by the back lane.",
                                effect="kehillah_din_cost_shame_effect = { WHO = scope:kbd_litigant_a }")),
                 outcome=f"The horn is ruled unfit. A whole horn is borrowed from another house in the quarter, and a younger man blows it in {A}’s place.",
                 gain=["kehillah_din_gain_piety_effect = { SIZE = minor }",
                       "kehillah_din_gain_opinion_effect = { WHO = scope:kbd_litigant_b }"],
                 cost=["kehillah_din_cost_shame_effect = { WHO = scope:kbd_litigant_a }"]),
            dict(line=f"“The sound was clear, so the horn is fit. {A} blows tomorrow.”",
                 flavor=f"{A} blows, and the congregation listens closely.",
                 skill="diplomacy", way="law", topic="high_holy_days", plus=["trusting", "content"], minus=["zealous"],
                 flow=dict(
                     would="have [kbd_litigant_a.GetFirstName] blow the same horn tomorrow, since the sound was clear",
                     ruled="the sound was clear, and that [kbd_litigant_a.GetFirstName] should blow the same horn again",
                     outcome="[kbd_litigant_a.GetFirstName] blew every note of it on the second day. Nobody coughed.",
                     agrees=["I heard it at the back, and I am a little deaf.",
                             "It is an old crack, and he has blown that horn through it for years, and we were all glad to hear him."],
                     objects=["He stopped that crack with pitch and told nobody, until [kbd_litigant_b.GetFirstName] held the horn to the window.",
                              "People will be listening for the crack tomorrow. I know that I shall, God forgive me."],
                     won="[kbd_litigant_a.GetFirstName] shows the horn to the congregation first, crack and all, and they can hear for themselves.",
                     held="If the crack was nothing, why did [kbd_litigant_a.GetFirstName] not mention it?",
                     held_hot="[kbd_litigant_a.GetFirstName] knew. He stopped that crack with pitch, and he knew, and he blew it over our heads.",
                     held_soft="I would be standing there not knowing whether I had done what the day asks of me. I could not bear it, on that day.",
                     soured="There is pitch in that horn, and [kbd_litigant_a.GetFirstName] put it there, and told us nothing.",
                     soured_hot="[kbd_litigant_a.GetFirstName] had a year to buy another horn. They cost less than his hat.",
                     soured_soft="I was so moved this morning, when [kbd_litigant_a.GetFirstName] blew. Now I do not know what it was that I heard.",
                     arrange=dict(skill="diplomacy", price="name", label="Ask the oldest members.",
                                  tip="You go to the oldest members and ask whether the horn’s voice has changed",
                                  yes="I went to the four oldest men in the town and asked whether the horn had changed its voice. It was the horn that they had always heard, they told me, and JUDGE took their word for it.",
                                  no="I went to the four oldest men in the town and asked whether the horn had changed its voice. Three said no. The fourth would not say, and JUDGE went by the fourth."),
                     party=dict(who="b", winner="a",
                                accept="Afterwards [kbd_litigant_b.GetFirstName] put the horn away in its cloth, as always.",
                                peace=f"{A} showed {B} how old the pitch was, with his thumbnail, and {B} said that it was very old.",
                                more=f"{B} has bought a new horn for next year, and gave it to {A} to break in.",
                                grief=f"{B} stopped both ears on the second day, and a good many people saw it.",
                                effect="kehillah_din_cost_opinion_effect = { WHO = scope:kbd_litigant_b }")),
                 outcome=f"The horn is ruled fit. {A} blows it again on the second day, and the congregation listens closely.",
                 gain=["kehillah_din_gain_opinion_effect = { WHO = scope:kbd_litigant_a }",
                       "kehillah_din_gain_pillar_effect = { PILLAR = stability SIZE = minor }"],
                 cost=["kehillah_din_cost_opinion_effect = { WHO = scope:kbd_litigant_b }"]),
            dict(line=f"“Find a whole horn in the quarter tonight, and {A} blows it.”",
                 flavor="A family gives up its own horn, and is paid when the festival is over.",
                 # way: a borrowed horn, paid for by the chest
                 skill="stewardship", way="arrangement", topic="high_holy_days", plus=["generous", "diligent"], minus=["greedy"],
                 flow=dict(
                     would="look for a whole horn tonight, and have [kbd_litigant_a.GetFirstName] blow that",
                     ruled="a whole horn should be found that night, and that [kbd_litigant_a.GetFirstName] should blow it",
                     outcome=f"A family by the gate gave up its own horn, and {A} blew it on the second day. It was pitched higher than ours, and the children looked round.",
                     agrees=["Nobody is shamed by it, and everybody hears a horn. I wish that every case were like that.",
                             "I know a house with one. They use it to call in the goats."],
                     objects=["If that horn is good, let him blow it. If it is not, let us say so.",
                              "It is dark, and people are at their tables. I would be ashamed to go knocking for a horn tonight."],
                     won="Bring [kbd_litigant_a.GetFirstName] a whole horn. But let him tell the town why it is a different one.",
                     held="We were asked about the horn that he blew this morning. Finding another one is not an answer.",
                     held_hot="Was this morning’s good or was it not? People are walking home, and they want to know if they have to come back.",
                     held_soft="I would be thinking all night about the ones who will not be there tomorrow, and only heard the first.",
                     soured="Half the town is asking whether it heard a shofar today, and nobody has told them.",
                     soured_hot="Say that this morning’s horn was good, or say that it was bad! You are sending the beadle out to look for a third thing.",
                     soured_soft="There was an old woman carried in this morning to hear it. She will not be carried in twice.",
                     arrange=dict(skill="stewardship", price="name", label="Knock on the doors myself.",
                                  tip="You go out tonight and ask for a horn at each house",
                                  yes="I went out with the beadle and asked at every door. At the ninth there was a horn, and JUDGE came out into the street to look at it.",
                                  no="I went out with the beadle and asked at every door. At the ninth there was a horn. JUDGE asked what [kbd_litigant_a.GetFirstName] thought of it, and I had not been to ask him."),
                     party=dict(who="keeper", winner="a",
                                accept="KEEPER waited until the festival was over, and then paid them more than they had asked.",
                                peace="[kbd_litigant_b.GetFirstName] held the new horn up to the window before [kbd_litigant_a.GetFirstName] had it, and gave it to him.",
                                more="KEEPER has bought us a horn for good, and keeps it wrapped in wool.",
                                grief="KEEPER has asked us twice whether the old horn can be sold.",
                                effect="kehillah_din_cost_opinion_small_effect = { WHO = scope:kbd_flow_keeper }")),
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
        recall="The whole town’s matzah had been baked in [kbd_litigant_a.GetFirstName]’s oven. [kbd_litigant_b.GetFirstName] told us that it had never been heated until it glowed, and there might be leaven in the walls. [kbd_litigant_a.GetFirstName] had fired it all morning. The seder was that night.",
        matter="an oven that may not have glowed",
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
                 flow=dict(
                     would="have all of the matzah baked again before dark",
                     ruled="the oven had not been made fit, and that the matzah must be baked again",
                     outcome="There was flour in the street by noon. Every household kneaded through the afternoon, and the seder started with the stars well up.",
                     agrees=["There may be crumbs in that wall, and everyone in this town would be eating from it tonight. We have to bake again.",
                             "We have until dark. My house can start now."],
                     objects=["A whole town, baking between now and sunset. Somebody’s dough will stand too long, and I am frightened of that.",
                              "And where is the flour to come from? There are houses here with none left. I went round some of them yesterday."],
                     won="What am I doing sitting here? Who has a rolling pin?",
                     held="You give the order very easily. It is a great deal to ask of people today.",
                     held_hot="Look at the sun! Go home and tell your own kitchen first, and then come back and tell me that it can be done.",
                     held_soft="My wife has been on her feet since before it was light, and I am to walk in and tell her that it was for nothing.",
                     soured="There are houses here where that matzah is all that they have for tonight.",
                     soured_hot="Every woman in this town will be on her knees at that oven until dark, and not one of them was in this room.",
                     soured_soft="Somebody will hurry, and burn a hand, or let the dough stand too long. I am frightened for all of them.",
                     arrange=dict(skill="stewardship", price="chest", label="Give out flour at the door.",
                                  tip="The chest gives flour and wood to every household at once",
                                  yes="The chest opened the flour store and gave it out at the door. JUDGE took a sack like everybody else, and went home with it.",
                                  no="The chest opened the flour store and gave it out at the door. But JUDGE had counted the hours, and there were not enough of them."),
                     party=dict(who="a", winner="b",
                                accept=f"{A} had the oven glowing by the second hour, and stood aside for anyone to look.",
                                peace=f"{B} brought [kbd_litigant_b.GetHerHis] own dough to {A}’s oven, before any of the others.",
                                more=f"{A} baked for the houses that had nobody to knead, and ate last.",
                                grief=f"{A} sat on the step all that afternoon, and watched the others burn theirs.",
                                effect="kehillah_din_cost_opinion_small_effect = { WHO = scope:kbd_litigant_a }")),
                 outcome="The oven is ruled unfit, and the matzah is given away. Every household kneads through the afternoon, and the seder starts late.",
                 gain=["kehillah_din_gain_piety_effect = { SIZE = minor }",
                       "kehillah_din_gain_opinion_effect = { WHO = scope:kbd_litigant_b }"],
                 cost=["kehillah_din_cost_gold_effect = { SIZE = minor }",
                       "kehillah_din_cost_pillar_effect = { PILLAR = stability SIZE = minor }"]),
            dict(line=f"“{A} fired it all morning. The matzah is fit.”",
                 flavor="The baskets go home as they are.",
                 skill="diplomacy", way="reading", topic="pesach", plus=["trusting", "content"], minus=["paranoid"],
                 flow=dict(
                     would="pass the matzah as it is, since [kbd_litigant_a.GetFirstName] fired the oven all morning",
                     ruled="the oven had been fired all morning, and that the matzah was fit",
                     outcome="The baskets went home as they were. The seder started on time, and the little ones were still awake for the questions.",
                     agrees=["A whole morning’s fire. There is nothing left in that wall but soot.",
                             f"{A} has baked for us all these years, and nobody looked into the oven until today."],
                     objects=["Did that oven glow? I am not asking how long it burned. Did anyone see it glow?",
                              "There are houses that will eat nothing tonight sooner than eat that matzah. You will know them tomorrow by their faces."],
                     won="I asked [kbd_litigant_a.GetFirstName] what color the oven stones had been, and was told white. That is enough for me.",
                     held="Nobody has told me that the oven glowed. I have been listening for it.",
                     held_hot="It is a plain question. Did it glow? If nobody can say yes, then nobody eats it.",
                     held_soft="I would have to sit there tonight and put it in my little one’s mouth. I would not be sure.",
                     soured="By midnight the whole town will have eaten that matzah, and nobody has told me that the stones were white.",
                     soured_hot="A whole winter of bread in those walls, and a broom, and a morning’s fire. I want to hear that they glowed!",
                     soured_soft="I know how late it is. It frightens me too. I am more frightened of the bread.",
                     arrange=dict(skill="stewardship", price="name", label="Look into the oven myself.",
                                  tip="You climb in with a lamp and look at the walls",
                                  yes="I took off my coat and went into the oven with a lamp. JUDGE ran a finger down my sleeve when I came out, found only ash, and gave way.",
                                  no="I took off my coat and went into the oven with a lamp. All that I could swear to was that the walls were black, and JUDGE wanted more than that."),
                     party=dict(who="b", winner="a",
                                accept="[kbd_litigant_b.GetFirstName] ate the matzah, and found it a little burnt.",
                                peace=f"{A} had sent a basket round to {B}’s door with the blackest pieces on top.",
                                more=f"{B} has promised to stand there next year from the first log, and watch the stones.",
                                grief=f"{B} ate bitter herbs and an egg, and told the table why.",
                                effect="kehillah_din_cost_opinion_effect = { WHO = scope:kbd_litigant_b }")),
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
                 flow=dict(
                     would="have the matzah baked again, and make [kbd_litigant_a.GetFirstName] pay for it",
                     ruled="the matzah must be baked again, and that [kbd_litigant_a.GetFirstName] should pay for the flour and the wood",
                     outcome=f"Everything was baked again, and {A} stood at the court’s table and counted out the price of the flour and the wood.",
                     agrees=[f"{A} knew about the winter’s bread. A baker is the one person who should.",
                             "There is flour to be bought, and there are people who cannot buy it twice."],
                     objects=[f"{A} swept that oven and fired it from dawn. What is the fine for, getting up early?",
                              "If [kbd_litigant_a.GetFirstName] gives up the oven after this, I do not know who will bake for us next year."],
                     won="[kbd_litigant_a.GetFirstName] pays, then. But [kbd_litigant_a.GetFirstName] has to sit down to a seder tonight as well, so leave enough for that.",
                     held=f"I saw the soot on {A}’s arms. I cannot call that carelessness.",
                     held_hot="[kbd_litigant_a.GetFirstName] was up at that oven before any of us had turned over in bed. And there is a fine for it.",
                     held_soft="[kbd_litigant_a.GetFirstName] looked so tired. I kept wanting to say that somebody should bring a chair.",
                     soured="[kbd_litigant_a.GetFirstName] has baked for this town every year, and this is the first time that anybody asked about the stones.",
                     soured_hot="Who stood there and watched the oven, and never opened his mouth until it was all baked? Charge the wood to that one.",
                     soured_soft="People were all shouting on the stairs, and [kbd_litigant_a.GetFirstName] was standing in the middle of it with flour up to the elbows.",
                     arrange=dict(skill="stewardship", price="purse", label="Pay for the wood myself.",
                                  tip="You pay for the wood, and leave the baker only the flour",
                                  yes="I paid for the wood myself, and left [kbd_litigant_a.GetFirstName] the flour. [kbd_litigant_a.GetFirstName] could bear that much, and told us so before JUDGE had to ask.",
                                  no="I paid for the wood myself, and left [kbd_litigant_a.GetFirstName] the flour. JUDGE did not care who paid for the wood, when [kbd_litigant_a.GetFirstName] had been called careless in front of the whole town."),
                     party=dict(who="a", winner="b",
                                accept=f"{A} asked for the brooms back, and started on the oven again.",
                                peace="[kbd_litigant_b.GetFirstName] put in for a sack of the flour, and told us that it was for [kbd_litigant_b.GetHerHis] own household anyway.",
                                more=f"{A} baked the second time for nothing, and it came out better than the first.",
                                grief="After the holiday the price of a loaf went up, and it has stayed up.",
                                effect="kehillah_din_cost_opinion_effect = { WHO = scope:kbd_litigant_a }")),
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
        recall="[kbd_litigant_a.GetFirstName] had built a sukkah in the courtyard that [kbd_litigant_a.GetSheHe] shared with [kbd_litigant_b.GetFirstName], right across [kbd_litigant_b.GetFirstName]’s door. The festival began at sunset. [kbd_litigant_a.GetFirstName] told us that there was nowhere else to build, and [kbd_litigant_b.GetFirstName] that half of the ground was [kbd_litigant_b.GetHerHis] own.",
        matter="a door with a sukkah across it",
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
                 flow=dict(
                     would="let the sukkah stand where it is for the seven days",
                     ruled="the sukkah should stand for the seven days, and then come down",
                     outcome="All that week [kbd_litigant_b.GetFirstName] went in and out under the branches, bent double.",
                     agrees=["It is seven days. My brother stayed with us longer than that.",
                             "There is no time to build another. The sun is on the wall already."],
                     objects=["[kbd_litigant_b.GetFirstName] has to climb through a hedge to get to bed. Suppose there were a fire.",
                              "[kbd_litigant_b.GetFirstName] came to us before sunset because there was still time to do something about the door."],
                     won="Let the sukkah stand. But [kbd_litigant_a.GetFirstName] ties the branches back from that door, before anything else is done tonight.",
                     held="That is a neighbor walled up for a week, and we are to say that nothing was taken.",
                     held_hot="It is [kbd_litigant_b.GetFirstName]’s door! You do not build in front of a person’s door. I do not care what for.",
                     held_soft="I keep trying to picture an old woman getting through those branches with a lamp in her hand.",
                     soured="[kbd_litigant_b.GetFirstName] will be going in and out on hands and knees until the holiday is over.",
                     soured_hot="Let [kbd_litigant_a.GetFirstName] sit in it for a week, and get the soup in and out through the branches.",
                     soured_soft="If somebody in that house is taken ill in the night, how do we bring anybody in to them?",
                     arrange=dict(skill="diplomacy", price="purse", label="Feed the neighbors in mine.",
                                  tip="You have the neighbor’s household to eat in your own sukkah all week",
                                  yes="I asked [kbd_litigant_b.GetFirstName]’s household to eat in my own sukkah for the week. [kbd_litigant_b.GetFirstName] had the better of it, JUDGE decided, and let the thing stand.",
                                  no="I asked [kbd_litigant_b.GetFirstName]’s household to eat in my own sukkah for the week. JUDGE went to look at the door, and [kbd_litigant_a.GetFirstName]’s wall was where it had been."),
                     party=dict(who="b", winner="a",
                                accept=f"By the third day {B} had stopped ducking.",
                                peace=f"{A} hung a lamp at {B}’s end, so that nobody should trip over the poles.",
                                more=f"On the last night {B} helped to take it down, and stacked the poles by [kbd_litigant_b.GetHerHis] own wall for next year.",
                                grief=f"{B} swept every leaf back across the line, every morning.",
                                effect="kehillah_din_cost_opinion_effect = { WHO = scope:kbd_litigant_b }")),
                 outcome=f"The sukkah stands for the seven days. {B} goes in and out through the branches all week.",
                 gain=["kehillah_din_gain_piety_effect = { SIZE = minor }",
                       "kehillah_din_gain_opinion_effect = { WHO = scope:kbd_litigant_a }"],
                 cost=["kehillah_din_cost_opinion_effect = { WHO = scope:kbd_litigant_b }"]),
            dict(line=f"“Both households eat in it, and {B}’s door is cleared.”",
                 flavor=f"{A} moves one wall back an arm’s length, and {B} brings {B_HIS} table.",
                 # way: a compromise between neighbours
                 skill="diplomacy", way="arrangement", topic="neighbours", plus=["gregarious", "forgiving"], minus=["shy"],
                 flow=dict(
                     would="clear the door, and have both households eat in the one sukkah",
                     ruled="both households should eat in the sukkah, and that [kbd_litigant_b.GetFirstName]’s door must be cleared",
                     outcome=f"{A} moved one wall back an arm’s length, and {B} carried a table in under the branches. It was a tight fit for both households.",
                     agrees=["One roof and two tables. It will be warmer that way.",
                             "If they can bear it, so can I. My mother always said that a sukkah should be crowded."],
                     objects=["[kbd_litigant_a.GetFirstName] and [kbd_litigant_b.GetFirstName] could not agree about a door, and you want them to agree about the soup.",
                              "If [kbd_litigant_a.GetFirstName] moves a wall now, the whole sukkah may come down, and then nobody has one tonight."],
                     won="Let them try sharing it. I live close by, and I will look in.",
                     held="[kbd_litigant_a.GetFirstName] and [kbd_litigant_b.GetFirstName] will be back here on the second day, and it will be worse than it is now.",
                     held_hot="[kbd_litigant_a.GetFirstName] and [kbd_litigant_b.GetFirstName] have not had a good word for each other since the spring. Seven days! I would not give it one supper.",
                     held_soft="I have sat at a table like that. The children stop talking, and everyone looks at the bread.",
                     soured="[kbd_litigant_b.GetFirstName] asked for a way in at the door, and has been given a week of suppers with [kbd_litigant_a.GetFirstName].",
                     soured_hot="When the first bowl goes over somebody’s head, do not send for me.",
                     soured_soft="[kbd_litigant_a.GetFirstName] and [kbd_litigant_b.GetFirstName] will be polite until the lamps are lit. After that I am afraid for them.",
                     arrange=dict(skill="diplomacy", price="name", label="Sit between them.",
                                  tip="You eat the first night’s meal with them, in the middle",
                                  yes="I promised to sit between them on the first night. JUDGE thought that somebody had better.",
                                  no="I promised to sit between them on the first night. It was the other six that worried JUDGE."),
                     party=dict(who="a", winner="b",
                                accept=f"{A} gave {B} the side out of the wind.",
                                peace=f"On the fourth night it rained, and they ran for {B}’s house together with the pots.",
                                more=f"{A} has drawn a plan for next year, with two doors.",
                                grief=f"{A} says that {B} snores.",
                                effect="kehillah_din_cost_opinion_small_effect = { WHO = scope:kbd_litigant_a }")),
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
                 flow=dict(
                     would="let the sukkah stand, and have [kbd_litigant_a.GetFirstName] pay [kbd_litigant_b.GetFirstName] for the ground",
                     ruled="the sukkah should stand, and that [kbd_litigant_a.GetFirstName] should pay [kbd_litigant_b.GetFirstName] for the use of the ground",
                     outcome=f"The price was agreed with the sun already on the rooftops. {A} paid it, and lit the lamp.",
                     agrees=[f"Half of that yard is {B}’s, and I think that people take these things better when they have been paid something.",
                             "Set the price quickly. I have my own branches to tie down."],
                     objects=["Rent, for a sukkah? Next they will be charging each other for the shade.",
                              f"{B} did not ask us for money. {B} asked to be able to get in at the door."],
                     won="A small price for the ground, then, and let it be paid before the holiday comes in.",
                     held="My father built against the neighbor’s wall for thirty years, and the neighbor brought the nails. Nobody spoke of money.",
                     held_hot="You can pay as much as you like, and the door is still behind a wall of branches.",
                     held_soft="[kbd_litigant_a.GetFirstName] and [kbd_litigant_b.GetFirstName] will remember what it cost, all their lives. They have to live in that yard.",
                     soured="[kbd_litigant_b.GetFirstName] will have a handful of coppers, and will still have to climb in over the poles.",
                     soured_hot="A sukkah is a commandment. You do not rent out the ground from under a commandment.",
                     soured_soft="We used to borrow poles from each other all down the street, and nobody counted them.",
                     arrange=dict(skill="stewardship", price="name", label="Pace out the yard myself.",
                                  tip="You measure the two halves and name a price for the ground it covers",
                                  yes="I paced out the yard with my robe tucked up, and named a price by the cubit. It was so small that JUDGE had no quarrel with it.",
                                  no="I paced out the yard with my robe tucked up, and named a price by the cubit. JUDGE was afraid that now it had a price, it would be asked for every year."),
                     party=dict(who="a", winner="b",
                                accept=f"{A} paid it, and wished {B} a good holiday.",
                                peace="[kbd_litigant_b.GetFirstName] spent the money on a melon, and brought the melon.",
                                more=f"{A} cut the branches back from the door as well, though nobody had put that in the price.",
                                grief=f"{A} had the exact ground marked off with string, and nobody of {B}’s might lean on it.",
                                effect="kehillah_din_cost_opinion_effect = { WHO = scope:kbd_litigant_a }")),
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
        recall="[kbd_litigant_a.GetFirstName] and the other refugees prayed with us now that their town was burned. On the Ninth of Av they wanted to sit on the floor and sing their own poet’s laments. [kbd_litigant_b.GetFirstName] spoke for our elders, who keep to ours.",
        matter="people whose town has burned",
        desc=variants([B_GABBAI], desc76),
        answers=[
            dict(line="“In this town, the town’s custom. They read with us.”",
                 flavor="The refugees sit on the benches, and say nothing.",
                 # way: the plain rule: the custom of the place
                 skill="learning", way="law", topic="fasts", plus=["stubborn", "just"], minus=["compassionate"],
                 flow=dict(
                     would="keep the fast by our own custom, and have the refugees read with us",
                     ruled="the fast should be kept by the town’s custom, and that the refugees should read with us",
                     outcome="We read the laments of this town. The refugees sat on the benches with the rest of us, and their half of the room was silent.",
                     agrees=["A guest does not move the furniture. I am sorry for them, and that is still so.",
                             "My children will have to keep this fast after me. I want them to know one way of doing it."],
                     objects=["Those laments are the only thing they carried out of the fire. You would have them keep quiet on that day, of all days?",
                              "We are going to mourn a burned house, and tell the people whose house burned to follow along."],
                     won="Our custom, then. And afterwards I am going to go and sit with them.",
                     held="It is their own town that the refugees would be weeping for. I will not hand them our page.",
                     held_hot="Those people had a synagogue in the spring. They know very well what they are mourning, and they do not need our book for it.",
                     held_soft="One of the women sings those laments to herself while she washes. I have stopped on the stairs to listen.",
                     soured="The refugees got out with some children and that one poet, and we have asked them not to sing him.",
                     soured_hot="I will tell you what I will do on the fast. I will sit on the floor, with them, and let anyone say a word to me.",
                     soured_soft="The refugees will do as we ask. They have nowhere else to go, and they know it.",
                     arrange=dict(skill="stewardship", price="purse", label="Have their laments written down.",
                                  tip="You pay a scribe to copy the refugees’ laments into the community’s book",
                                  yes="I paid a scribe to take down their laments and put them in our book. The first page was passed along the bench, and JUDGE read it twice.",
                                  no="I paid a scribe to take down their laments and put them in our book. [kbd_litigant_a.GetFirstName] gave him the first line, and then would not go on."),
                     party=dict(who="a", winner="b",
                                accept=f"{A} sat beside {B}, and followed with a finger.",
                                peace=f"In the evening {B} asked {A} to say one of theirs, and they sat on the step until it was finished.",
                                more=f"{A} has learned our laments by heart, and teaches them to the children who came out of the fire with [kbd_litigant_a.GetHerHim].",
                                grief="At midday on the fast [kbd_litigant_a.GetFirstName] took them all down to the river, and we could hear them singing from the walls.",
                                effect="kehillah_din_cost_opinion_effect = { WHO = scope:kbd_litigant_a }")),
                 outcome=f"The fast keeps the town’s custom. The refugees sit on the benches beside {B}, and say nothing.",
                 gain=["kehillah_din_gain_pillar_effect = { PILLAR = stability SIZE = minor }",
                       "kehillah_din_case76_elders_gain_effect = yes",
                       "kehillah_din_gain_opinion_effect = { WHO = scope:kbd_litigant_b }"],
                 cost=["kehillah_din_case76_refugees_cost_effect = yes",
                       "kehillah_din_cost_opinion_effect = { WHO = scope:kbd_litigant_a }"]),
            dict(line="“Both laments are read, theirs after ours.”",
                 flavor="The service runs past noon.",
                 skill="diplomacy", way="law", topic="prayer", plus=["compassionate", "patient"], minus=["impatient"],
                 flow=dict(
                     would="read the refugees’ laments as well as our own",
                     ruled="both laments should be read, theirs after ours",
                     outcome="Theirs came after ours, and it was past noon when their reader closed the book. The benches were half empty by then, and the floor was full.",
                     agrees=["Read them both. It is a fast. Nobody is going home to dinner.",
                             "I should like to hear them. I knew that town."],
                     objects=["My father is eighty, and fasting. You want another two hours of laments out of him.",
                              "And which laments do we read first next year, and the year after? It is never only once."],
                     won="We begin earlier, and the old ones may go home after the first laments.",
                     held="There were people carried out of the fast last year, and that was with one set of laments.",
                     held_hot="Until past noon, in Av, without a drop of water. Whoever wants that has never sat by the wall where the sun comes in.",
                     held_soft="My father will not leave before the end. He would be ashamed to. I am afraid of what it will do to him.",
                     soured="There are people of eighty on those benches, and they will not get up while anyone is still reading.",
                     soured_hot="Somebody will faint. Somebody always does! And then which poet do we stop for?",
                     soured_soft="I carried an old man home last year. He weighed no more than a coat.",
                     arrange=dict(skill="diplomacy", price="name", label="Ask the elders to shorten ours.",
                                  tip="You go to the elders and ask them to leave out some of the town’s laments",
                                  yes="I went to the elders and asked them to leave out four of our laments. They gave me three, and JUDGE took that for a wonder.",
                                  no="I went to the elders and asked them to leave out four of our laments. The eldest told me to leave his house, and JUDGE took his part."),
                     party=dict(who="b", winner="a",
                                accept=f"{B} stayed until the last line.",
                                peace=f"{B} asked {A} who their poet had been, and got the whole story, which took until evening.",
                                more=f"{B} found their reader a low bench to put his book on.",
                                grief="[kbd_litigant_b.GetFirstName] got up when our laments were done, and eleven others got up too.",
                                effect="kehillah_din_cost_opinion_effect = { WHO = scope:kbd_litigant_b }")),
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
                 flow=dict(
                     would="give the refugees the study house for the fast, with their own reader",
                     ruled="the refugees should keep their custom in the study house, with their own reader",
                     outcome="There were lamps in the study house that night. With the windows open, you could hear the two laments run into each other across the yard.",
                     agrees=["Each can weep as he was taught, and nobody has to take a vote about it.",
                             "The study house is empty that night in any case, and I would be glad to think of somebody sitting in it."],
                     objects=["On the fast, of all days, you want to send half of us across the yard.",
                              "They will want their own reader after this, and their own ark. I shall be sorry. I have got used to seeing them here."],
                     won="Leave the doors open between the two rooms. I do not want it looking like a wall.",
                     held="The refugees have been put out of one synagogue already.",
                     held_hot="We took them in. Now we are showing them which room.",
                     held_soft="The refugees will thank us for it, and carry their own benches over. I do not want to see that.",
                     soured="We say that we weep for one house that day, and we are going to do it in two.",
                     soured_hot="In the spring I gave up half my bench to one of the refugees. I want him back on it.",
                     soured_soft="One of the children has been sitting beside me since the summer. I suppose that he will have to go too.",
                     arrange=dict(skill="diplomacy", price="name", label="Sit in both rooms.",
                                  tip="You spend the first half of the fast in one room and the second in the other",
                                  yes="I promised to sit the first half of the fast in one room and the second in the other. If I did that, JUDGE would do the same the other way about, and we should meet in the yard.",
                                  no="I promised to sit the first half of the fast in one room and the second in the other. Whichever I began in, the other would see me come late, and JUDGE had thought of that before I did."),
                     party=dict(who="keeper", winner="a",
                                accept="KEEPER trimmed the lamps, and sat down on the floor with them to listen.",
                                peace=f"When it was over {A} and {B} came out into the yard at the same time, and stood there for a while.",
                                more="KEEPER paid their reader twice what was agreed.",
                                grief="KEEPER has put the oil down in the accounts as two towns’ worth.",
                                effect="kehillah_din_cost_opinion_small_effect = { WHO = scope:kbd_flow_keeper }")),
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
        recall="[kbd_litigant_b.GetFirstName], a kohen, asked for the three cuts of every slaughtered cow that the Torah gives to the priests. [kbd_litigant_a.GetFirstName], the slaughterer, told us that nobody here had given them in living memory. [kbd_litigant_b.GetFirstName] had gone without for thirty years.",
        matter="an old man and his cut of beef",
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
                 flow=dict(
                     would="have [kbd_litigant_a.GetFirstName] give [kbd_litigant_b.GetFirstName] the priest’s cuts from every cow",
                     ruled="the portions should be given here, as in every land",
                     outcome=f"{A} set aside the foreleg, the cheeks and the maw, and {B} came for them with a basket bought for the purpose. Meat is a penny dearer.",
                     agrees=["It is written, and he has waited thirty years for someone to say so.",
                             "My butcher will cry about it. He cries about everything."],
                     objects=["Nobody ever asked for those cuts in my time. I do not see how [kbd_litigant_a.GetFirstName] can be blamed for that.",
                              "The price of those cuts comes out of the poor man’s pot in the end. The butchers are not going to pay for it."],
                     won="From now on, then, and nobody digs up the last thirty years.",
                     held="If those cuts were owed, they have been owed since my grandfather’s time, and he never said a word.",
                     held_hot="A penny on every pound, so that one man can have a foreleg. Go and tell that to the women at the stall.",
                     held_soft="There is a family by the bridge that buys the shins on a Friday. It will be a penny too much for them.",
                     soured="The price of meat goes up tomorrow, and it goes up for the ones who buy the least of it.",
                     soured_hot="My grandfather was a judge here, and my father. Were they thieves, the two of them?",
                     soured_soft="[kbd_litigant_a.GetFirstName] went quite white. Nobody had ever told [kbd_litigant_a.GetFirstName] that there was anything to give.",
                     arrange=dict(skill="diplomacy", price="name", label="Go round the butchers.",
                                  tip="You go round the butchers’ stalls and ask them to hold their prices for a season",
                                  yes="I went round the butchers’ stalls, and they promised to hold their prices until the autumn. They had to promise it again in front of JUDGE.",
                                  no="I went round the butchers’ stalls, and they promised to hold their prices until the autumn. JUDGE had heard them promise such things before, and did not believe it."),
                     party=dict(who="a", winner="b",
                                accept="[kbd_litigant_a.GetFirstName] had wrapped the cuts in clean leaves.",
                                peace=f"{B} sends the shins back to {A}’s house, because he cannot eat so much alone.",
                                more="[kbd_litigant_a.GetFirstName] has told [kbd_litigant_b.GetFirstName] which days to come, and cuts generously.",
                                grief="[kbd_litigant_a.GetFirstName] leaves the cuts on his step, and does not knock.",
                                effect="kehillah_din_cost_opinion_small_effect = { WHO = scope:kbd_litigant_a }")),
                 outcome=f"The portions are given. From now on {A} sets aside the foreleg, the cheeks and the maw for {B}, and the butchers raise their prices.",
                 gain=["kehillah_din_gain_piety_effect = { SIZE = minor }",
                       "kehillah_din_gain_opinion_effect = { WHO = scope:kbd_litigant_b }"],
                 cost=["kehillah_din_cost_earnings_effect = { SIZE = minor }"]),
            dict(line="“The custom here is not to give them, and it stands.”",
                 flavor=f"{B} goes home with nothing.",
                 # way: holds a local custom against the plain law
                 skill="diplomacy", way="reading", topic="tithes", plus=["content", "cynical"], minus=["zealous"],
                 flow=dict(
                     would="keep to the custom here, and give [kbd_litigant_b.GetFirstName] no portions",
                     ruled="the custom here was not to give the portions, and that it stood",
                     outcome=f"{B} went home with nothing, by way of the butchers’ row, where they were all very polite to him.",
                     agrees=["I never heard of its being given here. Neither did my father, and he knew everybody’s business.",
                             "He has managed without it for thirty years, and there are people here who can hardly buy meat as it is."],
                     objects=["The Torah says to give those cuts to him. I am waiting to hear what this town has that is older.",
                              "[kbd_litigant_b.GetFirstName] put up with it for thirty years and never raised his voice. I do not like what we are telling him."],
                     won="If it has always been so, then let it be so. But I want [kbd_litigant_b.GetFirstName] told that he was right to ask.",
                     held="So we forgot the priest’s portion for a hundred years, and now it is a custom.",
                     held_hot="It is a verse! You cannot have a custom against a verse. Read it to me again and tell me where it says “except here”.",
                     held_soft="[kbd_litigant_b.GetFirstName] knows the verse by heart. He said it to us so politely, as if it might be news.",
                     soured="[kbd_litigant_b.GetFirstName] asked for what is written there, and he is going home with an empty basket.",
                     soured_hot="Thirty years [kbd_litigant_b.GetFirstName] let us off, and we have told him that he may go on doing it.",
                     soured_soft="[kbd_litigant_b.GetFirstName] folded up the basket. He had brought it with him, to be ready.",
                     arrange=dict(skill="diplomacy", price="purse", label="Have him to my own table.",
                                  tip="You have the old man to eat meat at your table every week",
                                  yes="I promised him meat at my table every week. He would sooner have that than a foreleg, JUDGE thought, and gave in.",
                                  no="I promised him meat at my table every week, and he bowed to me. He had not come to us for a dinner. JUDGE was angry on his behalf."),
                     party=dict(who="b", winner="a",
                                accept="[kbd_litigant_b.GetFirstName] had wanted to hear it from a court once, he told us, either way.",
                                peace=f"{A} saved him a piece of brisket for the Sabbath, and charged him what it cost.",
                                more="[kbd_litigant_b.GetFirstName] has taught the butchers’ children the verse, since nobody else was going to use it.",
                                grief="[kbd_litigant_b.GetFirstName] recites that verse, very slowly, whenever [kbd_litigant_a.GetFirstName] is in the room.",
                                effect="kehillah_din_cost_opinion_effect = { WHO = scope:kbd_litigant_b }")),
                 outcome=f"The custom stands, and the portions are not given. {B} goes home with nothing, and {A} and the butchers keep their prices.",
                 gain=["kehillah_din_gain_opinion_effect = { WHO = scope:kbd_litigant_a }"],
                 cost=["kehillah_din_cost_opinion_effect = { WHO = scope:kbd_litigant_b }"]),
            dict(line=f"“The community buys the portions from the butchers, and gives them to {B}.”",
                 flavor="The butchers are paid from the chest.",
                 # charity: the community buys them for him
                 # way: the community buys the portions
                 skill="stewardship", way="arrangement", topic="charity", plus=["generous", "patient"], minus=["greedy"],
                 flow=dict(
                     would="buy the priest’s cuts out of the chest, and give them to [kbd_litigant_b.GetFirstName]",
                     ruled="the community should buy the portions and give them to [kbd_litigant_b.GetFirstName]",
                     outcome=f"The chest paid the butchers, and {B} walked home with the foreleg under one arm.",
                     agrees=["He gets it, they get paid, and I can still afford tongue.",
                             "He is an old man, and it is a few cuts of meat. Let him have them."],
                     objects=["Those cuts are supposed to be a gift to him. You have made it a purchase from us.",
                              "[kbd_litigant_b.GetFirstName] is not the only kohen in this town. If we buy the cuts for one, the others may come, and I do not know what we would tell them."],
                     won="Let a butcher put the meat into his hands, at least, whoever has paid.",
                     held="That chest is for people who have nothing. I will not open it for a priest’s cut of beef.",
                     held_hot="The one who slaughters is the one who gives. That is all there is to it, and [kbd_litigant_a.GetFirstName] has been let off.",
                     held_soft="[kbd_litigant_b.GetFirstName] asked for a gift, and we are giving him alms. I think that he will know the difference.",
                     soured="There are people on that list who have not tasted meat since the holidays, and we are buying a foreleg.",
                     soured_hot="[kbd_litigant_a.GetFirstName] owes it, the poor pay for it, and [kbd_litigant_b.GetFirstName] is to be grateful. I never saw a thing stood so neatly on its head.",
                     soured_soft="[kbd_litigant_b.GetFirstName] asked us whose gift it would be, and nobody answered him.",
                     arrange=dict(skill="stewardship", price="chest", label="Pay a season ahead.",
                                  tip="The chest pays the butchers for the whole season at once, at a better price",
                                  yes="I had the chest pay for the whole season at once, and got the cuts for less. JUDGE ran down the figures, and they were good figures.",
                                  no="The chest would pay for the whole season at once, and get the cuts for less. But a gift to the priests ought not to be bargained over, and JUDGE would not have it."),
                     party=dict(who="keeper", winner="b",
                                accept="KEEPER picked out the first foreleg, and took some trouble over it.",
                                peace=f"{A} showed {B} how to dress the maw, which nobody living had ever cooked.",
                                more="KEEPER went and ate it with him, so that he should not have to eat alone.",
                                grief="KEEPER has asked to be told the names of all the cows.",
                                effect="kehillah_din_cost_opinion_small_effect = { WHO = scope:kbd_flow_keeper }")),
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
        recall="A stranger had died, and [kbd_litigant_a.GetFirstName]’s burial society had to carry him to the cemetery. The short way ran under [kbd_litigant_b.GetFirstName]’s house. He is a kohen, and could not stay at home while a body passed beneath his roof. The long way went through the fair.",
        matter="a dead man with nobody of his own",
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
                     would="take the dead man the short way, and have [kbd_litigant_b.GetFirstName] leave his house for the hour",
                     ruled="the body should go the short way, and [kbd_litigant_b.GetFirstName] leave his house for the hour",
                     outcome=f"The bier went by under {B}’s rooms while he waited at the end of the lane.",
                     agrees=["An hour at the end of the lane. I have waited longer for a loaf.",
                             "Yes, and quickly. The man has been lying there since last night."],
                     objects=["[kbd_litigant_b.GetFirstName] is an old man, and it is his own door. You would put him out of it like a cat.",
                              "Do this once, and [kbd_litigant_b.GetFirstName] will be standing out there every time somebody dies."],
                     won="An hour, then. But somebody brings him a stool.",
                     held="Find someone else to tell an old man to stand in the street. I will not.",
                     held_hot="It is his house. He does not have to stand in the lane for anybody, living or dead.",
                     held_soft="He will go if we ask him. He will say that it is nothing, and he will stand there with his bad leg.",
                     soured="[kbd_litigant_b.GetFirstName] is an old man, and we have put him out in the lane to wait for a funeral.",
                     soured_hot="I would have taken the boards up with my own hands before I moved that old man one step.",
                     soured_soft="[kbd_litigant_b.GetFirstName] was looking for his other glove when I left. His hands were not good.",
                     arrange=dict(skill="diplomacy", price="name", label="Go and ask him myself.",
                                  tip="You go to the kohen’s door and ask, with the whole lane looking on",
                                  yes=f"I went to {B}’s door and asked. He was already reaching for his coat, and JUDGE let the matter go.",
                                  no=f"I asked at {B}’s door, with the whole lane looking on. JUDGE wanted to know what else he could have said."),
                     party=dict(who="b", winner="a",
                                accept=f"{B} followed it, some way behind, as far as the town wall.",
                                peace=f"{A} came by in the evening to tell {B} where the stranger lies.",
                                more=f"The shroud was {B}’s gift, and he asked us not to mention it.",
                                grief=f"{B} has kept his shutters closed on that side ever since.",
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
                     would="take the dead man the long way round, through the fair",
                     ruled="the body should go the long way, through the fair",
                     outcome="The bier crossed the fair between the stalls, and it was nearly dark when they reached the grave.",
                     agrees=["The stranger is in no hurry any more. Go around.",
                             "I know the warden. He will grumble, and then he will clear the middle row."],
                     objects=["Past the pie-sellers and the man with the bear? The poor man had nobody, and now he gets them.",
                              "They will be half the day in that crowd with him. I do not want him buried by lantern."],
                     won="Go around, then. But I will not have them set the bier down beside the bear.",
                     held="Somebody at the fair will laugh while he goes by. No.",
                     held_hot="You do not carry a dead man through a fair. I would not carry a dead dog through one.",
                     held_soft="That man had no one to sit with him last night. I did not know it, or I would have gone.",
                     soured="There is a man on that bier, and they will be selling sausages on both sides of him.",
                     soured_hot="I have carried at a good many funerals, and I have never yet had to ask a juggler to stand aside.",
                     soured_soft="That man died among strangers, and he is going to be carried through some more of them.",
                     arrange=dict(skill="stewardship", price="chest", label="Buy an hour of quiet.",
                                  tip="The chest pays the stallholders to shut for an hour",
                                  yes="The chest paid the stallholders to shut. JUDGE waited to see the first awning come down, and agreed.",
                                  no="The chest paid the stallholders to shut. They stood in front of their stalls with nothing to do but stare, and JUDGE liked that no better."),
                     party=dict(who="a", winner="b",
                                accept=f"{A} says that he has seen richer men buried worse.",
                                peace=f"That evening {B} came down to the lane to thank {A} for the trouble.",
                                more=f"{A} had the whole society walk behind the bier, as they do for one of their own.",
                                grief="[kbd_litigant_a.GetFirstName] will not talk about the fair, except to say that somebody whistled.",
                                effect="kehillah_din_cost_opinion_small_effect = { WHO = scope:kbd_litigant_a }")),
                 outcome=f"The bier goes the long way. {A} leads it across the crowded fair, between the stalls, and the dead man comes late to his grave.",
                 gain=["kehillah_din_gain_opinion_effect = { WHO = scope:kbd_litigant_b }"],
                 cost=["kehillah_din_cost_piety_effect = { SIZE = minor }"]),
            dict(line="“Take up the boards over the lane. We pay to lay them again.”",
                 flavor=f"A carpenter climbs up before the procession leaves. Under the open sky, no impurity enters {B}’s house.",
                 # neighbours: the house's floor over a shared lane
                 # way: a carpenter, paid by the community
                 skill="stewardship", way="arrangement", topic="neighbours", plus=["diligent", "patient"], minus=["impatient"],
                 flow=dict(
                     would="take up the boards over the lane, and carry the dead man under the open sky",
                     ruled="the boards over the lane should come up, and the body pass under the open sky",
                     outcome="A carpenter had the boards up within the hour. The bier went by, and for a moment there was sun on it.",
                     agrees=["Take them up. They were half rotten anyway.",
                             "That is the first sensible thing I have heard today. Who has a ladder?"],
                     objects=["By the holidays every kohen with an upper floor will be in here about his boards.",
                              "You want a carpenter, on the day of the fair? If you find him, he will not be sober."],
                     won="Take the boards up, this once. And write down that it was this once.",
                     held="And when his cousin comes to us about a balcony? No.",
                     held_hot="Every upper floor in this town leans over somebody. I will not begin taking them down.",
                     held_soft="[kbd_litigant_b.GetFirstName] will be sitting up there with a hole in his floor, and being polite about it.",
                     soured="The body has to go before sunset, and we are waiting for a carpenter.",
                     soured_hot="A hammer and a crowbar, with a dead man lying in the lane! Is that how we do him honor?",
                     soured_soft="The dead man has been waiting since last night. I would so much like him to be in the ground.",
                     arrange=dict(skill="stewardship", price="purse", label="Pay the carpenter myself.",
                                  tip="You pay for the work from your own purse, beside what the chest pays",
                                  yes="I promised to pay the carpenter myself. JUDGE had nothing against my purse.",
                                  no="I promised to pay the carpenter myself. JUDGE asked whether I would pay the next one too."),
                     party=dict(who="keeper", winner="b",
                                accept="KEEPER held the ladder for the carpenter.",
                                peace=f"From the window {B} asked {A} whether anyone knew the dead man’s name.",
                                more="KEEPER remembered some good planks behind the storehouse, and nobody had to buy any.",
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
        recall="[kbd_litigant_b.GetFirstName], a kohen, may not marry a divorced woman. [kbd_litigant_a.GetFirstName] told us that his betrothed, [kbd_bride.GetFirstName], had been given a bill of divorce at ten years old, when her father broke off a match. Her mother swore that there had been no betrothal.",
        matter="a bill of divorce for a child of ten",
        desc=variants([A_COUSIN, BRIDE_MOTHER_DEAD], desc117),
        answers=[
            dict(line="“There was a bill of divorce. A kohen may not marry her.”",
                 flavor=f"The betrothal is ended, and {L} is free to marry another man.",
                 # way: the plain rule: a divorced woman is forbidden to a kohen
                 skill="learning", way="law", topic="lineage", plus=["zealous", "stubborn"], minus=["compassionate"],
                 flow=dict(
                     would="forbid the marriage, since there was a bill of divorce",
                     ruled="there had been a bill of divorce, and that a kohen might not marry her",
                     outcome=f"The betrothal was ended that afternoon. {B} went home by himself, and {L} was left to walk out past the benches.",
                     agrees=["I do not know what was said over that wine. But there is a bill, and I am afraid to pass over it.",
                             "He is a kohen. He did not choose it, and neither did I."],
                     objects=["[kbd_bride.GetFirstName] was ten. She was asleep in her bed, I dare say, while they drank on it.",
                              "The scribe wrote that bill to stop a gossip, and now the gossip has got what it came for."],
                     won="We say first that [kbd_bride.GetFirstName] did no wrong, and that goes into the record above everything else.",
                     held="[kbd_bride.GetFirstName] was ten. I will not hang that paper round her neck.",
                     held_hot="A scribe was careful, once, for a fee. She is not divorced. She was never married!",
                     held_soft="[kbd_bride.GetFirstName] did not know that there was a paper until this week. She asked me what it said.",
                     soured="[kbd_bride.GetFirstName] was a child, and two men were drinking, and she has lost a husband by it.",
                     soured_hot="I would put that bill in the stove, and I would like to see who stopped me.",
                     soured_soft="[kbd_bride.GetFirstName] has been sitting there turning the ring round. Nobody has told her whether to take it off.",
                     arrange=dict(skill="diplomacy", price="name", label="Walk her home myself.",
                                  tip="You walk home beside her afterwards, through the middle of the quarter",
                                  yes="I promised to walk home with [kbd_bride.GetFirstName] myself, by the main street, so that it should be seen. She would have JUDGE on her other side.",
                                  no="I promised to walk home with [kbd_bride.GetFirstName] myself, by the main street, so that it should be seen. JUDGE asked who would be walking with her the day after."),
                     party=dict(who="b", winner="a",
                                accept=f"{B} asked that she keep what he had given her.",
                                peace="[kbd_litigant_a.GetFirstName] found [kbd_litigant_b.GetFirstName] down at the wall that evening, and they shared a loaf.",
                                more="[kbd_litigant_b.GetFirstName] has told every young man he knows that she is free, and that they are fools.",
                                grief=f"{B} has not gone up to bless the congregation since.",
                                effect="kehillah_din_cost_opinion_effect = { WHO = scope:kbd_litigant_b }")),
                 outcome=f"The betrothal is ended, and {L} is free to marry another man. She is shamed before the congregation, and {B} goes home alone.",
                 gain=["kehillah_din_gain_piety_effect = { SIZE = minor }",
                       "kehillah_din_gain_opinion_effect = { WHO = scope:kbd_litigant_a }"],
                 cost=["kehillah_din_cost_shame_effect = { WHO = scope:kbd_bride }",
                       "kehillah_din_cost_opinion_effect = { WHO = scope:kbd_litigant_b }"]),
            dict(line="“There was no betrothal, so there was no divorce. They marry.”",
                 flavor="The wedding is set for the new month.",
                 # marriage: whether there ever was a betrothal
                 skill="diplomacy", way="reading", topic="marriage", plus=["compassionate", "trusting"], minus=["zealous"],
                 flow=dict(
                     would="let [kbd_litigant_b.GetFirstName] and [kbd_bride.GetFirstName] marry, since there never was a betrothal",
                     ruled="there had been no betrothal, and so no divorce, and that they should marry",
                     outcome=f"They were married at the new month, and {L} wore her grandmother’s belt. Some people stayed away, and said why.",
                     agrees=["Two fathers and a jug of wine. I have been betrothed to half the town, by that reckoning.",
                             "Her father was careful, and had it written to be safe. I do not think that it ought to cost her this."],
                     objects=["Nobody writes a bill of divorce for a girl who was never betrothed. I have not heard of it, and I have heard a good deal.",
                              "[kbd_litigant_b.GetFirstName] stands up there and blesses us, with his hands spread. I would want to be sure."],
                     won="We write that there was no betrothal, all three names to it, so that no one digs this up for her sons.",
                     held="A scribe took money to write that bill. Somebody thought it was needed.",
                     held_hot="There is a bill of divorce on this table. You cannot look at it and tell me that there was no divorce.",
                     held_soft="Her mother would say anything to see her married. I would too. That is what makes me afraid to believe her.",
                     soured="Her father is dead, and he was the only one who knew what he had promised for her.",
                     soured_hot="[kbd_litigant_b.GetFirstName] is a kohen! With anybody else I would shut my eyes to it. I will not do it with him.",
                     soured_soft="If we are wrong, it is their sons who will be told, one day, that they may not go up and bless us.",
                     arrange=dict(skill="stewardship", price="name", label="Go through her father’s papers.",
                                  tip="You search the dead man’s papers for a deed of betrothal",
                                  yes="I went through her father’s papers, box after box, and there was no deed of betrothal in them. I could tell JUDGE that somebody had looked.",
                                  no="I went through her father’s papers, box after box, and there was no deed of betrothal in them. Nor was the bill of divorce, as JUDGE pointed out, and that was lying on our table."),
                     party=dict(who="a", winner="b",
                                accept="[kbd_litigant_a.GetFirstName] danced at the wedding, badly, like the rest of us.",
                                peace=f"{B} poured {A}’s wine himself.",
                                more=f"{A} stood up at the meal and said that [kbd_litigant_a.GetSheHe] had been wrong to bring it.",
                                grief="[kbd_litigant_a.GetFirstName] did not come to the wedding, and had the shutters closed when they went by.",
                                effect="kehillah_din_cost_opinion_small_effect = { WHO = scope:kbd_litigant_a }")),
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
                 flow=dict(
                     would="write to her father’s town for witnesses, and have [kbd_litigant_b.GetFirstName] and [kbd_bride.GetFirstName] wait",
                     ruled="we should write for witnesses, and that the wedding should wait for the answer",
                     outcome=f"The messenger left with our letter under his shirt. {L} folded up the wedding linen, and {B} counted days.",
                     agrees=["There must be somebody still alive in that town who sat at the table that night, and I would like to ask them.",
                             "If it is true, better now than after there is a child."],
                     objects=["By the time our messenger is back, the whole province will know what we were asking about her.",
                              "And if the witnesses are all dead, or one says yes and one says no? We shall be where we are, and she will be a year older."],
                     won="Write the letter so that whoever opens it on the way learns nothing about her, and then I will agree to it.",
                     held="Once a letter like that is on the road, there is no calling it back.",
                     held_hot="You want an answer to something that nobody remembers. They will write back whatever they think we would like.",
                     held_soft="Every day of it she will be listening for the horse, and so shall I.",
                     soured="The answer may be a year in coming, and she has to walk about this town all that time.",
                     soured_hot="Those two were to be married at the new moon. The wine is bought! Say yes to them or say no.",
                     soured_soft="The linen is half sewn. Somebody has to tell her whether to go on with it.",
                     arrange=dict(skill="stewardship", price="chest", label="Hire a faster rider.",
                                  tip="The chest pays for a rider who changes horses on the way",
                                  yes="I had the chest pay for a rider who would change horses on the road. JUDGE worked it out at nineteen days, and could bear nineteen days.",
                                  no="I had the chest pay for a rider who would change horses on the road. “The gossip will ride with him,” said JUDGE."),
                     party=dict(who="b", winner="a",
                                accept="[kbd_litigant_b.GetFirstName] went with the messenger as far as the ford, and told him to hurry.",
                                peace=f"{A} gave {B} the name of the old woman who had poured the wine, and it went into the letter.",
                                more=f"{B} has put the time to use, and is building her a bed.",
                                grief="[kbd_litigant_b.GetFirstName] is at our door every morning to ask whether anyone has come up the road.",
                                effect="kehillah_din_cost_opinion_small_effect = { WHO = scope:kbd_litigant_b }")),
                 outcome=f"A messenger leaves for the town of {L}’s father with a letter under the court’s seal. Nobody is shamed today, but {B} and {L} resent the wait.",
                 gain=["kehillah_din_gain_pillar_effect = { PILLAR = stability SIZE = minor }"],
                 cost=["kehillah_din_cost_gold_effect = { SIZE = minor }",
                       "kehillah_din_cost_opinion_small_effect = { WHO = scope:kbd_litigant_b }",
                       "kehillah_din_cost_opinion_small_effect = { WHO = scope:kbd_bride }"]),
        ],
        loc={"kehillah_bet_din.01174.t": "The Court Records Its Ruling"},
    ),
]
