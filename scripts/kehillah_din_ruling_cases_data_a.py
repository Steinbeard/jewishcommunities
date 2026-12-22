"""The doc's Bet Din cases 2, 5, 7, 13, 33 and 44, as the game runs them (2026-12-22, the ruling rework, phase 6).

Fields: see kehillah_din_ruling_cases_data.py. Outcomes the shared effects do not cover (a husband who may
come home, a captive the captors may keep, sickness by the courtyard, an old reader replaced) are in
common/scripted_effects/kehillah_din_ruling_cases_extra_a_effects.txt, with their text in
localization/english/kehillah_din_ruling_cases_extra_a_l_english.yml.
"""

A = "[kbd_litigant_a.GetFirstName]"
B = "[kbd_litigant_b.GetFirstName]"

CASES = [
    # 2. Litigant A is created for the case, a woman married to the missing husband
    # (kehillah_bet_din_pick_agunah_litigants_effect); B is a man of the court, not his real kin.
    dict(
        n=2, file="events/kehillah_bet_din_events.txt", base="001",
        title="The Agunah’s Plea",
        desc=(f"{A}’s husband fell from a ferry two years ago. A boatman saw him go under, but could not see the far "
              f"bank, and no body was found. {A} asks to be declared a widow so that she may marry again. {B}, who "
              f"speaks for her husband’s family, says that he may have reached the other side alive. If he returns "
              f"after she has remarried, both marriages are ruined.\n\n"
              f"The court must decide whether {A} is a widow."),
        answers=[
            dict(line="“She is a widow. Let her marry.”",
                 flavor=f"The court accepts the boatman’s word. {A} marries again before the court rises.",
                 skill="stewardship", plus=["compassionate", "brave"], minus=["craven"],
                 outcome=f"The court accepts the boatman’s word, and declares {A} a widow. She marries again before the court rises.",
                 gain=["kehillah_din_gain_opinion_effect = { WHO = scope:kbd_litigant_a }",
                       "kehillah_din_case2_remarry_effect = yes"],
                 cost=["kehillah_din_case2_husband_returns_effect = yes"]),
            dict(line="“One man’s glimpse of the water is not a death.”",
                 flavor=f"{A} remains a married woman.",
                 skill="learning", plus=["stubborn", "callous"], minus=["compassionate"],
                 outcome=f"The court will not take one man’s glimpse of the water for a death. {A} remains a married woman, and {B} is satisfied.",
                 gain=["kehillah_din_gain_pillar_effect = { PILLAR = greatness SIZE = minor }",
                       "kehillah_din_gain_strict_effect = yes"],
                 cost=["kehillah_din_cost_opinion_effect = { WHO = scope:kbd_litigant_a }"]),
            dict(line="“Nobody saw the far bank. We forbid it, but we will not undo it.”",
                 flavor=f"{A} may not remarry here. If she marries elsewhere, the court will not part them.",
                 skill="diplomacy", plus=["forgiving", "patient"], minus=["zealous"],
                 outcome=f"The court forbids {A} to remarry here, but will not part her from a husband she marries elsewhere.",
                 gain=["kehillah_din_gain_pillar_effect = { PILLAR = greatness SIZE = minor }"],
                 cost=["kehillah_din_cost_strict_effect = yes"]),
        ],
    ),
    # 5. Generic casting: neither party's sex, children or trade is known, so the doc's "Dinah's son"
    # is "a child in A's house", and B is not called the community's Sofer.
    dict(
        n=5, file="events/kehillah_bet_din_events.txt", base="004",
        title="The Amulet Against Fever",
        desc=(f"A child in {A}’s house has had a fever for nine days. A traveling scribe sold {A} an amulet to hang at "
              f"the child’s neck, for a week’s bread. {B}, who reads well, opened its case and found the names of "
              f"angels nobody here knows, written around the Name of God. {B} says that it is sorcery, and wants it "
              f"burned. {A} says that the child has slept since the amulet was hung, and will not take it off.\n\n"
              f"The court must decide what becomes of the amulet."),
        answers=[
            dict(line="“It bears the Name. It goes to the genizah, not the fire.”",
                 flavor="The amulet is wrapped in cloth and buried with the worn-out books.",
                 skill="learning", plus=["zealous", "just"], minus=["compassionate"],
                 outcome=f"The amulet bears the Name, so it is not burned. It is wrapped in cloth and buried in the genizah with the worn-out books, and {A} goes home without it.",
                 gain=["kehillah_din_gain_piety_effect = { SIZE = minor }",
                       "kehillah_din_gain_opinion_effect = { WHO = scope:kbd_litigant_b }"],
                 cost=["kehillah_din_cost_opinion_effect = { WHO = scope:kbd_litigant_a }"]),
            dict(line="“If it helps him, it is no sorcery. Let him wear it.”",
                 flavor="The amulet stays at the child’s neck.",
                 skill="diplomacy", plus=["compassionate", "trusting"], minus=["zealous"],
                 outcome=f"The court rules that what helps the child is no sorcery. The amulet stays at the child’s neck, and {B} leaves the court angry.",
                 gain=["kehillah_din_gain_opinion_effect = { WHO = scope:kbd_litigant_a }"],
                 cost=["kehillah_din_cost_opinion_effect = { WHO = scope:kbd_litigant_b }",
                       "kehillah_din_cost_piety_effect = { SIZE = minor }"]),
            dict(line="“The physician sees him first. The amulet waits in the chest.”",
                 flavor="The physician is sent for, and the amulet is locked away.",
                 skill="stewardship", plus=["patient", "temperate"], minus=["impatient"],
                 outcome=f"The court sends for the physician, and locks the amulet in the chest until the child has been seen. {A} and {B} both wait.",
                 gain=["kehillah_din_gain_pillar_effect = { PILLAR = stability SIZE = minor }"],
                 cost=["kehillah_din_cost_gold_effect = { SIZE = minor }"]),
        ],
    ),
    # 7. The old case casts nobody: no litigants, no captive. His family and the householders are
    # described, not named; the captors' answer is a roll (kehillah_din_case7_captive_effect).
    dict(
        n=7, litigants=False, file="events/kehillah_bet_din_events.txt", base="006",
        title="A Captive’s Ransom",
        desc=("A young man of the community has been taken captive. The captors ask four times the usual ransom. Their "
              "agent waits outside the court, and they sail tonight. His family, who have already sold their house, "
              "beg the court to pay. Householders whose own sons travel the same road answer that if the town pays "
              "four times over, it will be asked again.\n\n"
              "The court must decide what the community will offer."),
        answers=[
            dict(line="“A life is a life. Pay it.”",
                 flavor="The chest pays half, which is twice the usual price. Every household is taxed for the other half. The agent is handed the full price.",
                 skill="diplomacy", plus=["compassionate", "generous"], minus=["greedy"],
                 outcome="The court pays what the captors ask: half from the chest, and half from a tax on every household. The agent is handed the full price.",
                 gain=["kehillah_din_case7_captive_effect = { ODDS = high HOME = 85 LOST = 15 }"],
                 cost=["kehillah_din_cost_gold_effect = { SIZE = medium }",
                       "kehillah_din_cost_pillar_effect = { PILLAR = prosperity SIZE = minor }"]),
            dict(line="“The usual price, and no more.”",
                 flavor="A messenger goes out to bargain with the agent while the court waits.",
                 skill="learning", plus=["stubborn", "callous"], minus=["compassionate"],
                 outcome="The court offers the usual price and no more. A messenger goes out to bargain with the agent, and the court waits for the answer.",
                 gain=["kehillah_din_gain_gold_effect = { SIZE = minor }"],
                 cost=["kehillah_din_case7_captive_effect = { ODDS = low HOME = 35 LOST = 65 }"]),
            dict(line="“The chest gives the usual price. Kin and friends may add to it.”",
                 flavor="A bowl is passed around the court, and the agent is offered whatever is in it.",
                 skill="stewardship", plus=["gregarious", "humble"], minus=["shy"],
                 outcome="The chest gives the usual price, and a bowl is passed around the court for the rest. The agent is offered whatever is in it.",
                 gain=["kehillah_din_case7_captive_effect = { ODDS = fair HOME = 55 LOST = 45 }"],
                 cost=["kehillah_din_cost_pillar_effect = { PILLAR = prosperity SIZE = minor }"]),
        ],
        ordinance=dict(pos=2, key="ransom_limit"),
    ),
    # 13. Generic casting. The beadle is not a scope, so he is not named.
    dict(
        n=13, file="events/kehillah_bet_din_expansion_events.txt", base="013",
        title="The Marked Purse",
        desc=(f"The beadle found a purse in the snow by the synagogue door, and cried it on three Sabbaths, holding it "
              f"up so that everyone could see it. Now {A} and {B} both claim it. {A} says that it is tied with three "
              f"knots of red thread, and it is. {B} says that it holds eleven silver pennies and one clipped one, and "
              f"it does. Everyone saw the knots. Nobody but the beadle has seen inside.\n\n"
              f"The court must decide whose purse it is."),
        answers=[
            dict(line="“Each swears that it is his, and they share it.”",
                 flavor="Both swear before the Ark, and the coins are counted out in two piles.",
                 skill="diplomacy", plus=["trusting", "forgiving"], minus=["paranoid"],
                 outcome=f"{A} and {B} each swear before the Ark that the purse is theirs, and the coins are counted out in two piles. One of them has sworn falsely.",
                 gain=["kehillah_din_gain_pillar_effect = { PILLAR = stability SIZE = minor }"],
                 cost=["kehillah_din_cost_piety_effect = { SIZE = minor }"]),
            dict(line=f"“Nobody saw inside. It is {B}’s.”",
                 flavor=f"{B} takes the purse.",
                 skill="learning", plus=["just", "paranoid"], minus=["trusting"],
                 outcome=f"Only the owner could know what was inside, so the court gives the purse to {B}. {A} leaves with nothing.",
                 gain=["kehillah_din_gain_pillar_effect = { PILLAR = greatness SIZE = minor }",
                       "kehillah_din_gain_opinion_effect = { WHO = scope:kbd_litigant_b }"],
                 cost=["kehillah_din_cost_opinion_effect = { WHO = scope:kbd_litigant_a }"]),
            dict(line="“Neither has proven it. Let it wait for Elijah.”",
                 flavor="The purse is sealed and put in the chest, and stays there.",
                 skill="stewardship", plus=["patient", "stubborn"], minus=["impatient"],
                 outcome=f"Neither {A} nor {B} has proven the purse theirs. It is sealed and put in the chest until Elijah comes.",
                 gain=["kehillah_din_gain_pillar_effect = { PILLAR = prosperity SIZE = minor }"],
                 cost=["kehillah_din_cost_opinion_effect = { WHO = scope:kbd_litigant_a }",
                       "kehillah_din_cost_opinion_effect = { WHO = scope:kbd_litigant_b }"]),
        ],
    ),
    # 33. Generic casting: A is not known to run the tannery, so A speaks for it.
    dict(
        n=33, file="events/kehillah_bet_din_tanner_courtyard_events.txt", base="033",
        title="The Tanner and the Courtyard",
        desc=(f"{A} speaks for the tannery beside a shared courtyard, and the water in the courtyard runs brown. {B} "
              f"speaks for the neighbors, whose children are often sick. The tannery was here before most of them. "
              f"The tanner’s household lives by it, and the whole quarter shares in what it earns.\n\n"
              f"The court must decide whether the tannery may stay."),
        answers=[
            dict(line="“It was here first. It stays.”",
                 flavor="The neighbors may move if they wish. None do, and before the year is out there is sickness in their families.",
                 skill="stewardship", plus=["greedy", "callous"], minus=["compassionate"],
                 outcome=f"The court rules that the tannery was here first, and it stays. {B} and the neighbors may move if they wish.",
                 gain=["kehillah_din_gain_pillar_effect = { PILLAR = prosperity SIZE = minor }"],
                 cost=["kehillah_din_case33_illness_effect = yes",
                       "kehillah_din_cost_opinion_effect = { WHO = scope:kbd_litigant_b }"]),
            dict(line="“A tannery belongs outside the town.”",
                 flavor="It must close, and the tanner’s household needs other work.",
                 skill="learning", plus=["just", "compassionate"], minus=["greedy"],
                 outcome=f"The court sends the tannery outside the town. It closes here, and {A} goes home to a household that needs other work.",
                 gain=["kehillah_din_gain_pillar_effect = { PILLAR = stability SIZE = minor }",
                       "kehillah_din_gain_opinion_effect = { WHO = scope:kbd_litigant_b }"],
                 cost=["kehillah_din_cost_pillar_effect = { PILLAR = prosperity SIZE = minor }",
                       "kehillah_din_cost_household_effect = { WHO = scope:kbd_litigant_a }"]),
            dict(line="“Whoever fouls the water pays for clean.”",
                 flavor="The tannery stays, and must pay for water to be carried in.",
                 skill="diplomacy", plus=["patient", "diligent"], minus=["lazy"],
                 outcome=f"The tannery stays, and pays for clean water to be carried into the courtyard. {A} counts the cost, and {B}’s neighbors draw clean water.",
                 gain=["kehillah_din_gain_pillar_effect = { PILLAR = stability SIZE = minor }"],
                 cost=["kehillah_din_cost_household_effect = { WHO = scope:kbd_litigant_a }",
                       "kehillah_din_cost_opinion_effect = { WHO = scope:kbd_litigant_a }"]),
        ],
    ),
    # 44. Generic casting. The rabbi and the old reader are not scopes, so neither is named; the reader's
    # age is "old", not seventy, since a real Chazzan or Tutor may stand behind him.
    dict(
        n=44, file="events/kehillah_bet_din_reader_accent_events.txt", base="044",
        title="The Reader’s Disputed Accent",
        desc=(f"A rabbi says that the Torah is being read here with the wrong vowels, and wants the reader replaced. "
              f"{A} speaks for the rabbi. {B} speaks for the reader, who has taught every child in the room and reads "
              f"as his own teacher did. The reader offers to learn. He is old, and he cannot do it.\n\n"
              f"The court must decide how the Torah is read."),
        answers=[
            dict(line="“Read it correctly, with a new reader.”",
                 flavor="The old reader is dismissed, and a younger man takes his post. He still comes, and sits at the back.",
                 skill="learning", plus=["zealous", "callous"], minus=["compassionate"],
                 outcome=f"The court rules for the rabbi, and {A} has won. The old reader is dismissed, and a younger man takes his post. The old man still comes, and sits at the back.",
                 gain=["kehillah_din_gain_pillar_effect = { PILLAR = greatness SIZE = minor }",
                       "kehillah_din_gain_opinion_effect = { WHO = scope:kbd_litigant_a }"],
                 cost=["kehillah_din_case44_replace_reader_effect = yes"]),
            dict(line="“He reads as we have always read.”",
                 flavor="The rabbi stays, and winces every Sabbath.",
                 skill="diplomacy", plus=["compassionate", "content"], minus=["zealous"],
                 outcome=f"The court rules for the old reader, as {B} asked. He reads as the community always has, and the rabbi winces every Sabbath.",
                 gain=["kehillah_din_case44_reader_grateful_effect = yes",
                       "kehillah_din_gain_pillar_effect = { PILLAR = stability SIZE = minor }"],
                 cost=["kehillah_din_cost_opinion_effect = { WHO = scope:kbd_litigant_a }"]),
            dict(line="“He reads until he dies. The children learn the new way.”",
                 flavor="In time there will be no quarrel. For now, the children correct him.",
                 skill="stewardship", plus=["patient", "humble"], minus=["impatient"],
                 outcome=f"The old reader keeps his post until he dies, and the children learn the new way. Neither {A} nor {B} has all they asked, and for now the children correct him.",
                 gain=["kehillah_din_gain_pillar_effect = { PILLAR = greatness SIZE = minor }"],
                 cost=["kehillah_din_cost_opinion_small_effect = { WHO = scope:kbd_litigant_a }",
                       "kehillah_din_cost_opinion_small_effect = { WHO = scope:kbd_litigant_b }"]),
        ],
    ),
]
