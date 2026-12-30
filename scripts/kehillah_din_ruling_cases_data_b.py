"""The doc's Bet Din cases 14, 15, 16, 27, 28 and 68, as the game runs them (2026-12-22, the ruling rework, phase 6).

Same fields as scripts/kehillah_din_ruling_cases_data.py (see its docstring), plus cast, extras and draw. Written
from the "Forty Bet Din cases" doc, and cast as its "Cast:" lines say (the casting toolkit in
common/scripted_effects/kehillah_din_casting_effects.txt; this batch's own casting and outcomes in
kehillah_din_ruling_cases_extra_b_effects.txt and common/scripted_triggers/kehillah_din_casting_extra_b_triggers.txt).
The text says only what the casting guarantees: where a party's sex is not certain, it uses the
pronoun functions.
"""

A = "[kbd_litigant_a.GetFirstName]"
B = "[kbd_litigant_b.GetFirstName]"


def P(role, fn):
    """A party's pronoun: P("a", "GetSheHe|U") -> [kbd_litigant_a.GetSheHe|U]."""
    return f"[kbd_litigant_{role}.{fn}]"


LORD = "[kbd_lord.GetTitledFirstName]"
PARTNER = "[kbd_partner.GetFirstName]"
GIRL1 = "[kbd_girl1.GetFirstName]"
GIRL2 = "[kbd_girl2.GetFirstName]"
FATHER = "[kbd_father.GetFirstName]"

# The poorer households: heads of Struggling households (kehillah_court_struggling_head_trigger).
POOR = 'kehillah_court_struggling_head_trigger'


def goose_desc(purpose, when):
    return (f"{A} fattened one goose all winter {purpose}. When {B}, the slaughterer, opened it, "
            f"{P('b', 'GetSheHe')} found a needle in the wall of its gizzard. There is no blood on the needle. "
            f"{B} will not pass the bird, so {A} has brought it to the court on a plate, with the needle beside it. "
            f"{when}\n\n"
            "The court must decide whether the goose may be eaten.")


