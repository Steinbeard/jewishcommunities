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
                 outcome="The fund is opened, and [kbd_litigant_a.GetFirstName] eats tonight. The donor’s family says that it will not give again.",
                 gain=["kehillah_din_gain_piety_effect = { SIZE = minor }"],
                 cost=["kehillah_din_cost_earnings_effect = { SIZE = minor }"]),
            dict(line="“The fund is for the town. The judges will feed the traveler.”",
                 flavor="Each judge pays from his own purse.",
                 # way: the judges pay from their own purses
                 skill="stewardship", way="arrangement", topic="charity", plus=["generous", "humble"], minus=["greedy"],
                 outcome="The fund stays closed. The judges feed [kbd_litigant_a.GetFirstName] from their own purses, and the whole quarter speaks well of them.",
                 gain=["kehillah_din_gain_prestige_effect = { SIZE = minor }"],
                 cost=["kehillah_din_cost_purse_effect = { SIZE = minor }"]),
            dict(line="“The donor’s word stands. Ask the households.”",
                 flavor="The beadle goes from door to door, and the traveler waits in the cold until one opens.",
                 # way: the plain rule: the fund is for the poor of the town
                 skill="diplomacy", way="law", topic="charity", plus=["gregarious", "just"], minus=["shy", "compassionate"],
                 outcome="The fund stays closed. The beadle knocks from door to door, and [kbd_litigant_a.GetFirstName] waits in the cold until one opens.",
                 gain=["kehillah_din_gain_earnings_effect = { SIZE = minor }"],
                 cost=["kehillah_din_cost_piety_effect = { SIZE = minor }"]),
        ],
        ordinance=dict(pos=1, key="bread_for_travelers"),
    ),
]
