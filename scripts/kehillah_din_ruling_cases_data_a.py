"""The doc's Bet Din cases 2, 5, 7, 13, 33 and 44, as the game runs them (2026-12-22, the ruling rework, phase 6).

Fields: see kehillah_din_ruling_cases_data.py. Each case's casting (the doc's "Cast:" line) and the outcomes the
shared effects do not cover (the doc's "Afterwards") are in
common/scripted_effects/kehillah_din_ruling_cases_extra_a_effects.txt, with their triggers in
common/scripted_triggers/kehillah_din_casting_extra_a_triggers.txt and their text in
localization/english/kehillah_din_ruling_cases_extra_a_l_english.yml.
"""

A = "[kbd_litigant_a.GetFirstName]"
B = "[kbd_litigant_b.GetFirstName]"


def hidden(line):
    """A cast line, hidden: an immediate block's "has happened" list would show the marriages and deaths."""
    return "hidden_effect = { " + line + " }"


CASES = [
    # 2. Cast: the case's own picker makes Leah (A, a woman) and her husband; the cast makes him dead
    # (lost from the ferry), keeps him as kbd_husband, and makes Shimon (B, a man) his brother.
    dict(
        n=2, file="events/kehillah_bet_din_events.txt", base="001",
        title="The Agunah’s Plea",
        cast=[hidden("kehillah_din_case2_cast_effect = yes")],
        extras=["husband"],
        desc=(f"{A}’s husband, [kbd_husband.GetFirstName], fell from a ferry two years ago. A boatman saw him go "
              f"under, but could not see the far bank, and no body was found. {A} asks to be declared a widow so "
              f"that she may marry again. {B}, her husband’s brother, says that [kbd_husband.GetFirstName] may have reached the other side "
              f"alive. If he returns after she has remarried, both marriages are ruined.\n\n"
              f"The court must decide whether {A} is a widow."),
        answers=[
            dict(line="“She is a widow. Let her marry.”",
                 flavor=f"The court accepts the boatman’s word. {A} marries again before the month is out.",
                 # way: departs from the rule for water whose shores cannot be seen
                 skill="stewardship", way="reading", topic="divorce", plus=["compassionate", "brave"], minus=["craven"],
                 outcome=f"The court declares {A} a widow.",
                 gain=["kehillah_din_gain_opinion_effect = { WHO = scope:kbd_litigant_a }",
                       "kehillah_din_case2_remarry_effect = yes"],
                 cost=["kehillah_din_case2_husband_returns_effect = yes"]),
            dict(line="“One man’s glimpse of the water is not a death.”",
                 flavor=f"{A} remains a married woman.",
                 # way: the plain rule for water whose shores cannot be seen
                 skill="learning", way="law", topic="divorce", plus=["stubborn", "callous"], minus=["compassionate"],
                 outcome=f"The court will not take one man’s glimpse of the water for a death. {A} remains [kbd_husband.GetFirstName]’s wife, and his brother {B} is satisfied.",
                 gain=["kehillah_din_gain_prestige_effect = { SIZE = minor }",
                       "kehillah_din_gain_strict_effect = yes",
                       "kehillah_din_case2_comes_home_effect = yes"],
                 cost=["kehillah_din_cost_opinion_effect = { WHO = scope:kbd_litigant_a }"]),
            dict(line="“Nobody saw the far bank. We forbid it, but we will not undo it.”",
                 flavor=f"{A} may not remarry here. If she marries elsewhere, the court will not part them.",
                 # marriage: what stands once she has married again (Yevamot 121b), not whether he is dead
                 # way: the plain rule: she may not marry, but is not taken from the man she married
                 skill="diplomacy", way="law", topic="marriage", plus=["forgiving", "patient"], minus=["zealous"],
                 outcome=f"The court forbids {A} to remarry here, but will not part her from a husband she marries elsewhere.",
                 gain=["kehillah_din_gain_prestige_effect = { SIZE = minor }",
                       "kehillah_din_case2_comes_home_effect = yes"],
                 cost=["kehillah_din_cost_strict_effect = yes",
                       "kehillah_din_case2_leaves_effect = yes"]),
        ],
    ),
    # 5. Cast: Dinah (A, a woman) is a mother with a young son (kbd_son), real or made; Shimon (B, a man) is
    # the Sofer, or else a man of another household.
    dict(
        n=5, file="events/kehillah_bet_din_events.txt", base="004",
        title="The Amulet Against Fever",
        cast=[hidden("kehillah_din_case5_cast_effect = yes")],
        extras=["son"],
        desc=[
            ("scope:kbd_litigant_b ?= { has_court_position = sofer_kehillah_position }",
             f"{A}’s son, [kbd_son.GetFirstName], has had a fever for nine days. A traveling scribe sold her an "
             f"amulet to hang at his neck, and she paid him a week’s bread for it. {B}, the community’s Sofer, "
             f"opened its case and found the names of angels he does not know, written around the Name of God. He "
             f"says that it is sorcery, and wants it burned. {A} says that the boy has slept since she hung it, and "
             f"she will not take it off.\n\n"
             f"The court must decide what becomes of the amulet."),
            (None,
             f"{A}’s son, [kbd_son.GetFirstName], has had a fever for nine days. A traveling scribe sold her an "
             f"amulet to hang at his neck, and she paid him a week’s bread for it. {B}, who reads well, opened its "
             f"case and found the names of angels he does not know, written around the Name of God. He says that it "
             f"is sorcery, and wants it burned. {A} says that the boy has slept since she hung it, and she will not "
             f"take it off.\n\n"
             f"The court must decide what becomes of the amulet."),
        ],
        answers=[
            dict(line="“It bears the Name. It goes to the genizah, not the fire.”",
                 flavor="The amulet is wrapped in cloth and buried with the worn-out books.",
                 # scribal: what is done with a writing that bears the Name
                 skill="learning", way="law", topic="scribal", plus=["zealous", "just"], minus=["compassionate"],
                 outcome=f"The amulet bears the Name, so it is not burned. It is wrapped in cloth and buried in the genizah with the worn-out books, and {A} takes [kbd_son.GetFirstName] home without it.",
                 gain=["kehillah_din_gain_piety_effect = { SIZE = minor }",
                       "kehillah_din_gain_opinion_effect = { WHO = scope:kbd_litigant_b }"],
                 cost=["kehillah_din_cost_opinion_effect = { WHO = scope:kbd_litigant_a }"]),
            dict(line="“If it helps him, it is no sorcery. Let him wear it.”",
                 flavor="The amulet stays at the boy’s neck.",
                 skill="diplomacy", way="law", topic="sorcery", plus=["compassionate", "trusting"], minus=["zealous"],
                 outcome=f"The court rules that what helps the boy is no sorcery. The amulet stays at [kbd_son.GetFirstName]’s neck, and {B} leaves the court angry.",
                 gain=["kehillah_din_gain_opinion_effect = { WHO = scope:kbd_litigant_a }"],
                 cost=["kehillah_din_cost_opinion_effect = { WHO = scope:kbd_litigant_b }",
                       "kehillah_din_cost_piety_effect = { SIZE = minor }"]),
            dict(line="“The physician sees him first. The amulet waits in the chest.”",
                 flavor="The physician is sent for, and the amulet is locked away.",
                 # damages: the leave given to physicians comes from the law of injuries (Bava Kamma 85a)
                 # way: a physician, and the chest locked meanwhile; against its passage, which only allows him to heal
                 skill="stewardship", way="arrangement", topic="damages", plus=["patient", "temperate"], minus=["impatient"],
                 outcome=f"The court sends for the physician, and locks the amulet in the chest until [kbd_son.GetFirstName] has been seen. {A} and {B} both wait.",
                 gain=["kehillah_din_gain_pillar_effect = { PILLAR = stability SIZE = minor }"],
                 cost=["kehillah_din_cost_gold_effect = { SIZE = minor }"]),
        ],
    ),
    # 7. Cast: the captive (kbd_captive, a young man) is a real prisoner of this community held by another
    # ruler, or else made for the case; Reuven (A) is his kin where one can stand before the court.
    dict(
        n=7, file="events/kehillah_bet_din_events.txt", base="006",
        title="A Captive’s Ransom",
        cast=["kehillah_bet_din_pick_litigants_effect = yes",
              hidden("kehillah_din_case7_cast_effect = yes")],
        extras=["captive"],
        desc=("[kbd_captive.GetFirstName], a young man of the community, has been taken captive. The captors ask "
              "four times the usual [kehillah_ransom|E]. Their agent waits outside the court, and they sail tonight. "
              f"{A} speaks for his family, who have already sold their house. {B} speaks for householders whose own "
              "sons travel the same road: if the town pays four times over, it will be asked again.\n\n"
              "The court must decide what the community will offer."),
        answers=[
            dict(line="“A life is a life. Pay it.”",
                 flavor="The chest pays half, which is twice the usual price. Every household is taxed for the other half. The agent is handed the full price.",
                 # way: sets the usual limit aside for a life
                 skill="diplomacy", way="reading", topic="captives", plus=["compassionate", "generous"], minus=["greedy"],
                 outcome="The court pays what the captors ask: half from the chest, and half from a tax on every household. The agent is handed the full price for [kbd_captive.GetFirstName].",
                 gain=["kehillah_din_case7_captive_effect = { ODDS = high HOME = 85 LOST = 15 }"],
                 cost=["kehillah_din_cost_gold_effect = { SIZE = medium }",
                       "kehillah_din_cost_earnings_effect = { SIZE = minor }"]),
            dict(line="“The usual price, and no more.”",
                 flavor="A messenger goes out to bargain with the agent while the court waits.",
                 # way: the plain limit on what the chest may pay
                 skill="learning", way="law", topic="captives", plus=["stubborn", "callous"], minus=["compassionate"],
                 outcome=f"The court offers the usual price and no more. A messenger goes out to bargain with the agent, and {A} waits with the court for the answer.",
                 gain=["kehillah_din_gain_gold_effect = { SIZE = minor }"],
                 cost=["kehillah_din_case7_captive_effect = { ODDS = low HOME = 35 LOST = 65 }"]),
            dict(line="“The chest gives the usual price. Kin and friends may add to it.”",
                 flavor="A bowl is passed around the court, and the agent is offered whatever is in it.",
                 # charity: what the chest may give, and a collection for the rest
                 # way: a collection
                 skill="stewardship", way="arrangement", topic="charity", plus=["gregarious", "humble"], minus=["shy"],
                 outcome="The chest gives the usual price, and a bowl is passed around the court for the rest. The agent is offered whatever is in it.",
                 gain=["kehillah_din_case7_captive_effect = { ODDS = fair HOME = 55 LOST = 45 }"],
                 cost=["kehillah_din_cost_earnings_effect = { SIZE = minor }"]),
        ],
        ordinance=dict(pos=2, key="ransom_limit"),
    ),
    # 13. Cast: the generic two parties, of different households; the beadle is the Shammash (kbd_beadle) when
    # there is one, else unnamed.
    dict(
        n=13, file="events/kehillah_bet_din_expansion_events.txt", base="013",
        title="The Marked Purse",
        cast=["if = { limit = { kehillah_din_casta_parties_share_house_trigger = yes } "
              "kehillah_din_cast_match_or_create_effect = { ROLE = b OTHER = a TRIGGER = kehillah_din_casta_not_house_of_a_trigger FEMALE = 50 } }",
              "kehillah_din_casta_extra_post_holder_effect = { NAME = beadle POSITION = kehillah_office_shammash_position }"],
        extras=["beadle"],
        desc=[
            ("exists = scope:kbd_beadle",
             f"[kbd_beadle.GetFirstName], the beadle, found a purse in the snow by the synagogue door, and cried it "
             f"on three Sabbaths, holding it up so that everyone could see it. Now {A} and {B} both claim it. {A} says "
             f"that it is tied with three knots of red thread, and it is. {B} says that it holds eleven silver pennies "
             f"and one clipped one, and it does. Everyone saw the knots. Nobody but [kbd_beadle.GetFirstName] has "
             f"seen inside.\n\n"
             f"The court must decide whose purse it is."),
            (None,
             f"The beadle found a purse in the snow by the synagogue door, and cried it on three Sabbaths, holding it "
             f"up so that everyone could see it. Now {A} and {B} both claim it. {A} says that it is tied with three "
             f"knots of red thread, and it is. {B} says that it holds eleven silver pennies and one clipped one, and "
             f"it does. Everyone saw the knots. Nobody but the beadle has seen inside.\n\n"
             f"The court must decide whose purse it is."),
        ],
        answers=[
            dict(line="“Each swears that it is theirs, and they share it.”",
                 flavor="Both swear before the Ark, and the coins are counted out in two piles.",
                 # oaths: each swears before they divide it (Bava Metzia 2a)
                 # way: applies the oath over a shared cloak to a purse that nobody holds
                 skill="diplomacy", way="reading", topic="oaths", plus=["trusting", "forgiving"], minus=["paranoid"],
                 outcome=f"{A} and {B} each swear before the Ark that the purse is theirs, and the coins are counted out in two piles. One of them has sworn falsely.",
                 gain=["kehillah_din_gain_pillar_effect = { PILLAR = stability SIZE = minor }",
                       "kehillah_din_case13_share_effect = yes"],
                 cost=["kehillah_din_cost_piety_effect = { SIZE = minor }"]),
            dict(line=f"“Only the owner could know what was inside. It is {B}’s.”",
                 flavor=f"{B} takes the purse.",
                 skill="learning", way="law", topic="property", plus=["just", "paranoid"], minus=["trusting"],
                 outcome=f"Only the owner could know what was inside, so the court gives the purse to {B}. {A} leaves with nothing.",
                 gain=["kehillah_din_gain_prestige_effect = { SIZE = minor }",
                       "kehillah_din_gain_opinion_effect = { WHO = scope:kbd_litigant_b }",
                       "kehillah_din_case13_purse_effect = yes"],
                 cost=["kehillah_din_cost_opinion_effect = { WHO = scope:kbd_litigant_a }"]),
            dict(line="“Neither has proven it. Let it wait for Elijah.”",
                 flavor="The purse is sealed and put in the chest, and stays there.",
                 skill="stewardship", way="law", topic="property", plus=["patient", "stubborn"], minus=["impatient"],
                 outcome=f"Neither {A} nor {B} has proven the purse theirs. It is sealed and put in the chest until Elijah comes.",
                 gain=["kehillah_din_gain_earnings_effect = { SIZE = minor }"],
                 cost=["kehillah_din_cost_opinion_effect = { WHO = scope:kbd_litigant_a }",
                       "kehillah_din_cost_opinion_effect = { WHO = scope:kbd_litigant_b }"]),
        ],
    ),
    # 33. Cast: Reuven (A) runs the community's tannery (drawn only where a tanner can stand before the court);
    # Shimon (B) is of another household. The doc's dyers', parchment and soap versions are not built: a case
    # has one title and one line per answer.
    dict(
        n=33, file="events/kehillah_bet_din_tanner_courtyard_events.txt", base="033",
        title="The Tanner and the Courtyard",
        draw=["kehillah_din_casta_has_tanner_trigger = yes"],
        cast=["kehillah_din_cast_post_effect = { ROLE = a OTHER = b POSITION = kehillah_business_tanners_position }",
              "if = { limit = { kehillah_din_casta_parties_share_house_trigger = yes } "
              "kehillah_din_cast_match_or_create_effect = { ROLE = b OTHER = a TRIGGER = kehillah_din_casta_not_house_of_a_trigger FEMALE = 50 } }"],
        desc=(f"{A} runs the tannery beside a shared courtyard, and the water in it runs brown. {B} speaks for the "
              f"neighbors, whose children are often sick. The tannery was here before most of them. {A}’s household "
              f"lives by it, and the whole quarter shares in what it earns.\n\n"
              f"The court must decide whether the tannery may stay."),
        answers=[
            dict(line="“It was here first. It stays.”",
                 flavor="The neighbors may move if they wish. None do, and before the year is out there is sickness in their families.",
                 # way: reads being there first as a right, against the plain distance
                 skill="stewardship", way="reading", topic="neighbours", plus=["greedy", "callous"], minus=["compassionate"],
                 outcome=f"The court rules that the tannery was here first, and it stays. {B} and the neighbors may move if they wish.",
                 gain=["kehillah_din_gain_earnings_effect = { SIZE = minor }"],
                 cost=["kehillah_din_case33_illness_effect = yes",
                       "kehillah_din_cost_opinion_effect = { WHO = scope:kbd_litigant_b }"]),
            dict(line="“A tannery belongs outside the town.”",
                 flavor=f"It must close, and {A}’s household needs other work.",
                 # way: the plain distance of a tannery from the town
                 skill="learning", way="law", topic="neighbours", plus=["just", "compassionate"], minus=["greedy"],
                 outcome=f"The court sends the tannery outside the town. It closes here, and {A} goes home to a household that needs other work.",
                 gain=["kehillah_din_gain_pillar_effect = { PILLAR = stability SIZE = minor }",
                       "kehillah_din_gain_opinion_effect = { WHO = scope:kbd_litigant_b }"],
                 cost=["kehillah_din_cost_earnings_effect = { SIZE = minor }",
                       "kehillah_din_case33_close_effect = yes",
                       "kehillah_din_cost_household_effect = { WHO = scope:kbd_litigant_a }"]),
            dict(line="“Whoever fouls the water pays for clean.”",
                 flavor=f"The tannery stays, and {A} must pay for water to be carried in.",
                 # damages: he pays for the harm he does (Bava Batra 25b)
                 # way: a payment for clean water
                 skill="diplomacy", way="arrangement", topic="damages", plus=["patient", "diligent"], minus=["lazy"],
                 outcome=f"The tannery stays. Every day {A} pays for clean water to be carried into the courtyard for {B} and the neighbors.",
                 gain=["kehillah_din_gain_pillar_effect = { PILLAR = stability SIZE = minor }"],
                 cost=["kehillah_din_cost_household_effect = { WHO = scope:kbd_litigant_a }",
                       "kehillah_din_cost_opinion_effect = { WHO = scope:kbd_litigant_a }"]),
        ],
    ),
    # 44. Cast: the old reader (kbd_reader, a man) is the Chazzan or Study-house Tutor of 60 or more, or a new
    # man of seventy; the rabbi (kbd_rabbi) is the Dayyan when he is not on the bench, else unnamed; Reuven (A)
    # the Darshan and Shimon (B) the Gabbai of the Synagogue or the Shammash, where there are such.
    dict(
        n=44, file="events/kehillah_bet_din_reader_accent_events.txt", base="044",
        title="The Reader’s Disputed Accent",
        cast=[hidden("kehillah_din_case44_cast_effect = yes")],
        extras=["reader", "rabbi"],
        desc=[
            ("exists = scope:kbd_rabbi",
             f"[kbd_rabbi.GetFirstName], the community’s Dayyan, says that the Torah is being read here with the "
             f"wrong vowels, and wants the reader replaced. {A} speaks for the rabbi. {B} speaks for the reader, "
             f"[kbd_reader.GetFirstName], who has taught every child in the room and reads as his own teacher did. "
             f"The reader offers to learn. He is [kbd_reader.GetAge], and he cannot do it.\n\n"
             f"The court must decide how the Torah is read."),
            (None,
             f"A rabbi says that the Torah is being read here with the wrong vowels, and wants the reader replaced. "
             f"{A} speaks for the rabbi. {B} speaks for the reader, [kbd_reader.GetFirstName], who has taught every "
             f"child in the room and reads as his own teacher did. The reader offers to learn. He is "
             f"[kbd_reader.GetAge], and he cannot do it.\n\n"
             f"The court must decide how the Torah is read."),
        ],
        answers=[
            dict(line="“Read it correctly, with a new reader.”",
                 flavor="The old reader is dismissed, and a younger man takes his post. He still comes, and sits at the back.",
                 # way: the plain rule: whoever confuses the letters does not lead
                 skill="learning", way="law", topic="prayer", plus=["zealous", "callous"], minus=["compassionate"],
                 outcome=f"The court rules for the rabbi, as {A} asked. [kbd_reader.GetFirstName] is dismissed, and a younger man reads in his place. The old man still comes, and sits at the back.",
                 gain=["kehillah_din_gain_prestige_effect = { SIZE = minor }",
                       "kehillah_din_gain_opinion_effect = { WHO = scope:kbd_rabbi }",
                       "kehillah_din_gain_opinion_effect = { WHO = scope:kbd_litigant_a }"],
                 cost=["kehillah_din_case44_replace_reader_effect = yes"]),
            dict(line="“He reads as we have always read.”",
                 flavor="The rabbi stays, and winces every Sabbath.",
                 # way: departs from it for an old man
                 skill="diplomacy", way="reading", topic="prayer", plus=["compassionate", "content"], minus=["zealous"],
                 outcome=f"The court rules for [kbd_reader.GetFirstName], as {B} asked. He reads as the community always has, and the rabbi winces every Sabbath.",
                 gain=["kehillah_din_case44_reader_grateful_effect = yes",
                       "kehillah_din_gain_pillar_effect = { PILLAR = stability SIZE = minor }"],
                 cost=["kehillah_din_cost_opinion_effect = { WHO = scope:kbd_rabbi }",
                       "kehillah_din_cost_opinion_effect = { WHO = scope:kbd_litigant_a }"]),
            dict(line="“He reads until he dies. The children learn the new way.”",
                 flavor="In time there will be no quarrel. For now, the children correct him.",
                 # schools: what the children are taught
                 # way: a compromise over time
                 skill="stewardship", way="arrangement", topic="schools", plus=["patient", "humble"], minus=["impatient"],
                 outcome=f"[kbd_reader.GetFirstName] reads until he dies, and the children learn the new way. For now, they correct him, and the rabbi must wait.",
                 gain=["kehillah_din_gain_prestige_effect = { SIZE = minor }"],
                 cost=["kehillah_din_cost_opinion_small_effect = { WHO = scope:kbd_reader }",
                       "kehillah_din_cost_opinion_small_effect = { WHO = scope:kbd_rabbi }",
                       "kehillah_din_cost_opinion_small_effect = { WHO = scope:kbd_litigant_a }"]),
        ],
    ),
]
