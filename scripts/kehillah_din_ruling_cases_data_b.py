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
                 flow=dict(
                     outcome=f"{A} took the goose home under her shawl, and left the needle lying on the plate.",
                     agrees=["I have turned it over twice. There is no blood. Give her back her goose.",
                             "All winter she fed that bird, and there is not a mark on it. I would eat it."],
                     objects=[f"{B} has opened more geese than the three of us have eaten, and would not pass this one.",
                              "A needle can go in clean. I ran one through my own thumb once and never bled a drop."],
                     won="No blood. I had to hold it to the window to be sure. Let her take it home.",
                     held="When the slaughterer puts down the knife and says no, I am not the one to say yes.",
                     soured=f"Next time let her bring the bird straight to you, and save {B} the walk.",
                     arrange=dict(skill="diplomacy", price="name", label="Eat the first slice myself.",
                                  tip="You sit down at her table and eat of the bird before anyone else",
                                  yes=f"I told {A} to set me a place, and that I would eat of it first. JUDGE said that two had better come, and wanted to know about the stuffing.",
                                  no=f"I told {A} to set me a place, and that I would eat of it first. “Nobody came here about your appetite,” said JUDGE."),
                     party=dict(who="b", winner="a",
                                accept=f"{B} ran after her with the needle, since needles cost money.",
                                peace=f"{A} sent {B} the down, enough for a pillow.",
                                more=f"{B} would not touch the bird, but came to her table all the same, and ate the fish.",
                                grief=f"When a customer argues now, {B} points with the knife toward our door.",
                                effect="kehillah_din_cost_opinion_effect = { WHO = scope:kbd_litigant_b }")),
                 outcome=f"The goose may be eaten, and it goes back to {A}’s kitchen. {B}, the slaughterer, will not "
                         "say that it was right, and the strictest households keep away from her table.",
                 gain=["kehillah_din_gain_opinion_effect = { WHO = scope:kbd_litigant_a }",
                       "kehillah_din_gain_prestige_effect = { SIZE = minor }"],
                 cost=["kehillah_din_cost_opinion_effect = { WHO = scope:kbd_litigant_b }",
                       "kehillah_din_cost_strict_effect = yes"]),
            dict(line="“A needle in the gizzard. It is forbidden.”",
                 flavor="The goose is sold to a gentile for a third of its worth.",
                 skill="diplomacy", way="law", topic="kashrut", plus=["zealous", "paranoid"], minus=["trusting"],
                 flow=dict(
                     outcome="The goose went to a gentile at the market, and he wanted to know about the hole.",
                     agrees=["It hurts me to say it, with her standing there. A needle in the wall is a needle in the wall.",
                             f"If we pass this one, what do we say to {B} about the next?"],
                     objects=["One goose. She has no other, and nobody has shown me a drop of blood.",
                              "My wife sews. There is not a yard in this town without a needle in it somewhere."],
                     won="Tell her why, and show her the place. She fattened it. She ought to see.",
                     held="I looked for the blood. So did you. There is none.",
                     soured="How quickly you get through other people’s dinners.",
                     arrange=dict(skill="stewardship", price="name", label="Sell the goose for her.",
                                  tip="You take the goose to the market yourself, and stand there until you have a fair price",
                                  yes="I took the goose to the market myself, and stood there until I had a fair price for it. JUDGE thought it right that I should be seen with it.",
                                  no="I took the goose to the market myself, and stood there until I had a fair price for it. JUDGE asked whether I was proud of the extra penny."),
                     party=dict(who="a", winner="b",
                                accept=f"{A} said that she would rather know.",
                                peace=f"{B} sharpened her kitchen knives that week, and took no money for it.",
                                more=f"{A} has the children on her street picking needles out of the yards, at a nut for each.",
                                grief=f"{A} set the table that night, and put the empty plate in the middle.",
                                effect="kehillah_din_cost_opinion_effect = { WHO = scope:kbd_litigant_a }")),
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
                 flow=dict(
                     outcome=f"{A} had another goose by nightfall, thinner than the first, and nothing in it that should not be.",
                     agrees=["Good. I was going to have trouble eating tonight.",
                             "Forbid it and pay her. It is a goose. We will not be ruined."],
                     objects=["There are hens in this town with worse than needles in them. They will all be on this table by the new moon.",
                              "Rule on the goose, and leave the chest shut. I do not like to see an answer softened with money."],
                     won="Pay her, then. The next one who comes in with a bird had better be as poor.",
                     held="I can hear them plucking already.",
                     soured="It is a pleasure to watch you give, out of that chest. I have never seen it done out of your own.",
                     arrange=dict(skill="stewardship", price="chest", label="Find a goose at cost.",
                                  tip="You ask a friend with a full yard to sell the chest a bird for what it cost to feed",
                                  yes="I asked a friend with a full yard to let the chest have one at cost. JUDGE heard the price, and could find nothing wrong with it.",
                                  no="I asked a friend with a full yard to let the chest have one at cost. JUDGE heard the price, and said that my friend was no friend of the chest."),
                     party=dict(who="keeper", winner="a",
                                accept="KEEPER chose the bird, and felt its breast with both thumbs before paying.",
                                peace=f"{B} came to {A}’s kitchen to open the new one, and they both held their breath.",
                                more="KEEPER threw in a jar of fat that nobody had asked for.",
                                grief="KEEPER calls it the community’s goose, and wants to know when we are all to be fed from it.",
                                effect="kehillah_din_cost_opinion_small_effect = { WHO = scope:kbd_flow_keeper }")),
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
                 flow=dict(
                     outcome="The masons broke open the channel. Until they were done, the women went down to the river with a lantern, in twos.",
                     agrees=["My daughter has gone there every month since the frost. Close it.",
                             "Masons work fast when they are told who is waiting."],
                     objects=["Have you put your hand in that river this week? There is ice along the edges.",
                              f"You will frighten every wife in the quarter about last winter, over a finger’s breadth that {B} measured with his own finger."],
                     won="Close it. But a fire on the riverbank, every night, and someone to mind it.",
                     held="I put my hand in that river this morning, and I could not hold my pen afterward.",
                     soured="They will be very warm, I am sure, thinking of how careful you were.",
                     arrange=dict(skill="stewardship", price="chest", label="Have the masons work at night.",
                                  tip="The chest pays the masons double to work by torchlight",
                                  yes="The chest paid the masons double to work by torchlight. JUDGE went to see them begin, and told me yes on the way back.",
                                  no="The chest paid the masons double to work by torchlight. It still left a good many nights of river, and JUDGE had added them up."),
                     party=dict(who="a", winner="b",
                                accept=f"{A} had drained the pool herself, so that they could start at once.",
                                peace=f"{B} carried the lantern as far as the bank, and {A} took it from there.",
                                more=f"{A} sat by the river every night until the work was done, with dry sheets warming at a brazier.",
                                grief=f"{A} handed us the key, and said that we had better keep the place ourselves.",
                                effect="kehillah_din_cost_opinion_small_effect = { WHO = scope:kbd_litigant_a }")),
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
                 flow=dict(
                     outcome=f"A notched rod hangs by the pool, and {A} measures the water every night before the last lamp is put out.",
                     agrees=["It was full this morning. She showed me the mark on the stone.",
                             "A rod, and a pair of eyes we trust. I ask no more of my own cistern."],
                     objects=[f"{B} paid for that channel. He has no reason to tell us that it leaks, and he is telling us.",
                              "It is full in the morning because the cistern tops it up in the night. And what was it at midnight?"],
                     won=f"Let {B} read the rod as well, once a week. She can put up with him for that long.",
                     held="A man does not come here to say that his own gift is spoiled, unless it is.",
                     soured="He paid for the stone, and you have called him a fool in front of the whole court.",
                     arrange=dict(skill="stewardship", price="name", label="Watch the pool for a night.",
                                  tip="You sit by the pool from the last lamp until morning, and mark the water every hour",
                                  yes="I sat by the pool from the last lamp until morning, and chalked the stone every hour. JUDGE came at dawn to see the marks, and all but one were on the same line.",
                                  no="I sat by the pool from the last lamp until morning, and chalked the stone every hour. JUDGE came at dawn, and put a finger on the lowest mark."),
                     party=dict(who="b", winner="a",
                                accept=f"{B} cut the notches in the rod himself.",
                                peace=f"{A} sends him the count before every Sabbath. It is always the same number.",
                                more=f"{B} had the channel sealed again at his own cost, on a day when nobody needed the pool.",
                                grief=f"{B} says that he paid for a leak, and that the court has hung a stick beside it.",
                                effect="kehillah_din_cost_opinion_effect = { WHO = scope:kbd_litigant_b }")),
                 outcome=f"The mikvah stays open. A notched rod hangs by the pool, and {A} measures the water each night.",
                 gain=["kehillah_din_gain_opinion_effect = { WHO = scope:kbd_litigant_a }"],
                 cost=["kehillah_din_cost_opinion_effect = { WHO = scope:kbd_litigant_b }"]),
            dict(line="“Line the pool anew, and the community pays.”",
                 flavor="The masons start tomorrow, and the mikvah is shut for a week.",
                 # charity: the water is not argued; the community pays for its bath
                 # way: repairs, paid for by the community
                 skill="stewardship", way="arrangement", topic="charity", plus=["diligent", "generous"], minus=["greedy"],
                 flow=dict(
                     outcome="The pool was lined with new stone, and for a week the mikvah was shut. The night it opened again, there was a line down the stairs.",
                     agrees=["A week, and then nobody ever has to bring this up again.",
                             "That floor was slippery in any case. My wife has been saying so for years."],
                     objects=["We are mending a thing before anyone has shown me that it is broken.",
                              "A week, say the masons. The same masons who built the channel?"],
                     won="Mend it. When they lift the old stones, I want to be there to see whether it was broken.",
                     held="First show me the crack.",
                     soured="At your own house, I notice, you wait until the rain comes in.",
                     arrange=dict(skill="diplomacy", price="name", label="Talk to the quarryman.",
                                  tip="You persuade the quarryman to sell the community his stone at cost",
                                  yes="I talked the quarryman down to what the stone had cost him. JUDGE said that at that price the pool could have two floors.",
                                  no="I talked the quarryman down to what the stone had cost him. Cheap stone, said JUDGE, was how we had come to be here."),
                     party=dict(who="keeper", winner="b",
                                accept="KEEPER had the masons up at first light every day until it was done.",
                                peace=f"The night the rain filled it, {A} sent for {B} to come and look.",
                                more="KEEPER found the money for a stove in the outer room as well.",
                                grief="KEEPER prices everything else we ask for in feet of that stone.",
                                effect="kehillah_din_cost_opinion_small_effect = { WHO = scope:kbd_flow_keeper }")),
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
                 flow=dict(
                     outcome=f"{A} left on foot with his father’s razor and a loaf. {GIRL1} and {GIRL2} kept the house.",
                     agrees=["He is nineteen and has two hands. They are twelve and nine.",
                             "His father signed that promise. I did not hear anyone say that the ink was false."],
                     objects=["You are putting a boy out of his father’s house, and the earth on the grave is still loose.",
                              "Nobody has asked the girls. The little one has not let go of his sleeve since they came in."],
                     won="He takes his father’s tools with him, whatever they are, and nobody puts them on a list.",
                     held="The man has hardly been buried, and we are to put his son in the road.",
                     soured="I have seen more trouble taken over a dog.",
                     arrange=dict(skill="diplomacy", price="name", label="Find the boy a master.",
                                  tip="You ask a craftsman who owes you a kindness to take the son in",
                                  yes=f"I went to a cooper who owed me a kindness, and he said that he would take {A}. JUDGE had bought barrels from him for years, and raised nothing more.",
                                  no=f"I went to a cooper who owed me a kindness, and he said that he would take {A}. JUDGE wanted to know what was wrong with the bed he had."),
                     party=dict(who="a", winner="b",
                                accept=f"At the door he told {GIRL1} which vines to cut back first.",
                                peace=f"{B} has him back to the table for every holiday.",
                                more="He sends them something out of his wages every month, though nobody told him to.",
                                grief=f"{A} has found work two streets away, and has not once gone past the house.",
                                effect="kehillah_din_cost_opinion_effect = { WHO = scope:kbd_litigant_a }")),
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
                 flow=dict(
                     outcome=f"{A} sat down in his father’s chair that evening, with {GIRL1} on one side of him and {GIRL2} on the other.",
                     agrees=["They have lost a father. I would not take the house apart as well.",
                             "It is a small vineyard, but I have seen families live on less."],
                     objects=[f"{A} will marry in a year or two. What will his wife say about two more at the table?",
                              f"{B} has walked those rows, and says that they will not feed three. Have you walked them?"],
                     won="When he marries, his contract says that they come with the house. Write that in, and I will sign.",
                     held="I have known a good many brothers, and a good many brothers’ wives.",
                     soured="You want it to be enough, so you say that it is.",
                     arrange=dict(skill="stewardship", price="purse", label="Let him work my lower field.",
                                  tip="You give him the use of a field of your own, without rent, until the girls are grown",
                                  yes=f"I told {A} that he could work my lower field without rent until the girls were grown. JUDGE added it all up again with the field in it, and it came out.",
                                  no=f"I told {A} that he could work my lower field without rent until the girls were grown. JUDGE asked who was to finish his father’s rows in the meantime."),
                     party=dict(who="b", winner="a",
                                accept=f"{B} went through the cellar with him, and showed him which barrels to sell first.",
                                peace=f"At the vintage {B} came with two baskets, and {A} put him at the head of the row.",
                                more=f"{B} sent over a cow in milk, and said that it was only eating its head off at his place.",
                                grief=f"{B} drops in at suppertime, and looks into the pot before he greets anyone.",
                                effect="kehillah_din_cost_opinion_effect = { WHO = scope:kbd_litigant_b }")),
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
                 flow=dict(
                     outcome=f"A man from across the river bought the vineyard, and paid for that year’s grapes as well. {A} had one half of the money, and the girls’ dowries the other.",
                     agrees=["I would not know how to cut a vine in two. I can do it with money.",
                             "Sell it while it is still pruned and looks well."],
                     objects=["His grandfather planted that hill. You will get a price for it, and then there is no hill.",
                              "A dowry, for a child of nine? Who is going to hold it for ten years, and keep his fingers off it?"],
                     won="Sell it, then. But let the boy walk the man round it himself.",
                     held="My father sold a field once, to be sensible.",
                     soured="Have you ever owned anything that grew?",
                     arrange=dict(skill="diplomacy", price="name", label="Find a buyer who will keep him.",
                                  tip="You look for a buyer who will hire the son to work the vines",
                                  yes=f"I looked until I found a buyer who would keep {A} on to work the rows. JUDGE had it put in the deed.",
                                  no=f"I looked until I found a buyer who would keep {A} on to work the rows. “A hired man, on his own hill,” said JUDGE, and that was all."),
                     party=dict(who="a", winner="b",
                                accept=f"{A} begged one cutting before he gave up the gate key, and got it.",
                                peace=f"{A} gave {B} the girls’ half to hold, and {B} gave him a paper for it.",
                                more="Before he left our table, he had moved a quarter of his own half over to theirs.",
                                grief=f"{A} goes up there at dusk sometimes, and the new owner has asked us to speak to him.",
                                effect="kehillah_din_cost_opinion_small_effect = { WHO = scope:kbd_litigant_a }")),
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
                 flow=dict(
                     outcome=f"{B} counted out forty pieces of silver, and we burned the lord’s deed in the brazier. The seal took longest.",
                     agrees=["Forty went out. I do not need a lord’s clerk to tell me how many should come back.",
                             "They wrote it twice because they knew very well what the second one was."],
                     objects=[f"{B} asked for that seal, and stood there while the wax was poured. Are we to pretend that [kbd_litigant_b.GetSheHe] was carried in?",
                              "Nobody lends silver for love. Burn that, and see who can borrow before the next fair."],
                     won=f"Burn it. And let {B} hold the tongs.",
                     held=f"{B} went to that court on [kbd_litigant_b.GetHerHis] own two feet. I will not play the rescuer.",
                     soured="I know them both, and I would not leave my sheep with either. You might have said that.",
                     arrange=dict(skill="diplomacy", price="purse", label="Go to the lord’s clerk.",
                                  tip="You go to the lord’s clerk yourself and have the suit withdrawn without a fine",
                                  yes="I went to the lord’s clerk, and had the suit struck off without a fine. JUDGE had been worried about the fine.",
                                  no="I went to the lord’s clerk, and had the suit struck off without a fine. JUDGE asked what I had promised him, and did not like how long I took to answer."),
                     party=dict(who="a", winner="b",
                                accept=f"{A} held out a hand for the tongs at the end, and pushed the last corner in.",
                                peace=f"{A} and {B} shook hands on it, and {A} has lent {B} a mule since.",
                                more=f"Twenty of it went into the chest, to be lent for nothing to whoever needs it. {A} had not been asked.",
                                grief=f"{A} has locked the strongbox, and sends people round to the court to borrow.",
                                effect="kehillah_din_cost_opinion_effect = { WHO = scope:kbd_litigant_a }")),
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
                 flow=dict(
                     outcome=f"{B} paid the forty, and then the pennies on top of it, counted aloud, week by week.",
                     agrees=[f"Two deeds, two signatures, both {B}’s. I can read.",
                             f"{B} liked that deed well enough while there was silver in it."],
                     objects=["Two pennies a week on the pound, between Jews. I would be ashamed to read that out in this room.",
                              "There is a Hebrew deed here, signed by our own witnesses, that says forty. You will make liars of them."],
                     won="Let it be paid. But I do not want it read out on the Sabbath.",
                     held=f"I know what it is called, and so do you, and so does {A}.",
                     soured="So the lord’s wax weighs more in here than our own ink. You might have told us before.",
                     arrange=dict(skill="stewardship", price="name", label="Talk the interest down.",
                                  tip="You sit with the lender and go over the weeks again, until they come to less",
                                  yes=f"I sat with {A} and went over the weeks again, and [kbd_litigant_a.GetSheHe] let eleven of them go. JUDGE could live with what was left.",
                                  no=f"I sat with {A} and went over the weeks again, and [kbd_litigant_a.GetSheHe] let eleven of them go. Eleven weeks rubbed out, and it was the same deed underneath. JUDGE would not have it."),
                     party=dict(who="b", winner="a",
                                accept=f"{B} said that [kbd_litigant_b.GetSheHe] had signed it, and that was that.",
                                peace=f"{A} gave back the last week’s pennies when it was done, and {B} bought them both a drink with them.",
                                more=f"{B} shows that deed to every young trader who comes asking about a loan.",
                                grief=f"{B} has gone over to borrowing from the gentiles, who at least say what it is.",
                                effect="kehillah_din_cost_opinion_effect = { WHO = scope:kbd_litigant_b }")),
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
                 flow=dict(
                     outcome=f"{B} paid forty pieces of silver into {A}’s hand, and dropped the rest through the slot of the poor chest, a penny at a time.",
                     agrees=["The poor can use it, and it will not trouble them where it came from.",
                             "I should like to see the lender’s face. Yes."],
                     objects=["So it is filthy money, and we are going to buy bread with it?",
                              f"{A} loses it and {B} loses it. I would have thought that one of them was right."],
                     won="Buy firewood with it, then. I would rather not eat it.",
                     held="I would not take that to a widow’s door and tell her where I got it.",
                     soured="I came to hear what the law was. You have told me what we could do with the money.",
                     arrange=dict(skill="diplomacy", price="name", label="Take it round to them myself.",
                                  tip="You take the money round to the poorer houses in person, and tell them what it is",
                                  yes="I said that I would take the first of it round myself, and tell them at each door what it was. JUDGE came along, and saw nobody shut one.",
                                  no="I said that I would take the first of it round myself, and tell them at each door what it was. JUDGE knew of one old woman who would send it back."),
                     party=dict(who="a", winner="b",
                                accept=f"{A} put the forty away, and said that [kbd_litigant_a.GetSheHe] had not truly expected the rest.",
                                peace=f"They met at the chest on the last day, and {A} dropped in a coin beside {B}’s.",
                                more=f"{A} tore up two old deeds of the same kind that we had never heard of.",
                                grief=f"{A} asks the treasurer every month what [kbd_litigant_a.GetHerHis] gift has bought.",
                                effect="kehillah_din_cost_opinion_effect = { WHO = scope:kbd_litigant_a }")),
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
                 flow=dict(
                     outcome=f"{A} laid the share on the assessors’ table and waited for it to be counted. The poorest houses had their wood before the first frost.",
                     agrees=["The lord can forgive what is owed to the lord. This is owed to us.",
                             "If the richest house pays nothing, I should like my share back too."],
                     objects=[f"That is {LORD}’s seal on the table. You want to put a candlestick on it and carry on?",
                              f"{A} is the only one of us who can get in at the lord’s door. We may need that before the year is out."],
                     won=f"We write to {LORD} first, very politely, before somebody else does it for us.",
                     held="I have read that seal. I would like to keep my house.",
                     soured="It is a brave ruling. You do not live under the castle wall.",
                     arrange=dict(skill="diplomacy", price="name", label="Go up to the lord myself.",
                                  tip="You go to the lord and explain what the letter does and does not cover",
                                  yes="I went up to the lord’s hall and explained which levy the letter was about. JUDGE saw me come back with my hat on, and signed.",
                                  no="I went up to the lord’s hall and explained which levy the letter was about. I was kept waiting until dusk, and JUDGE drew a conclusion from that."),
                     party=dict(who="a", winner="b",
                                accept=f"{A} asked only that it be entered in the book, with the date.",
                                peace=f"{B} brought the receipt round in person, and was shown the lord’s letter, and they laughed over the spelling.",
                                more=f"{A} sent a cart of wood besides, to the four houses at the end of the lane.",
                                grief=f"{A} had paid it in the smallest coins that there are.",
                                effect="kehillah_din_cost_opinion_effect = { WHO = scope:kbd_litigant_a }")),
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
                 flow=dict(
                     outcome=f"The letter went back into its case, and {B} went round the quarter telling each house its new share.",
                     agrees=["We live here by the lord’s leave. I would not pick this letter to forget it over.",
                             f"{A} has earned that, in rooms that none of us would care to sit in."],
                     objects=[f"The cobbler’s share was set at four pennies. Now it is six, because {A} knows how to talk to a lord.",
                              "How many others in the quarter will be lending to the lord, do you think, once they hear what it buys?"],
                     won=f"The letter stands. But then {A} does not sit with the assessors, or tell anyone here what is fair.",
                     held="Go and collect the other two pennies from the cobbler. I cannot.",
                     soured="For someone who had already decided, you read that seal very slowly.",
                     arrange=dict(skill="stewardship", price="chest", label="Ease the poorest shares.",
                                  tip="The chest pays what the five poorest houses would have to add",
                                  yes="I had the chest cover what would have fallen on the five poorest houses. JUDGE went through the list of five, made it six, and was with me.",
                                  no="I had the chest cover what would have fallen on the five poorest houses. JUDGE asked where I thought the chest got its money."),
                     party=dict(who="b", winner="a",
                                accept=f"{B} did the sums again that night, and rounded the widows down.",
                                peace=f"{A} walked with {B} to the first few doors, so that {B} need not take all of it alone.",
                                more=f"{B} had put [kbd_litigant_b.GetHerHis] own share at the top of the list, higher than it need have been.",
                                grief=f"At each door {B} says whose share it is that they are paying.",
                                effect="kehillah_din_cost_opinion_small_effect = { WHO = scope:kbd_litigant_b }")),
                 outcome=f"{LORD}’s letter stands, and {A} pays nothing. Every other share rises, "
                         f"as {B} warned.",
                 gain=["kehillah_din_gain_opinion_effect = { WHO = scope:kbd_litigant_a }",
                       "kehillah_din_case28_lord_gain_effect = yes"],
                 cost=["kehillah_din_cost_earnings_effect = { SIZE = minor }"]),
            dict(line=f"“{A} pays half, and lends the chest the rest.”",
                 flavor=f"The chest pays the levy on time, and owes {A}.",
                 # way: a payment of half and a loan to the chest
                 skill="stewardship", way="arrangement", topic="taxes", plus=["patient", "diligent"], minus=["impatient"],
                 flow=dict(
                     outcome=f"The levy reached {LORD} on the day it was due. {A} holds a note from the chest for the other half.",
                     agrees=["The lord gets paid, and no one freezes. I can sign that.",
                             "A note from the chest is as good as money. Nearly."],
                     objects=["So the town will owe money to its richest household. I know who will be choosing the assessors next year.",
                              f"{A} will want it back. In the middle of winter, perhaps, with the chest empty."],
                     won="Ten years, the note says, and no favors meanwhile.",
                     held="I lived once in a town that owed its rich man money.",
                     soured="Wait a year. We shall see who has borrowed from whom.",
                     arrange=dict(skill="stewardship", price="chest", label="Pay the first part back now.",
                                  tip="The chest repays the first part of the loan at once",
                                  yes="I had the chest pay back the first part of it there and then. JUDGE liked to see the number on the note crossed out and written smaller.",
                                  no="I had the chest pay back the first part of it there and then. “So we borrow money in order to give it back,” said JUDGE, and put down the pen."),
                     party=dict(who="a", winner="b",
                                accept=f"{A} did not ask for a pledge.",
                                peace=f"{B} drew up the note, and {A} signed it without reading it, and said so.",
                                more=f"At the New Year {A} sent the note back to us with a line through it.",
                                grief=f"{A} has the note read aloud to guests.",
                                effect="kehillah_din_cost_opinion_small_effect = { WHO = scope:kbd_litigant_a }")),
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
                 flow=dict(
                     outcome=f"They divided up the week with a piece of chalk on the shutter. {PARTNER} has the Sabbath, and all that comes in on it.",
                     agrees=["What a gentile sells on his own day, for his own purse, is no business of ours.",
                             "Let them cut up the week, and write down where they cut it."],
                     objects=[f"The same cloth, on the same boards, with {A}’s sign over it. Who walking past will know whose day it is?",
                              f"And if the partner has a good Sabbath and {A} a poor Tuesday, will nobody mention it over supper?"],
                     won=f"On Friday, before the candles, {A}’s sign comes down. I want that in.",
                     held=f"I walked past it last Sabbath. It looked like {A}’s stall to me.",
                     soured="It is always other people’s Sabbaths that one can be so clever with.",
                     arrange=dict(skill="diplomacy", price="name", label="Explain it to the partner.",
                                  tip="You go over the new terms with the gentile partner yourself, until they are understood",
                                  yes=f"I went to {PARTNER} and explained it, twice, until we had it the same way. JUDGE had it repeated to the bench, and was content.",
                                  no=f"I went to {PARTNER} and explained it, twice, until we had it the same way. JUDGE had it repeated to the bench, and by then it had turned back into halves."),
                     party=dict(who="b", winner="a",
                                accept=f"{B} said that it was at least written down.",
                                peace=f"When the blue runs out, {A} sends people across the row to {B}.",
                                more=f"{B} minds {A}’s cloth beside [kbd_litigant_b.GetHerHis] own when {A} is away at the fair.",
                                grief=f"{B} stands in the lane after prayers on the Sabbath, and watches who is buying.",
                                effect="kehillah_din_cost_opinion_effect = { WHO = scope:kbd_litigant_b }")),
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
                 flow=dict(
                     outcome=f"The shutters stay down on the Sabbath. {PARTNER} took the better half of the cloth, and went to look for someone else.",
                     agrees=[f"Part of it is {A}’s, and that part is open on the Sabbath. Shut it.",
                             "I know what it will cost. We have all paid it."],
                     objects=[f"There is one market in the week, and that is the day. {A} may as well sell off the boards.",
                              f"{B}’s customers come back, I see. Did nobody else notice who brought this?"],
                     won="Shut it, and shut every other one like it. I know of two.",
                     held=f"And what is {A} to do with forty ells of cloth?",
                     soured="It is easily said in a room full of scholars. Cloth has to be sold.",
                     arrange=dict(skill="stewardship", price="chest", label="Buy up the cloth.",
                                  tip="The chest buys cloth from the stall, for the winter coats of the poor",
                                  yes=f"I had the chest take ten lengths of {A}’s cloth, for winter coats. JUDGE felt it, said that it was good cloth, and came round.",
                                  no=f"I had the chest take ten lengths of {A}’s cloth, for winter coats. JUDGE bought a length as well, and still voted against me."),
                     party=dict(who="a", winner="b",
                                accept=f"{A} folded up the awning, and asked {B} where cloth sold best on a weekday.",
                                peace=f"{B} gave up the end of [kbd_litigant_b.GetHerHis] own table on weekdays, and {A} sells from it.",
                                more=f"{A} talked two more of the cloth sellers into shutting.",
                                grief=f"{A} can say to the ell how much {B} has sold since.",
                                effect="kehillah_din_cost_opinion_small_effect = { WHO = scope:kbd_litigant_a }")),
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
                 flow=dict(
                     outcome=f"The morning after every Sabbath, {PARTNER} brings a bag to the chest with {A}’s half in it.",
                     agrees=[f"The poor will be glad of it, and {A} gets no richer by the Sabbath. That was all that worried me.",
                             "It keeps the place in the market. Next year the market may move to another day."],
                     objects=["Now the widows are in business on the Sabbath too.",
                              f"Who is going to tell us what a half comes to? {A} was not there to see."],
                     won="Give it to the poor, then, and do not tell them which day it came from.",
                     held="I do not want the chest looking forward to the Sabbath trade.",
                     soured="With a tongue like that, you should be selling cloth yourself.",
                     arrange=dict(skill="stewardship", price="name", label="Go through the accounts.",
                                  tip="You look over the stall’s accounts yourself, and answer for them",
                                  yes="I said that I would go through the stall’s accounts myself, and answer for them. JUDGE tried me on a column of figures, and was reassured.",
                                  no="I said that I would go through the stall’s accounts myself, and answer for them. JUDGE asked me the price of hemp, and I did not know it."),
                     party=dict(who="a", winner="b",
                                accept=f"{A} tied up the first bag, and said that it was only cloth money.",
                                peace=f"{A} had {B} count the first bag, and it came out a little over.",
                                more=f"{A} has been putting in the odd pennies from the weekdays as well.",
                                grief="Every bad coin that the stall takes in ends up in that bag.",
                                effect="kehillah_din_cost_opinion_effect = { WHO = scope:kbd_litigant_a }")),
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
