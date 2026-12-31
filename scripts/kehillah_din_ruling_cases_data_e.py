"""The doc's Bet Din cases 4, 11, 21, 23, 29, 31 and 32, as the game runs them (2026-12-22, the fourteen that
bring the docket to forty; 37 to 109 are in kehillah_din_ruling_cases_data_f.py).

Fields: see kehillah_din_ruling_cases_data.py. Casting and the outcomes the shared effects do not cover:
common/scripted_effects/kehillah_din_ruling_cases_extra_e_effects.txt, with their triggers in
common/scripted_triggers/kehillah_din_casting_extra_e_triggers.txt and their text in
localization/english/kehillah_din_ruling_cases_extra_e_l_english.yml. The doc's Reuven, Shimon and Levi may be of
either sex unless the case's cast fixes it, so the text gives them no pronoun.
"""

A = "[kbd_litigant_a.GetFirstName]"
B = "[kbd_litigant_b.GetFirstName]"


def who(name):
    return f"[kbd_{name}.GetFirstName]"


def cast(n):
    return [f"hidden_effect = {{ kehillah_din_case{n}_cast_effect = yes }}"]


def gain(pillar, size="minor"):
    if pillar == "greatness":  # Greatness is a record (2026-12-24)
        return f"kehillah_din_gain_prestige_effect = {{ SIZE = {size} }}"
    if pillar == "prosperity":  # Affluence is a reading (2026-12-24)
        return f"kehillah_din_gain_earnings_effect = {{ SIZE = {size} }}"
    return f"kehillah_din_gain_pillar_effect = {{ PILLAR = {pillar} SIZE = {size} }}"


def cost(pillar, size="minor"):
    if pillar == "greatness":  # Greatness is a record (2026-12-24)
        return f"kehillah_din_cost_prestige_effect = {{ SIZE = {size} }}"
    if pillar == "prosperity":  # Affluence is a reading (2026-12-24)
        return f"kehillah_din_cost_earnings_effect = {{ SIZE = {size} }}"
    return f"kehillah_din_cost_pillar_effect = {{ PILLAR = {pillar} SIZE = {size} }}"


def piety(sign="gain", size="minor"):
    return f"kehillah_din_{sign}_piety_effect = {{ SIZE = {size} }}"


def likes(w):
    return f"kehillah_din_gain_opinion_effect = {{ WHO = scope:kbd_{w} }}"


def resents(w):
    return f"kehillah_din_cost_opinion_effect = {{ WHO = scope:kbd_{w} }}"


def grumbles(w):
    return f"kehillah_din_cost_opinion_small_effect = {{ WHO = scope:kbd_{w} }}"


def does(n, what):
    return f"kehillah_din_case{n}_{what}_effect = yes"


def pays(n, frm, to, part, text):
    return f"kehillah_din_e_pay_effect = {{ CASE = {n} FROM = scope:kbd_{frm} TO = scope:kbd_{to} PART = {part} TEXT = {text} }}"


LA, LB = "litigant_a", "litigant_b"

