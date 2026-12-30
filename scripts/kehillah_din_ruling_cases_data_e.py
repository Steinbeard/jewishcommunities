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
                 outcome=f"The court bids the whole town turn its back on {B} until he writes the bill. Nobody will trade with him, eat with him or pray beside him.",
                 gain=[likes(LA)],
                 cost=[does(4, "shunned"), resents(LB)]),
            dict(line="“He has done her no wrong. Nobody may force him.”",
                 flavor=f"{A} is still his wife, and goes back to her brother’s kitchen.",
                 skill="learning", way="law", topic="divorce", plus=["stubborn", "callous"], minus=["compassionate"],
                 outcome=f"{B} has done {A} no wrong, so the court will not press him. She is still his wife, and goes back to her brother’s kitchen.",
                 gain=[piety(), likes(LB)],
                 cost=[resents(LA), resents("brother")]),
            dict(line="“He names his price, and writes the bill today.”",
                 flavor=f"{A} gives up her marriage settlement, and {who('brother')} adds silver to it.",
                 # marriage: she buys the bill with her ketubah: the marriage settlement
                 # way: a price agreed between them; against its passage, which only allows it
                 skill="stewardship", way="arrangement", topic="marriage", plus=["cynical", "patient"], minus=["just"],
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
                 outcome=f"The hide may have notched the knife, so the court forbids the meat. The calves go to a gentile butcher, and {B}’s guests eat fish.",
                 gain=[piety(), likes("witness")],
                 cost=[f"kehillah_din_cost_household_effect = {{ WHO = scope:kbd_{LB} }}", resents(LB)]),
            dict(line="“Bone notches a knife. Hide hardly ever does. Serve it.”",
                 flavor=f"The meat goes back to {B}’s kitchen.",
                 skill="diplomacy", way="reading", topic="kashrut", plus=["trusting", "gluttonous"], minus=["zealous"],
                 outcome=f"The court rules that a bone notched the knife. The meat is served at {B}’s table, and the strictest households stay at home.",
                 gain=[likes(LB), likes(LA)],
                 cost=[resents("witness"), piety("cost")]),
            dict(line=f"“The meat may be eaten, and {A} puts down the knife.”",
                 flavor="Another slaughterer takes it up tomorrow.",
                 # kashrut: the slaughterer's post hangs on his knife (Hullin 18a)
                 skill="stewardship", way="law", topic="kashrut", plus=["just", "diligent"], minus=["forgiving"],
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
                 outcome=f"The court rules that the poems are not sung. {A}’s book is laid on the reader’s desk, and the older members pray from it in silence.",
                 gain=[gain("greatness"), likes(LA)],
                 cost=["kehillah_din_cost_group_effect = { TEXT = c21_elders LIMIT = kehillah_din_e_elder_trigger }", resents(LB)]),
            dict(line="“Sing them where they have always been sung.”",
                 flavor=f"{A}’s book goes on the shelf.",
                 skill="diplomacy", way="reading", topic="prayer", plus=["content", "gregarious"], minus=["ambitious"],
                 outcome=f"The court rules that the poems are sung where they have always been sung. {A}’s book goes on the shelf.",
                 gain=[gain("stability"), likes(LB)],
                 cost=[resents(LA)]),
            dict(line="“Finish the prayer as it is written, and sing the poems after it.”",
                 flavor="Whoever wants the poems stays for them.",
                 skill="stewardship", way="law", topic="prayer", plus=["patient", "temperate"], minus=["impatient"],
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
                 outcome=f"{who('girl')} stays with her mother, and {B} pays for her bread. He counts out a year’s flour before he goes home.",
                 gain=[piety(), likes(LA), does(23, "with_mother")],
                 cost=[pays(23, LB, LA, 1, "bread"), resents(LB)]),
            dict(line="“He feeds her, at his own table.”",
                 flavor=f"{who('girl')} goes home with {B} tonight.",
                 # way: reads his duty to feed her as a right to do it at his own table
                 skill="stewardship", way="reading", topic="maintenance", plus=["callous", "cynical"], minus=["compassionate"],
                 outcome=f"The court sends {who('girl')} home with {B} tonight. She will not miss supper there, and {A} walks home alone.",
                 gain=[likes(LB), does(23, "with_father")],
                 cost=[resents(LA)]),
            dict(line="“She lives with her mother, and spends the Sabbath with him. He pays half.”",
                 flavor=f"{B} comes for her every Friday.",
                 # divorce: how two divorced parents share a child, and what the father owes
                 # way: a compromise over days and bread; against its passage, which only says that he feeds her
                 skill="diplomacy", way="arrangement", topic="divorce", plus=["patient", "forgiving"], minus=["vengeful"],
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
                 outcome=f"The court takes the key back, because the town was never asked. The benches choose between {A} and {B} by a show of hands.",
                 gain=[gain("stability"), "kehillah_din_gain_group_effect = { TEXT = c29_town LIMIT = kehillah_din_group_all_trigger }"],
                 cost=[does(29, "vote"), "kehillah_din_cost_group_effect = { TEXT = c29_rich LIMIT = kehillah_din_e_rich_trigger }"]),
            dict(line=f"“The widows have eaten. {A} keeps the key.”",
                 flavor="The choice of the seven stands.",
                 # offices: an officer already chosen and already serving
                 # way: leaves the key where it already works, and rests on no text
                 skill="stewardship", way="arrangement", topic="offices", plus=["cynical", "ambitious"], minus=["humble"],
                 outcome=f"The widows have eaten, and the court lets the choice of the seven stand. {A} keeps the key, and fills the chest again.",
                 gain=[gain("prosperity"), likes(LA), does(29, "keeps_key")],
                 cost=["kehillah_din_cost_group_effect = { TEXT = c29_town LIMIT = kehillah_din_group_all_trigger }", resents(LB)]),
            dict(line=f"“Two locks. {A} holds one key, and {B} the other.”",
                 flavor="Neither can open the chest alone.",
                 # charity: two hold the community's money, never one (Bava Batra 8b)
                 skill="diplomacy", way="law", topic="charity", plus=["paranoid", "patient"], minus=["trusting"],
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
                 outcome=f"The court rules that the town prays as one, at sunrise. {A}’s porters and dyers lose an hour’s wage every day.",
                 gain=[piety(), likes(LB)],
                 cost=[cost("prosperity"), resents(LA)]),
            dict(line="“The porters have the hall until first light. Then they go.”",
                 flavor="The bolt is taken off the door.",
                 # prayer: laborers pray where and when they can (Berakhot 16a)
                 skill="stewardship", way="reading", topic="prayer", plus=["diligent", "just"], minus=["impatient"],
                 outcome=f"The court gives {A}’s porters and dyers the hall until first light, and {B}’s people the hours after it. The bolt is taken off the door.",
                 gain=[gain("prosperity"), likes(LA)],
                 cost=[resents(LB), piety("cost")]),
            dict(line=f"“{A}’s people get a room of their own.”",
                 flavor="The chest pays for a room beside the dye works.",
                 # synagogue: a room is built for them
                 # way: a room paid for from the chest
                 skill="diplomacy", way="arrangement", topic="synagogue", plus=["generous", "patient"], minus=["greedy"],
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
                     outcome="Six families slept in the synagogue that night, and it will be a hungry winter for everyone.",
                     agrees=["Open it. I slept outside a gate once, and I was alone, with no child to carry.",
                             "Yes. And let nobody ask them tonight how long they mean to stay."],
                     objects=["I have seen that storeroom. You are opening the gate with other people’s bread, and by Purim they will know it.",
                              "Six families today. When the next town burns, do we open again? I would like to hear it before I vote."],
                     won="All right. Open it. But I want to be there when the flour is given out.",
                     held="I hear you. I still see the sacks.",
                     soured="You are telling hungry people to be ashamed of counting. I will not put my name near that.",
                     arrange=dict(skill="stewardship", price="chest", label="Buy more grain now.",
                                  tip="The chest buys grain now, before the price rises",
                                  yes="I had the chest buy grain in the next market, before the price rose. JUDGE looked at the bill, and nodded.",
                                  no="I had the chest buy grain in the next market. JUDGE said that one cartload would not see us to Passover."),
                     party=dict(who="b", winner="a",
                                accept=f"{B} measured out the first loaves without being asked.",
                                peace=f"{A} asked to work off the bread, and {B} found something for all of them to do.",
                                more=f"By morning {B} had brought over the sacks put away for [kbd_litigant_b.GetHerHis] own house.",
                                grief=f"{B} is bitter over the flour.",
                                effect="kehillah_din_cost_opinion_effect = { WHO = scope:kbd_litigant_b }")),
                 outcome=f"The court opens the gate. {A} and the six families sleep in the synagogue tonight, and it will be a hungry winter for everyone.",
                 gain=[piety(), likes(LA), does(32, "come_in")],
                 cost=[cost("prosperity", "major"), resents(LB)]),
            dict(line="“Our own poor eat first. Give them bread, and shut the gate.”",
                 flavor=f"{A} is handed two loaves for each family.",
                 skill="learning", way="law", topic="charity", plus=["callous", "cynical"], minus=["compassionate"],
                 flow=dict(
                     outcome=f"{A} was handed two loaves for each family, and the gate shut at dark.",
                     agrees=["It is an ugly thing to say, and I would have said it too.",
                             "I know which of our own ate once yesterday. Shut it."],
                     objects=["There are children out there in the dark, and you send them on with two loaves. To where?",
                              "Nobody here will admit to having voted for this. I will not either."],
                     won="God forgive us. Then give them the good loaves, and not yesterday’s.",
                     held="No. I cannot make my mouth say it.",
                     soured="You found a page for it. I expect one can always be found.",
                     arrange=dict(skill="diplomacy", price="name", label="Write to the next town.",
                                  tip="You beg the next town, in your own name, to take the families in",
                                  yes="I wrote to the next town and begged a roof for them, in my own name. JUDGE read the letter twice, and gave way.",
                                  no="I wrote to the next town and begged a roof for them. JUDGE asked where they were to sleep until it answered."),
                     party=dict(who="a", winner="b",
                                accept=f"{A} took the bread, and asked the name of the next town.",
                                peace=f"{B} walked with them as far as the first milestone, carrying a lantern.",
                                more=f"Before they left, {A} had the families split wood for the synagogue stove.",
                                grief=f"{A} said nothing. Those who watched the families walk away are ashamed.",
                                effect="kehillah_din_cost_opinion_small_effect = { WHO = scope:kbd_litigant_a }")),
                 outcome=f"{A} is handed two loaves for each family, and the gate shuts at dark. The flour will last until Passover, and those who watched the families walk away are ashamed.",
                 gain=[gain("prosperity"), likes(LB)],
                 cost=[piety("cost", "major")]),
            dict(line="“Whoever has a bed and a loaf to spare takes in a family.”",
                 flavor="The benches are asked, one household at a time.",
                 # way: a request to the households
                 skill="stewardship", way="arrangement", topic="charity", plus=["generous", "trusting"], minus=["shy"],
                 flow=dict(
                     outcome="The court forced nobody. The benches were asked, one household at a time, and four families found a roof.",
                     agrees=["Ask them. And look at the front bench when you do, they have the rooms.",
                             "I can take two, if they do not mind the stairs."],
                     objects=["And when you have asked everyone, and there is still a family standing there? What do you tell them?",
                              "I know these people. They will all look at their shoes."],
                     won="Ask, then. But ask the rich ones first, and out loud.",
                     held="You are hoping. I cannot vote for hoping.",
                     soured="So the kind ones pay, and the rest go home to bed. No. I like this less the more you talk.",
                     arrange=dict(skill="diplomacy", price="purse", label="Take a family home myself.",
                                  tip="You feed one family in your own house until spring",
                                  yes="I said that one family would come home with me. JUDGE was quiet for a while, and then stopped arguing.",
                                  no="I said that one family would come home with me. JUDGE said that this left five."),
                     party=dict(who="b", winner="a",
                                accept=f"{B} was the first to stand up and offer a roof.",
                                peace=f"{B} gave {A} the place by the stove, and they talked until the lamp went out.",
                                more=f"{B} came back later to ask whether anyone was still without a bed, and took in two more.",
                                grief=f"{B} says that the court asked for what it had no right to ask.",
                                effect="kehillah_din_cost_opinion_small_effect = { WHO = scope:kbd_litigant_b }")),
                 outcome="The court forces nobody. The benches are asked, one household at a time, who has a bed and a loaf to spare for a family.",
                 gain=[piety(), does(32, "beds")],
                 cost=[cost("prosperity")]),
        ],
    ),
]
