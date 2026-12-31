"""The doc's Bet Din cases 2, 5, 7, 13, 33 and 44, as the game runs them (2026-12-22, the ruling rework, phase 6).

Fields: see kehillah_din_ruling_cases_data.py. Each case's casting (the doc's "Cast:" line) and the outcomes the
shared effects do not cover (the doc's "Afterwards") are in
common/scripted_effects/kehillah_din_ruling_cases_extra_a_effects.txt, with their triggers in
common/scripted_triggers/kehillah_din_casting_extra_a_triggers.txt and their text in
localization/english/kehillah_din_ruling_cases_extra_a_l_english.yml.
"""

A = "[kbd_litigant_a.GetFirstName]"
B = "[kbd_litigant_b.GetFirstName]"


def hidden(line):
    """A cast line, hidden: an immediate block's "has happened" list would show the marriages and deaths."""
    return "hidden_effect = { " + line + " }"


CASES = [
    # 2. Cast: the case's own picker makes Leah (A, a woman) and her husband; the cast makes him dead
    # (lost from the ferry), keeps him as kbd_husband, and makes Shimon (B, a man) his brother.
    dict(
        n=2, file="events/kehillah_bet_din_events.txt", base="001",
        title="The Agunah’s Plea",
        cast=[hidden("kehillah_din_case2_cast_effect = yes")],
        extras=["husband"],
        desc=(f"{A}’s husband, [kbd_husband.GetFirstName], fell from a ferry two years ago. A boatman saw him go "
              f"under, but could not see the far bank, and no body was found. {A} asks to be declared a widow so "
              f"that she may marry again. {B}, her husband’s brother, says that [kbd_husband.GetFirstName] may have reached the other side "
              f"alive. If he returns after she has remarried, both marriages are ruined.\n\n"
              f"The court must decide whether {A} is a widow."),
        answers=[
            dict(line="“She is a widow. Let her marry.”",
                 flavor=f"The court accepts the boatman’s word. {A} marries again before the month is out.",
                 # way: departs from the rule for water whose shores cannot be seen
                 skill="stewardship", way="reading", topic="divorce", plus=["compassionate", "brave"], minus=["craven"],
                 flow=dict(
                     outcome=f"{A} stood under the canopy before the month was out, and the boatman was asked to the wedding.",
                     agrees=["Two years in that river. He is not coming up the path, and we all know it.",
                             "I believe the boatman. He has pulled enough people out to know when one is gone."],
                     objects=["The boatman could not see the far bank. He told us so himself, and he had no reason to.",
                              "If [kbd_husband.GetFirstName] walks in at Passover, which of us goes to her new house to tell her?"],
                     won="I was taught otherwise, and it frightens me. Write down exactly what the boatman said, the bank as well, and I will sign it.",
                     held="He never saw the bank. I cannot get past it.",
                     soured="You were sorry for her from the moment she came in. So was I, but I did not let it answer for me.",
                     arrange=dict(skill="diplomacy", price="purse", label="Ask along the far bank.",
                                  tip="You cross the river and ask in every village on the other side",
                                  yes="I crossed over and asked in every village on the far side. JUDGE made me name them, one by one, and then agreed.",
                                  no="I crossed over and asked in every village on the far side. Nobody had seen him, alive or dead, and for JUDGE that was not enough."),
                     party=dict(who="b", winner="a",
                                accept=f"{B} lit a lamp for his brother that night. Until then he had refused to.",
                                peace=f"{A} sent {B} his brother’s good coat, and he wore it to her wedding.",
                                more=f"At the wedding it was {B} who poured the wine.",
                                grief=f"{B} still goes down to the landing whenever the ferry comes in, and counts who gets off.",
                                effect="kehillah_din_cost_opinion_small_effect = { WHO = scope:kbd_litigant_b }")),
                 outcome=f"The court declares {A} a widow.",
                 gain=["kehillah_din_gain_opinion_effect = { WHO = scope:kbd_litigant_a }",
                       "kehillah_din_case2_remarry_effect = yes"],
                 cost=["kehillah_din_case2_husband_returns_effect = yes"]),
            dict(line="“One man’s glimpse of the water is not a death.”",
                 flavor=f"{A} remains a married woman.",
                 # way: the plain rule for water whose shores cannot be seen
                 skill="learning", way="law", topic="divorce", plus=["stubborn", "callous"], minus=["compassionate"],
                 flow=dict(
                     outcome=f"{A} went home as she had come, [kbd_husband.GetFirstName]’s wife.",
                     agrees=["I would like to let her go. But nobody saw him dead.",
                             "I knew him. He could swim. I would not swear to his death either."],
                     objects=["She sets one place at the table, and you would have her do it for forty years.",
                              "That boatman had nothing to gain by it. I think that we owe his word more than this."],
                     won="On condition that her husband’s name is cried in every port we write to until we know, I agree to it.",
                     held="I would not say it to her face, and so I will not sign it.",
                     soured="You will have forgotten her name by the new month. She will still be waiting.",
                     arrange=dict(skill="stewardship", price="chest", label="Send men down the river.",
                                  tip="The chest pays two men to ask after him downstream, as far as the sea",
                                  yes="The chest hired two men to ask for [kbd_husband.GetFirstName] all the way to the sea. JUDGE would wait for what they brought back.",
                                  no="The chest hired two men to ask for [kbd_husband.GetFirstName] all the way to the sea. JUDGE did not believe that anyone would remember him now, and said that she had waited long enough."),
                     party=dict(who="a", winner="b",
                                accept=f"{A} asked for a copy of the boatman’s words, and keeps it with her marriage deed.",
                                peace=f"{B} brings her flour on the first of the month, and chops the wood while he is there.",
                                more=f"When another woman’s husband was late home from the coast, it was {A} who went to sit with her.",
                                grief=f"{A} took off her ring, laid it on our table, and went out.",
                                effect="kehillah_din_cost_opinion_effect = { WHO = scope:kbd_litigant_a }")),
                 outcome=f"The court will not take one man’s glimpse of the water for a death. {A} remains [kbd_husband.GetFirstName]’s wife, and his brother {B} is satisfied.",
                 gain=["kehillah_din_gain_prestige_effect = { SIZE = minor }",
                       "kehillah_din_gain_strict_effect = yes",
                       "kehillah_din_case2_comes_home_effect = yes"],
                 cost=["kehillah_din_cost_opinion_effect = { WHO = scope:kbd_litigant_a }"]),
            dict(line="“Nobody saw the far bank. We forbid it, but we will not undo it.”",
                 flavor=f"{A} may not remarry here. If she marries elsewhere, the court will not part them.",
                 # marriage: what stands once she has married again (Yevamot 121b), not whether he is dead
                 # way: the plain rule: she may not marry, but is not taken from the man she married
                 skill="diplomacy", way="law", topic="marriage", plus=["forgiving", "patient"], minus=["zealous"],
                 flow=dict(
                     outcome=f"We forbade it, and wrote underneath that we would part nobody. {A} had it read to her twice.",
                     agrees=["It is not handsome. But she can live with it, and so can I.",
                             "Let some other town find her the husband. We will leave her be."],
                     objects=["So we tell her no, and point down the road with the other hand?",
                              "People will say that this court forbids a thing and then does nothing about it. I do not know what I should answer them."],
                     won="Say it to her aloud, both parts. I do not want her finding it out from a neighbor.",
                     held="I cannot tell her no and mean something else by it. She would see it in my face.",
                     soured="She asked us whether her husband is dead. You have found a way not to say.",
                     arrange=dict(skill="diplomacy", price="name", label="Find her a kinder town.",
                                  tip="You write to a judge elsewhere, in your own name, to receive her kindly",
                                  yes="I wrote to a colleague two days’ ride off, and asked him to receive her kindly. JUDGE added the greeting.",
                                  no="I wrote to a colleague two days’ ride off, and asked him to receive her kindly. JUDGE read it over, and said that if we dared not do it ourselves we had no business asking him."),
                     party=dict(who="a", winner="b",
                                accept=f"{A} thanked us for the second half.",
                                peace=f"{B} came to tell her that nobody in his family would shame her, whatever she did.",
                                more=f"{A} baked for the whole bench that Friday, and for the boatman.",
                                grief=f"At the well {A} does the three of us, each in his own voice.",
                                effect="kehillah_din_cost_opinion_small_effect = { WHO = scope:kbd_litigant_a }")),
                 outcome=f"The court forbids {A} to remarry here, but will not part her from a husband she marries elsewhere.",
                 gain=["kehillah_din_gain_prestige_effect = { SIZE = minor }",
                       "kehillah_din_case2_comes_home_effect = yes"],
                 cost=["kehillah_din_cost_strict_effect = yes",
                       "kehillah_din_case2_leaves_effect = yes"]),
        ],
    ),
    # 5. Cast: Dinah (A, a woman) is a mother with a young son (kbd_son), real or made; Shimon (B, a man) is
    # the Sofer, or else a man of another household.
    dict(
        n=5, file="events/kehillah_bet_din_events.txt", base="004",
        title="The Amulet Against Fever",
        cast=[hidden("kehillah_din_case5_cast_effect = yes")],
        extras=["son"],
        desc=[
            ("scope:kbd_litigant_b ?= { has_court_position = sofer_kehillah_position }",
             f"{A}’s son, [kbd_son.GetFirstName], has had a fever for nine days. A traveling scribe sold her an "
             f"amulet to hang at his neck, and she paid him a week’s bread for it. {B}, the community’s Sofer, "
             f"opened its case and found the names of angels he does not know, written around the Name of God. He "
             f"says that it is sorcery, and wants it burned. {A} says that the boy has slept since she hung it, and "
             f"she will not take it off.\n\n"
             f"The court must decide what becomes of the amulet."),
            (None,
             f"{A}’s son, [kbd_son.GetFirstName], has had a fever for nine days. A traveling scribe sold her an "
             f"amulet to hang at his neck, and she paid him a week’s bread for it. {B}, who reads well, opened its "
             f"case and found the names of angels he does not know, written around the Name of God. He says that it "
             f"is sorcery, and wants it burned. {A} says that the boy has slept since she hung it, and she will not "
             f"take it off.\n\n"
             f"The court must decide what becomes of the amulet."),
        ],
        answers=[
            dict(line="“It bears the Name. It goes to the genizah, not the fire.”",
                 flavor="The amulet is wrapped in cloth and buried with the worn-out books.",
                 # scribal: what is done with a writing that bears the Name
                 skill="learning", way="law", topic="scribal", plus=["zealous", "just"], minus=["compassionate"],
                 flow=dict(
                     outcome=f"The amulet was wrapped in a clean cloth and buried with the worn-out books. {A} carried [kbd_son.GetFirstName] home asleep.",
                     agrees=["There are names of angels on it that nobody here can read, and it is hanging on a sick child. I say bury it.",
                             "I should be afraid to burn it, with the Name in there. Put it in the ground, and gently."],
                     objects=["We talk about where the writing should go, and the boy has had a fever for nine days. What is to be done for the boy?",
                              "She gave a week’s bread for that thing. She will go out and buy another, and this time she will hide it."],
                     won="Take it while he is asleep, then, and let his mother do it with her own hands.",
                     held="He is still burning up, and I have heard nothing yet that will help him.",
                     soured="His mother has been listening to you all this while. You never once asked her how he slept.",
                     arrange=dict(skill="diplomacy", price="name", label="Sit up with the boy tonight.",
                                  tip="You sit the night with the child yourself, so that his mother can sleep",
                                  yes="I said that I would sit up with the boy myself. JUDGE took the second half of the night.",
                                  no="I said that I would sit up with the boy myself. JUDGE thanked me for it, and asked what we were going to do for the fever."),
                     party=dict(who="a", winner="b",
                                accept=f"{A} asked if she might keep the cord it had hung on, and we saw no harm in it.",
                                peace=f"The next evening {B} came by with honey for the boy’s throat, and stayed until he had swallowed it.",
                                more="She gave us the traveling scribe’s name, and the road he had taken.",
                                grief=f"{A} sits up at the boy’s bed all night now, and tells the neighbors why.",
                                effect="kehillah_din_cost_opinion_effect = { WHO = scope:kbd_litigant_a }")),
                 outcome=f"The amulet bears the Name, so it is not burned. It is wrapped in cloth and buried in the genizah with the worn-out books, and {A} takes [kbd_son.GetFirstName] home without it.",
                 gain=["kehillah_din_gain_piety_effect = { SIZE = minor }",
                       "kehillah_din_gain_opinion_effect = { WHO = scope:kbd_litigant_b }"],
                 cost=["kehillah_din_cost_opinion_effect = { WHO = scope:kbd_litigant_a }"]),
            dict(line="“If it helps him, it is no sorcery. Let him wear it.”",
                 flavor="The amulet stays at the boy’s neck.",
                 skill="diplomacy", way="law", topic="sorcery", plus=["compassionate", "trusting"], minus=["zealous"],
                 flow=dict(
                     outcome="[kbd_son.GetFirstName] went home with the amulet still round his neck, and his mother’s hand over it.",
                     agrees=["He sleeps. I have had four children, and I would have paid more than a week’s bread for that.",
                             "Nobody is praying to the thing. It is hanging on a string."],
                     objects=["I can read most of it. It is the rest that I would not have in the house with a child.",
                              "If he dies with that thing round his neck, they will say that it was the court that hung it there."],
                     won="Let him wear it. But shut the case, and nobody opens it again.",
                     held="There are names in there that I would not read aloud in this room.",
                     soured="You wanted to be kind to her. I was trying to tell you that I am frightened of it.",
                     arrange=dict(skill="stewardship", price="purse", label="Send a copy to be read.",
                                  tip="You pay for a copy of the writing to go to scholars who may know it",
                                  yes="I paid to have the writing copied and sent to people who know such names. Until they answered, JUDGE was content to leave the boy alone.",
                                  no="I paid to have the writing copied and sent to people who know such names. JUDGE would not let the copy stay in the room overnight."),
                     party=dict(who="b", winner="a",
                                accept=f"{B} told the mother how to keep the damp out of the case.",
                                peace=f"{A} had {B} look over the scroll on her doorpost, and paid him for it.",
                                more=f"{B} sat down and wrote her a psalm, and she let him put it in beside the other.",
                                grief=f"{B} leaves the synagogue by the other door when the boy comes in.",
                                effect="kehillah_din_cost_opinion_effect = { WHO = scope:kbd_litigant_b }")),
                 outcome=f"The court rules that what helps the boy is no sorcery. The amulet stays at [kbd_son.GetFirstName]’s neck, and {B} leaves the court angry.",
                 gain=["kehillah_din_gain_opinion_effect = { WHO = scope:kbd_litigant_a }"],
                 cost=["kehillah_din_cost_opinion_effect = { WHO = scope:kbd_litigant_b }",
                       "kehillah_din_cost_piety_effect = { SIZE = minor }"]),
            dict(line="“The physician sees him first. The amulet waits in the chest.”",
                 flavor="The physician is sent for, and the amulet is locked away.",
                 # damages: the leave given to physicians comes from the law of injuries (Bava Kamma 85a)
                 # way: a physician, and the chest locked meanwhile; against its passage, which only allows him to heal
                 skill="stewardship", way="arrangement", topic="damages", plus=["patient", "temperate"], minus=["impatient"],
                 flow=dict(
                     outcome=f"The amulet was locked in the chest, and the physician came before noon. He looked at the boy’s tongue, with {A} on one side of the bed and {B} on the other.",
                     agrees=["At last, someone who can take a pulse.",
                             "Yes. I do not know what is in that case, and neither does she. Let somebody look at the boy."],
                     objects=["He will bleed him. He bleeds everyone, and this one has had nine days without a proper meal.",
                              "Suppose that he cannot help. Do we hand the thing back to her then, with our blessing?"],
                     won="Let him come. I will be in the room, and there will be no bleeding.",
                     held="I buried a nephew after that man had finished with him.",
                     soured="You have more trust in that man than I have. You were not there when my nephew died.",
                     arrange=dict(skill="diplomacy", price="name", label="Bring the physician myself.",
                                  tip="You go to the physician’s house yourself and ask him to put this patient first",
                                  yes="I went to the physician’s house and walked back with him. JUDGE had three questions for him on the stairs, and liked the answers.",
                                  no="I went to the physician’s house and walked back with him. JUDGE asked him on the stairs how many such fevers he had cured, and he would not say."),
                     party=dict(who="keeper", winner="a",
                                accept="KEEPER paid him at the door, and did not count it in front of the mother.",
                                peace=f"By evening {A} had let {B} hold the cup.",
                                more="KEEPER sent a hen over afterwards, for broth, and asked twice how the boy did.",
                                grief="KEEPER says that at this rate the chest will be paying for everyone’s cough.",
                                effect="kehillah_din_cost_opinion_small_effect = { WHO = scope:kbd_flow_keeper }")),
                 outcome=f"The court sends for the physician, and locks the amulet in the chest until [kbd_son.GetFirstName] has been seen. {A} and {B} both wait.",
                 gain=["kehillah_din_gain_pillar_effect = { PILLAR = stability SIZE = minor }"],
                 cost=["kehillah_din_cost_gold_effect = { SIZE = minor }"]),
        ],
    ),
    # 7. Cast: the captive (kbd_captive, a young man) is a real prisoner of this community held by another
    # ruler, or else made for the case; Reuven (A) is his kin where one can stand before the court.
    dict(
        n=7, file="events/kehillah_bet_din_events.txt", base="006",
        title="A Captive’s Ransom",
        cast=["kehillah_bet_din_pick_litigants_effect = yes",
              hidden("kehillah_din_case7_cast_effect = yes")],
        extras=["captive"],
        desc=("[kbd_captive.GetFirstName], a young man of the community, has been taken captive. The captors ask "
              "four times the usual [kehillah_ransom|E]. Their agent waits outside the court, and they sail tonight. "
              f"{A} speaks for his family, who have already sold their house. {B} speaks for householders whose own "
              "sons travel the same road: if the town pays four times over, it will be asked again.\n\n"
              "The court must decide what the community will offer."),
        answers=[
            dict(line="“A life is a life. Pay it.”",
                 flavor="The chest pays half, which is twice the usual price. Every household is taxed for the other half. The agent is handed the full price.",
                 # way: sets the usual limit aside for a life
                 skill="diplomacy", way="reading", topic="captives", plus=["compassionate", "generous"], minus=["greedy"],
                 flow=dict(
                     outcome="We paid what they asked. It went down to the agent’s boat in two flour sacks, and every household had given toward it.",
                     agrees=["Pay. I have seen what comes home when people bargain too long.",
                             "I have two sons on that road. If it were one of them, I would want you to be fools."],
                     objects=["Four times over. They will be telling it in every harbor before the week is out.",
                              "That chest was for the winter. I would like to hear who goes without before we empty it."],
                     won="Pay it, then. And God help the next boy they catch.",
                     held="And the one after him will cost eight, and some other mother will be told that the chest is empty. I cannot.",
                     soured="Whose silver was that you were so free with? Half of it is the widows’.",
                     arrange=dict(skill="stewardship", price="purse", label="Sell my own silver.",
                                  tip="You sell your own silver, so that the tax falls lighter on the poorer houses",
                                  yes="I put my own silver on the table beside the chest’s. JUDGE moved it into the pile, and that was the vote.",
                                  no="I put my own silver on the table beside the chest’s. JUDGE pushed it back to me, and said that the price was the trouble, whoever paid it."),
                     party=dict(who="b", winner="a",
                                accept=f"{B} was the first to pay the tax, and asked how old [kbd_captive.GetFirstName] was.",
                                peace=f"{A} came to {B}’s house to say what the money had meant, and was made to sit down and eat.",
                                more=f"{B} went round to the houses that had not paid, so that we did not have to.",
                                grief=f"{B} says that the next boat is already on its way.",
                                effect="kehillah_din_cost_opinion_small_effect = { WHO = scope:kbd_litigant_b }")),
                 outcome="The court pays what the captors ask: half from the chest, and half from a tax on every household. The agent is handed the full price for [kbd_captive.GetFirstName].",
                 gain=["kehillah_din_case7_captive_effect = { ODDS = high HOME = 85 LOST = 15 }"],
                 cost=["kehillah_din_cost_gold_effect = { SIZE = medium }",
                       "kehillah_din_cost_earnings_effect = { SIZE = minor }"]),
            dict(line="“The usual price, and no more.”",
                 flavor="A messenger goes out to bargain with the agent while the court waits.",
                 # way: the plain limit on what the chest may pay
                 skill="learning", way="law", topic="captives", plus=["stubborn", "callous"], minus=["compassionate"],
                 flow=dict(
                     outcome="The messenger went down to the agent with the usual price, and we sat and listened for his step on the stairs.",
                     agrees=["The price is the price. If we had held to it ten years ago, they would be asking less now.",
                             "I hate it. But there will be another one, and I have to think of him too."],
                     objects=["They have already sold their house. What did they sell it for, if we give what we would have given anyway?",
                              "You are haggling, and the boat has its sails half up."],
                     won="Send someone who can bargain, and let me pick him.",
                     held="Go down and look at that agent. He does not come back for a second talk.",
                     soured="I can tell that you have never had to ask for anything.",
                     arrange=dict(skill="diplomacy", price="name", label="Bargain with him myself.",
                                  tip="You go down to the agent yourself, as head of the court, and speak for the captive",
                                  yes="I went down to speak to the agent myself. JUDGE came along to keep count, and signed when we were back upstairs.",
                                  no="I went down to speak to the agent myself. “Now he knows how badly we want him,” said JUDGE, when I came back up."),
                     party=dict(who="a", winner="b",
                                accept=f"{A} waited it out with us, and held the lamp for the reckoning.",
                                peace=f"The others had gone home, but {B} stayed and waited with {A}.",
                                more=f"{A} wrote down for us what the road is like there, and where the raiders had lain.",
                                grief=f"{A} would not wait in the same room with us.",
                                effect="kehillah_din_cost_opinion_small_effect = { WHO = scope:kbd_litigant_a }")),
                 outcome=f"The court offers the usual price and no more. A messenger goes out to bargain with the agent, and {A} waits with the court for the answer.",
                 gain=["kehillah_din_gain_gold_effect = { SIZE = minor }"],
                 cost=["kehillah_din_case7_captive_effect = { ODDS = low HOME = 35 LOST = 65 }"]),
            dict(line="“The chest gives the usual price. Kin and friends may add to it.”",
                 flavor="A bowl is passed around the court, and the agent is offered whatever is in it.",
                 # charity: what the chest may give, and a collection for the rest
                 # way: a collection
                 skill="stewardship", way="arrangement", topic="charity", plus=["gregarious", "humble"], minus=["shy"],
                 flow=dict(
                     outcome="The chest put in the usual price, and the bowl went round for the rest. It came back with silver in it, and somebody’s belt buckle.",
                     agrees=["Pass it. People give more when they can hear the one beside them giving.",
                             "I will put in first. It is not much, but it is what I have here."],
                     objects=["A bowl. That is his life going from hand to hand, and some of them will pass it on quickly.",
                              f"And when it comes back half empty, who tells {A}? In front of everybody?"],
                     won="All right, but it goes round twice.",
                     held="I would be ashamed to tell his mother that we sent round a bowl. That is all I have to say.",
                     soured="So we want him ransomed, as long as no one can blame us for the price.",
                     arrange=dict(skill="diplomacy", price="name", label="Carry the bowl myself.",
                                  tip="You carry the bowl from bench to bench yourself, and stop in front of each",
                                  yes="I carried the bowl round myself, and stopped in front of each. JUDGE watched me stand before the wine merchant until he had found his purse, and was satisfied.",
                                  no="I carried the bowl round myself, and stopped in front of each. “They gave because you were looking at them,” JUDGE told me. “You cannot ransom a man on that.”"),
                     party=dict(who="a", winner="b",
                                accept=f"{A} went along the benches afterwards and thanked them one at a time.",
                                peace=f"{B} had put in as much as any two others, and {A} had seen it.",
                                more=f"{A} has offered to carry the bowl for anyone who needs it after this.",
                                grief=f"{A} remembers what every house put in that night, and which of them looked away.",
                                effect="kehillah_din_cost_opinion_small_effect = { WHO = scope:kbd_litigant_a }")),
                 outcome="The chest gives the usual price, and a bowl is passed around the court for the rest. The agent is offered whatever is in it.",
                 gain=["kehillah_din_case7_captive_effect = { ODDS = fair HOME = 55 LOST = 45 }"],
                 cost=["kehillah_din_cost_earnings_effect = { SIZE = minor }"]),
        ],
        ordinance=dict(pos=2, key="ransom_limit"),
    ),
    # 13. Cast: the generic two parties, of different households; the beadle is the Shammash (kbd_beadle) when
    # there is one, else unnamed.
    dict(
        n=13, file="events/kehillah_bet_din_expansion_events.txt", base="013",
        title="The Marked Purse",
        cast=["if = { limit = { kehillah_din_casta_parties_share_house_trigger = yes } "
              "kehillah_din_cast_match_or_create_effect = { ROLE = b OTHER = a TRIGGER = kehillah_din_casta_not_house_of_a_trigger FEMALE = 50 } }",
              "kehillah_din_casta_extra_post_holder_effect = { NAME = beadle POSITION = kehillah_office_shammash_position }"],
        extras=["beadle"],
        desc=[
            ("exists = scope:kbd_beadle",
             f"[kbd_beadle.GetFirstName], the beadle, found a purse in the snow by the synagogue door, and cried it "
             f"on three Sabbaths, holding it up so that everyone could see it. Now {A} and {B} both claim it. {A} says "
             f"that it is tied with three knots of red thread, and it is. {B} says that it holds eleven silver pennies "
             f"and one clipped one, and it does. Everyone saw the knots. Nobody but [kbd_beadle.GetFirstName] has "
             f"seen inside.\n\n"
             f"The court must decide whose purse it is."),
            (None,
             f"The beadle found a purse in the snow by the synagogue door, and cried it on three Sabbaths, holding it "
             f"up so that everyone could see it. Now {A} and {B} both claim it. {A} says that it is tied with three "
             f"knots of red thread, and it is. {B} says that it holds eleven silver pennies and one clipped one, and "
             f"it does. Everyone saw the knots. Nobody but the beadle has seen inside.\n\n"
             f"The court must decide whose purse it is."),
        ],
        answers=[
            dict(line="“Each swears that it is theirs, and they share it.”",
                 flavor="Both swear before the Ark, and the coins are counted out in two piles.",
                 # oaths: each swears before they divide it (Bava Metzia 2a)
                 # way: applies the oath over a shared cloak to a purse that nobody holds
                 skill="diplomacy", way="reading", topic="oaths", plus=["trusting", "forgiving"], minus=["paranoid"],
                 flow=dict(
                     outcome=f"They swore before the Ark, one after the other, and the beadle counted the coins into two piles. The clipped one went to {A}.",
                     agrees=["Let them both swear. I want to watch the second one do it.",
                             "Neither can prove it, and neither will give way. Let them share, and let us all go home before the snow starts again."],
                     objects=["One of those two is lying, and you mean to bring the liar up to the Ark and hand over the scroll.",
                              "All of us could see that thread. It seems a great deal to give a person, half of a purse, for having looked at it."],
                     won="I am to read them the oath, slowly, and they can stop me whenever they like.",
                     held="I am not going to stand there and listen to a false oath for six pennies.",
                     soured="You know as well as I do that one of them was lying, and you held the scroll out all the same.",
                     arrange=dict(skill="diplomacy", price="name", label="Warn each of them alone.",
                                  tip="You take each of them aside before the oath, and tell them what it is to swear",
                                  yes="I took each of them aside first, and told them what they were about to do. JUDGE saw that neither had turned back, and let it go forward.",
                                  no="I took each of them aside first, and told them what they were about to do. JUDGE had been watching their faces, and said that one of them ought to have been more afraid."),
                     party=dict(who="b", winner="a",
                                accept=f"{B} took the six coins without counting them.",
                                peace=f"There was only the one purse to carry them in, and {A} told {B} to have it.",
                                more=f"On the way out {B} put all six in the poor box.",
                                grief=f"{B} still asks people how anyone could have guessed about the clipped one.",
                                effect="kehillah_din_cost_opinion_small_effect = { WHO = scope:kbd_litigant_b }")),
                 outcome=f"{A} and {B} each swear before the Ark that the purse is theirs, and the coins are counted out in two piles. One of them has sworn falsely.",
                 gain=["kehillah_din_gain_pillar_effect = { PILLAR = stability SIZE = minor }",
                       "kehillah_din_case13_share_effect = yes"],
                 cost=["kehillah_din_cost_piety_effect = { SIZE = minor }"]),
            dict(line=f"“Only the owner could know what was inside. It is {B}’s.”",
                 flavor=f"{B} takes the purse.",
                 skill="learning", way="law", topic="property", plus=["just", "paranoid"], minus=["trusting"],
                 flow=dict(
                     outcome=f"The beadle put the purse into {B}’s hands, knots and all.",
                     agrees=["Red thread I could see from the back row. The clipped penny I could not.",
                             "Whoever filled it knew what was in it. What else is there to ask?"],
                     objects=["Three weeks that purse lay at the beadle’s house. Do you suppose that nobody there ever talked?",
                              "I could not tell you this minute what is in my own purse. Could you?"],
                     won=f"I asked the beadle just now, and I believe him. Give it to {B}.",
                     held="Three weeks is a long time to keep quiet about a clipped penny.",
                     soured="I have nothing against the beadle. You made it sound as if I had.",
                     arrange=dict(skill="stewardship", price="purse", label="Match it from my own purse.",
                                  tip="You give the one who loses the same sum yourself, in case the court is wrong",
                                  yes=f"I said that I would give {A} the same twelve myself, in case we were wrong. JUDGE had been sorry for {A}, and this settled it.",
                                  no=f"I said that I would give {A} the same twelve myself, in case we were wrong. JUDGE said that it was kindly meant, and that people would think we had our doubts."),
                     party=dict(who="a", winner="b",
                                accept=f"{A} said that there must be two purses with red thread in the world, and went home to look again.",
                                peace=f"{B} gave {A} the clipped penny, and they both laughed at it.",
                                more=f"A week later {A} came back to tell us that the other purse had turned up, behind the flour bin.",
                                grief=f"{A} ties everything with three red knots now, and makes sure that we see it.",
                                effect="kehillah_din_cost_opinion_effect = { WHO = scope:kbd_litigant_a }")),
                 outcome=f"Only the owner could know what was inside, so the court gives the purse to {B}. {A} leaves with nothing.",
                 gain=["kehillah_din_gain_prestige_effect = { SIZE = minor }",
                       "kehillah_din_gain_opinion_effect = { WHO = scope:kbd_litigant_b }",
                       "kehillah_din_case13_purse_effect = yes"],
                 cost=["kehillah_din_cost_opinion_effect = { WHO = scope:kbd_litigant_a }"]),
            dict(line="“Neither has proven it. Let it wait for Elijah.”",
                 flavor="The purse is sealed and put in the chest, and stays there.",
                 skill="stewardship", way="law", topic="property", plus=["patient", "stubborn"], minus=["impatient"],
                 flow=dict(
                     outcome="We sealed the purse with wax and put it at the bottom of the chest, under the deeds, where it still is.",
                     agrees=["I do not know whose it is. I am too old to pretend that I do.",
                             "Let it wait. I would sooner keep it safe than hand it to the wrong one."],
                     objects=["One of these two has lost twelve coins, and it may have been the rent. And we are to put them in the chest and wait?",
                              "I cannot like it, because the one who lied loses nothing by it."],
                     won="Seal it, then. With my ring as well as yours.",
                     held="One of them counted those pennies into that purse. I want to know which.",
                     soured="They came here for an answer. We had the whole morning, and we are sending them away without one.",
                     arrange=dict(skill="stewardship", price="chest", label="Lend against the purse.",
                                  tip="The chest lends each of them a little against the purse, until one can prove it",
                                  yes="I had the chest lend them six pennies each against it, until one of them could bring proof. JUDGE drew up the two notes.",
                                  no="I had the chest lend them six pennies each against it, until one of them could bring proof. JUDGE would not lend to the one who had lied, and we could not say which that was."),
                     party=dict(who="b", winner="a",
                                accept=f"{B} watched the wax go on, and said that at least the other one had not got it.",
                                peace=f"{A} and {B} walked home the same way, since neither had anything to carry.",
                                more=f"{B} brought a better lock for the chest, and fitted it.",
                                grief=f"{B} comes on the first of every month to see that the seal is whole.",
                                effect="kehillah_din_cost_opinion_effect = { WHO = scope:kbd_litigant_b }")),
                 outcome=f"Neither {A} nor {B} has proven the purse theirs. It is sealed and put in the chest until Elijah comes.",
                 gain=["kehillah_din_gain_earnings_effect = { SIZE = minor }"],
                 cost=["kehillah_din_cost_opinion_effect = { WHO = scope:kbd_litigant_a }",
                       "kehillah_din_cost_opinion_effect = { WHO = scope:kbd_litigant_b }"]),
        ],
    ),
    # 33. Cast: Reuven (A) runs the community's tannery (drawn only where a tanner can stand before the court);
    # Shimon (B) is of another household. The doc's dyers', parchment and soap versions are not built: a case
    # has one title and one line per answer.
    dict(
        n=33, file="events/kehillah_bet_din_tanner_courtyard_events.txt", base="033",
        title="The Tanner and the Courtyard",
        draw=["kehillah_din_casta_has_tanner_trigger = yes"],
        cast=["kehillah_din_cast_post_effect = { ROLE = a OTHER = b POSITION = kehillah_business_tanners_position }",
              "if = { limit = { kehillah_din_casta_parties_share_house_trigger = yes } "
              "kehillah_din_cast_match_or_create_effect = { ROLE = b OTHER = a TRIGGER = kehillah_din_casta_not_house_of_a_trigger FEMALE = 50 } }"],
        desc=(f"{A} runs the tannery beside a shared courtyard, and the water in it runs brown. {B} speaks for the "
              f"neighbors, whose children are often sick. The tannery was here before most of them. {A}’s household "
              f"lives by it, and the whole quarter shares in what it earns.\n\n"
              f"The court must decide whether the tannery may stay."),
        answers=[
            dict(line="“It was here first. It stays.”",
                 flavor="The neighbors may move if they wish. None do, and before the year is out there is sickness in their families.",
                 # way: reads being there first as a right, against the plain distance
                 skill="stewardship", way="reading", topic="neighbours", plus=["greedy", "callous"], minus=["compassionate"],
                 flow=dict(
                     outcome="By evening they were stirring the vats again. The neighbors went home round the edge of the yard, where it is drier.",
                     agrees=[f"They knew what it was when they took the houses. {A}’s people have nowhere else to go.",
                             "Half the shoes in this room came out of those vats."],
                     objects=["Go and fill a cup from that water, and put it on the table here while we vote.",
                              "My sister lives on that yard. She has boiled every drop since the autumn, and the little one still cannot keep his food down."],
                     won="It stays. But I want those children’s mothers told to draw from the other well, and told why.",
                     held="I have smelled that water. I cannot vote for it.",
                     soured="My children drink from another well, and so do yours. I would have liked to hear you say so.",
                     arrange=dict(skill="stewardship", price="chest", label="Dig them a gutter.",
                                  tip="The chest pays for a stone gutter to carry the vats’ water out of the yard",
                                  yes="I had the chest pay for a stone gutter, to take the vat water out to the ditch. JUDGE walked the line of it, heel to toe, and found it long enough.",
                                  no="I had the chest pay for a stone gutter, to take the vat water out to the ditch. JUDGE had seen that yard after rain, and did not think much of gutters."),
                     party=dict(who="b", winner="a",
                                accept=f"{B} told the neighbors at the gate, so that they heard it without shouting.",
                                peace=f"{A} has the vats emptied at night now, when {B}’s people are in bed.",
                                more=f"{B} got the neighbors to sweep the whole yard, up to the tannery wall.",
                                grief=f"Every Friday there is a cup of brown water on my doorstep. It can only be {B}.",
                                effect="kehillah_din_cost_opinion_effect = { WHO = scope:kbd_litigant_b }")),
                 outcome=f"The court rules that the tannery was here first, and it stays. {B} and the neighbors may move if they wish.",
                 gain=["kehillah_din_gain_earnings_effect = { SIZE = minor }"],
                 cost=["kehillah_din_case33_illness_effect = yes",
                       "kehillah_din_cost_opinion_effect = { WHO = scope:kbd_litigant_b }"]),
            dict(line="“A tannery belongs outside the town.”",
                 flavor=f"It must close, and {A}’s household needs other work.",
                 # way: the plain distance of a tannery from the town
                 skill="learning", way="law", topic="neighbours", plus=["just", "compassionate"], minus=["greedy"],
                 flow=dict(
                     outcome="When the last hides were finished, the vats went out past the wall on two carts. After a week the yard smelled of nothing at all.",
                     agrees=["There is a reason that the old towns kept them outside. Ask anyone who has slept beside one.",
                             "It earned well, and we shall feel that. Close it all the same."],
                     objects=[f"{A}’s household has eaten from those vats since before the yard had neighbors. What do they do on Monday?",
                              "Everyone in the quarter lives a little off that leather. My brother cuts soles. I do not know what he will do."],
                     won="Then let the hides that are in the vats now be finished first, so that they have something to sell this winter.",
                     held=f"And on Monday {A} gets up and goes where?",
                     soured="You spoke as if it were only a smell. There is a whole house living on it.",
                     arrange=dict(skill="diplomacy", price="name", label="Find the tanner’s people work.",
                                  tip="You ask the masters of other trades, in your own name, to take on the tanner’s people",
                                  yes=f"I went to the glovers and the saddler, and asked them to take on {A}’s people. JUDGE heard that two had said yes, and gave way.",
                                  no=f"I went to the glovers and the saddler, and asked them to take on {A}’s people. JUDGE had their answer before I did, and it was no."),
                     party=dict(who="a", winner="b",
                                accept=f"{A} took the scraping knives off their hooks before anyone else could touch them.",
                                peace=f"One of the carts was {B}’s, and {B} helped to load it.",
                                more=f"{A} showed the well-digger where the old stream had run, so that the yard might have clean water again.",
                                grief=f"{A} goes and sits in the yard some mornings, on the edge of where the big vat was.",
                                effect="kehillah_din_cost_opinion_small_effect = { WHO = scope:kbd_litigant_a }")),
                 outcome=f"The court sends the tannery outside the town. It closes here, and {A} goes home to a household that needs other work.",
                 gain=["kehillah_din_gain_pillar_effect = { PILLAR = stability SIZE = minor }",
                       "kehillah_din_gain_opinion_effect = { WHO = scope:kbd_litigant_b }"],
                 cost=["kehillah_din_cost_earnings_effect = { SIZE = minor }",
                       "kehillah_din_case33_close_effect = yes",
                       "kehillah_din_cost_household_effect = { WHO = scope:kbd_litigant_a }"]),
            dict(line="“Whoever fouls the water pays for clean.”",
                 flavor=f"The tannery stays, and {A} must pay for water to be carried in.",
                 # damages: he pays for the harm he does (Bava Batra 25b)
                 # way: a payment for clean water
                 skill="diplomacy", way="arrangement", topic="damages", plus=["patient", "diligent"], minus=["lazy"],
                 flow=dict(
                     outcome=f"A boy with a yoke and two buckets now crosses the yard from morning until noon, and {A} pays him by the trip.",
                     agrees=["That seems right to me. We make our children clean up what they spill.",
                             "The smell I can put up with, if nobody has to drink it."],
                     objects=["For how many weeks? One missed payment, and the children are back at the old bucket.",
                              f"Carried water, for a yard that size? {A} will be shut by summer, and you will have closed it without saying so."],
                     won="I will agree if it is paid a month ahead, and into our hands.",
                     held="I know how such payments go. The first month is always on time.",
                     soured="One of them has a sick child, and you talked about buckets.",
                     arrange=dict(skill="stewardship", price="purse", label="Pay for the first month.",
                                  tip="You pay the water carrier yourself until the tannery’s next hides are sold",
                                  yes="I paid the water carrier for the first month myself. JUDGE tasted the first bucket, and held out the cup for more.",
                                  no=f"I paid the water carrier for the first month myself. JUDGE pointed out that {A} had not offered."),
                     party=dict(who="a", winner="b",
                                accept=f"{A} filled a jug from the first bucket for the tannery’s own table.",
                                peace=f"{B} showed the boy a shorter way, through {A}’s gate, and {A} leaves it open for him.",
                                more=f"{A} has begun sinking a proper well on the far side, and says that it comes cheaper.",
                                grief=f"{A} counts the buckets from the window, and sends back any that are not full.",
                                effect="kehillah_din_cost_opinion_effect = { WHO = scope:kbd_litigant_a }")),
                 outcome=f"The tannery stays. Every day {A} pays for clean water to be carried into the courtyard for {B} and the neighbors.",
                 gain=["kehillah_din_gain_pillar_effect = { PILLAR = stability SIZE = minor }"],
                 cost=["kehillah_din_cost_household_effect = { WHO = scope:kbd_litigant_a }",
                       "kehillah_din_cost_opinion_effect = { WHO = scope:kbd_litigant_a }"]),
        ],
    ),
    # 44. Cast: the old reader (kbd_reader, a man) is the Chazzan or Study-house Tutor of 60 or more, or a new
    # man of seventy; the rabbi (kbd_rabbi) is the Dayyan when he is not on the bench, else unnamed; Reuven (A)
    # the Darshan and Shimon (B) the Gabbai of the Synagogue or the Shammash, where there are such.
    dict(
        n=44, file="events/kehillah_bet_din_reader_accent_events.txt", base="044",
        title="The Reader’s Disputed Accent",
        cast=[hidden("kehillah_din_case44_cast_effect = yes")],
        extras=["reader", "rabbi"],
        desc=[
            ("exists = scope:kbd_rabbi",
             f"[kbd_rabbi.GetFirstName], the community’s Dayyan, says that the Torah is being read here with the "
             f"wrong vowels, and wants the reader replaced. {A} speaks for the rabbi. {B} speaks for the reader, "
             f"[kbd_reader.GetFirstName], who has taught every child in the room and reads as his own teacher did. "
             f"The reader offers to learn. He is [kbd_reader.GetAge], and he cannot do it.\n\n"
             f"The court must decide how the Torah is read."),
            (None,
             f"A rabbi says that the Torah is being read here with the wrong vowels, and wants the reader replaced. "
             f"{A} speaks for the rabbi. {B} speaks for the reader, [kbd_reader.GetFirstName], who has taught every "
             f"child in the room and reads as his own teacher did. The reader offers to learn. He is "
             f"[kbd_reader.GetAge], and he cannot do it.\n\n"
             f"The court must decide how the Torah is read."),
        ],
        answers=[
            dict(line="“Read it correctly, with a new reader.”",
                 flavor="The old reader is dismissed, and a younger man takes his post. He still comes, and sits at the back.",
                 # way: the plain rule: whoever confuses the letters does not lead
                 skill="learning", way="law", topic="prayer", plus=["zealous", "callous"], minus=["compassionate"],
                 flow=dict(
                     outcome="The new reader had a clear voice and made no mistakes. [kbd_reader.GetFirstName] came, as he always has, and sat at the back.",
                     agrees=["I love the old man. But he swallows half the letters, and I have been filling them in from memory for years.",
                             "It is the Torah. We ought to get the words right."],
                     objects=["He taught half of this bench its letters. How do you think you sound to that rabbi?",
                              "He is an old man. I would wait, and let him finish."],
                     won="I will be the one to tell him. He should hear it from a pupil.",
                     held="I still say the alphabet in his voice. I will not vote him out of it.",
                     soured="You were correcting his vowels while he sat there. He heard you.",
                     arrange=dict(skill="diplomacy", price="name", label="Ask him to train the new man.",
                                  tip="You go to the old reader and ask him to teach the man who will take his place",
                                  yes="I went to [kbd_reader.GetFirstName] and asked him to teach the new man the tunes. He began that same hour, and JUDGE had nothing left to say.",
                                  no="I went to [kbd_reader.GetFirstName] and asked him to teach the new man the tunes. He said yes. JUDGE told me that it was the cruelest thing I had done yet."),
                     party=dict(who="b", winner="a",
                                accept=f"{B} sat down beside him.",
                                peace=f"{A} brought the old man his book, open at the place, and {B} made room for them both.",
                                more=f"{B} has the new reader to supper, and has told the children to stop imitating him.",
                                grief=f"{B} reads along half a word behind, in the old way, and not quietly.",
                                effect="kehillah_din_cost_opinion_small_effect = { WHO = scope:kbd_litigant_b }")),
                 outcome=f"The court rules for the rabbi, as {A} asked. [kbd_reader.GetFirstName] is dismissed, and a younger man reads in his place. The old man still comes, and sits at the back.",
                 gain=["kehillah_din_gain_prestige_effect = { SIZE = minor }",
                       "kehillah_din_gain_opinion_effect = { WHO = scope:kbd_rabbi }",
                       "kehillah_din_gain_opinion_effect = { WHO = scope:kbd_litigant_a }"],
                 cost=["kehillah_din_case44_replace_reader_effect = yes"]),
            dict(line="“He reads as we have always read.”",
                 flavor="The rabbi stays, and winces every Sabbath.",
                 # way: departs from it for an old man
                 skill="diplomacy", way="reading", topic="prayer", plus=["compassionate", "content"], minus=["zealous"],
                 flow=dict(
                     outcome="[kbd_reader.GetFirstName] read that Sabbath as he has always read, and at the third verse the rabbi was heard to cough.",
                     agrees=["God has been listening to him for fifty years, and has not complained to me.",
                             "I learned my letters from that man’s finger on the page, and I am not going to be the one to send him down."],
                     objects=["There are forty children in this town, and every one of them will say it wrong until the day they die.",
                              "We could at least be honest, and say that we are doing it for his sake."],
                     won="Let him read. But when my grandson asks me which way is right, I shall tell him.",
                     held="I love him too. That is no reason to teach forty children wrong.",
                     soured="If I say one word against him, I am a monster. You saw to that.",
                     arrange=dict(skill="stewardship", price="purse", label="Stand at his elbow.",
                                  tip="You buy a copy with every vowel marked, and stand beside him to prompt him",
                                  yes="I bought a copy with the vowels marked, and stood at his elbow. JUDGE counted the mistakes, and found that there were fewer.",
                                  no="I bought a copy with the vowels marked, and stood at his elbow. JUDGE asked whether I had noticed that he never looked at it. He had it all by heart before I was born."),
                     party=dict(who="a", winner="b",
                                accept=f"{A} stayed until the end, and helped him down the steps.",
                                peace=f"{A} and {B} have taken to arguing about the vowels at {B}’s table, over supper.",
                                more=f"{A} went to the rabbi and talked him out of writing to the next town about us.",
                                grief=f"{A} stands in the doorway during the reading, and comes in when it is over.",
                                effect="kehillah_din_cost_opinion_effect = { WHO = scope:kbd_litigant_a }")),
                 outcome=f"The court rules for [kbd_reader.GetFirstName], as {B} asked. He reads as the community always has, and the rabbi winces every Sabbath.",
                 gain=["kehillah_din_case44_reader_grateful_effect = yes",
                       "kehillah_din_gain_pillar_effect = { PILLAR = stability SIZE = minor }"],
                 cost=["kehillah_din_cost_opinion_effect = { WHO = scope:kbd_rabbi }",
                       "kehillah_din_cost_opinion_effect = { WHO = scope:kbd_litigant_a }"]),
            dict(line="“He reads until he dies. The children learn the new way.”",
                 flavor="In time there will be no quarrel. For now, the children correct him.",
                 # schools: what the children are taught
                 # way: a compromise over time
                 skill="stewardship", way="arrangement", topic="schools", plus=["patient", "humble"], minus=["impatient"],
                 flow=dict(
                     outcome="[kbd_reader.GetFirstName] read on the Sabbath. In the front row the children moved their lips along with him, and some of them were saying it the other way.",
                     agrees=["He has a few years. Let him have them, and let the children have the right letters.",
                             "It is untidy. I never minded untidy."],
                     objects=["Children of seven, calling out in front of everyone that their teacher is wrong. You will have arranged that.",
                              "And which way do they read at home, to a father who learned it from the old man?"],
                     won="They learn it in the mornings, then, and hold their tongues on the Sabbath.",
                     held="I have seen what a row of children can do to an old man.",
                     soured="So nobody tells him, and we wait until he is past hearing it.",
                     arrange=dict(skill="diplomacy", price="name", label="Speak to the children first.",
                                  tip="You go to the schoolroom and tell the children how to sit through an old man’s reading",
                                  yes="I went to the schoolroom and told them what he had done for their fathers. JUDGE heard them promise, and believed them.",
                                  no="I went to the schoolroom and told them what he had done for their fathers. They would keep that promise, JUDGE thought, as far as the first long word."),
                     party=dict(who="a", winner="b",
                                accept=f"{A} drew up the lessons, and began with the easy letters.",
                                peace=f"{B} sits in on {A}’s lessons, at the back, and has been heard joining in.",
                                more=f"{A} visits [kbd_reader.GetFirstName] of an evening, and writes down the old way before it is lost.",
                                grief=f"{A} still says that it was the wrong ruling, and says it to [kbd_reader.GetFirstName] as well.",
                                effect="kehillah_din_cost_opinion_small_effect = { WHO = scope:kbd_litigant_a }")),
                 outcome=f"[kbd_reader.GetFirstName] reads until he dies, and the children learn the new way. For now, they correct him, and the rabbi must wait.",
                 gain=["kehillah_din_gain_prestige_effect = { SIZE = minor }"],
                 cost=["kehillah_din_cost_opinion_small_effect = { WHO = scope:kbd_reader }",
                       "kehillah_din_cost_opinion_small_effect = { WHO = scope:kbd_rabbi }",
                       "kehillah_din_cost_opinion_small_effect = { WHO = scope:kbd_litigant_a }"]),
        ],
    ),
]
