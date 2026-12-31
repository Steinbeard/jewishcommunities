"""The doc's Bet Din cases, as the game runs them (2026-12-22, the ruling rework, phase 6).

Source: the "Forty Bet Din cases" doc (Daniel and Claude). scripts/kehillah_generate_ruling_cases.py reads
every scripts/kehillah_din_ruling_cases_data*.py and rewrites each case's events and text from it.

Fields of a case:
  n          the case number (kehillah_din_case)
  file       its events file; base is the event id stem: base+1..+3 are the three judges, +4 the ruling
  title      the event title
  desc       the case as the presiding judge reads it: the scene, a blank line, then the question.
             The parties are scope:kbd_litigant_a ("Reuven" in the doc) and scope:kbd_litigant_b ("Shimon").
             Say nothing about them that the docket's casting does not guarantee.
  answers    three, in the doc's order (= positions 1, 2, 3):
    line     the option: the judge's words, in quotes in the doc
    flavor   the doc's sentence after it: what will happen
    skill    diplomacy, learning or stewardship: what the judge argues it with, one answer of each in a case
    way      law, reading or arrangement (2026-12-29): what kind of argument it is, and so which study counts for it.
             docs/implementation/2026-12-29-bet-din-ways-of-arguing.md
    topic    what the answer rests on, one of the TOPICS of kehillah_din_topics.py (2026-12-29): a judge who
             gives it cites books on this topic. The case's own topics are the union of its answers'. Choose it
             by the substance of the answer, and by the tractate of its passage (kehillah_din_ruling_quotes.py):
             a passage is shown only when the volume it stands in can be cited on the topic
    plus     traits that make an AI judge likelier to choose it
    minus    traits that make it less likely, and cost a judge with them stress
    outcome  the result screen's sentence when it wins
    note     a line above the gains and costs in the answer's hover, where they alone would mislead; seldom needed
    gain     effects from kehillah_din_outcome_effects.txt (scaled by the ruling's strength)
    cost     the same
  ordinance  {"pos": answer, "key": ordinance} (kehillah_din_ordinance_effects.txt), or absent
  loc        extra text keys, such as kehillah_din_group_<x>_gain_tt for a group named in a gain or cost
"""

