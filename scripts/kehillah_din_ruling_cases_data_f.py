"""The doc's Bet Din cases 37, 61, 79, 80, 105, 106 and 109, as the game runs them (2026-12-22, the fourteen that
bring the docket to forty). See kehillah_din_ruling_cases_data_e.py, whose helpers these use.
"""
from kehillah_din_ruling_cases_data_e import (A, B, LA, LB, cast, cost, does, gain, grumbles, likes, pays, piety,
                                              resents, who)

CASES = [
    # 37. Reuven (A), Shimon (B).
    dict(
        n=37, file="events/kehillah_bet_din_pepper_sea_loss_events.txt", base="037",
        title="The Pepper Cargo’s Sea Loss",
        cast=cast(37),
        desc=(f"{A} sent ten sacks of pepper to sea with {B}, who was to sell them for a share of the profit. A storm "
              f"caught the ship, and the crew threw cargo overboard to save it. {A}’s pepper went over first. {B}’s own "
              f"cloth came home dry. {B} says that the crew took whatever lay nearest. A sailor says that {B} was "
              f"pointing at the sacks.\n\n"
              f"The court must decide who bears the loss."),
        answers=[
            dict(line="“Swear that you never pointed, and you owe nothing.”",
                 flavor=f"{B} takes the oath in front of {A}.",
                 skill="learning", way="law", topic="oaths", plus=["trusting", "honest"], minus=["paranoid"],
                 outcome=f"{B} swears in front of {A} that [kbd_litigant_b.GetSheHe] never pointed at the pepper, and owes nothing. {A} bears the whole loss.",
                 gain=[does(37, "oath"), likes(LB)],
                 cost=[f"kehillah_din_cost_household_effect = {{ WHO = scope:kbd_{LA} }}", resents(LA)]),
            dict(line="“The ship was lightened for everybody. The cloth pays too.”",
                 flavor="The loss is shared by the weight of what each had aboard.",
                 # damages: what is owed when a cargo is thrown overboard (Bava Kamma 116b)
                 skill="diplomacy", way="law", topic="damages", plus=["just", "calm"], minus=["impatient"],
                 outcome=f"The ship was lightened for everybody, so the court has {B}’s cloth pay too. The loss is shared by the weight of what each had aboard.",
                 gain=[gain("stability")],
                 cost=[pays(37, LB, LA, 0.4, "by_weight"), resents(LB)]),
            dict(line=f"“Half of it was {B}’s venture. Pay for half.”",
                 flavor=f"Five sacks are {B}’s loss, and five are {A}’s.",
                 # trade: a venture is a kind of partnership (Bava Metzia 104b)
                 # way: reads the agreement as half a venture of his own, though its passage is the plain rule for one; otherwise all three would be law
                 skill="stewardship", way="reading", topic="trade", plus=["diligent", "stubborn"], minus=["forgiving"],
                 outcome=f"The court rules that half of the pepper was {B}’s own venture. Five sacks are {B}’s loss, and five are {A}’s.",
                 gain=[gain("prosperity")],
                 cost=[pays(37, LB, LA, 0.6, "five_sacks"), grumbles(LA), grumbles(LB)]),
        ],
    ),
    # 61. Reuven (A), the visitor Shimon (B).
    dict(
        n=61, file="events/kehillah_bet_din_missing_scroll_events.txt", base="061",
        title="The Missing Torah Scroll",
        cast=cast(61),
        desc=(f"{B} has come from a town whose synagogue was looted four years ago. Before our ark was opened, {B} "
              f"described a scroll with a mended tear beside the Song of the Sea. We unrolled ours, and there it was. "
              f"{A} bought that scroll at a fair, in good faith, for forty pieces of the synagogue’s silver. We have "
              f"read from it ever since.\n\n"
              f"The court must decide whose scroll it is."),
        answers=[
            dict(line="“It was stolen from them. It goes home, for the price we paid.”",
                 flavor=f"{B} counts out forty pieces of silver.",
                 # damages: stolen goods in a buyer's hands (Bava Kamma 114b)
                 skill="learning", way="law", topic="damages", plus=["just", "honest"], minus=["greedy"],
                 flow=dict(
                     outcome=f"The scroll went home, and {B} counted out forty pieces of silver.",
                     agrees=["I will miss it. It has a beautiful hand. But it is theirs.",
                             "Let them pay the forty and take it, and let us not haggle over the mantle."],
                     objects=["It was four years. I never heard that they had it cried in any market. At some point a thing is lost.",
                              f"And {A} is to stand there, in front of everyone, as the one who bought stolen goods?"],
                     won="Then I was thinking of the scroll, and not of them. Let it go home.",
                     held="It may be so. I cannot get past the four years.",
                     soured="You talk as if we had robbed them ourselves. We paid.",
                     arrange=dict(skill="stewardship", price="chest", label="Order a new scroll.",
                                  tip="The chest pays a scribe to begin a new scroll for our ark",
                                  yes="I had the chest order a new scroll from a scribe. Our ark would not stand empty, and JUDGE gave way.",
                                  no="I had the chest order a new scroll from a scribe. JUDGE said that nobody had asked us about a new scroll."),
                     party=dict(who="a", winner="b",
                                accept=f"{A} carried the scroll to the door without being asked.",
                                peace=f"{B} asked {A} to walk beside it as far as the town gate.",
                                more=f"{A} had a new mantle sewn for it, and would not let anyone share the cost.",
                                grief=f"{A} is shamed before the congregation.",
                                effect="kehillah_din_cost_shame_effect = { WHO = scope:kbd_litigant_a }")),
                 outcome=f"The scroll was stolen from {B}’s town, and the court sends it home. {B} counts out forty pieces of silver, and carries it to the door.",
                 # The gold is the price, repaid: without this line it reads as a gain with no loss (Daniel, 2026-12-29).
                 note="The synagogue loses the scroll, and is repaid the price it paid",
                 gain=[piety(), "kehillah_din_gain_gold_effect = { SIZE = minor }", likes(LB)],
                 cost=[cost("greatness"), f"kehillah_din_cost_shame_effect = {{ WHO = scope:kbd_{LA} }}"]),
            dict(line="“They gave it up for lost. It stays in our ark.”",
                 flavor=f"{B} kisses the scroll, and leaves without it.",
                 skill="stewardship", way="law", topic="property", plus=["greedy", "stubborn"], minus=["just"],
                 flow=dict(
                     outcome=f"The scroll stayed in our ark. {B} kissed it, and left without it.",
                     agrees=["They stopped looking. I am sorry for them, but they stopped.",
                             f"Forty pieces of silver, at an open fair. What more should {A} have done?"],
                     objects=["They knew the tear beside the Song of the Sea. Would you know a thing like that about something you had let go?",
                              "We will read from it on Shabbat, with all of us knowing. I do not know how one does that."],
                     won="I had not thought of the next honest buyer. Let it stay.",
                     held=f"No. I keep seeing {B} when we unrolled it.",
                     soured="You argue it so well that I want to count my spoons. I am against it.",
                     arrange=dict(skill="diplomacy", price="name", label="Write to their elders.",
                                  tip="You write to the elders of the robbed town, and take the blame on yourself",
                                  yes="I wrote to the elders of that town myself, and did not spare us in the letter. JUDGE let it rest after that.",
                                  no="I wrote to the elders of that town myself. JUDGE said that they had asked for a scroll, and not for a letter."),
                     party=dict(who="b", winner="a",
                                accept=f"{B} blessed the ark it rests in before leaving.",
                                peace=f"{A} promised that their town would be named whenever we read from it, and {B} wrote the name down for us.",
                                more=f"{B} stayed another day to write out where the scroll had been, and who had read from it.",
                                grief=f"{B} left bitter, and that town will hear of it.",
                                effect="kehillah_din_cost_opinion_effect = { WHO = scope:kbd_litigant_b }")),
                 outcome=f"The court rules that the scroll was given up for lost, and it stays in our ark. {B} kisses it, and leaves without it.",
                 gain=[gain("greatness")],
                 cost=[resents(LB), piety("cost")]),
            dict(line="“It is read here one year, and there the next.”",
                 flavor=f"{B} carries it home, and will bring it back.",
                 # scribal: both towns keep the scroll in use
                 # way: a sharing of the scroll by years; against its passage, which only asks that it be read
                 skill="diplomacy", way="arrangement", topic="scribal", plus=["trusting", "generous"], minus=["paranoid"],
                 flow=dict(
                     outcome="The scroll will be read here one year, and there the next, and the chest pays for the road.",
                     agrees=["Good. Then neither of them has to walk out of here with nothing.",
                             "It will be a nuisance every autumn, and I am for it."],
                     objects=["And when the year is out, and they have it in their ark, who goes to fetch it? You?",
                              "It is a scroll, not a cow. Twice on that road and the mended tear will open."],
                     won="Then write down the day it comes back. The day, not the season.",
                     held="I would like it to work. I do not believe it will.",
                     soured="You cannot decide whose it is, so you have put it on a cart. No.",
                     arrange=dict(skill="stewardship", price="purse", label="Pledge my own silver.",
                                  tip="You leave your own silver as a pledge for the scroll’s return",
                                  yes="I put down my own silver as a pledge for its return. JUDGE counted it, and was content.",
                                  no="I put down my own silver as a pledge. JUDGE said that this scroll had been paid for with silver once already."),
                     party=dict(who="keeper", winner="b",
                                accept="KEEPER asked to ride with the scroll the first year.",
                                peace=f"{A} and {B} rolled it up together, and tied it.",
                                more="KEEPER had a box made for the road, lined with wool, and sent no bill for it.",
                                grief="KEEPER will complain of that road every year.",
                                effect="kehillah_din_cost_opinion_small_effect = { WHO = scope:kbd_flow_keeper }")),
                 outcome=f"The scroll will be read here one year, and there the next. {B} carries it home, and the chest pays for the road.",
                 gain=[gain("stability"), likes(LB)],
                 cost=["kehillah_din_cost_gold_effect = { SIZE = minor }", does(61, "road")]),
        ],
    ),
    # 79. Reuven (A), Shimon (B), the witness Levi (kbd_levi).
    dict(
        n=79, file="events/kehillah_bet_din_changed_witness_events.txt", base="079",
        title="The Witness Who Changed His Story",
        cast=cast(79), extras=["levi"],
        desc=(f"{A} says that {B} borrowed twenty pieces of silver. {B} denies it. This morning the only witness, "
              f"{who('levi')}, swore that he saw the silver counted out on the day of the new moon. But {B} was in "
              f"another town that day, and can prove it. {who('levi')} went to eat, came back, and said that it was the "
              f"day after. He had eaten at {A}’s table.\n\n"
              f"The court must decide what {who('levi')}’s word is worth."),
        answers=[
            dict(line="“A witness speaks once. We hold him to this morning.”",
                 flavor=f"{B} was away that day, and owes nothing.",
                 skill="learning", way="law", topic="witnesses", plus=["just", "stubborn"], minus=["forgiving"],
                 outcome=f"The court holds {who('levi')} to what he swore this morning. {B} was away that day, and owes nothing.",
                 gain=[gain("greatness"), likes(LB)],
                 cost=[f"kehillah_din_cost_household_effect = {{ WHO = scope:kbd_{LA} }}", resents(LA),
                       "kehillah_din_cost_shame_effect = { WHO = scope:kbd_levi }"]),
            dict(line="“Anybody may mistake a day. He saw the silver.”",
                 flavor=f"{B} pays all twenty.",
                 skill="stewardship", way="law", topic="witnesses", plus=["trusting", "forgiving"], minus=["paranoid"],
                 outcome=f"The court rules that {who('levi')} mistook the day, and saw the silver. {B} pays all twenty, and people talk about that meal.",
                 gain=[gain("prosperity"), likes(LA)],
                 cost=[pays(79, LB, LA, 1, "twenty"), resents(LB), piety("cost")]),
            dict(line="“Ten pieces, and the matter is closed.”",
                 flavor=f"{B} pays half, and {A} signs that nothing is owed.",
                 # procedure: a compromise, which is a matter of how judges judge (Sanhedrin 32b)
                 # way: a settlement at half; against its passage, which only allows a compromise
                 skill="diplomacy", way="arrangement", topic="procedure", plus=["calm", "cynical"], minus=["zealous"],
                 outcome=f"The court closes the matter at ten pieces. {B} pays, {A} signs that nothing more is owed, and one of them has been cheated.",
                 gain=[gain("stability")],
                 cost=[pays(79, LB, LA, 0.5, "ten"), piety("cost"), grumbles(LA), grumbles(LB)]),
        ],
    ),
    # 80. Reuven (A), Shimon (B), the judge Levi (kbd_levi).
    dict(
        n=80, file="events/kehillah_bet_din_judges_relative_events.txt", base="080",
        title="The Judge’s Brother-in-Law",
        cast=cast(80), extras=["levi"],
        desc=(f"Last winter {who('levi')} judged a quarrel over the house by the well, and gave it to {A}. {A} has since "
              f"put on a new roof. Now it comes out that {who('levi')} is married to {A}’s sister. {B}, who lost the "
              f"house, wants it back. {A} answers that {B} knew of the marriage that very day, and said aloud: “I trust "
              f"{who('levi')} all the same.”\n\n"
              f"The court must decide what becomes of the house."),
        answers=[
            dict(line=f"“No one judges a wife’s brother. The house is {B}’s.”",
                 flavor=f"{who('levi')}’s ruling is struck from the book.",
                 skill="learning", way="law", topic="procedure", plus=["just", "zealous"], minus=["forgiving"],
                 outcome=f"No one may judge a wife’s brother, so {who('levi')}’s ruling is struck from the book. The house is {B}’s, new roof and all.",
                 gain=[piety(), likes(LB)],
                 cost=[cost("stability"), resents(LA), resents("levi")]),
            dict(line=f"“{B} trusted him. That cannot be unsaid.”",
                 flavor=f"{A} keeps the house.",
                 skill="diplomacy", way="law", topic="procedure", plus=["stubborn", "cynical"], minus=["just"],
                 outcome=f"{B} trusted {who('levi')} aloud, and the court rules that it cannot be unsaid. {A} keeps the house, and it looks like favor among judges.",
                 gain=[gain("stability"), likes(LA)],
                 cost=[resents(LB), piety("cost")]),
            dict(line="“Each names an appraiser. The house is sold, and they share the price.”",
                 flavor="A third buyer moves in by the well.",
                 # trade: the house is appraised and sold
                 # way: a sale and a division; against its passage, which only says how appraisers are chosen
                 skill="stewardship", way="arrangement", topic="trade", plus=["patient", "calm"], minus=["stubborn"],
                 outcome=f"{A} and {B} each name an appraiser. The house is sold, they share the price, and a third buyer moves in by the well.",
                 gain=[does(80, "sold"), gain("prosperity")],
                 cost=[grumbles(LA), grumbles(LB)]),
        ],
    ),
    # 105. Leah (A), Dinah (B), Leah's husband Reuven (kbd_husband), Shimon (kbd_witness).
    dict(
        n=105, file="events/kehillah_bet_din_sorcery_accusation_events.txt", base="0105",
        title="The Accusation of Sorcery",
        cast=cast(105), extras=["husband", "witness"],
        desc=(f"On Tuesday {A}’s husband, {who('husband')}, woke and could not move his right hand. He is a weaver. {A} "
              f"says that {B} did it. The two women had quarreled over a drain, and that night {who('witness')} heard "
              f"{B} through the wall, speaking words that nobody knew. {B} says that she was praying as her grandmother "
              f"taught her. This morning she found her door nailed shut.\n\n"
              f"The court must decide what to do about {B}."),
        answers=[
            dict(line="“Nobody saw her do anything. She is clear.”",
                 flavor=f"{A} must ask her pardon in front of the benches.",
                 # witnesses: what a witness who saw nothing is worth (Sanhedrin 37b)
                 skill="learning", way="law", topic="witnesses", plus=["just", "brave"], minus=["paranoid"],
                 outcome=f"Nobody saw {B} do anything, and the court clears her. {A} asks her pardon in front of the benches, but the street is still afraid.",
                 gain=[piety(), likes(LB)],
                 cost=[cost("stability"), resents(LA)]),
            dict(line=f"“Let {B} come and pray for his hand.”",
                 flavor=f"{A} walks home beside her, and the neighbors follow.",
                 skill="diplomacy", way="reading", topic="sorcery", plus=["compassionate", "trusting"], minus=["cynical"],
                 outcome=f"The court asks {B} to pray for {who('husband')}’s hand. {A} walks home beside her, and the neighbors follow to see.",
                 gain=[does(105, "prayer")],
                 cost=[]),
            dict(line=f"“{B} moves across the town tonight.”",
                 flavor="The watch carries her chest through the streets.",
                 # way: moves her away to keep the peace; against its passage, a saying about curses
                 skill="stewardship", way="arrangement", topic="sorcery", plus=["craven", "callous"], minus=["just"],
                 outcome=f"The court finds {B} guilty of nothing, and moves her across the town all the same. The watch carries her chest through the streets.",
                 gain=[gain("stability"), likes(LA)],
                 cost=[resents(LB), piety("cost"), "kehillah_din_cost_gold_effect = { SIZE = minor }"]),
        ],
    ),
    # 106. The aunt Leah (A), the uncle Reuven (B), the boy (kbd_boy).
    dict(
        n=106, file="events/kehillah_bet_din_returned_child_events.txt", base="0106",
        title="The Child Returned from Captivity",
        cast=cast(106), extras=["boy"],
        desc=(f"{who('boy')} was four when raiders took him, and nine when his ransom was paid. His parents are dead. His "
              f"father’s brother, {B}, has worked the family vineyard for five years, and wants to raise him. {A}, his "
              f"mother’s sister, says that whoever inherits the vineyard if the boy dies should not be the one to put "
              f"him to bed. {who('boy')} remembers neither of them.\n\n"
              f"The court must decide who raises {who('boy')}, and who works his vines."),
        answers=[
            dict(line=f"“Not with his heir. He goes to {A}, and the vineyard with him.”",
                 flavor=f"{B} hands over the pruning knives.",
                 skill="learning", way="law", topic="maintenance", plus=["paranoid", "just"], minus=["trusting"],
                 outcome=f"The court will not leave {who('boy')} with his own heir. He goes home with {A}, and {B} hands over the pruning knives.",
                 gain=[piety(), likes(LA), does(106, "aunt")],
                 cost=[resents(LB), cost("prosperity")]),
            dict(line=f"“{B} kept the vines alive for him. He raises the boy.”",
                 flavor=f"{who('boy')} goes home with his uncle.",
                 # captives: who is set over a captive's property (Bava Metzia 38b)
                 skill="stewardship", way="law", topic="captives", plus=["trusting", "content"], minus=["paranoid"],
                 outcome=f"{B} kept the vines alive for five years, and the court trusts him with the boy too. {who('boy')} goes home with his uncle.",
                 gain=[gain("prosperity"), likes(LB)],
                 cost=[does(106, "uncle"), resents(LA)]),
            dict(line=f"“He sleeps at {A}’s. {B} works the vines, for a tenant’s share.”",
                 flavor=f"The rest of the wine is {who('boy')}’s.",
                 # captives: the same law, on the keeper's share (Bava Metzia 39a)
                 # way: divides the boy's care and his vines; against its passage, which only sets a tenant's share
                 skill="diplomacy", way="arrangement", topic="captives", plus=["patient", "diligent"], minus=["impatient"],
                 outcome=f"{who('boy')} sleeps at {A}’s house, and {B} works the vines for a tenant’s share. The rest of the wine is {who('boy')}’s.",
                 gain=[gain("stability"), does(106, "aunt"), does(106, "income")],
                 cost=["kehillah_din_e_quarrel_effect = { TEXT = case106_quarrel }", grumbles(LA), grumbles(LB)]),
        ],
    ),
    # 109. Dinah (A), Reuven (B).
    dict(
        n=109, file="events/kehillah_bet_din_duress_conversion_events.txt", base="0109",
        title="The Woman Converted Under Duress",
        cast=cast(109),
        desc=(f"{A} was seized on the road in spring, and held until she spoke the words of her captors’ faith. While "
              f"she was there she signed away her house, and {B} bought it for a third of its worth. On Thursday she "
              f"escaped. Nobody disputes her place among us. But {B} has a deed with two witnesses, and has already "
              f"moved in. {A} says that there was a guard at the door when she signed.\n\n"
              f"The court must decide whose house it is."),
        answers=[
            dict(line="“There was a guard at the door. The deed is worth nothing.”",
                 flavor=f"{B}’s family is out by nightfall.",
                 # converts: she was forced to her new faith and to the sale by the same hand
                 skill="learning", way="law", topic="converts", plus=["just", "brave"], minus=["callous"],
                 outcome=f"{A} signed with a guard at the door, so the court rules that the deed is worth nothing. {B}’s family is out by nightfall.",
                 gain=[piety(), likes(LA)],
                 cost=[f"kehillah_din_cost_household_effect = {{ WHO = scope:kbd_{LB} }}", resents(LB)]),
            dict(line="“She sold, and she was paid. The deed stands.”",
                 flavor=f"{A} looks for a room.",
                 # witnesses: two witnesses signed the deed
                 skill="stewardship", way="law", topic="witnesses", plus=["callous", "cynical"], minus=["compassionate"],
                 outcome=f"The court rules that {A} sold her house and was paid for it, and that the deed stands. {B} stays, and she looks for a room.",
                 gain=[gain("prosperity"), likes(LB)],
                 cost=[piety("cost", "major"), resents(LA)]),
            dict(line=f"“{B} keeps the house, and pays her another quarter of its worth.”",
                 flavor="The silver is weighed on the judges’ table.",
                 # captives: property bought from a captor (Gittin 55b)
                 # way: a further payment; against its passage, which only sets the quarter
                 skill="diplomacy", way="arrangement", topic="captives", plus=["calm", "patient"], minus=["vengeful"],
                 outcome=f"{B} keeps the house, and pays {A} another quarter of its worth. The silver is weighed on the judges’ table, and she passes her own door every day.",
                 gain=[gain("stability"), pays(109, LB, LA, 0.5, "quarter")],
                 cost=[grumbles(LA), grumbles(LB)]),
        ],
    ),
]