CASES = [
    # 4. Leah (A), Reuven (B), her brother Shimon (kbd_brother).
    dict(
        n=4, file="events/kehillah_bet_din_events.txt", base="003",
        title="The Recalcitrant Husband",
        cast=cast(4), extras=["brother"],
        desc=(f"{A} left {B}’s house two years ago, and sleeps in her brother {who('brother')}’s kitchen. She says that "
              f"she cannot bear {B}, and asks for a bill of divorce. {B} has never struck her or kept bread from her, "
              f"and says that he would take her home tonight. He will not write the bill. Until he does, she can never "
              f"marry again.\n\n"
              f"The court must decide how to answer her."),
        answers=[
            dict(line="“Nobody trades with him, eats with him or prays beside him until he writes it.”",
                 flavor=f"The whole town turns its back on {B}.",
                 skill="diplomacy", way="law", topic="divorce", plus=["just", "brave"], minus=["forgiving"],
                 flow=dict(
                     outcome=f"The baker would not sell to {B} that week, and the bench he sat on was empty to the wall.",
                     agrees=["Two years in a kitchen is long enough. Let him feel a little cold.",
                             "I have eaten at his table. I will tell him myself why I am stopping."],
                     objects=["He never struck her, and he never locked up the bread. What do we do to the next man, who did both?",
                              "They will enjoy it, you know. Give a street leave to be cruel, and see who comes out."],
                     won="Do it, then. But his mother may bring him his supper.",
                     held="I have looked for what he did, and I cannot find it.",
                     soured=f"You have listened to her brother all morning. I do not think that you heard {B} at all.",
                     arrange=dict(skill="diplomacy", price="name", label="Ask him once more myself.",
                                  tip="You sit an evening with the husband, alone, before the ban is cried",
                                  yes=f"I sat with {B} an evening before it was cried, and asked him once more. He would not say yes, and he would not look at me. JUDGE had no more to say for him.",
                                  no=f"I sat with {B} an evening before it was cried, and asked him once more. He wept, and still would not write it. JUDGE thought that a man in that state should be given time."),
                     party=dict(who="b", winner="a",
                                accept=f"{B} said that in our place he might have done the same.",
                                peace=f"{A} let it be known that she would wish him well, once it was written.",
                                more="When boys threw mud at his door, he told them that the court had judged as it had to, and sent them home.",
                                grief=f"{B} sat by himself on the empty bench, and did not turn his head when {A} came in.",
                                effect="kehillah_din_cost_opinion_effect = { WHO = scope:kbd_litigant_b }")),
                 outcome=f"The court bids the whole town turn its back on {B} until he writes the bill. Nobody will trade with him, eat with him or pray beside him.",
                 gain=[likes(LA)],
                 cost=[does(4, "shunned"), resents(LB)]),
            dict(line="“He has done her no wrong. Nobody may force him.”",
                 flavor=f"{A} is still his wife, and goes back to her brother’s kitchen.",
                 skill="learning", way="law", topic="divorce", plus=["stubborn", "callous"], minus=["compassionate"],
                 flow=dict(
                     outcome=f"{A} went back to {who('brother')}’s kitchen, and put her bed behind the stove again.",
                     agrees=["He has kept the law. I do not have to like him for it.",
                             "I know of no fault in him. If I force him today, I do not know whom I could refuse tomorrow."],
                     objects=["What would you like her to show us, a bruise?",
                              "He goes home to his own bed. She will be forty, in a kitchen."],
                     won="If that is the law, I will sign it. But I want him to tell her, to her face, what he means to do.",
                     held="Two years on a kitchen floor. People do not do that for nothing.",
                     soured="Four questions to him, and to her none.",
                     arrange=dict(skill="diplomacy", price="name", label="Call on him every month.",
                                  tip="You go to the husband’s house each month and ask again, for as long as it takes",
                                  yes=f"I said that I would call on {B} every month, and ask him, until he tired of me. JUDGE had been hoping that somebody would, and asked to come along.",
                                  no=f"I said that I would call on {B} every month, and ask him, until he tired of me. JUDGE said that he would be glad of the company, and that nothing would come of it."),
                     party=dict(who="a", winner="b",
                                accept=f"She asked {who('brother')} for a shelf of her own, and he put it up that night.",
                                peace=f"{B} sent over her winter blankets, the good ones, and no message with them.",
                                more=f"When a woman comes to us now with the same trouble, {A} takes her in and gives her soup.",
                                grief=f"When {B} is called up to the Torah she goes out by the women’s stair, and she is not quiet about it.",
                                effect="kehillah_din_cost_opinion_effect = { WHO = scope:kbd_litigant_a }")),
                 outcome=f"{B} has done {A} no wrong, so the court will not press him. She is still his wife, and goes back to her brother’s kitchen.",
                 gain=[piety(), likes(LB)],
                 cost=[resents(LA), resents("brother")]),
            dict(line="“He names his price, and writes the bill today.”",
                 flavor=f"{A} gives up her marriage settlement, and {who('brother')} adds silver to it.",
                 # marriage: she buys the bill with her ketubah: the marriage settlement
                 # way: a price agreed between them; against its passage, which only allows it
                 skill="stewardship", way="arrangement", topic="marriage", plus=["cynical", "patient"], minus=["just"],
                 flow=dict(
                     outcome=f"{B} named his price, and the scribe wrote the bill while [kbd_brother.GetFirstName] counted. She was free by the afternoon prayer.",
                     agrees=["It is an ugly way to do it. But she walks out of here free today, and I will put up with a good deal for that.",
                             "She says that it is cheap. I believe her."],
                     objects=["You will let him sell it to her. In front of us, with a scale.",
                              "The next husband will hear of it, and wait until he is paid. I have a daughter who is not happy at home, and I think about that."],
                     won="Let her have it. I am going to wait in the other room while they count.",
                     held="I did not sit down at this table to weigh out a woman.",
                     soured="I am ashamed that it was done in this room. You do not seem to be.",
                     arrange=dict(skill="stewardship", price="purse", label="Put in part of the price.",
                                  tip="You add your own silver to what her brother pays",
                                  yes=f"I put my own silver in beside {who('brother')}’s. The faster it was done the better, said JUDGE, and sat down again.",
                                  no=f"I put my own silver in beside [kbd_brother.GetFirstName]’s. JUDGE would not have {B} see it, for fear that the price would go up."),
                     party=dict(who="b", winner="a",
                                accept="He read the bill through once, and gave it into her hand himself, properly.",
                                peace=f"{A} told him where she had left the key to the flour bin, two years ago, and he laughed.",
                                more=f"That night he sent half of the silver back to {who('brother')}.",
                                grief=f"{B} tells people that he was robbed, and has bought a mule with it.",
                                effect="kehillah_din_cost_opinion_small_effect = { WHO = scope:kbd_litigant_b }")),
                 outcome=f"{B} names his price, and writes the bill before the court. {A} gives up her marriage settlement, {who('brother')} adds silver to it, and she is free tonight.",
                 gain=[likes(LA), does(4, "price")],
                 cost=[piety("cost")]),
        ],
    ),
    # 11. The slaughterer Reuven (A), Leah (B), the witness Shimon (kbd_witness).
    dict(
        n=11, file="events/kehillah_bet_din_expansion_events.txt", base="011",
        title="The Notched Knife",
        cast=cast(11), extras=["witness"],
        desc=(f"{A}, the [kehillah_slaughterer|E], killed three calves this morning for a wedding feast at {B}’s house. {A} broke up "
              f"the bones with the same knife, and only then saw a notch in its blade. If a bone made the notch, the "
              f"meat is fit. If the hide of a calf made it, no one may eat a bite. {who('witness')} saw the knife too, "
              f"and has already told the neighbors. The guests sit down at sunset.\n\n"
              f"The court must decide what becomes of the meat."),
        answers=[
            dict(line="“The hide may have done it. Nobody eats this meat.”",
                 flavor="The calves go to a gentile butcher, and the wedding guests eat fish.",
                 skill="learning", way="law", topic="kashrut", plus=["zealous", "paranoid"], minus=["gluttonous"],
                 flow=dict(
                     outcome=f"The calves went off on a gentile butcher’s cart, and {B}’s guests ate fish, two kinds, and a great deal of bread.",
                     agrees=[f"I do not know what made that notch, and nor does {A}, and so I suppose that we eat fish.",
                             "Half the guests have heard about it already. I would sooner see them go home hungry than uneasy."],
                     objects=["Fifty people are walking here in their good clothes. What are they to be given at sunset, an explanation?",
                              f"It was the bones, surely. {A} broke up three calves with that blade, and it is bone that spoils an edge."],
                     won="Fish, then. But somebody runs to the river now, this minute.",
                     held="There is a bride in that house, and her mother has been cooking for a week. I cannot do it to them.",
                     soured="They have been cooking in that house since Sunday. You might have said that you were sorry.",
                     arrange=dict(skill="stewardship", price="chest", label="Buy up the fish.",
                                  tip="The chest buys whatever fish is left at the quay, for the feast",
                                  yes="I had the chest buy every fish on the quay. JUDGE saw it carried past the window, and was able to vote.",
                                  no="I had the chest buy every fish on the quay. JUDGE saw it carried past the window, and said that it was mostly eel."),
                     party=dict(who="b", winner="a",
                                accept=f"{B} stood up and told the guests what had happened, and most of them laughed.",
                                peace=f"{A} came to the back door with apologies, and was put to work frying.",
                                more=f"{B} sent a whole carp to each of us afterwards, with a note that no knife had touched it.",
                                grief=f"{B} has another slaughterer now, and has told the neighbors why.",
                                effect="kehillah_din_cost_opinion_effect = { WHO = scope:kbd_litigant_b }")),
                 outcome=f"The hide may have notched the knife, so the court forbids the meat. The calves go to a gentile butcher, and {B}’s guests eat fish.",
                 gain=[piety(), likes("witness")],
                 cost=[f"kehillah_din_cost_household_effect = {{ WHO = scope:kbd_{LB} }}", resents(LB)]),
            dict(line="“Bone notches a knife. Hide hardly ever does. Serve it.”",
                 flavor=f"The meat goes back to {B}’s kitchen.",
                 skill="diplomacy", way="reading", topic="kashrut", plus=["trusting", "gluttonous"], minus=["zealous"],
                 flow=dict(
                     outcome=f"The meat went back to {B}’s kitchen, and the guests sat down at sunset. A few of the strictest houses sent presents and stayed at home.",
                     agrees=["I have carved enough to know what spoils an edge. It is never the skin.",
                             "It is a wedding. Give them the benefit of it."],
                     objects=[f"{A} put that knife to three necks, and looked at the edge when it was all over.",
                              "[kbd_witness.GetFirstName] has told the whole street already. People will sit down at that table and be afraid of what is on the plate."],
                     won="Let them eat. But I want to see that knife before it is used again.",
                     held="The time to look at the edge was between one calf and the next.",
                     soured="You wanted it to be bone, because there is a wedding. I would have liked that too.",
                     arrange=dict(skill="stewardship", price="name", label="Try it on a bone.",
                                  tip="You take a like knife and a shinbone, and show the bench what one does to the other",
                                  yes="I sent for a like knife and a shinbone, and showed them what the one did to the other. JUDGE ran a thumb along the edge, and passed it back to me hilt first.",
                                  no="I sent for a like knife and a shinbone. It took me eleven blows to make a notch, and JUDGE counted them."),
                     party=dict(who="a", winner="b",
                                accept=f"{A} ground out the notch that same night, and brought the blade to us to feel.",
                                peace=f"{B} had {A} sit at the high table, where everybody could see it.",
                                more=f"{A} would take no pay for the three calves.",
                                grief=f"{A} had to hear about that notch at every stall for a month, and blames us for it.",
                                effect="kehillah_din_cost_opinion_small_effect = { WHO = scope:kbd_litigant_a }")),
                 outcome=f"The court rules that a bone notched the knife. The meat is served at {B}’s table, and the strictest households stay at home.",
                 gain=[likes(LB), likes(LA)],
                 cost=[resents("witness"), piety("cost")]),
            dict(line=f"“The meat may be eaten, and {A} puts down the knife.”",
                 flavor="Another slaughterer takes it up tomorrow.",
                 # kashrut: the slaughterer's post hangs on his knife (Hullin 18a)
                 skill="stewardship", way="law", topic="kashrut", plus=["just", "diligent"], minus=["forgiving"],
                 flow=dict(
                     outcome=f"The guests ate the calves, and {A} laid the knife on our table, wrapped in its cloth. Another slaughterer took it up in the morning.",
                     agrees=[f"I will eat it. I would not hand {A} the next one.",
                             f"I am sorry for {A}. But the edge has to be looked at before, every time, and it was not."],
                     objects=[f"If the meat is fit, then what has {A} done?",
                              f"{A} is the one who told us about the notch. The next one will know better."],
                     won=f"{A} should have looked sooner. I suppose that I knew it when I saw the blade.",
                     held=f"{A} has a house to feed. You have not said a word about that.",
                     soured="That is a whole trade you have just picked up and put in a drawer.",
                     arrange=dict(skill="stewardship", price="purse", label="Feed the house until spring.",
                                  tip="You keep the slaughterer’s household in bread until there is other work",
                                  yes=f"I said that I would keep {A}’s house in bread until spring. It was the bread that had been in the way, and JUDGE said so.",
                                  no=f"I said that I would keep {A}’s house in bread until spring. {A} had never asked anybody for bread, and would not look at me. JUDGE saw it."),
                     party=dict(who="a", winner="b",
                                accept=f"{A} showed the new one how the stone should be wetted.",
                                peace=f"{B} sent {A} a plate from the feast, covered with a cloth.",
                                more=f"{A} has offered to look over the new one’s knife each week, and does it well.",
                                grief=f"{A} crosses the street now when the new slaughterer comes by with the case of knives.",
                                effect="kehillah_din_cost_opinion_effect = { WHO = scope:kbd_litigant_a }")),
                 outcome=f"The court lets the wedding guests eat the meat, and takes the knife from {A}. Another slaughterer takes it up tomorrow.",
                 gain=[gain("stability"), likes(LB)],
                 cost=[does(11, "lose_post"), resents(LA)]),
        ],
        ordinance=dict(pos=3, key="knife_shown"),
    ),
    # 21. The scholar Reuven (A), Shimon (B).
    dict(
        n=21, file="events/kehillah_bet_din_prayer_rite_events.txt", base="021",
        title="The Scholar Who Changed the Prayers",
        cast=cast(21),
        desc=(f"{A} came home from the academy in spring with a corrected prayer book. Last Sabbath {A} led the prayers "
              f"from it, and left out the poems that this congregation sings between the blessings. The sages fixed the "
              f"words of a blessing, says {A}, and a poem cuts it in two. {B} says that those poems were sung here "
              f"before {A} was born, and that forty people walked out.\n\n"
              f"The court must decide whether the poems are sung."),
        answers=[
            dict(line="“The sages fixed the words. The poems are not sung.”",
                 flavor=f"{A}’s book is laid on the reader’s desk.",
                 skill="learning", way="law", topic="prayer", plus=["zealous", "stubborn"], minus=["gregarious"],
                 flow=dict(
                     outcome=f"{A}’s book lay open on the reader’s desk, and the prayers were over by mid-morning. The older members stood about in the yard, not ready to go home.",
                     agrees=["I like the poems. I have never understood one of them, and I have never known where the blessing went.",
                             "The words were fixed before any of us could sing, and I think that we should say them as they are."],
                     objects=["My mother sang the one for the dew at the washtub. You are going to tell her that it was a mistake?",
                              "Forty people walked out last Sabbath. I counted thirty-nine, and then I looked for my hat."],
                     won="Leave them out, then. I shall miss them every year, and I do not want to be told that I will not.",
                     held="I would sooner lose the scholar than the dew.",
                     soured="You have your book. I have what my mother taught me, and you did not think that it needed an answer.",
                     arrange=dict(skill="diplomacy", price="name", label="Visit the ones who left.",
                                  tip="You go to those who walked out, house by house, and ask them back",
                                  yes="I went to the ones who had walked out, house by house, and asked them back. Most of them said yes. JUDGE had been sure that none would.",
                                  no="I went to the ones who had walked out, house by house, and asked them back. They were polite to me, and not one of them promised. JUDGE had told me how it would be."),
                     party=dict(who="b", winner="a",
                                accept=f"{B} came back the next week, and sat where [kbd_litigant_b.GetSheHe] had always sat.",
                                peace=f"{A} had {B} sing the old ones over one evening, to write down the words.",
                                more=f"{B} sings them now at weddings, and has taught them to half the young people.",
                                grief=f"{B} hums through the silent prayer.",
                                effect="kehillah_din_cost_opinion_effect = { WHO = scope:kbd_litigant_b }")),
                 outcome=f"The court rules that the poems are not sung. {A}’s book is laid on the reader’s desk, and the older members pray from it in silence.",
                 gain=[gain("greatness"), likes(LA)],
                 cost=["kehillah_din_cost_group_effect = { TEXT = c21_elders LIMIT = kehillah_din_e_elder_trigger }", resents(LB)]),
            dict(line="“Sing them where they have always been sung.”",
                 flavor=f"{A}’s book goes on the shelf.",
                 skill="diplomacy", way="reading", topic="prayer", plus=["content", "gregarious"], minus=["ambitious"],
                 flow=dict(
                     outcome=f"The poems were sung where they have always been sung, and very loudly. {A}’s book is on the shelf.",
                     agrees=["They were good enough for the people who are buried here.",
                             "Forty people do not walk out on a whim. They have buried their parents to those tunes."],
                     objects=[f"{A} is right, you know. Nobody in the yard would say it to me, but they all looked it.",
                              f"We were all very proud when {A} went to the academy. What did we think they would teach there?"],
                     won=f"Very well. {A} is right, and we sing them. I only wanted it said.",
                     held="I am as fond of those tunes as anyone, but I cannot see that being fond of them is an argument.",
                     soured=f"Nobody answered {A}. We only said how old we all were.",
                     arrange=dict(skill="stewardship", price="purse", label="Pay for lessons in the book.",
                                  tip="You pay for the scholar to teach from the corrected book on weekday evenings",
                                  yes=f"I said that I would pay {A} to teach from the new book, on weekday evenings. JUDGE put down a name for the first lesson.",
                                  no=f"I said that I would pay {A} to teach from the new book, on weekday evenings. JUDGE said that {A} would teach one thing on Tuesday, and have to hear another on the Sabbath."),
                     party=dict(who="a", winner="b",
                                accept=f"{A} stood through all of them, and got most of the words.",
                                peace=f"{B} lent {A} the old family book, with a grandfather’s notes on where to breathe.",
                                more=f"{A} has written a small book on what the poems mean. It turns out that some of them are very good.",
                                grief=f"{A} has stopped leading the prayers, and will not say why when people ask.",
                                effect="kehillah_din_cost_opinion_effect = { WHO = scope:kbd_litigant_a }")),
                 outcome=f"The court rules that the poems are sung where they have always been sung. {A}’s book goes on the shelf.",
                 gain=[gain("stability"), likes(LB)],
                 cost=[resents(LA)]),
            dict(line="“Finish the prayer as it is written, and sing the poems after it.”",
                 flavor="Whoever wants the poems stays for them.",
                 skill="stewardship", way="law", topic="prayer", plus=["patient", "temperate"], minus=["impatient"],
                 flow=dict(
                     outcome="The prayer was said straight through, and then the poems were sung. About half of them stayed, and sang as if they had been let out of school.",
                     agrees=["The book is satisfied, and so are my ears. When do we eat?",
                             "Let those stay who want to. The young ones will go, I suppose, and we must let them."],
                     objects=["If they are sung after, people will talk through them and fold up their shawls. I could not bear to hear them like that.",
                              f"{A} will not stay for them, and {B} will notice. You will have a line down the middle of the room by the New Year."],
                     won="After, then, but nobody is to leave until the first one is finished. I will stand at the door.",
                     held="I know how we leave a synagogue. It is like cows at a gate.",
                     soured="You have put them where nobody will have to listen. I would sooner you had said no.",
                     arrange=dict(skill="diplomacy", price="name", label="Lead the first one myself.",
                                  tip="You sing the first poem yourself, from the reader’s place",
                                  yes="I said that I would lead the first of them myself. JUDGE had heard me sing, and said that nobody would dare to leave.",
                                  no="I said that I would lead the first of them myself. JUDGE said that it was not a singer that would be wanting, but people to sing to."),
                     party=dict(who="a", winner="b",
                                accept=f"{A} stayed for one of them, and then for another.",
                                peace=f"{B} found {A} a copy, and pointed to the place.",
                                more=f"It was {A} who put the poems in the right order. Nobody had known that it was wrong.",
                                grief=f"{A} is halfway down the lane before the first note.",
                                effect="kehillah_din_cost_opinion_small_effect = { WHO = scope:kbd_litigant_a }")),
                 outcome=f"The court has the prayer said as {A}’s book gives it, and the poems sung when it is over. Whoever wants them stays for them.",
                 gain=[piety()],
                 cost=[grumbles(LA), grumbles(LB)]),
        ],
        loc={
            "kehillah_din_group_c21_elders_gain_tt": "The older members are grateful",
            "kehillah_din_group_c21_elders_cost_tt": "The older members resent you",
        },
    ),
    # 23. Leah (A), Reuven (B), their daughter (kbd_girl), his new wife (kbd_newwife).
    dict(
        n=23, file="events/kehillah_bet_din_child_maintenance_events.txt", base="023",
        title="The Child’s Maintenance After Divorce",
        cast=cast(23), extras=["girl", "newwife"],
        desc=(f"{A} and {B} were divorced in the autumn. Their daughter {who('girl')} is [kbd_girl.GetAge]. She lives "
              f"with {A}, who spins wool, and there is not always supper. {B} has a new wife and a full table, and pays "
              f"nothing. He says that {who('girl')} may eat as well as anybody, if she comes to live in his house. {A} "
              f"says that his new wife, {who('newwife')}, has already told the neighbors that she will not have her.\n\n"
              f"The court must decide where {who('girl')} lives, and who feeds her."),
        answers=[
            dict(line="“A daughter stays with her mother, and he pays for her bread.”",
                 flavor=f"{B} counts out a year’s flour before he goes home.",
                 # way: the plain rule: a daughter stays with her mother
                 skill="learning", way="law", topic="maintenance", plus=["just", "compassionate"], minus=["greedy"],
                 flow=dict(
                     outcome=f"{B} counted out the first month’s flour, sack by sack, and {who('girl')} sat on the last one until he had finished.",
                     agrees=["He has the table. Let him send some of it over.",
                             "There is not always supper. I did not need to hear anything after that."],
                     objects=["He has offered her a bed and a full table. I do not know many courts that would call that refusing.",
                              f"{A} and {B} will be fighting over that flour every month of the year. The child will hear all of it."],
                     won="He pays, then. And he brings it himself. I will not have him send a boy.",
                     held="The man has said that he will feed her. What more do you want him to say?",
                     soured="As soon as you heard that there was a new wife, you had made up your mind about him.",
                     arrange=dict(skill="stewardship", price="name", label="Take the flour in myself.",
                                  tip="You take in the father’s flour yourself and give it out, so that the two need not meet",
                                  yes="I said that the flour would come through our own store, so that the two of them need not meet over it. JUDGE had heard the two of them on the stairs, and agreed at once.",
                                  no="I said that the flour would come through our own store, so that the two of them need not meet over it. The child would know whose it was, JUDGE thought, whichever door it came in by."),
                     party=dict(who="b", winner="a",
                                accept="He put in a jar of honey that was not on the list.",
                                peace=f"{A} sent him back a pair of stockings, out of her own wool.",
                                more=f"{B} sends more than was set, and asks [kbd_girl.GetFirstName] what she has learned that month.",
                                grief=f"{B} sends the sacks with the weight written on them, and a witness.",
                                effect="kehillah_din_cost_opinion_effect = { WHO = scope:kbd_litigant_b }")),
                 outcome=f"{who('girl')} stays with her mother, and {B} pays for her bread. He counts out a year’s flour before he goes home.",
                 gain=[piety(), likes(LA), does(23, "with_mother")],
                 cost=[pays(23, LB, LA, 1, "bread"), resents(LB)]),
            dict(line="“He feeds her, at his own table.”",
                 flavor=f"{who('girl')} goes home with {B} tonight.",
                 # way: reads his duty to feed her as a right to do it at his own table
                 skill="stewardship", way="reading", topic="maintenance", plus=["callous", "cynical"], minus=["compassionate"],
                 flow=dict(
                     outcome=f"{who('girl')} went home with {B} that evening, with her things in a pillowcase. {A} walked the other way.",
                     agrees=["There is food in that house. I went hungry once, and I did not much care who was cooking.",
                             "The father feeds her, and the father says where. It is not a cruel answer."],
                     objects=["The new wife has told the neighbors already. The child knows it, too. Children always hear that sort of thing.",
                              "He is not asking for her. He is asking not to pay."],
                     won=f"{who('newwife')} comes here tonight and says to us that the girl is welcome. Aloud.",
                     held="I would not send a hen to a house where it had been spoken of like that.",
                     soured="You heard what that woman said about her, and you are sending her there all the same.",
                     arrange=dict(skill="diplomacy", price="name", label="Speak to the new wife.",
                                  tip="You go to the new wife, alone, and ask her to be good to the girl",
                                  yes=f"I went to see {who('newwife')}, alone, and asked her to be good to the girl. She cried, and JUDGE thought better of her for it.",
                                  no="I went to see [kbd_newwife.GetFirstName], alone, and asked her to be good to the girl. She said that she would try, and did not look up. For JUDGE it was not enough."),
                     party=dict(who="a", winner="b",
                                accept=f"{A} had packed for her, and put a ball of wool in with the rest.",
                                peace=f"{B} sends the girl over with a basket every week, and does not ask what is left.",
                                more=f"{A} made a shawl, and sent it to {who('newwife')}.",
                                grief=f"{A} stands across the street at suppertime, until the lamp goes out.",
                                effect="kehillah_din_cost_opinion_effect = { WHO = scope:kbd_litigant_a }")),
                 outcome=f"The court sends {who('girl')} home with {B} tonight. She will not miss supper there, and {A} walks home alone.",
                 gain=[likes(LB), does(23, "with_father")],
                 cost=[resents(LA)]),
            dict(line="“She lives with her mother, and spends the Sabbath with him. He pays half.”",
                 flavor=f"{B} comes for her every Friday.",
                 # divorce: how two divorced parents share a child, and what the father owes
                 # way: a compromise over days and bread; against its passage, which only says that he feeds her
                 skill="diplomacy", way="arrangement", topic="divorce", plus=["patient", "forgiving"], minus=["vengeful"],
                 flow=dict(
                     outcome=f"{who('girl')} lives with her mother. On Fridays {B} comes for her before the candles, and half of her bread is his to pay.",
                     agrees=["He gets to hear her say the blessing, and she gets fed, and nobody has to win. I am for it.",
                             "Let him walk over there every Friday. It will do him good."],
                     objects=["She will eat well one day in the week, and remember it the other six. I am thinking of what that does to a child.",
                              "Which half does he pay? The half she eats, or the half she does not get?"],
                     won="Let us see how it goes, then. At Passover we ask her, and nobody else.",
                     held="It makes a guest of her twice over.",
                     soured="You have been fair to both of them. I am not sure that you have been fair to her.",
                     arrange=dict(skill="diplomacy", price="name", label="Take her over the first time.",
                                  tip="You bring the girl to her father’s door yourself on the first Friday",
                                  yes="I said that I would take her across myself the first Friday. JUDGE wanted to know whether I had any stories, and seemed content with the answer.",
                                  no="I said that I would take her across myself the first Friday. JUDGE said that she did not need a judge beside her. She needed to know where she lived."),
                     party=dict(who="b", winner="a",
                                accept=f"{B} is never late.",
                                peace=f"When he brings her back, {A} has him in as far as the stove.",
                                more="The other half of her bread has started coming as well, and nobody has mentioned it.",
                                grief=f"{B} asks the girl every Friday what she had for supper on Thursday.",
                                effect="kehillah_din_cost_opinion_small_effect = { WHO = scope:kbd_litigant_b }")),
                 outcome=f"{who('girl')} lives with {A}, and spends the Sabbath at {B}’s table. He pays half of her bread, and comes for her every Friday.",
                 gain=[gain("stability"), does(23, "with_mother")],
                 cost=[pays(23, LB, LA, 0.5, "half_bread"), grumbles(LA), grumbles(LB)]),
        ],
    ),
    # 29. Reuven (A), Shimon (B).
    dict(
        n=29, file="events/kehillah_bet_din_parnas_election_events.txt", base="029",
        title="The Keeper of the Chest",
        cast=cast(29),
        desc=(f"The old keeper of the charity chest died last month. On Thursday night the seven richest householders "
              f"met behind a closed door, and gave the key to {A}. {B}, who has paid into the chest for twenty years, "
              f"says that nobody else was asked. {A} opened the chest on Friday, found it empty, and paid for the "
              f"widows’ bread out of [kbd_litigant_a.GetHerHis] own purse.\n\n"
              f"The court must decide who holds the key."),
        answers=[
            dict(line="“The town was not asked. It chooses now, before we rise.”",
                 flavor="The benches vote by a show of hands.",
                 # charity: the post is keeper of the charity chest; who gives authority over it
                 skill="learning", way="law", topic="charity", plus=["just", "honest"], minus=["arrogant"],
                 flow=dict(
                     outcome="The key lay on our table while the benches voted, and hands went up that had never gone up before.",
                     agrees=["Some of them have paid into that chest for twenty years. They ought to be asked.",
                             "It was the door I did not like. Who shuts a door to give away a key?"],
                     objects=[f"{A} fed the widows on Friday out of [kbd_litigant_a.GetHerHis] own purse, and now we take away the key.",
                              "They will choose whoever talks loudest, I am afraid. I have seen it done, and we were sorry for years."],
                     won=f"I will agree if somebody thanks {A} before a single hand goes up, and I am willing to be the one.",
                     held="I saw who stood at the widows’ doors on Friday. I do not need to see a show of hands.",
                     soured=f"{A} did the one decent thing that anybody did that week, and you have made it look like theft.",
                     arrange=dict(skill="stewardship", price="purse", label="Pay for the widows’ bread.",
                                  tip="You pay back what the new keeper spent on the widows",
                                  yes=f"I paid {A} back for the widows’ bread before anyone voted. That was what had been troubling JUDGE.",
                                  no=f"I paid {A} back for the widows’ bread before anyone voted. JUDGE said that it had been a gift, and that I had no right to turn it into a loan."),
                     party=dict(who="a", winner="b",
                                accept=f"{A} had put the key down before we asked for it.",
                                peace=f"{B} counted the hands, and had {A} count them after.",
                                more=f"{A} gave the whole town an account of the empty chest, which the old keeper had never done.",
                                grief=f"Nobody’s hand was up on Friday, when the bread was wanted. {A} has said so in every shop.",
                                effect="kehillah_din_cost_opinion_small_effect = { WHO = scope:kbd_litigant_a }")),
                 outcome=f"The court takes the key back, because the town was never asked. The benches choose between {A} and {B} by a show of hands.",
                 gain=[gain("stability"), "kehillah_din_gain_group_effect = { TEXT = c29_town LIMIT = kehillah_din_group_all_trigger }"],
                 cost=[does(29, "vote"), "kehillah_din_cost_group_effect = { TEXT = c29_rich LIMIT = kehillah_din_e_rich_trigger }"]),
            dict(line=f"“The widows have eaten. {A} keeps the key.”",
                 flavor="The choice of the seven stands.",
                 # offices: an officer already chosen and already serving
                 # way: leaves the key where it already works, and rests on no text
                 skill="stewardship", way="arrangement", topic="offices", plus=["cynical", "ambitious"], minus=["humble"],
                 flow=dict(
                     outcome=f"{A} hung the key back on [kbd_litigant_a.GetHerHis] belt, and by the next month there was something in the chest to lock up.",
                     agrees=["The widows ate on Friday. I have never known a vote to do that.",
                             f"It was badly done, that door. But I would have picked {A} myself."],
                     objects=[f"Twenty years {B} has paid in. One knock at the door would have cost them nothing.",
                              "I was not asked. My wife heard of it at the well, and told me, and I did not know what to say to her."],
                     won="Leave the key where it is. But that door is not to be shut again, and I want it written down.",
                     held="I live next door to two of them. They saw me in the street that night, and looked away.",
                     soured="When you say that it works, you mean that it works for seven.",
                     arrange=dict(skill="stewardship", price="name", label="Read out the accounts.",
                                  tip="You have the chest opened and its accounts read to the whole town",
                                  yes="I said that the chest would be opened and the accounts read out to everyone, by me. JUDGE wanted to begin that same evening.",
                                  no="I said that the chest would be opened and the accounts read out to everyone, by me. JUDGE asked whether anyone would be allowed to answer back."),
                     party=dict(who="b", winner="a",
                                accept=f"{B} paid in that week as usual, and saw it written in the book.",
                                peace=f"{A} asked {B} which houses the old keeper had forgotten, and there were five.",
                                more=f"{B} goes round with {A} on Fridays, and carries the heavier basket.",
                                grief=f"{B} gives straight to the widows now, and tells them that it does not come from the chest.",
                                effect="kehillah_din_cost_opinion_effect = { WHO = scope:kbd_litigant_b }")),
                 outcome=f"The widows have eaten, and the court lets the choice of the seven stand. {A} keeps the key, and fills the chest again.",
                 gain=[gain("prosperity"), likes(LA), does(29, "keeps_key")],
                 cost=["kehillah_din_cost_group_effect = { TEXT = c29_town LIMIT = kehillah_din_group_all_trigger }", resents(LB)]),
            dict(line=f"“Two locks. {A} holds one key, and {B} the other.”",
                 flavor="Neither can open the chest alone.",
                 # charity: two hold the community's money, never one (Bava Batra 8b)
                 skill="diplomacy", way="law", topic="charity", plus=["paranoid", "patient"], minus=["trusting"],
                 flow=dict(
                     outcome="The smith put a second lock on the chest. That Friday it took the two of them a good while to get it open.",
                     agrees=["I would put three on it, but I do not know three people.",
                             "Nobody should be alone with that much money. I would not trust myself."],
                     objects=["Some Friday one of them will have a cough, and the widows will wait on the step.",
                              "They cannot stand in one room together. There will be shouting, and the widows will have to listen to it."],
                     won="Two locks. And if either of them is ill, the key comes to me.",
                     held="I was a widow’s son. We used to listen for the key.",
                     soured="You have told them both, in front of everyone, that they are not to be trusted.",
                     arrange=dict(skill="diplomacy", price="name", label="Sit the two of them down.",
                                  tip="You keep the two of them at a table until they have agreed on a day and an hour",
                                  yes="I sat the two of them down until they had agreed on a day and an hour. It took until dark. JUDGE stayed to the end, and agreed.",
                                  no="I sat the two of them down until they had agreed on a day and an hour. They quarreled over the hour for so long that JUDGE begged me to give it up."),
                     party=dict(who="a", winner="b",
                                accept=f"{A} oiled both of the locks.",
                                peace="They come up the steps together now, so that neither is seen waiting.",
                                more=f"{A} has found the money for a store of flour beside the chest, and that needs no key.",
                                grief=f"{A} turns [kbd_litigant_a.GetHerHis] key, and stands back as if {B} might be a long time.",
                                effect="kehillah_din_cost_opinion_small_effect = { WHO = scope:kbd_litigant_a }")),
                 outcome=f"The court has a second lock put on the chest. {A} holds one key and {B} the other, and neither can open it alone.",
                 gain=[piety()],
                 cost=["kehillah_din_e_quarrel_effect = { TEXT = case29_quarrel }", grumbles(LA), grumbles(LB)]),
        ],
        loc={
            "kehillah_din_group_c29_town_gain_tt": "The community is glad to be asked",
            "kehillah_din_group_c29_town_cost_tt": "The community resents not being asked",
            "kehillah_din_group_c29_rich_gain_tt": "The rich householders are grateful",
            "kehillah_din_group_c29_rich_cost_tt": "The rich householders resent you",
        },
    ),
    # 31. Reuven (A), Shimon (B).
    dict(
        n=31, file="events/kehillah_bet_din_shared_synagogue_events.txt", base="031",
        title="Two Congregations, One Synagogue",
        cast=cast(31),
        desc=(f"The porters and dyers pray before dawn, because their work begins at sunrise. {A} leads them. {B}’s "
              f"people come at sunrise, and find the lamps burnt low and {A}’s people still singing. On Monday somebody "
              f"bolted the door from the inside. Each side says that its grandparents built the hall.\n\n"
              f"The court must decide who prays in the hall, and when."),
        answers=[
            dict(line="“One town, one prayer, at sunrise.”",
                 flavor="The two congregations pray as one.",
                 # prayer: when the prayer is said, and with how many (Berakhot 9b, 53a)
                 # way: the plain time of the prayer, and one congregation
                 skill="learning", way="law", topic="prayer", plus=["zealous", "stubborn"], minus=["lazy"],
                 flow=dict(
                     outcome="The whole town prays at sunrise now. The porters come in with their ropes already over their shoulders, and run for the wharf at the last word.",
                     agrees=["There is one hall, and one right hour for it. I would not make it any harder than that.",
                             "There are people in this town whose faces I have not seen since the spring, because they pray in the dark and I do not."],
                     objects=["The dyers’ vats are hot at sunrise. Who pays them for the hour, you?",
                              "You will get them in at one door and at one hour, and they will stand in two halves."],
                     won="At sunrise, then, the moment there is light, and the reader does not stretch a single note.",
                     held="A porter who comes late finds that somebody else has the load.",
                     soured="You get up when you like. Those men do not, and you never mentioned it.",
                     arrange=dict(skill="diplomacy", price="name", label="Go to the masters.",
                                  tip="You ask the masters of the wharf and the dye works to start an hour later",
                                  yes="I went to the masters at the wharf and the dye works, and asked for one hour. They gave me half. JUDGE asked the porters whether they could manage with that, and they thought so.",
                                  no="I went to the masters at the wharf and the dye works, and asked for one hour. They gave me half. It takes that long, JUDGE told me, to find one’s shoes."),
                     party=dict(who="a", winner="b",
                                accept=f"{A} brought them all in the first morning, and stood at the front.",
                                peace=f"{B}’s people leave the benches by the door free for them, so that they can get away.",
                                more=f"{A} calls the rest of us now, from door to door, because the porters are the only ones awake.",
                                grief=f"{A} tells us each morning how many did not come, and what they are earning.",
                                effect="kehillah_din_cost_opinion_effect = { WHO = scope:kbd_litigant_a }")),
                 outcome=f"The court rules that the town prays as one, at sunrise. {A}’s porters and dyers lose an hour’s wage every day.",
                 gain=[piety(), likes(LB)],
                 cost=[cost("prosperity"), resents(LA)]),
            dict(line="“The porters have the hall until first light. Then they go.”",
                 flavor="The bolt is taken off the door.",
                 # prayer: laborers pray where and when they can (Berakhot 16a)
                 skill="stewardship", way="reading", topic="prayer", plus=["diligent", "just"], minus=["impatient"],
                 flow=dict(
                     outcome=f"The bolt came off the door. The porters are out by first light, and {B}’s people come in while the lamps are still smoking.",
                     agrees=["They have to be at work, and they get up in the dark to pray first. I would give them the moon.",
                             "First light is something that a man can see for himself, and he does not need one of us at the door to tell him."],
                     objects=[f"{A}’s people will sing one more, and {B}’s will stand in the rain and listen to it.",
                              "They begin while it is still black outside, and I am not easy about the hour. I was taught to wait for the light."],
                     won=f"{B} gets a key, and may open the door on the last verse.",
                     held="I have heard them on a good morning. They will not stop for the light, and by the new month somebody will have bolted that door again.",
                     soured=f"{B}’s people found that door bolted on Monday, and you have not said one word to them about it.",
                     arrange=dict(skill="stewardship", price="chest", label="Pay for more oil.",
                                  tip="The chest buys enough oil that both congregations find the lamps full",
                                  yes="I had the chest pay for enough oil for both. JUDGE had heard about nothing but those lamps for a month, and was glad of an end to it.",
                                  no="I had the chest pay for enough oil for both. Nobody had bolted a door over oil, and JUDGE was not going to act as if somebody had."),
                     party=dict(who="b", winner="a",
                                accept=f"{B} found that they had swept the floor, and told us so.",
                                peace=f"{A}’s people leave the lamps trimmed now, and find the stove banked.",
                                more=f"{B} comes before dawn once a week, and prays with the porters to make up their ten.",
                                grief=f"{B} is in the doorway at the first grey, clearing [kbd_litigant_b.GetHerHis] throat.",
                                effect="kehillah_din_cost_opinion_effect = { WHO = scope:kbd_litigant_b }")),
                 outcome=f"The court gives {A}’s porters and dyers the hall until first light, and {B}’s people the hours after it. The bolt is taken off the door.",
                 gain=[gain("prosperity"), likes(LA)],
                 cost=[resents(LB), piety("cost")]),
            dict(line=f"“{A}’s people get a room of their own.”",
                 flavor="The chest pays for a room beside the dye works.",
                 # synagogue: a room is built for them
                 # way: a room paid for from the chest
                 skill="diplomacy", way="arrangement", topic="synagogue", plus=["generous", "patient"], minus=["greedy"],
                 flow=dict(
                     outcome=f"{A}’s people have a room beside the dye works, with a stove, and a blue ceiling that nobody planned.",
                     agrees=["A room and a stove, and nobody waiting for them to finish. I would give them that.",
                             "Somebody bolted that door. I do not want to find out who."],
                     objects=["There will be ten of them there and eleven of us here. One bad winter, and neither can pray.",
                              "First a room, then an ark, then their own rabbi. I have seen how it goes."],
                     won="They come back to us on the Sabbath. All of them, and singing.",
                     held="We are not so many that we can be cut in two.",
                     soured="Their grandfathers built that hall too, and you have paid them to leave it.",
                     arrange=dict(skill="diplomacy", price="name", label="Carry the scroll over myself.",
                                  tip="You walk over with them on the first morning, with a scroll for the new room",
                                  yes="I said that I would walk over with them the first morning, and carry the scroll. JUDGE did not want to miss that, and voted for it.",
                                  no="I said that I would walk over with them the first morning, and carry the scroll. JUDGE said that it would look very well, and that they would still be out of the hall."),
                     party=dict(who="keeper", winner="a",
                                accept="KEEPER went to see the room, and came back smelling of woad.",
                                peace=f"{B} gave them the old lamp from over the door, and {A} hung it.",
                                more="KEEPER found them benches that somebody was throwing out, and a man to mend them.",
                                grief="KEEPER asks which trade wants a synagogue next.",
                                effect="kehillah_din_cost_opinion_small_effect = { WHO = scope:kbd_flow_keeper }")),
                 outcome=f"The chest pays for a room beside the dye works, and {A}’s people pray there. The old hall is quiet at dawn, and half empty.",
                 gain=[gain("stability"), likes(LA), likes(LB)],
                 cost=["kehillah_din_cost_gold_effect = { SIZE = minor }", cost("greatness")]),
        ],
    ),
    # 32. Leah (A), Reuven (B), her child (kbd_child).
    dict(
        n=32, file="events/kehillah_bet_din_refugee_families_events.txt", base="032",
        title="The Community That Refuses Its Refugees",
        cast=cast(32), extras=["child"],
        desc=(f"{A} is at the gate with six families. Their town burned nine days ago, and they have walked here with "
              f"what they could carry. {B}, who keeps the community’s flour, has counted the sacks twice. There is "
              f"enough until Passover for those who live here, and only until Purim if the families come in. The gate "
              f"shuts at dark.\n\n"
              f"The court must decide who comes in."),
        answers=[
            dict(line="“Open the gate. We will all eat less.”",
                 flavor="Six families sleep in the synagogue tonight.",
                 # way: sets the order of the poor aside to save lives
                 skill="diplomacy", way="reading", topic="charity", plus=["compassionate", "brave"], minus=["greedy"],
                 flow=dict(
                     outcome="Six families slept in the synagogue that night. Within the week every house was cutting its bread thinner.",
                     agrees=["Open it. I slept outside a gate once, and I had no child with me.",
                             "Let them in. And nobody asks them tonight how long they mean to stay."],
                     objects=["By Purim my neighbors will be at my door, asking where the flour went.",
                              "And when the next town burns? Whoever comes down that road will have heard that we opened."],
                     won="Open it, then. But I stand by the sacks when the flour is given out.",
                     held="And what do I tell my neighbors at Purim? You have not said.",
                     soured="You talk as if I had lit that fire. All I did was count the sacks.",
                     arrange=dict(skill="stewardship", price="chest", label="Buy more grain now.",
                                  tip="The chest buys grain now, before the price rises",
                                  yes="I had the chest buy a cartload of grain. JUDGE asked what it cost, asked again, and voted with me.",
                                  no="I had the chest buy a cartload of grain. JUDGE worked it out on the table: eleven days’ bread."),
                     party=dict(who="b", winner="a",
                                accept=f"{B} brought the first loaves over before anyone asked.",
                                peace=f"{A} wanted to work for the bread, and {B} set all of them to sifting flour.",
                                more=f"By morning {B} had carried over two sacks from [kbd_litigant_b.GetHerHis] own house.",
                                grief=f"{B} counts the sacks every evening, and lets me know the number.",
                                effect="kehillah_din_cost_opinion_effect = { WHO = scope:kbd_litigant_b }")),
                 outcome=f"The court opens the gate. {A} and the six families sleep in the synagogue tonight, and it will be a hungry winter for everyone.",
                 gain=[piety(), likes(LA), does(32, "come_in")],
                 cost=[cost("prosperity", "major"), resents(LB)]),
            dict(line="“Our own poor eat first. Give them bread, and shut the gate.”",
                 flavor=f"{A} is handed two loaves for each family.",
                 skill="learning", way="law", topic="charity", plus=["callous", "cynical"], minus=["compassionate"],
                 flow=dict(
                     outcome=f"{A} was handed two loaves for each family, and the gate shut at dark.",
                     agrees=["Somebody had to say it. I am sorry it was you.",
                             "There are people on my street who ate once yesterday. Shut it."],
                     objects=["There is a child at that gate with no shoes. Who is going to tell them to start walking?",
                              "My grandfather came here in winter, with a sack on his back. Somebody let him in."],
                     won="God forgive us. Give them the good loaves, at least, and something for the child’s feet.",
                     held="Then go down and say it to the child yourself. I vote no.",
                     soured="You have not once gone down to the gate to look at them. I have.",
                     arrange=dict(skill="diplomacy", price="name", label="Write to the next town.",
                                  tip="You beg the next town, in your own name, to take the families in",
                                  yes="I wrote to the next town and begged a roof for them. JUDGE asked to sign under me.",
                                  no="I wrote to the next town and begged a roof for them. JUDGE asked where the child was to sleep until it answered."),
                     party=dict(who="a", winner="b",
                                accept=f"{A} thanked us for the bread, and asked how far it was to the next town.",
                                peace=f"{B} walked out with them to the first milestone, and left them the lantern.",
                                more=f"In the morning we found split wood stacked outside the gate. {A} had seen to it.",
                                grief=f"{A} said nothing. We could hear the child for a long way down the road.",
                                effect="kehillah_din_cost_opinion_small_effect = { WHO = scope:kbd_litigant_a }")),
                 outcome=f"{A} is handed two loaves for each family, and the gate shuts at dark. The flour will last until Passover, and those who watched the families walk away are ashamed.",
                 gain=[gain("prosperity"), likes(LB)],
                 cost=[piety("cost", "major")]),
            dict(line="“Whoever has a bed and a loaf to spare takes in a family.”",
                 flavor="The benches are asked, one household at a time.",
                 # way: a request to the households
                 skill="stewardship", way="arrangement", topic="charity", plus=["generous", "trusting"], minus=["shy"],
                 flow=dict(
                     outcome="The benches were asked, one household at a time. Four families had a roof by dark, and two lay down in the synagogue.",
                     agrees=["Ask them. Start with the front bench. They have the rooms.",
                             "I can take a family, if they do not mind the ladder."],
                     objects=["And when every bench has been asked, and one family is still standing there?",
                              "The weaver sleeps five to a bed, and will say yes. The ones with rooms to spare will remember a sick aunt."],
                     won="Ask, then. But not with the families in the room.",
                     held="I have seen a full synagogue look at its shoes before. No.",
                     soured="Easily said, by a judge with a warm house. I am against it.",
                     arrange=dict(skill="diplomacy", price="purse", label="Take a family home myself.",
                                  tip="You feed one family in your own house until spring",
                                  yes="I said that one family would come home with me. JUDGE offered a loft for another.",
                                  no="I said that one family would come home with me. JUDGE asked about the other five."),
                     party=dict(who="b", winner="a",
                                accept=f"{B} was the first to stand up.",
                                peace=f"That evening {A} had the place by {B}’s stove, and told them about the town.",
                                more=f"Late that night {B} came back for the two families in the synagogue.",
                                grief=f"{B} took nobody in, and says that the court had no right to ask.",
                                effect="kehillah_din_cost_opinion_small_effect = { WHO = scope:kbd_litigant_b }")),
                 outcome="The court forces nobody. The benches are asked, one household at a time, who has a bed and a loaf to spare for a family.",
                 gain=[piety(), does(32, "beds")],
                 cost=[cost("prosperity")]),
        ],
    ),
]