CASES = [
    dict(
        n=18, file="events/kehillah_bet_din_stranger_aid_events.txt", base="018",
        title="The Aid Refused to a Stranger",
        # Casting (2026-12-22, the doc's Cast: line): the traveler is made for the case; Shimon, who keeps the
        # fund, is someone here whose mother is living where there is one, and the line about her drops otherwise.
        cast=["kehillah_din_cast_create_effect = { ROLE = a OTHER = b FEMALE = 0 AGE_MIN = 25 AGE_MAX = 50 }",
              "kehillah_din_cast_match_effect = { ROLE = b OTHER = a TRIGGER = kehillah_din_cast_has_mother_trigger }"],
        recall="[kbd_litigant_a.GetFirstName], a poor traveler, had asked for a meal and a bed on a cold night. [kbd_litigant_b.GetFirstName] kept a fund for the poor “of this town”, and would not open it for a stranger. The general chest was empty.",
        matter="a hungry man on a cold night",
        desc=[("scope:kbd_litigant_b = { kehillah_din_cast_has_mother_trigger = yes }",
               "[kbd_litigant_a.GetFirstName], a poor traveler, asks for a meal and a bed. "
               "[kbd_litigant_b.GetFirstName] keeps a fund for the poor “of this town”, as its donor wrote, and will "
               "not open it. The general chest is empty until the new month, and the night is cold. "
               "[kbd_litigant_b.GetFirstName]’s own mother is one of those the fund feeds.\n\n"
               "The court must decide who feeds the traveler tonight."),
              (None,
               "[kbd_litigant_a.GetFirstName], a poor traveler, asks for a meal and a bed. "
               "[kbd_litigant_b.GetFirstName] keeps a fund for the poor “of this town”, as its donor wrote, and will "
               "not open it. The general chest is empty until the new month, and the night is cold.\n\n"
               "The court must decide who feeds the traveler tonight.")],
        answers=[
            dict(line="“Open the fund tonight.”",
                 flavor="The traveler eats. The donor’s family says that it will not give again.",
                 # way: departs from the words of the donor
                 skill="learning", way="reading", topic="charity", plus=["compassionate", "impatient"], minus=["stubborn"],
                 flow=dict(
                     would="open the fund tonight and feed [kbd_litigant_a.GetFirstName] from it",
                     ruled="the fund should be opened that night, and the traveler fed",
                     outcome="[kbd_litigant_b.GetFirstName] unlocked the fund, and [kbd_litigant_a.GetFirstName] had soup, and a bed by the bakery wall. The donor’s family has sent to say that there will be no more.",
                     agrees=["It says the poor of this town. Well, he is in it. I can see him from here.",
                             "The donor will not miss a bowl of soup."],
                     objects=["There are eleven names on [kbd_litigant_b.GetFirstName]’s list, and the pot was made to feed eleven.",
                              "Who will ever leave us money again, if that is how we read what they wrote?"],
                     won="He eats from the fund tonight, then, and tomorrow I put the price of it back.",
                     held="That money was given for the eleven on the list. Some of them are in this room.",
                     held_hot="The donor wrote “of this town”. If he had meant the whole road, he knew how to write it.",
                     held_soft="One of the eleven is my neighbor. She waters the soup as it is.",
                     soured="Eleven people live on that pot, and every one of them is going to hear of this.",
                     soured_hot="A dead man left that money for one thing. He cannot come in here and speak for himself.",
                     soured_soft="I know what each of the eleven gets. It is a ladle and a half.",
                     arrange=dict(skill="diplomacy", price="name", label="Go to the donor’s family.",
                                  tip="You go to the donor’s family that night and ask their leave",
                                  yes="I went to the donor’s family and asked their leave. They gave it with a bad grace, and JUDGE was relieved to have it at all.",
                                  no="The donor’s family were at supper when I came to ask their leave, and I was kept standing. I came back with nothing, as JUDGE had expected."),
                     party=dict(who="b", winner="a",
                                accept="[kbd_litigant_b.GetFirstName] gave him the second helping.",
                                peace="In the morning [kbd_litigant_a.GetFirstName] swept the step, and [kbd_litigant_b.GetFirstName] showed him the right road.",
                                more="[kbd_litigant_b.GetFirstName] has written a new line into the book, for travelers, and put in the first coin.",
                                grief="[kbd_litigant_b.GetFirstName] has hung the donor’s letter on the lid of the fund, so that everyone can read what we ignored.",
                                effect="kehillah_din_cost_opinion_small_effect = { WHO = scope:kbd_litigant_b }")),
                 outcome="The fund is opened, and [kbd_litigant_a.GetFirstName] eats tonight. The donor’s family says that it will not give again.",
                 gain=["kehillah_din_gain_piety_effect = { SIZE = minor }"],
                 cost=["kehillah_din_cost_earnings_effect = { SIZE = minor }"]),
            dict(line="“The fund is for the town. The judges will feed the traveler.”",
                 flavor="Each judge pays from his own purse.",
                 # way: the judges pay from their own purses
                 skill="stewardship", way="arrangement", topic="charity", plus=["generous", "humble"], minus=["greedy"],
                 flow=dict(
                     would="leave the fund shut, and have the three of us pay for [kbd_litigant_a.GetFirstName]’s supper",
                     ruled="the fund was for the town, and that the judges should feed the traveler themselves",
                     outcome="We turned out our purses on the table, and it came to a meal and a bed, with a little over for the road.",
                     agrees=["It is less trouble than talking about it. Here.",
                             "My share, and I would like him to sit near the fire."],
                     objects=["And tomorrow night there will be another traveler. I have a small purse, and it is going to be a long winter.",
                              "It is kind of us. But [kbd_litigant_b.GetFirstName] still has the key, and the next one who comes will be no better off."],
                     won="Here is my share. But if there is another one tomorrow, we sit down and find a proper answer.",
                     held="I gave to a man on the road this morning, and to one last night. It is no way to run a town.",
                     held_hot="I sat down here to judge a fund. If I am to be the fund, somebody might have told me.",
                     held_soft="I would give it gladly, but I have only this until the new month, and I am ashamed to say so.",
                     soured="A supper feeds one man for one night, and nobody has said a word about the fund.",
                     soured_hot="They asked us whether that fund opens. It is still shut, and I am a penny poorer.",
                     soured_soft="What happens to the one who comes when we are not sitting?",
                     arrange=dict(skill="stewardship", price="purse", label="Pay for all three of us.",
                                  tip="You put down the other judges’ share as well as your own",
                                  yes="I put down the money for all three of us, and nobody argued about it.",
                                  no="I put down the money for all three of us, and had a share of it handed back to me by JUDGE. It was not what we had been asked to settle."),
                     party=dict(who="b", winner="a",
                                accept="[kbd_litigant_b.GetFirstName] brought the bread to [kbd_litigant_a.GetFirstName]’s supper, out of [kbd_litigant_b.GetHerHis] own kitchen.",
                                peace="[kbd_litigant_a.GetFirstName] told [kbd_litigant_b.GetFirstName] about the road, and [kbd_litigant_b.GetFirstName] got out the better cheese.",
                                more="[kbd_litigant_b.GetFirstName] has gone to the donor’s family to ask whether the words of the gift can be widened.",
                                grief="[kbd_litigant_b.GetFirstName] has told the eleven on the list that the judges can find money for a stranger.",
                                effect="kehillah_din_cost_opinion_small_effect = { WHO = scope:kbd_litigant_b }")),
                 outcome="The fund stays closed. The judges feed [kbd_litigant_a.GetFirstName] from their own purses, and the whole quarter speaks well of them.",
                 gain=["kehillah_din_gain_prestige_effect = { SIZE = minor }"],
                 cost=["kehillah_din_cost_purse_effect = { SIZE = minor }"]),
            dict(line="“The donor’s word stands. Ask the households.”",
                 flavor="The beadle goes from door to door, and the traveler waits in the cold until one opens.",
                 # way: the plain rule: the fund is for the poor of the town
                 skill="diplomacy", way="law", topic="charity", plus=["gregarious", "just"], minus=["shy", "compassionate"],
                 flow=dict(
                     would="keep to the donor’s word, and send the beadle from door to door for [kbd_litigant_a.GetFirstName]",
                     ruled="the donor’s word stood, and that the households should be asked, door by door",
                     outcome="The beadle went from door to door, and [kbd_litigant_a.GetFirstName] waited in the cold until one opened. It was the seventh.",
                     agrees=["The fund is for the ones it was left to. Try the houses.",
                             "Somebody always opens. It is a matter of which street one starts in."],
                     objects=["Look at his lips. He should not be taken out there again, not for a quarter of an hour.",
                              "What if nobody opens? I would like to know before we send the beadle out."],
                     won="Quickly, then. I will walk with the beadle and do the talking.",
                     held="I have knocked on doors in this town at night, with something to sell, and I would not send a sick man to do it.",
                     held_hot="There is a pot of soup under this roof, and you want to walk him round the town in the cold?",
                     held_soft="I once stood at doors like that myself. You hear them stop talking inside, and wait for you to go.",
                     soured="[kbd_litigant_a.GetFirstName] is shaking, and it will be an hour before he sees a bowl.",
                     soured_hot="I would have had him fed by now, and argued about it afterwards.",
                     soured_soft="What if it is the last door, or none of them? [kbd_litigant_a.GetFirstName] will have heard every one of them say no.",
                     arrange=dict(skill="diplomacy", price="name", label="Give him my cloak to wait in.",
                                  tip="You put your own cloak on the traveler, and stand with him until a door opens",
                                  yes="I put my own cloak on [kbd_litigant_a.GetFirstName], and promised to stand out there with him. JUDGE lent him gloves, and voted for it.",
                                  no="I put my own cloak on [kbd_litigant_a.GetFirstName], and promised to stand out there with him. “It was a meal that he came about,” said JUDGE."),
                     party=dict(who="a", winner="b",
                                accept="[kbd_litigant_a.GetFirstName] thanked every door, the six that stayed shut as well.",
                                peace="[kbd_litigant_b.GetFirstName] had come along with a lantern, and it was [kbd_litigant_b.GetFirstName] who thought of the seventh door.",
                                more="[kbd_litigant_a.GetFirstName] mended the latch of that house before he went on, and two others in the street.",
                                grief="[kbd_litigant_a.GetFirstName] was gone before it was light, and had not used the blanket.",
                                effect="kehillah_din_cost_opinion_small_effect = { WHO = scope:kbd_litigant_a }")),
                 outcome="The fund stays closed. The beadle knocks from door to door, and [kbd_litigant_a.GetFirstName] waits in the cold until one opens.",
                 gain=["kehillah_din_gain_earnings_effect = { SIZE = minor }"],
                 cost=["kehillah_din_cost_piety_effect = { SIZE = minor }"]),
        ],
        ordinance=dict(pos=1, key="bread_for_travelers"),
    ),
]
