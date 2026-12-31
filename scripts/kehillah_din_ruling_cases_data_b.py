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
                     outcome=f"{A} took the goose home under her shawl, and walked fast.",
                     agrees=["I have turned it over twice. There is no blood. Give her back her goose.",
                             "She fed that bird all winter, and there is not a mark on it, and I would eat it at my own table."],
                     objects=[f"{B} has opened more geese than the three of us have eaten, and would not pass this one.",
                              "A needle can go in clean. I ran one through my own thumb once and never bled a drop."],
                     won="No blood. I had to hold it to the window to be sure. Let her take it home.",
                     held="When the slaughterer puts down the knife and says no, I am not the one to say yes.",
                     soured=f"Next time let her bring the bird straight to you, and save {B} the walk.",
                     arrange=dict(skill="diplomacy", price="name", label="Eat the first slice myself.",
                                  tip="You sit down at her table and eat of the bird before anyone else",
                                  yes=f"I told {A} to set me a place, and that I would eat of it first. JUDGE said that two had better come, and wanted to know about the stuffing.",
                                  no=f"I told {A} to set me a place, and that I would eat of it first. JUDGE thought that I could be mistaken at her table as easily as here."),
                     party=dict(who="b", winner="a",
                                accept=f"{B} wiped the needle and gave it to her, and wished her a good Sabbath.",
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
                     outcome=f"The goose was sold to a gentile at the market. {A} kept the needle.",
                     agrees=["It hurts me to say it, with her standing there. A needle in the wall is a needle in the wall.",
                             f"If we pass this one, what do we say to {B} about the next?"],
                     objects=["She fed that bird all winter, and she has no other. You would send her home with nothing?",
                              "I am not sure of it. I keep turning the needle over. Could it not have gone in and done no harm to anything?"],
                     won="Tell her why, then, and show her the place. She fattened that bird, and she ought to see it for herself.",
                     held="I cannot say no to her and leave it at that.",
                     soured="You did not look at her once while you were saying it.",
                     arrange=dict(skill="stewardship", price="name", label="Sell the goose for her.",
                                  tip="You take the goose to the market yourself, and stand there until you have a fair price",
                                  yes="I took the goose to the market myself, and stood there until I had a fair price for it. JUDGE thought it right that I should be seen with it.",
                                  no="I took the goose to the market myself, and stood there until I had a fair price for it. JUDGE said that it was not the money that she had wanted for the Sabbath."),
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
                     agrees=["Good. She should not go home with nothing, the day before the Sabbath.",
                             "Forbid it and pay her. It is a goose. We will not be ruined."],
                     objects=["There are hens in this town with worse than needles in them. They will all be on this table by the new moon.",
                              "I do not like to see an answer softened with money. If it is forbidden, say so, and leave the chest shut."],
                     won="Pay her, then. She is poor enough, and it is only this once.",
                     held="There will be another bird tomorrow, and I do not know how I would say no to it.",
                     soured="She stood there and wept, and you reached for the chest. I am sorry for her, but I would not call it a ruling.",
                     arrange=dict(skill="stewardship", price="chest", label="Find a goose at cost.",
                                  tip="You ask a friend with a full yard to sell the chest a bird for what it cost to feed",
                                  yes="I asked a friend with a full yard to let the chest have one at cost. JUDGE heard the price, and could find nothing wrong with it.",
                                  no="I asked a friend with a full yard to let the chest have one at cost. JUDGE said that it was a fair price, and that the chest was not there for geese."),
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
                     agrees=["My daughter has gone down there every month since the frost, and now I do not know what to tell her. Close it.",
                             "Masons work fast when they are told who is waiting."],
                     objects=["Have you put your hand in that river this week? There is ice along the edges.",
                              f"You will frighten every wife in the quarter about last winter, over a finger’s breadth that {B} measured with his own finger."],
                     won="Close it. But a fire on the riverbank, every night, and someone to mind it.",
                     held="I put my hand in that river this morning, and I could not hold my pen afterward.",
                     soured="You would not want your own people going down to that river in the dark.",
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
                             "That floor was slippery in any case. My wife has been saying so for years, and I told her that nobody would ever pay for it."],
                     objects=[f"Nobody has shown me that it is broken. I have only heard that {B} thinks so.",
                              "A week, say the masons. The same masons who built the channel?"],
                     won="Mend it. When they lift the old stones, I want to be there to see whether it was broken.",
                     held="First show me the crack.",
                     soured="You have frightened yourself, and now the town must pay for it.",
                     arrange=dict(skill="diplomacy", price="name", label="Talk to the quarryman.",
                                  tip="You persuade the quarryman to sell the community his stone at cost",
                                  yes="I talked the quarryman down to what the stone had cost him. JUDGE had the figure in writing before the man could change his mind, and agreed.",
                                  no="I talked the quarryman down to what the stone had cost him. JUDGE had gone to look at it, and did not think that it would last."),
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
                     soured="You did not ask him where he would sleep tonight.",
                     arrange=dict(skill="diplomacy", price="name", label="Find the boy a master.",
                                  tip="You ask a craftsman who owes you a kindness to take the son in",
                                  yes=f"I went to a cooper who owed me a kindness, and he said that he would take {A}. JUDGE had bought barrels from him for years, and raised nothing more.",
                                  no=f"I went to a cooper who owed me a kindness, and he said that he would take {A}. JUDGE said that he had a bed already, in his father’s house."),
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
                     held="I took in two sisters of my own once. It is harder than you make it sound.",
                     soured="I hope that you are right. I do not see what you are going by, except that you like the boy.",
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
                     soured="You have never had land, I think, or you would not say it like that.",
                     arrange=dict(skill="diplomacy", price="name", label="Find a buyer who will keep him.",
                                  tip="You look for a buyer who will hire the son to work the vines",
                                  yes=f"I looked until I found a buyer who would keep {A} on to work the rows. JUDGE had it put in the deed.",
                                  no=f"I looked until I found a buyer who would keep {A} on to work the rows. “A hired man, on his own hill,” said JUDGE, and that was all."),
                     party=dict(who="a", winner="b",
                                accept=f"{A} begged one cutting before he gave up the gate key, and got it.",
                                peace=f"{A} gave {B} the girls’ half to hold, and {B} gave him a paper for it.",
                                more="Before he left our table, he had moved a quarter of his own half over to theirs.",
                                grief=f"{A} goes up there at dusk sometimes, and stands at the gate.",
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
                     objects=[f"{B} asked for that seal, and nobody forced it. It is late in the day to come and tell us that it was wrong.",
                              "Nobody lends silver for love. Burn that, and see who can borrow before the next fair."],
                     won="Burn it, then. I will hold the tongs, and I want both of them to watch.",
                     held=f"{B} went to that court on [kbd_litigant_b.GetHerHis] own two feet. I will not play the rescuer.",
                     soured=f"You have made {A} out to be a wolf. {A} did what {B} asked for.",
                     arrange=dict(skill="diplomacy", price="purse", label="Go to the lord’s clerk.",
                                  tip="You go to the lord’s clerk yourself and have the suit withdrawn without a fine",
                                  yes=f"I went to the lord’s clerk, and had the suit struck off without a fine. JUDGE had been afraid that {B} would pay twice, and was content.",
                                  no="I went to the lord’s clerk, and had the suit struck off without a fine. JUDGE did not like our being in that man’s debt."),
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
                     agrees=[f"There are two deeds, and {B}’s name is on both of them, and nobody held {B}’s hand.",
                             f"{B} had the use of that silver, and was glad of it at the time. I am sorry, but it has to be paid."],
                     objects=["Two pennies a week on the pound, between Jews. I would be ashamed to read that out in this room.",
                              "There is a Hebrew deed here, signed by our own witnesses, that says forty. You will make liars of them."],
                     won="Let it be paid, if it must be. But I would ask you not to read it out in front of the children.",
                     held=f"I know what it is called, and so do you, and so does {A}.",
                     soured="I was ashamed when I read that second deed. I had thought that you would be.",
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
                     objects=["If it should never have been taken, I do not see how it gets any cleaner by passing through our hands.",
                              f"{A} loses it and {B} loses it. I would have thought that one of them was right."],
                     won="Buy firewood with it, then. I could not say a blessing over bread that came from it.",
                     held="I would not take that to a widow’s door and tell her where I got it.",
                     soured="I asked whether it was allowed. You have been telling me who could use the money.",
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
                     outcome=f"{A} had no coin in the house, because the lord has it. A gold ring went onto the assessors’ table instead, and the poorest had their wood before the first frost.",
                     agrees=["The lord can forgive what is owed to the lord. This is owed to us.",
                             "I know those houses at the end of the lane. One of them burned its table last winter."],
                     objects=[f"When the lord’s men come to ask why that letter was set aside, they will pass {A}’s door and knock at mine.",
                              f"{A} is the only one of us who can get in at the castle. When they took my brother, it was {A} who went up for him."],
                     won=f"I am afraid of this. But the people next door to me have a sick child and no wood. Let {A} pay.",
                     held="I live under that wall, with my wife and her mother. I cannot put my name to it.",
                     soured="It is easy to be brave before anybody has been taken. I have seen what it is like afterwards.",
                     arrange=dict(skill="diplomacy", price="name", label="Go up to the lord myself.",
                                  tip="You go to the lord and explain what the letter does and does not cover",
                                  yes="I went up to the lord’s hall and explained which levy the letter was about. The steward said that it was all one to him. JUDGE let out a long breath, and signed.",
                                  no="I went up to the lord’s hall and explained which levy the letter was about. I was kept standing until dusk, and sent home without an answer. JUDGE would not sign after that."),
                     party=dict(who="a", winner="b",
                                accept=f"{A} told us that the lord had not paid back a penny since the spring, and that we might as well know it.",
                                peace=f"{B} came to say that the wood had gone round, and named the houses. {A} had not known that there were so many.",
                                more=f"{A} sent a second cart of wood to the end of the lane, and asked us not to say where it came from.",
                                grief=f"{A} carries no more petitions up to the castle for us. The last one is still lying in the synagogue.",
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
                     outcome=f"{B} went round the quarter that evening to tell each house its new share. At the cobbler’s they were at table, and {B} stood on the step for some time before knocking.",
                     agrees=["We live here by the lord’s leave. If we set aside one of the lord’s seals, I do not know what the others will be worth to us.",
                             f"{A} goes up there and is pleasant to people whom I could not look in the face. We have all been safer for it."],
                     objects=["The cobbler’s share was set at four pennies. Now it is six, and he has five children. Who is going to tell him why?",
                              "If this is what a loan to the lord can buy, everybody who is able will be lending by the spring. Who will be left to pay?"],
                     won="Let the letter stand. But I am going to pay the cobbler’s two pennies, and I do not want him to hear of it.",
                     held="I collected that levy one year. A woman paid me in eggs, and I took them. I will not do it again.",
                     soured="I do not think that you have ever been unable to pay. It is no fault of yours, but I wish that you knew it.",
                     arrange=dict(skill="stewardship", price="chest", label="Ease the poorest shares.",
                                  tip="The chest pays what the five poorest houses would have to add",
                                  yes="I had the chest cover what would have fallen on the five poorest houses. JUDGE went through the list of five, made it six, and was with me.",
                                  no="I had the chest cover what would have fallen on the five poorest houses. JUDGE knew that the same five would be at the chest by midwinter, and was afraid that they would find it empty."),
                     party=dict(who="b", winner="a",
                                accept=f"{B} did the sums again that night, and moved two pennies from the widows’ shares to [kbd_litigant_b.GetHerHis] own.",
                                peace=f"{A} walked with {B} to the first few doors, and told them [kbd_litigant_a.GetHerselfHimself] whose share it was.",
                                more=f"{B} brought me the whole list the next day, and we sat over it together until there was no house on it that could not pay.",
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
                     outcome=f"The levy was paid on the day that it was due. {A} has a note from the chest for the other half, to put away with the lord’s notes.",
                     agrees=["The lord is paid, and nobody freezes. I can sign that.",
                             "I do not like loans. But I have lived through a winter without wood, and I liked that less."],
                     objects=[f"Once we owe {A} money, who will ever tell {A} no? I would find it hard, and I am supposed to be a judge.",
                              f"The lord has borrowed from {A}, and now we do it as well. If they ruin {A} up there, what becomes of us?"],
                     won=f"For ten years, then, and in that time {A} has no say in who the assessors are. I want that written in the note.",
                     held="I grew up in a town that owed money to one man. My father used to take off his hat to that man’s dog.",
                     soured="You are pleased, because nobody shouted. It is our children who will be paying it back.",
                     arrange=dict(skill="stewardship", price="chest", label="Pay the first part back now.",
                                  tip="The chest repays the first part of the loan at once",
                                  yes="I had the chest pay back the first part of it there and then. JUDGE saw the figure on the note struck out and a smaller one put in, and was easier.",
                                  no=f"I had the chest pay back the first part of it there and then. JUDGE said that we should miss that money before Purim, and have to go to {A} for more."),
                     party=dict(who="a", winner="b",
                                accept=f"{A} did not ask for a pledge, though I had one ready.",
                                peace=f"{B} drew up the note, and {A} asked {B} to keep it, so that nobody need be afraid of it.",
                                more=f"At the New Year {A} sent the note back to us with a line through it.",
                                grief=f"{A} says openly now that it is safer to lend to the lord.",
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
                              "They share everything else. I do not see how they will keep that one day apart, even if they mean to."],
                     won=f"If {A}’s sign comes down on Friday, before the candles, then I can agree to it.",
                     held=f"I walked past it last Sabbath. It looked like {A}’s stall to me.",
                     soured="It is always other people’s Sabbaths that one can be so clever with.",
                     arrange=dict(skill="diplomacy", price="name", label="Explain it to the partner.",
                                  tip="You go over the new terms with the gentile partner yourself, until they are understood",
                                  yes=f"I went to {PARTNER} and explained it, twice, until we had it the same way. JUDGE had it repeated to the bench, and was content.",
                                  no="I went to [kbd_partner.GetFirstName] and explained it, twice, until we had it the same way. JUDGE had it repeated to the bench, and it was not what we had ruled."),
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
                     agrees=[f"Part of that stall is {A}’s, and it stands open on the Sabbath, and I do not know how to call that anything else.",
                             "I know what it will cost. We have all paid it."],
                     objects=[f"That is the one market in the week. If {A} cannot sell then, {A} cannot sell.",
                              f"{B}’s customers come back, I see. Did nobody else notice who brought this?"],
                     won="Then we should shut every other one like it as well, and I am sorry to say that I know of two.",
                     held=f"And what is {A} to do with forty ells of cloth?",
                     soured="It is easily said in a room full of scholars. Cloth has to be sold.",
                     arrange=dict(skill="stewardship", price="chest", label="Buy up the cloth.",
                                  tip="The chest buys cloth from the stall, for the winter coats of the poor",
                                  yes=f"I had the chest take ten lengths of {A}’s cloth, for winter coats. JUDGE felt it, said that it was good cloth, and came round.",
                                  no=f"I had the chest take ten lengths of {A}’s cloth, for winter coats. JUDGE asked what {A} was to live on when the ten were paid for."),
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
                     objects=["The poor keep the Sabbath too. I do not want them fed from what was sold on it.",
                              f"Who is going to tell us what a half comes to? {A} was not there to see."],
                     won="Give it to the poor, then. I would be easier if they were told where it comes from.",
                     held="If it is wrong, it does not come right because we give it away.",
                     soured=f"You let {A} off very gently. {B} has kept that stall shut every week, and lost by it.",
                     arrange=dict(skill="stewardship", price="name", label="Go through the accounts.",
                                  tip="You look over the stall’s accounts yourself, and answer for them",
                                  yes="I said that I would go through the stall’s accounts myself, and answer for them. JUDGE tried me on a column of figures, and was reassured.",
                                  no="I said that I would go through the stall’s accounts myself, and answer for them. JUDGE asked me the price of hemp, and I did not know it."),
                     party=dict(who="a", winner="b",
                                accept=f"{A} tied up the first bag, and said that it was only cloth money.",
                                peace=f"{A} had {B} count the first bag, and it came out a little over.",
                                more=f"{A} has been putting in the odd pennies from the weekdays as well.",
                                grief=f"{A} pays it over without a word, and gives nothing else to the poor now.",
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
