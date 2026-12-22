"""The doc's Bet Din cases 14, 15, 16, 27, 28 and 68, as the game runs them (2026-12-22, the ruling rework, phase 6).

Same fields as scripts/kehillah_din_ruling_cases_data.py (see its docstring). Written from the "Forty Bet Din
cases" doc. The parties are cast by the generic picker (any adult, either sex), so the text gives them no
sex, kin or age; where the doc's person is a relative or a woman, the party speaks for that person or the
detail is dropped.
"""

A = "[kbd_litigant_a.GetFirstName]"
B = "[kbd_litigant_b.GetFirstName]"

# The poorer households: heads of Struggling households (kehillah_court_struggling_head_trigger).
POOR = 'kehillah_court_struggling_head_trigger'

CASES = [
    dict(
        n=14, file="events/kehillah_bet_din_barnacle_goose_events.txt", base="014",
        title="The Needle in the Goose",
        desc=(f"{A} fattened one goose all winter for the Sabbath table. When {B} slaughtered it and opened it, "
              f"there was a needle in the wall of its gizzard. There is no blood on the needle. {B} will not pass "
              f"the bird, so {A} has brought it to the court on a plate, with the needle beside it. The Sabbath "
              "begins tomorrow.\n\n"
              "The court must decide whether the goose may be eaten."),
        answers=[
            dict(line="“No blood, so no wound before the knife. It may be eaten.”",
                 flavor=f"The goose goes back to {A}’s kitchen.",
                 skill="learning", plus=["compassionate", "trusting"], minus=["paranoid"],
                 outcome=f"The goose may be eaten, and it goes back to {A}’s kitchen. {B} will not say that it was right, "
                         "and the strictest households keep away from that table.",
                 gain=["kehillah_din_gain_opinion_effect = { WHO = scope:kbd_litigant_a }",
                       "kehillah_din_gain_pillar_effect = { PILLAR = greatness SIZE = minor }"],
                 cost=["kehillah_din_cost_opinion_effect = { WHO = scope:kbd_litigant_b }",
                       "kehillah_din_cost_strict_effect = yes"]),
            dict(line="“A needle in the gizzard. It is forbidden.”",
                 flavor="The goose is sold to a gentile for a third of its worth.",
                 skill="diplomacy", plus=["zealous", "paranoid"], minus=["trusting"],
                 outcome=f"The goose is forbidden, and {A} sells it to a gentile for a third of its worth. {B} is satisfied.",
                 gain=["kehillah_din_gain_strict_effect = yes",
                       "kehillah_din_gain_opinion_effect = { WHO = scope:kbd_litigant_b }"],
                 cost=["kehillah_din_cost_household_effect = { WHO = scope:kbd_litigant_a }",
                       "kehillah_din_cost_opinion_effect = { WHO = scope:kbd_litigant_a }"]),
            dict(line="“It is forbidden, and the chest pays for it.”",
                 flavor=f"{A} buys another bird with the chest’s money before nightfall.",
                 skill="stewardship", plus=["generous", "compassionate"], minus=["greedy"],
                 outcome=f"The goose is forbidden, and the chest pays for it. {A} buys another bird before nightfall, "
                         "and nobody can doubt what is on the Sabbath table.",
                 gain=["kehillah_din_gain_opinion_effect = { WHO = scope:kbd_litigant_a }"],
                 cost=["kehillah_din_cost_gold_effect = { SIZE = minor }"]),
        ],
    ),
    dict(
        n=15, file="events/kehillah_bet_din_mikvah_events.txt", base="015",
        title="The Leaking Mikvah",
        desc=(f"Last winter {B} paid for a stone channel to join the mikvah’s pool to the rain cistern beside it. "
              f"Now {B} says that the pool sinks a finger’s breadth every night, so the channel must be leaking. "
              "If the pool has held too little water, every immersion in it since the frost was void. "
              f"{A}, who keeps the mikvah, says that the pool is full every morning when its door is opened, "
              "and that women come every night.\n\n"
              "The court must decide whether the mikvah stays open."),
        answers=[
            dict(line="“Close it until the masons have opened the channel.”",
                 flavor="Until the work is done, women walk to the river in the cold.",
                 skill="learning", plus=["zealous", "diligent"], minus=["compassionate"],
                 outcome=f"The mikvah is closed until the masons have opened the channel, as {B} asked. "
                         "Until the work is done, the women walk to the river in the cold.",
                 gain=["kehillah_din_gain_piety_effect = { SIZE = minor }",
                       "kehillah_din_gain_opinion_effect = { WHO = scope:kbd_litigant_b }"],
                 cost=["kehillah_din_cost_group_effect = { TEXT = c15_women LIMIT = kehillah_din_group_women_trigger }"]),
            dict(line=f"“It was full this morning. It stays open, and {A} measures it each night.”",
                 flavor="A notched rod hangs by the pool.",
                 skill="diplomacy", plus=["trusting", "content"], minus=["paranoid"],
                 outcome=f"The mikvah stays open. A notched rod hangs by the pool, and {A} measures the water each night.",
                 gain=["kehillah_din_gain_opinion_effect = { WHO = scope:kbd_litigant_a }"],
                 cost=["kehillah_din_cost_opinion_effect = { WHO = scope:kbd_litigant_b }"]),
            dict(line="“Line the pool anew, and the community pays.”",
                 flavor="The masons start tomorrow, and the mikvah is shut for a week.",
                 skill="stewardship", plus=["diligent", "generous"], minus=["greedy"],
                 outcome="The pool is lined anew at the community’s cost. The mikvah is shut for a week, "
                         "and when it opens nobody doubts the water.",
                 gain=["kehillah_din_gain_pillar_effect = { PILLAR = stability SIZE = minor }"],
                 cost=["kehillah_din_cost_gold_effect = { SIZE = minor }"]),
        ],
        ordinance=dict(pos=3, key="mikvah_penny"),
        loc={
            "kehillah_din_group_c15_women_gain_tt": "The women of the community are grateful",
            "kehillah_din_group_c15_women_cost_tt": "The women of the community resent you",
        },
    ),
    dict(
        n=16, file="events/kehillah_bet_din_inheritance_events.txt", base="016",
        title="The Brother and His Half-Sisters",
        desc=("A vintner of the quarter has died, leaving a house and a small vineyard. By law his son inherits. "
              "But he also left two daughters by his second wife, aged twelve and nine, and his ketubah promised "
              f"that they would be fed from his estate until they married. {B}, who speaks for the girls, says "
              f"that the vineyard cannot feed the girls and their brother both. {A} speaks for the son, who is "
              "nineteen and has nothing else.\n\n"
              "The court must decide who lives from the estate."),
        answers=[
            dict(line="“The estate is small. The girls are fed, and the son must fend for himself.”",
                 flavor="The son leaves the house to find work.",
                 skill="learning", plus=["just", "compassionate"], minus=["callous"],
                 outcome=f"The girls are fed from the estate, as {B} asked. Their brother leaves the house to find work, "
                         f"and {A} says that the court has turned a young man out.",
                 gain=["kehillah_din_gain_pillar_effect = { PILLAR = greatness SIZE = minor }",
                       "kehillah_din_gain_opinion_effect = { WHO = scope:kbd_litigant_b }"],
                 cost=["kehillah_din_cost_opinion_effect = { WHO = scope:kbd_litigant_a }"]),
            dict(line="“It is enough for all three. The son inherits, and feeds his sisters from it.”",
                 flavor="The girls stay in the house, at their brother’s table.",
                 skill="diplomacy", plus=["trusting", "content"], minus=["paranoid"],
                 outcome=f"The son inherits, as {A} asked, and the girls stay in the house at his table. "
                         f"{B} says that they will go hungry before the year is out.",
                 gain=["kehillah_din_gain_pillar_effect = { PILLAR = stability SIZE = minor }"],
                 cost=["kehillah_din_cost_opinion_effect = { WHO = scope:kbd_litigant_b }"]),
            dict(line="“Sell the vineyard. Half for the girls’ dowries, half for the son.”",
                 flavor="A buyer is found before the court rises.",
                 skill="stewardship", plus=["diligent", "generous"], minus=["lazy"],
                 outcome=f"The vineyard is sold before the court rises, and the money is divided. Each side has something, "
                         f"and the family’s land is gone; {A} and {B} both grumble.",
                 gain=["kehillah_din_gain_pillar_effect = { PILLAR = prosperity SIZE = minor }"],
                 cost=["kehillah_din_cost_opinion_small_effect = { WHO = scope:kbd_litigant_a }",
                       "kehillah_din_cost_opinion_small_effect = { WHO = scope:kbd_litigant_b }"]),
        ],
    ),
    dict(
        n=27, file="events/kehillah_bet_din_bilingual_loan_events.txt", base="027",
        title="The Loan Written Twice",
        desc=(f"{A} lent {B} forty silver pieces, and two deeds were written. The Hebrew deed, signed before this "
              "community’s witnesses, asks for the forty and nothing more. The other, sealed in the lord’s court, "
              f"adds two pennies a week on every pound. {A} has now sued on the second. {B} says that a Jew may not "
              f"take interest from a Jew. {A} says that {B} knew both deeds when the money changed hands, and asked "
              "for the lord’s seal in person.\n\n"
              f"The court must decide what {B} pays."),
        answers=[
            dict(line=f"“No interest between Jews. {B} pays the forty, and the lord’s deed is burned.”",
                 flavor=f"{A} must drop the suit in the lord’s court.",
                 skill="learning", plus=["just", "zealous"], minus=["cynical"],
                 outcome=f"{B} pays the forty and no more, and the lord’s deed is burned. {A} drops the suit in the "
                         "lord’s court, and the profit with it.",
                 gain=["kehillah_din_gain_pillar_effect = { PILLAR = greatness SIZE = minor }",
                       "kehillah_din_gain_piety_effect = { SIZE = minor }"],
                 cost=["kehillah_din_cost_opinion_effect = { WHO = scope:kbd_litigant_a }"]),
            dict(line=f"“{B} signed both, and pays what was signed.”",
                 flavor=f"{B} pays the forty and the interest.",
                 skill="stewardship", plus=["diligent", "stubborn"], minus=["compassionate"],
                 outcome=f"{B} pays the forty and the interest, as the lord’s deed says. Every lender in the quarter "
                         "hears that deeds signed here are kept.",
                 gain=["kehillah_din_gain_pillar_effect = { PILLAR = prosperity SIZE = minor }"],
                 cost=["kehillah_din_cost_piety_effect = { SIZE = minor }",
                       "kehillah_din_cost_strict_effect = yes",
                       "kehillah_din_cost_opinion_effect = { WHO = scope:kbd_litigant_b }"]),
            dict(line=f"“{B} pays the forty. The interest goes to the poor.”",
                 flavor=f"{B} pays the interest into the chest instead.",
                 skill="diplomacy", plus=["generous", "compassionate"], minus=["greedy"],
                 outcome=f"{B} pays the forty to {A}, and the interest into the chest for the poor. "
                         "Neither of them thanks the court.",
                 gain=["kehillah_din_gain_piety_effect = { SIZE = minor }",
                       f"kehillah_din_gain_group_effect = {{ TEXT = c27_poor LIMIT = {POOR} }}"],
                 cost=["kehillah_din_cost_opinion_effect = { WHO = scope:kbd_litigant_a }",
                       "kehillah_din_cost_opinion_effect = { WHO = scope:kbd_litigant_b }"]),
        ],
        loc={
            "kehillah_din_group_c27_poor_gain_tt": "The poorer households are grateful",
            "kehillah_din_group_c27_poor_cost_tt": "The poorer households resent you",
        },
    ),
    dict(
        n=28, file="events/kehillah_bet_din_tax_exemption_events.txt", base="028",
        title="The Letter Under the Lord’s Seal",
        desc=("The lord has demanded a levy from the community, and the assessors have set each household’s share "
              f"by its wealth. {A} shows a letter under the lord’s seal that frees its bearer from the levy: {A} "
              f"lends to the lord, and this is the reward. {B}, one of the assessors, says that {A}’s share must now "
              "fall on everyone else, and the poorest will go without their winter’s wood.\n\n"
              f"The court must decide whether {A} pays."),
        answers=[
            dict(line=f"“The letter frees {A} from the lord, not from us. {A} pays the share.”",
                 flavor=f"{A} pays, and says nothing.",
                 skill="learning", plus=["just", "brave"], minus=["craven"],
                 outcome=f"The letter does not reach the community’s own levy, and {A} pays the share. "
                         "The poorest households keep their winter’s wood.",
                 gain=["kehillah_din_gain_pillar_effect = { PILLAR = stability SIZE = minor }",
                       f"kehillah_din_gain_group_effect = {{ TEXT = c28_poor LIMIT = {POOR} }}"],
                 cost=["kehillah_din_cost_opinion_effect = { WHO = scope:kbd_litigant_a }",
                       "kehillah_din_cost_lord_effect = yes"]),
            dict(line="“The letter stands. The rest pay more.”",
                 flavor="Every other share rises.",
                 skill="diplomacy", plus=["ambitious", "gregarious"], minus=["just"],
                 outcome=f"The lord’s letter stands, and {A} pays nothing. Every other share rises, "
                         f"as {B} warned.",
                 gain=["kehillah_din_gain_opinion_effect = { WHO = scope:kbd_litigant_a }",
                       "kehillah_din_gain_lord_effect = yes"],
                 cost=["kehillah_din_cost_pillar_effect = { PILLAR = prosperity SIZE = minor }"]),
            dict(line=f"“{A} pays half, and lends the chest the rest.”",
                 flavor=f"The chest pays the levy on time, and owes {A}.",
                 skill="stewardship", plus=["patient", "diligent"], minus=["impatient"],
                 outcome=f"{A} pays half the share and lends the chest the rest. The levy reaches the lord on time, "
                         f"and the chest owes {A}.",
                 gain=["kehillah_din_gain_lord_effect = yes"],
                 cost=["kehillah_din_cost_opinion_small_effect = { WHO = scope:kbd_litigant_a }",
                       "kehillah_din_cost_gold_effect = { SIZE = minor }"]),
        ],
        ordinance=dict(pos=1, key="one_levy"),
        loc={
            "kehillah_din_group_c28_poor_gain_tt": "The poorer households are grateful",
            "kehillah_din_group_c28_poor_cost_tt": "The poorer households resent you",
        },
    ),
    dict(
        n=68, file="events/kehillah_bet_din_sabbath_stall_events.txt", base="068",
        title="The Sabbath Market Stall",
        desc=(f"The lord’s market is held on the Sabbath. {A} sells cloth there from a stall shared with a gentile "
              f"partner, who keeps it open while {A} rests, and every week they divide the takings. {B} sells cloth "
              f"too, and keeps that stall shut on the Sabbath. {B} says that {A} profits from the Sabbath, and takes "
              f"{B}’s customers.\n\n"
              "The court must decide whether the stall may stay open."),
        answers=[
            dict(line=f"“The Sabbath is the partner’s. He keeps all its takings, and {A} takes another day.”",
                 flavor="The partners divide the week instead of the money.",
                 skill="learning", plus=["diligent", "just"], minus=["zealous"],
                 outcome=f"The stall stays open, but the Sabbath and its takings are the partner’s, and {A} keeps "
                         f"another day. {B} says that it is the same stall either way.",
                 gain=["kehillah_din_gain_pillar_effect = { PILLAR = prosperity SIZE = minor }",
                       "kehillah_din_gain_opinion_effect = { WHO = scope:kbd_litigant_a }"],
                 cost=["kehillah_din_cost_opinion_effect = { WHO = scope:kbd_litigant_b }"]),
            dict(line="“No stall of ours stands open on the Sabbath.”",
                 flavor="The stall is shut on the Sabbath, and the partner looks for another.",
                 skill="diplomacy", plus=["zealous", "stubborn"], minus=["cynical"],
                 outcome=f"{A}’s stall is shut on the Sabbath, as {B} asked, and the partner looks for another.",
                 gain=["kehillah_din_gain_piety_effect = { SIZE = minor }",
                       "kehillah_din_gain_opinion_effect = { WHO = scope:kbd_litigant_b }"],
                 cost=["kehillah_din_cost_household_effect = { WHO = scope:kbd_litigant_a }"]),
            dict(line=f"“It stays open, and {A}’s half of the Sabbath goes to the poor.”",
                 flavor="Every week, a share of the takings goes into the chest.",
                 skill="stewardship", plus=["generous", "honest"], minus=["greedy"],
                 outcome=f"The stall stays open, and every week {A}’s half of the Sabbath takings goes into the chest "
                         "for the poor.",
                 gain=["kehillah_din_gain_piety_effect = { SIZE = minor }",
                       f"kehillah_din_gain_group_effect = {{ TEXT = c68_poor LIMIT = {POOR} }}"],
                 cost=["kehillah_din_cost_opinion_effect = { WHO = scope:kbd_litigant_a }"]),
        ],
        ordinance=dict(pos=2, key="shut_on_sabbath"),
        loc={
            "kehillah_din_group_c68_poor_gain_tt": "The poorer households are grateful",
            "kehillah_din_group_c68_poor_cost_tt": "The poorer households resent you",
        },
    ),
]