CASES = [
    dict(
        n=14, file="events/kehillah_bet_din_barnacle_goose_events.txt", base="014",
        title="The Needle in the Goose",
        # The slaughterer: the Shochet, or a new man. Leah: a woman who heads a poor household, or a new woman.
        # Her betrothed son, if she has one, is scope:kbd_son.
        cast=["kehillah_din_cast_post_or_create_effect = { ROLE = b OTHER = a POSITION = shochet_kehillah_position FEMALE = 0 }",
              "kehillah_din_cast_match_or_create_effect = { ROLE = a OTHER = b TRIGGER = kehillah_din_cast_poor_woman_trigger FEMALE = 100 }",
              "kehillah_din_case14_cast_son_effect = yes"],
        extras=["son"],
        desc=[("exists = scope:kbd_son",
               goose_desc("for the wedding of her son, [kbd_son.GetFirstName]", "The wedding is tomorrow.")),
              (None, goose_desc("for the Sabbath table", "The Sabbath begins tomorrow."))],
        answers=[
            dict(line="“No blood, so no wound before the knife. It may be eaten.”",
                 flavor=f"The goose goes back to {A}’s kitchen.",
                 # way: permits by reasoning from the missing blood
                 skill="learning", way="reading", topic="kashrut", plus=["compassionate", "trusting"], minus=["paranoid"],
                 outcome=f"The goose may be eaten, and it goes back to {A}’s kitchen. {B}, the slaughterer, will not "
                         "say that it was right, and the strictest households keep away from her table.",
                 gain=["kehillah_din_gain_opinion_effect = { WHO = scope:kbd_litigant_a }",
                       "kehillah_din_gain_prestige_effect = { SIZE = minor }"],
                 cost=["kehillah_din_cost_opinion_effect = { WHO = scope:kbd_litigant_b }",
                       "kehillah_din_cost_strict_effect = yes"]),
            dict(line="“A needle in the gizzard. It is forbidden.”",
                 flavor="The goose is sold to a gentile for a third of its worth.",
                 skill="diplomacy", way="law", topic="kashrut", plus=["zealous", "paranoid"], minus=["trusting"],
                 outcome=f"The goose is forbidden, and {A} sells it to a gentile for a third of its worth. "
                         f"{B}, the slaughterer, is satisfied.",
                 gain=["kehillah_din_gain_strict_effect = yes",
                       "kehillah_din_gain_opinion_effect = { WHO = scope:kbd_litigant_b }"],
                 cost=["kehillah_din_cost_household_effect = { WHO = scope:kbd_litigant_a }",
                       "kehillah_din_cost_opinion_effect = { WHO = scope:kbd_litigant_a }"]),
            dict(line="“It is forbidden, and the chest pays her for it.”",
                 flavor=f"{A} buys another bird with the chest’s money before nightfall.",
                 # charity: the bird is forbidden either way; what is new is the payment from the chest
                 # way: a payment from the chest
                 skill="stewardship", way="arrangement", topic="charity", plus=["generous", "compassionate"], minus=["greedy"],
                 outcome=f"The goose is forbidden, and the chest pays {A} for it. She buys another bird before "
                         "nightfall, and nobody can doubt what is on her table.",
                 gain=["kehillah_din_gain_opinion_effect = { WHO = scope:kbd_litigant_a }"],
                 cost=["kehillah_din_cost_gold_effect = { SIZE = minor }",
                       "kehillah_din_case14_paid_effect = yes"]),
        ],
    ),
    dict(
        n=15, file="events/kehillah_bet_din_mikvah_events.txt", base="015",
        title="The Leaking Mikvah",
        # Leah: the Mikvah Attendant (a woman's post), or a woman of the community, or a new woman.
        # Shimon: a man who heads another household, or a new man.
        cast=["kehillah_din_cast_post_effect = { ROLE = a OTHER = b POSITION = mikvah_attendant_kehillah_position }",
              "if = { limit = { NOT = { exists = scope:kbd_cast_pick } } kehillah_din_cast_match_or_create_effect = { ROLE = a OTHER = b TRIGGER = kehillah_din_cast_woman_trigger FEMALE = 100 } }",
              "kehillah_din_cast_match_or_create_effect = { ROLE = b OTHER = a TRIGGER = kehillah_din_case15_householder_trigger FEMALE = 0 }"],
        desc=(f"Last winter {B} paid for a stone channel to join the [kehillah_mikvah|E]’s pool to the rain cistern beside it. "
              "Now he says that the pool sinks a finger’s breadth every night, so the channel must be leaking. "
              "If the pool has held too little water, every immersion in it since the frost was void. "
              f"{A}, who keeps the mikvah, says that the pool is full every morning when she opens it, "
              "and that women come every night.\n\n"
              "The court must decide whether the mikvah stays open."),
        answers=[
            dict(line="“Close it until the masons have opened the channel.”",
                 flavor="Until the work is done, women walk to the river in the cold.",
                 skill="learning", way="law", topic="niddah", plus=["zealous", "diligent"], minus=["compassionate"],
                 outcome=f"The mikvah is closed until the masons have opened the channel, as {B} asked. "
                         "Until the work is done, the women walk to the river in the cold.",
                 gain=["kehillah_din_gain_piety_effect = { SIZE = minor }",
                       "kehillah_din_gain_opinion_effect = { WHO = scope:kbd_litigant_b }"],
                 cost=["kehillah_din_cost_group_effect = { TEXT = c15_women LIMIT = kehillah_din_group_women_trigger }",
                       "kehillah_din_case15_mikvah_closed_effect = { TEXT = channel DAYS = 30 }"]),
            dict(line=f"“It was full this morning. It stays open, and {A} measures it each night.”",
                 flavor="A notched rod hangs by the pool.",
                 # way: reasons that a pool full in the morning was full in the night
                 skill="diplomacy", way="reading", topic="niddah", plus=["trusting", "content"], minus=["paranoid"],
                 outcome=f"The mikvah stays open. A notched rod hangs by the pool, and {A} measures the water each night.",
                 gain=["kehillah_din_gain_opinion_effect = { WHO = scope:kbd_litigant_a }"],
                 cost=["kehillah_din_cost_opinion_effect = { WHO = scope:kbd_litigant_b }"]),
            dict(line="“Line the pool anew, and the community pays.”",
                 flavor="The masons start tomorrow, and the mikvah is shut for a week.",
                 # charity: the water is not argued; the community pays for its bath
                 # way: repairs, paid for by the community
                 skill="stewardship", way="arrangement", topic="charity", plus=["diligent", "generous"], minus=["greedy"],
                 outcome="The pool is lined anew at the community’s cost. The mikvah is shut for a week, "
                         "and when it opens nobody doubts the water.",
                 gain=["kehillah_din_gain_pillar_effect = { PILLAR = stability SIZE = minor }"],
                 cost=["kehillah_din_cost_gold_effect = { SIZE = minor }",
                       "kehillah_din_case15_mikvah_closed_effect = { TEXT = week DAYS = 7 }"]),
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
        # New: the father (dead before the case), Reuven (nineteen) and the girls (twelve and nine).
        # Shimon: a man of another household, or a new man.
        cast=["kehillah_din_case16_cast_family_effect = yes",
              "kehillah_din_cast_match_or_create_effect = { ROLE = b OTHER = a TRIGGER = kehillah_din_cast_man_trigger FEMALE = 0 }"],
        extras=["father", "girl1", "girl2"],
        desc=(f"{A}’s father, {FATHER}, has died, leaving a house and a small vineyard. By law the son inherits. "
              f"But {FATHER} also left two daughters by his second wife, {GIRL1} and {GIRL2}, aged twelve and nine, "
              "and his ketubah promised that they would be fed from his estate until they married. "
              f"{B}, their mother’s brother, says that the vineyard cannot feed the girls and {A} both. "
              f"{A} is nineteen, and has nothing else.\n\n"
              "The court must decide who lives from the estate."),
        answers=[
            dict(line="“The estate is small. The girls are fed, and the son must fend for himself.”",
                 flavor=f"{A} leaves the house to find work.",
                 # way: the plain rule for a small estate
                 skill="learning", way="law", topic="maintenance", plus=["just", "compassionate"], minus=["callous"],
                 outcome=f"{GIRL1} and {GIRL2} are fed from the estate, as their uncle {B} asked. {A} leaves the "
                         "house to find work, and says that the court has turned him out with nothing.",
                 gain=["kehillah_din_gain_prestige_effect = { SIZE = minor }",
                       "kehillah_din_gain_opinion_effect = { WHO = scope:kbd_litigant_b }"],
                 cost=["kehillah_din_cost_opinion_effect = { WHO = scope:kbd_litigant_a }",
                       "kehillah_din_case16_girls_fed_effect = yes"]),
            dict(line=f"“It is enough for all three. {A} inherits, and feeds his sisters from it.”",
                 flavor=f"The girls stay in the house, at {A}’s table.",
                 # way: reads the estate as large enough for the son to inherit
                 skill="diplomacy", way="reading", topic="inheritance", plus=["trusting", "content"], minus=["paranoid"],
                 outcome=f"{A} inherits, and {GIRL1} and {GIRL2} stay in the house at their brother’s table. "
                         f"Their uncle {B} says that they will go hungry before the year is out.",
                 gain=["kehillah_din_gain_pillar_effect = { PILLAR = stability SIZE = minor }",
                       "kehillah_din_case16_son_inherits_effect = yes"],
                 cost=["kehillah_din_cost_opinion_effect = { WHO = scope:kbd_litigant_b }"]),
            dict(line=f"“Sell the vineyard. Half for the girls’ dowries, half for {A}.”",
                 flavor="A buyer is soon found.",
                 # procedure: a compromise, which is a matter of how judges judge (Sanhedrin 6b)
                 # way: a sale and a division; against its passage, which only praises a compromise
                 skill="stewardship", way="arrangement", topic="procedure", plus=["diligent", "generous"], minus=["lazy"],
                 outcome=f"The vineyard is sold, and the money is divided between {A} and his "
                         f"sisters’ dowries. The family’s land is gone, and neither {A} nor {B} is content.",
                 gain=["kehillah_din_gain_earnings_effect = { SIZE = minor }",
                       "kehillah_din_case16_divided_effect = yes"],
                 cost=["kehillah_din_cost_opinion_small_effect = { WHO = scope:kbd_litigant_a }",
                       "kehillah_din_cost_opinion_small_effect = { WHO = scope:kbd_litigant_b }"]),
        ],
    ),
    dict(
        n=27, file="events/kehillah_bet_din_bilingual_loan_events.txt", base="027",
        title="The Loan Written Twice",
        # Reuven: one of the community's merchants (a business post), if there is one who can stand.
        # Shimon: the generic pick, of another household.
        cast=["kehillah_din_cast_match_effect = { ROLE = a OTHER = b TRIGGER = kehillah_din_cast_merchant_trigger }"],
        desc=(f"{A} lent {B} forty silver pieces, and two deeds were written. The Hebrew deed, signed before this "
              "community’s witnesses, asks for the forty and nothing more. The other, sealed in the lord’s court, "
              f"adds two pennies a week on every pound. {A} has now sued on the second. {B} says that a Jew may not "
              f"take [kehillah_ribbit_interest|E] from a Jew. {A} says that {B} knew both deeds when {P('b', 'GetSheHe')} took the money, "
              f"and asked for the lord’s seal {P('b', 'GetHerselfHimself')}.\n\n"
              f"The court must decide what {B} pays."),
        answers=[
            dict(line=f"“No interest between Jews. {B} pays the forty, and the lord’s deed is burned.”",
                 flavor=f"{A} must drop {P('a', 'GetHerHis')} suit in the lord’s court.",
                 skill="learning", way="law", topic="loans", plus=["just", "zealous"], minus=["cynical"],
                 outcome=f"{B} pays the forty and no more, and the lord’s deed is burned. {A} drops "
                         f"{P('a', 'GetHerHis')} suit in the lord’s court, and the profit with it.",
                 gain=["kehillah_din_gain_prestige_effect = { SIZE = minor }",
                       "kehillah_din_gain_piety_effect = { SIZE = minor }",
                       "kehillah_din_case27_forty_effect = yes"],
                 cost=["kehillah_din_cost_opinion_effect = { WHO = scope:kbd_litigant_a }"]),
            dict(line=f"“{B} signed both, and pays what was signed.”",
                 flavor=f"{B} pays the forty and the interest.",
                 # witnesses: a signed deed binds whoever signed it
                 # way: reads the second deed as binding, against the plain ban on interest
                 skill="stewardship", way="reading", topic="witnesses", plus=["diligent", "stubborn"], minus=["compassionate"],
                 outcome=f"{B} pays the forty and the interest, as the lord’s deed says. Every lender in the quarter "
                         "hears that deeds signed here are kept.",
                 gain=["kehillah_din_gain_earnings_effect = { SIZE = minor }",
                       "kehillah_din_case27_forty_effect = yes",
                       "kehillah_din_case27_interest_effect = yes"],
                 cost=["kehillah_din_cost_piety_effect = { SIZE = minor }",
                       "kehillah_din_cost_strict_effect = yes",
                       "kehillah_din_cost_opinion_effect = { WHO = scope:kbd_litigant_b }"]),
            dict(line=f"“{B} pays the forty. The interest goes to the poor.”",
                 flavor=f"{B} pays the interest into the chest instead.",
                 # charity: the interest is turned into a gift to the poor
                 # way: a payment to the poor
                 skill="diplomacy", way="arrangement", topic="charity", plus=["generous", "compassionate"], minus=["greedy"],
                 outcome=f"{B} pays the forty to {A}, and the interest into the chest for the poor. "
                         "Neither of them thanks the court.",
                 gain=["kehillah_din_gain_piety_effect = { SIZE = minor }",
                       f"kehillah_din_gain_group_effect = {{ TEXT = c27_poor LIMIT = {POOR} }}",
                       "kehillah_din_case27_forty_effect = yes",
                       "kehillah_din_case27_interest_poor_effect = yes"],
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
        # The doc's "The Richest Man’s Exemption" needs Reuven to be a man; the casting makes him the richest
        # adult who can stand, of either sex, so the title stays.
        title="The Letter Under the Lord’s Seal",
        # Shimon: the Tax Assessor, or a new man. Reuven: the richest adult who can stand. The lord: the holder
        # of the community's county.
        cast=["kehillah_din_cast_post_or_create_effect = { ROLE = b OTHER = a POSITION = kehillah_office_tax_assessor_position FEMALE = 0 }",
              "kehillah_din_cast_richest_effect = { ROLE = a OTHER = b }",
              "kehillah_din_cast_extra_lord_effect = { NAME = lord }"],
        extras=["lord"],
        desc=(f"{LORD} has demanded a levy from the community, and the assessors have set each household’s share "
              f"by its wealth. {A}, the richest {P('a', 'GetWomanMan')} in the quarter, shows a letter under "
              f"{LORD}’s seal that frees {P('a', 'GetHerHim')} from it. {P('a', 'GetSheHe|U')} lends to the lord, "
              f"and this is {P('a', 'GetHerHis')} reward. {B}, one of the assessors, says that {A}’s share must now "
              "fall on everyone else, and the poorest will go without their winter’s wood.\n\n"
              f"The court must decide whether {A} pays."),
        answers=[
            dict(line=f"“The letter frees {A} from the lord, not from us. {A} pays the share.”",
                 flavor=f"{A} pays, and says nothing.",
                 # way: the plain rule: a levy falls on every householder
                 skill="learning", way="law", topic="taxes", plus=["just", "brave"], minus=["craven"],
                 outcome=f"The letter does not reach the community’s own levy, and {A} pays the share. "
                         f"The poorest households keep their winter’s wood, but {LORD} is angry that [kbd_lord.GetHerHis] letter was set aside.",
                 gain=["kehillah_din_gain_pillar_effect = { PILLAR = stability SIZE = minor }",
                       f"kehillah_din_gain_group_effect = {{ TEXT = c28_poor LIMIT = {POOR} }}"],
                 cost=["kehillah_din_cost_opinion_effect = { WHO = scope:kbd_litigant_a }",
                       "kehillah_din_case28_lord_cost_effect = yes",
                       "kehillah_din_case28_share_effect = { TEXT = full PART = 1 }"]),
            dict(line="“The letter stands. The rest pay more.”",
                 flavor="Every other share rises.",
                 # kingdom: whether the lord's letter binds the community
                 # way: the law of the kingdom is the law
                 skill="diplomacy", way="law", topic="kingdom", plus=["ambitious", "gregarious"], minus=["just"],
                 outcome=f"{LORD}’s letter stands, and {A} pays nothing. Every other share rises, "
                         f"as {B} warned.",
                 gain=["kehillah_din_gain_opinion_effect = { WHO = scope:kbd_litigant_a }",
                       "kehillah_din_case28_lord_gain_effect = yes"],
                 cost=["kehillah_din_cost_earnings_effect = { SIZE = minor }"]),
            dict(line=f"“{A} pays half, and lends the chest the rest.”",
                 flavor=f"The chest pays the levy on time, and owes {A}.",
                 # way: a payment of half and a loan to the chest
                 skill="stewardship", way="arrangement", topic="taxes", plus=["patient", "diligent"], minus=["impatient"],
                 outcome=f"{A} pays half the share and lends the chest the rest. The levy reaches {LORD} on time, "
                         f"and the chest owes {A}.",
                 gain=["kehillah_din_case28_lord_gain_effect = yes"],
                 cost=["kehillah_din_cost_opinion_small_effect = { WHO = scope:kbd_litigant_a }",
                       "kehillah_din_case28_share_effect = { TEXT = half PART = 0.5 }",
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
        # Reuven: one of the community's merchants, if there is one who can stand. The partner: a gentile of the
        # host's faith in the community's county (the case is not drawn without one). Shimon: the generic pick.
        cast=["kehillah_din_cast_match_effect = { ROLE = a OTHER = b TRIGGER = kehillah_din_cast_merchant_trigger }",
              "kehillah_din_case68_cast_partner_effect = yes"],
        extras=["partner"],
        draw=["kehillah_din_case68_has_partner_trigger = yes"],
        desc=(f"The lord’s market is held on the Sabbath. {A} sells cloth there from a stall {P('a', 'GetSheHe')} "
              f"shares with a gentile partner, {PARTNER}, who keeps it open while {A} rests, and every week they "
              f"divide the takings. {B} sells cloth too, and keeps {P('b', 'GetHerHis')} stall shut. "
              f"{P('b', 'GetSheHe|U')} says that {A} profits from the Sabbath, and takes {P('b', 'GetHerHis')} "
              "customers.\n\n"
              "The court must decide whether the stall may stay open."),
        answers=[
            dict(line=f"“The Sabbath is the partner’s. [kbd_partner.GetSheHe|U] keeps all its takings, and {A} takes another day.”",
                 flavor="The partners divide the week instead of the money.",
                 # trade: how two partners divide their time
                 # way: reads the partnership as separate days
                 skill="learning", way="reading", topic="trade", plus=["diligent", "just"], minus=["zealous"],
                 outcome=f"The stall stays open, but the Sabbath and its takings are {PARTNER}’s, and {A} keeps "
                         f"another day. {B} says that it is the same stall either way.",
                 gain=["kehillah_din_gain_earnings_effect = { SIZE = minor }",
                       "kehillah_din_gain_opinion_effect = { WHO = scope:kbd_litigant_a }",
                       "kehillah_din_gain_opinion_effect = { WHO = scope:kbd_partner }"],
                 cost=["kehillah_din_cost_opinion_effect = { WHO = scope:kbd_litigant_b }"]),
            dict(line="“No stall of ours stands open on the Sabbath.”",
                 flavor=f"The stall is shut on the Sabbath, and {PARTNER} looks for another partner.",
                 # way: the plain rule: no work and no gain on the Sabbath
                 skill="diplomacy", way="law", topic="shabbat", plus=["zealous", "stubborn"], minus=["cynical"],
                 outcome=f"{A}’s stall is shut on the Sabbath, as {B} asked, and {PARTNER} looks for another partner.",
                 gain=["kehillah_din_gain_piety_effect = { SIZE = minor }",
                       "kehillah_din_gain_opinion_effect = { WHO = scope:kbd_litigant_b }"],
                 cost=["kehillah_din_cost_household_effect = { WHO = scope:kbd_litigant_a }",
                       "kehillah_din_cost_opinion_effect = { WHO = scope:kbd_partner }"]),
            dict(line=f"“It stays open, and {A}’s half of the Sabbath goes to the poor.”",
                 flavor="Every week, a share of the takings goes into the chest.",
                 # charity: what is earned goes to the chest
                 # way: a payment to the poor
                 skill="stewardship", way="arrangement", topic="charity", plus=["generous", "honest"], minus=["greedy"],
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
