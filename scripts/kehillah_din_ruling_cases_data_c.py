"""The doc's Bet Din cases 47, 66, 69, 74, 100 and 114, as the game runs them (2026-12-22, the ruling rework,
phase 6, with casting). Fields as in kehillah_din_ruling_cases_data.py, plus cast, extras, draw and desc variants.
Casting and consequences not in the toolkit or kehillah_din_outcome_effects.txt are in
common/scripted_effects/kehillah_din_ruling_cases_extra_c_effects.txt and
common/scripted_triggers/kehillah_din_casting_extra_c_triggers.txt.

What the casting guarantees, and so what the text may say:
  47  Reuven: the Gabbai of the Synagogue, else a householder, else new (the text calls him the gabbai only
      when he holds the post). Shimon: the Shammash, else anyone (named so only when he holds it). The
      carter: a real gentile man of the host's faith in the county, else a new one; named.
  66  Reuven: the Vintner, else a merchant, else new (called the vintner only when he holds the post).
      Shimon: of another household.
  69  Reuven: always a new man, a cantor who has just arrived. (The doc's "your Chazzan, if appointed within
      the last year" cannot be read: the game keeps no date of appointment.) Shimon: a merchant, else a new
      man. The other town: a real Kehillah of this faith in the region, named; else the case is not drawn.
  74  Reuven: the Sofer, else a new man who stands for the scribe. Shimon: the Gabbai of the Synagogue (named
      so), else anyone.
  100 Reuven and Shimon: of different households, neither playable (the docket never casts a playable
      character). The lord: the holder of the community's county, else its liege, named; else not drawn.
  114 Reuven: a new man of another culture, the convert. Dinah: an unmarried woman of a household (real or
      new), kept as scope:kbd_bride. Shimon: her brother or uncle, else an elder man of her household, else a
      new man of her household: always her kinsman, and a man.
"""

A = "[kbd_litigant_a.GetFirstName]"
B = "[kbd_litigant_b.GetFirstName]"
A_HE = "[kbd_litigant_a.GetSheHe]"
A_HE_U = "[kbd_litigant_a.GetSheHe|U]"
A_HIM = "[kbd_litigant_a.GetHerHim]"
A_HIS = "[kbd_litigant_a.GetHerHis]"
CARTER = "[kbd_carter.GetFirstName]"
TOWN = "[kbd_othertown.GetDomicile.GetLocation.GetBaronyNameExplicitlyNoTooltip]"
LORD = "[kbd_lord.GetTitledFirstName]"
DINAH = "[kbd_bride.GetFirstName]"

A_GABBAI = "scope:kbd_litigant_a = { has_court_position = kehillah_office_synagogue_gabbai_position }"
B_SHAMMASH = "scope:kbd_litigant_b = { has_court_position = kehillah_office_shammash_position }"
A_VINTNER = "scope:kbd_litigant_a = { has_court_position = kehillah_business_winery_position }"
B_GABBAI = "scope:kbd_litigant_b = { has_court_position = kehillah_office_synagogue_gabbai_position }"
B_BROTHER = "scope:kbd_litigant_b = { is_sibling_of = scope:kbd_bride }"
B_UNCLE = "scope:kbd_litigant_b = { is_uncle_or_aunt_of = scope:kbd_bride }"


def desc47(a_seller, b_says):
    return ("At Passover the community moved into its new synagogue. Last week " + a_seller + " sold the old building "
            "to " + CARTER + ", a gentile carter, who means to stable his horses in it, and the money is already in "
            "the new building’s fund. " + b_says + " that nobody asked the community, and that a house where the "
            "Torah was read cannot hold horses. " + CARTER + " has paid, and holds the key.\n\n"
            "The court must decide whether the sale stands.")


A47_POST = A + ", the gabbai,"
A47_ELSE = A + ", who keeps the synagogue’s accounts,"
B47_POST = B + ", the shammash, says"
B47_ELSE = B + " says"


def desc66(a_who):
    return (a_who + " brought forty jars of wine up the river for the festival. " + B + " watched a gentile porter "
            "at the dock pull the stoppers from some of the jars and smell the wine, and says that wine handled so "
            "is forbidden. " + A + " says that the porter only tested the seals. Nobody marked which jars he "
            "touched. The festival begins in three days, and there is no other wine in town.\n\n"
            "The court must decide whether the wine may be drunk.")


def desc74(b_who):
    return (A + ", the community’s scribe, spent a year writing a new [kehillah_sefer_torah|E], and was paid half in advance. "
            "At its first reading, the reader found the Name of God misspelled in the third column. A wrong letter "
            "anywhere else can be scraped away and written again. The Name may never be erased. " + b_who + ", who "
            "keeps the fund that paid for the scroll, wants the money back. " + A + " offers to write the sheet "
            "again, but asks to be paid for it.\n\n"
            "The court must decide who pays for the spoiled sheet.")


def desc114(kin):
    return (A + " became a Jew two years ago in another town, and has lived here as one ever since. Now he is "
            "betrothed to " + DINAH + ". " + B + ", her " + kin + ", says that " + A + " knew " + DINAH + " before "
            "he converted, and did it only to marry her. A convert must also be received by three judges, and "
            + A + " has no letter to prove that he was.\n\n"
            "The court must decide whether " + A + " may marry as a Jew.")


CASES = [
    dict(
        n=47, file="events/kehillah_bet_din_synagogue_sale_events.txt", base="047",
        title="The Old Synagogue Sold",
        cast=["kehillah_din_cast_post_effect = { ROLE = a OTHER = b POSITION = kehillah_office_synagogue_gabbai_position }",
              "if = { limit = { NOT = { exists = scope:kbd_cast_pick } } kehillah_din_cast_match_or_create_effect = { ROLE = a OTHER = b TRIGGER = kehillah_din_cast_c_householder_trigger FEMALE = 0 } }",
              "kehillah_din_cast_post_effect = { ROLE = b OTHER = a POSITION = kehillah_office_shammash_position }",
              "kehillah_din_case47_cast_carter_effect = yes"],
        extras=["carter"],
        desc=[(A_GABBAI + " " + B_SHAMMASH, desc47(A47_POST, B47_POST)),
              (A_GABBAI, desc47(A47_POST, B47_ELSE)),
              (B_SHAMMASH, desc47(A47_ELSE, B47_POST)),
              (None, desc47(A47_ELSE, B47_ELSE))],
        answers=[
            dict(line="“It was not sold before the town. The sale is void.”",
                 flavor=CARTER + " gets his money back, and the old house stands empty.",
                 # way: the plain rule: it is sold before the town, or not at all
                 skill="learning", way="law", topic="synagogue", plus=["zealous", "just"], minus=["greedy"],
                 flow=dict(
                     outcome=f"{CARTER} had his money back, and we had the key. The old house stands empty, with the lamp hooks still in the ceiling.",
                     agrees=["My father carried stones for that house. I would have liked to be asked.",
                             "It could have been cried on any Sabbath. It was not."],
                     objects=[f"{CARTER} paid what was asked and got the key. What has he done, that we should take it back?",
                              "And what pays for the new roof? That money is already up there, keeping the rain out."],
                     won="Give him his money, then. All of it, today, and in good coin.",
                     held="He shook hands with us. I would not do it to a Jew, and I will not do it to him.",
                     soured="I saw you at the new house last week, admiring the roof.",
                     arrange=dict(skill="stewardship", price="purse", label="Stand good for the roof.",
                                  tip="You find the money that the new building will be short of, from your own purse",
                                  yes="I said that I would stand good for the roof myself. JUDGE had seen the bill for it, and thought better of me.",
                                  no=f"I said that I would stand good for the roof myself. JUDGE did not doubt it. It was our word to {CARTER} that wanted standing good for."),
                     party=dict(who="a", winner="b",
                                accept=f"{A} went to {CARTER}’s yard alone, and gave him the reasons.",
                                peace=f"{A} and {B} swept the old house out together, and locked it.",
                                more=f"{A} stood up on the Sabbath and put it to the town, as it should have been put the first time.",
                                grief=f"{A} sends the accounts over with a boy now, and no message.",
                                effect="kehillah_din_cost_shame_effect = { WHO = scope:kbd_litigant_a }")),
                 outcome="The sale is void, and " + A + " is shamed before the town. " + CARTER + " gets his money back, and the old house stands empty.",
                 gain=["kehillah_din_gain_piety_effect = { SIZE = minor }",
                       "kehillah_din_gain_opinion_effect = { WHO = scope:kbd_litigant_b }"],
                 cost=["kehillah_din_case47_carter_cost_effect = yes",
                       "kehillah_din_cost_shame_effect = { WHO = scope:kbd_litigant_a }"]),
            dict(line="“The sale stands. The money pays for the new synagogue.”",
                 flavor="Next week the horses move in.",
                 skill="stewardship", way="law", topic="synagogue", plus=["greedy", "cynical"], minus=["zealous"],
                 flow=dict(
                     outcome=f"The horses moved in the next week. {CARTER} hung the harness on the lamp hooks.",
                     agrees=["They are stones. The scrolls are up the hill, and so are we.",
                             "He has paid, and the new roof is on. Let it be."],
                     objects=["I learned to read in the corner where he means to put the dung heap.",
                              f"If this stands, {A} can sell the benches from under us and tell us about it on the Sabbath."],
                     won="Somebody goes in first and takes down whatever is left on those walls. I will do it. Then he can have it.",
                     held="I know where the Ark stood. I would see it every time he led a horse out.",
                     soured="I was married in that shed, as you call it.",
                     arrange=dict(skill="diplomacy", price="name", label="Speak to the carter.",
                                  tip="You ask the carter to keep the horses from the end where the Ark stood",
                                  yes=f"I spoke to {CARTER}, and he said that he would keep his hay at the end where the Ark stood, and no horses. JUDGE said that hay was clean.",
                                  no=f"I spoke to {CARTER}, and he said that he would keep his hay at the end where the Ark stood, and no horses. JUDGE wondered what he would do in a wet year."),
                     party=dict(who="b", winner="a",
                                accept=f"{B} asked {CARTER} for the old doorpost, and he pried it off for [kbd_litigant_b.GetHerHim].",
                                peace=f"{A} had the old memorial stone brought up the hill, and let {B} say where it should go.",
                                more=f"{B} spent a day there before the horses came, picking scraps of pages out of the cracks.",
                                grief=f"{B} walks round by the tannery now, so as not to pass it.",
                                effect="kehillah_din_cost_opinion_effect = { WHO = scope:kbd_litigant_b }")),
                 outcome="The sale stands, and the money pays for the new synagogue. The next week " + CARTER + "’s horses move into the old one, and " + B + " tells everyone that it is a disgrace.",
                 gain=["kehillah_din_gain_earnings_effect = { SIZE = minor }"],
                 cost=["kehillah_din_cost_group_effect = { TEXT = c47_community LIMIT = kehillah_din_group_all_trigger }",
                       "kehillah_din_cost_opinion_effect = { WHO = scope:kbd_litigant_b }"]),
            dict(line="“Buy it back from him, and sell it for a storehouse.”",
                 flavor=CARTER + " is paid a little for his trouble, and a cloth merchant takes the building.",
                 # synagogue: what a synagogue may be sold for (Megillah 27b), not which officer sold it
                 # way: buys it back and sells it again; against its passage, which only says to whom it may not be sold
                 skill="diplomacy", way="arrangement", topic="synagogue", plus=["generous", "gregarious"], minus=["greedy"],
                 flow=dict(
                     outcome=f"{CARTER} took his money and a little over, and bought a shed nearer the river. There is cloth in the old house now, up to the windows.",
                     agrees=["Cloth does not kick or smell. I can walk past that.",
                             "He is a reasonable man. Pay him for his trouble, and he will help us move the benches."],
                     objects=["We sell it, we buy it, we sell it again. They will be telling this one in the market.",
                              "The merchant will have it three years and sell it to a tanner. Then what, do we buy it again?"],
                     won="Do it all in one afternoon, before anyone has time to make a song of it.",
                     held="They will be laughing at us as far as the river.",
                     soured="You would sell your own boots twice, I think.",
                     arrange=dict(skill="diplomacy", price="name", label="Find the carter a stable.",
                                  tip="You find the carter another building before he is asked to give up this one",
                                  yes=f"I found {CARTER} an empty barn by the river gate, and showed him round it. JUDGE heard that he preferred it, and there was no more talk.",
                                  no=f"I found {CARTER} an empty barn by the river gate, and showed him round it. JUDGE heard that he wanted the synagogue more than ever, because it was dry."),
                     party=dict(who="keeper", winner="b",
                                accept="KEEPER paid out, took in, and paid out again, and it came to less than we had feared.",
                                peace=f"{A} liked the merchant who paid more, and {B} the one who swept his shop. They settled on the one with the broom.",
                                more="KEEPER got the merchant to promise that he would keep up the roof.",
                                grief="KEEPER has it in the accounts under follies.",
                                effect="kehillah_din_cost_opinion_small_effect = { WHO = scope:kbd_flow_keeper }")),
                 outcome="The court buys the old synagogue back from " + CARTER + ", and pays him a little for his trouble. A cloth merchant takes it for a storehouse.",
                 gain=["kehillah_din_gain_opinion_effect = { WHO = scope:kbd_litigant_b }",
                       "kehillah_din_case47_carter_gain_effect = yes"],
                 cost=["kehillah_din_cost_gold_effect = { SIZE = minor }"]),
        ],
        loc={
            "kehillah_din_group_c47_community_gain_tt": "The community is satisfied",
            "kehillah_din_group_c47_community_cost_tt": "The community resents the stable",
        },
    ),
    dict(
        n=66, file="events/kehillah_bet_din_holiday_wine_events.txt", base="066",
        title="The Festival Wine at the Dock",
        cast=["kehillah_din_cast_post_effect = { ROLE = a OTHER = b POSITION = kehillah_business_winery_position }",
              "if = { limit = { NOT = { exists = scope:kbd_cast_pick } } kehillah_din_cast_match_or_create_effect = { ROLE = a OTHER = b TRIGGER = kehillah_din_cast_merchant_trigger FEMALE = 0 } }",
              "if = { limit = { kehillah_din_cast_c_parties_one_household_trigger = yes } kehillah_din_cast_match_or_create_effect = { ROLE = b OTHER = a TRIGGER = kehillah_din_cast_c_not_a_household_trigger FEMALE = 50 } }"],
        desc=[(A_VINTNER, desc66(A + ", the community’s vintner,")),
              (None, desc66(A))],
        answers=[
            dict(line="“Every jar is poured out.”",
                 flavor="The wine runs into the river, and the festival blessings are said over bread.",
                 skill="learning", way="law", topic="gentile_wine", plus=["zealous", "just"], minus=["greedy"],
                 flow=dict(
                     outcome="Forty jars went into the river, one after another, and it ran red as far as the mill. We said the festival blessings over bread.",
                     agrees=["Nobody marked the jars, so nobody can say which. Pour them.",
                             "I would have liked a cup as well as anyone. Pour it out."],
                     objects=["He pulled a stopper and smelled it. I do that with my neighbor’s soup.",
                              f"Forty jars is {A}’s year. What do we pour out next, the boat?"],
                     won="I shall say the blessing over bread, and try not to think of it. Pour.",
                     held="He smelled it. That is all that anybody saw him do.",
                     soured="I suppose that you have a cask of your own at home.",
                     arrange=dict(skill="stewardship", price="chest", label="Bear half of the loss.",
                                  tip="The chest bears half of what the jars were worth",
                                  yes=f"I had the chest bear half of {A}’s loss. JUDGE drew the first stopper.",
                                  no=f"I had the chest bear half of {A}’s loss. JUDGE asked what I would live on, if somebody paid me for half a year."),
                     party=dict(who="a", winner="b",
                                accept=f"{A} rinsed out the jars and stacked them, to be filled again.",
                                peace=f"{B} bought the empty jars, all forty, and paid too much for them.",
                                more=f"{A} brought one more jar up from the boat, which nobody had known about.",
                                grief=f"{A} unloads at another town’s dock now.",
                                effect="kehillah_din_cost_opinion_effect = { WHO = scope:kbd_litigant_a }")),
                 outcome="Every jar is poured into the river, and " + A + " bears the whole loss. The festival blessings are said over bread.",
                 gain=["kehillah_din_gain_piety_effect = { SIZE = minor }",
                       "kehillah_din_gain_opinion_effect = { WHO = scope:kbd_litigant_b }"],
                 cost=["kehillah_din_cost_household_effect = { WHO = scope:kbd_litigant_a }",
                       "kehillah_din_cost_opinion_effect = { WHO = scope:kbd_litigant_a }"]),
            dict(line="“Sell it to the gentiles, and buy wine with the money.”",
                 flavor="The jars go to the market, and the price buys a small cask from a Jewish vintner downriver.",
                 # festivals: the wine is given up; what matters is wine for the festival
                 # way: a sale and a purchase
                 skill="stewardship", way="arrangement", topic="festivals", plus=["greedy", "cynical"], minus=["zealous"],
                 flow=dict(
                     outcome="The jars were sold off the end of a cart by noon. The money bought a small cask from a Jewish vintner downriver, and every house had a cupful.",
                     agrees=["They can drink it, and we can drink something else. Where is the difficulty?",
                             "A small cask will do. No one needs to be drunk for the blessing."],
                     objects=["We may not drink it, and we may make money on it. Say that again slowly, and tell me how it sounds.",
                              "Three days. The vintner is a day down the river, and the river runs one way."],
                     won="Every penny goes into the cask, and nothing into anyone’s purse.",
                     held="I know how it sounds to me.",
                     soured="There is a merchant’s answer for everything. I came here for the other kind.",
                     arrange=dict(skill="stewardship", price="purse", label="Send my own horses.",
                                  tip="You lend your own horses and driver to fetch the new wine in time",
                                  yes="I sent my own horses down the river road for the cask. JUDGE saw who was paying for it, and left off about the money.",
                                  no="I sent my own horses down the river road for the cask. JUDGE had never been worried about the road."),
                     party=dict(who="b", winner="a",
                                accept=f"{B} went down with the cart, and tasted the new wine before it was loaded.",
                                peace=f"{A} had {B} carry the cask in, so that everyone could see who had passed it.",
                                more=f"{B} had found a second cask, and brought it along at [kbd_litigant_b.GetHerHis] own cost.",
                                grief=f"{B} drank water at the festival, and had a great deal to say about it.",
                                effect="kehillah_din_cost_opinion_small_effect = { WHO = scope:kbd_litigant_b }")),
                 outcome="The jars are sold in the market, and the price buys a small cask from a Jewish vintner downriver. " + A + " keeps "
                         + A_HIS + " money, but some say that the court sold forbidden wine.",
                 gain=["kehillah_din_gain_earnings_effect = { SIZE = minor }"],
                 cost=["kehillah_din_cost_piety_effect = { SIZE = minor }"]),
            dict(line="“Whatever jar still has its seal whole is drunk. The rest are sold.”",
                 flavor="Each jar is turned in the light, one by one.",
                 # way: reasons that a whole seal proves the jar
                 skill="diplomacy", way="reading", topic="gentile_wine", plus=["trusting", "content"], minus=["paranoid"],
                 flow=dict(
                     outcome="We turned the jars in the light one at a time. Twenty-six went to the festival, and fourteen to the market.",
                     agrees=["A whole seal is a whole seal. I would trust it on a letter.",
                             "That will take until dark. Bring a lamp."],
                     objects=["Wax can be warmed and pressed down again. He had the whole morning.",
                              "I have looked at a jar in this light. I could not swear to my own thumb in it."],
                     won=f"{B} holds the lamp, and any jar that [kbd_litigant_b.GetSheHe] does not like the look of is sold.",
                     held="I can do it myself, with a candle and a thumb. Shall I show you?",
                     soured="You are thirsty. I understand it. I do not call it law.",
                     arrange=dict(skill="diplomacy", price="name", label="Talk to the porter.",
                                  tip="You go down to the dock and have the porter show you what he did",
                                  yes="I went down to the dock and found the porter, and he showed me how he had done it. JUDGE was easier once I had shown it again upstairs.",
                                  no="I went down to the dock and found the porter. He could not remember how many he had opened, and I had to say so to JUDGE."),
                     party=dict(who="b", winner="a",
                                accept=f"{B} would not drink, and passed the cup along to the next without a word.",
                                peace=f"{A} made {B} a jug of raisin wine, so that [kbd_litigant_b.GetSheHe] could say the blessing with the rest.",
                                more=f"{B} cut a stamp for the stoppers, so that next year there will be nothing to argue about.",
                                grief=f"{B} asks after the health of everyone who drank.",
                                effect="kehillah_din_cost_opinion_effect = { WHO = scope:kbd_litigant_b }")),
                 outcome="Each jar is turned in the light, one by one. The sealed jars are drunk at the festival and the rest are sold. " + B + " will not touch a cup of it.",
                 gain=["kehillah_din_gain_prestige_effect = { SIZE = minor }",
                       "kehillah_din_gain_opinion_effect = { WHO = scope:kbd_litigant_a }"],
                 cost=["kehillah_din_cost_opinion_effect = { WHO = scope:kbd_litigant_b }"]),
        ],
    ),
    dict(
        n=69, file="events/kehillah_bet_din_cantor_prior_ban_events.txt", base="069",
        title="The Cantor’s Old Ban",
        cast=["kehillah_din_cast_create_effect = { ROLE = a OTHER = b FEMALE = 0 AGE_MIN = 25 AGE_MAX = 45 }",
              "kehillah_din_cast_match_or_create_effect = { ROLE = b OTHER = a TRIGGER = kehillah_din_cast_merchant_trigger FEMALE = 0 }",
              "kehillah_din_case69_cast_other_town_effect = yes"],
        extras=["othertown"],
        draw=["kehillah_din_case69_has_other_town_trigger = yes"],
        desc=("The community has hired " + A + ", a cantor who has just arrived, to lead the prayers at the coming "
              "festival. " + B + ", just back from trading in " + TOWN + ", says that the court there banned " + A
              + " three years ago, and never released him. " + A + " says that the ban came from a quarrel over his "
              "wages, and that nobody in " + TOWN + " has spoken of it since. The festival begins in a week.\n\n"
              "The court must decide whether " + A + " may lead the prayers."),
        answers=[
            dict(line="“A ban there is a ban here. He does not lead us until they release him.”",
                 flavor="Another man leads, and " + A + " sits apart.",
                 skill="learning", way="law", topic="cherem", plus=["just", "stubborn"], minus=["forgiving"],
                 flow=dict(
                     outcome=f"Another man led the prayers, and lost his place twice. {A} sat by himself, four cubits from the nearest bench.",
                     agrees=["I have signed bans myself. I would want them to hold past the first river.",
                             "Let him ask them. It is a letter. It costs him a little pride."],
                     objects=["Over his wages. They banned a man because he asked to be paid.",
                              "The festival is in a week, and the only other man who knows the tunes is seventy."],
                     won="The letter goes today, under our seal, and it says that we think well of him.",
                     held="He asked for his wages. I have done the same, and nobody put me out for it.",
                     soured="Remind me never to ask this court for my wages.",
                     arrange=dict(skill="stewardship", price="purse", label="Pay him for the festival.",
                                  tip="You pay the cantor his fee for the festival, although he may not lead it",
                                  yes=f"I said that {A} would have his fee for the festival from me, whether he sang or not. JUDGE had only ever been angry about the wages.",
                                  no=f"I said that {A} would have his fee for the festival from me, whether he sang or not. “He came here to sing,” said JUDGE."),
                     party=dict(who="a", winner="b",
                                accept="He left his book open on the desk for the other man to use.",
                                peace=f"{B} had a table set for him across the courtyard, and they talked through the window.",
                                more=f"He wrote to {TOWN} himself, and began by asking their pardon.",
                                grief=f"{A} sat there with his lips shut, all through the songs.",
                                effect="kehillah_din_cost_opinion_effect = { WHO = scope:kbd_litigant_a }")),
                 outcome=A + " may not lead the prayers until the court in " + TOWN + " releases him. A lesser cantor leads the festival, and "
                         + A + " sits apart.",
                 gain=["kehillah_din_gain_pillar_effect = { PILLAR = stability SIZE = minor }",
                       "kehillah_din_case69_other_court_gain_effect = yes"],
                 cost=["kehillah_din_cost_prestige_effect = { SIZE = minor }",
                       "kehillah_din_cost_opinion_effect = { WHO = scope:kbd_litigant_a }"]),
            dict(line="“A ban lasts thirty days, and theirs was never renewed. He leads.”",
                 flavor=A + " leads the festival prayers.",
                 skill="diplomacy", way="law", topic="cherem", plus=["forgiving", "trusting"], minus=["vengeful"],
                 flow=dict(
                     outcome=f"{A} led the festival prayers, and people who had gone out into the courtyard came back in.",
                     agrees=["Three years, and they never sent so much as a note. They have forgotten him.",
                             "Thirty days is thirty days. Let the man sing."],
                     objects=[f"{B} heard it from their own people, this season. It has not lapsed in {TOWN}.",
                              f"One day we shall ban someone, and {TOWN} will hire him."],
                     won="If they come and ask, you will answer them. I will be at home.",
                     held="It is a ban where it was made. I cannot act as if nobody had told me.",
                     soured="I like his voice as well as you do. I kept it out of my ruling.",
                     arrange=dict(skill="diplomacy", price="name", label="Have him tell the whole of it.",
                                  tip="You have him tell the quarrel before the congregation, and you answer for him",
                                  yes=f"I had {A} tell the whole quarrel before the congregation, and said that I would answer for him. JUDGE thought it a mean little story, and took his side in it.",
                                  no=f"I had {A} tell the whole quarrel before the congregation, and said that I would answer for him. JUDGE noticed that he told it differently the second time."),
                     party=dict(who="b", winner="a",
                                accept=f"{B} stayed for the whole of it, and said that the man could sing.",
                                peace=f"{A} found {B} afterwards, and thanked [kbd_litigant_b.GetHerHim] for saying it to his face.",
                                more=f"{B} is going back to {TOWN} to trade in the spring, and has offered to put in a word.",
                                grief=f"{B} has written to {TOWN}, and read us the letter first.",
                                effect="kehillah_din_cost_opinion_small_effect = { WHO = scope:kbd_litigant_b }")),
                 outcome=A + " leads the festival prayers, and " + TOWN + " hears that this court took no notice of its ban.",
                 gain=["kehillah_din_gain_opinion_effect = { WHO = scope:kbd_litigant_a }",
                       "kehillah_din_gain_prestige_effect = { SIZE = minor }"],
                 cost=["kehillah_din_case69_other_court_cost_effect = yes"]),
            dict(line="“He leads, and we write to them for his release.”",
                 flavor="A messenger leaves the same day, with a letter and a gift.",
                 # prayer: whether he may lead, while the ban is written about
                 # way: a letter and a gift
                 skill="stewardship", way="arrangement", topic="prayer", plus=["patient", "generous"], minus=["greedy"],
                 flow=dict(
                     outcome=f"The messenger left that afternoon, with our letter and a silver cup for their court. At the festival {A} led us.",
                     agrees=["It is good manners, and he can sing in the meantime.",
                             "Send something handsome with it. They are proud people."],
                     objects=["If he needs their release, he cannot sing until it comes. If he does not, why are we asking?",
                              "A gift, to a court that may have wronged him. I wonder what they will ban him for next."],
                     won="Let him sing, and let the letter say that he is singing. I will not have them find it out.",
                     held="Either he is banned this week or he is not.",
                     soured="I asked a plain question about the man, and you have told me about the present.",
                     arrange=dict(skill="stewardship", price="chest", label="Send a better gift.",
                                  tip="The chest adds to the gift, so that it cannot be taken for a slight",
                                  yes="I had the chest send something better than we could afford. JUDGE held it up to the light, and thought that it would do.",
                                  no="I had the chest send something better than we could afford. JUDGE held it up to the light, and called it a bribe."),
                     party=dict(who="keeper", winner="a",
                                accept="KEEPER wrapped it in three cloths, and told the messenger to sleep on top of it.",
                                peace=f"{B} told the messenger which inn to avoid, and {A} gave him a song to pass the time.",
                                more=f"KEEPER paid {A} the wages that {TOWN} had kept back, and has not mentioned it since.",
                                grief="KEEPER wonders aloud what the cantor would have cost without the letter.",
                                effect="kehillah_din_cost_opinion_small_effect = { WHO = scope:kbd_flow_keeper }")),
                 outcome=A + " leads the festival prayers, and a messenger carries the court’s letter and a gift to " + TOWN + ".",
                 gain=["kehillah_din_case69_both_courts_gain_effect = yes"],
                 cost=["kehillah_din_cost_gold_effect = { SIZE = minor }"]),
        ],
    ),
    dict(
        n=74, file="events/kehillah_bet_din_scribes_name_events.txt", base="074",
        title="The Scribe’s Mistake in the Name",
        cast=["kehillah_din_cast_post_or_create_effect = { ROLE = a OTHER = b POSITION = sofer_kehillah_position FEMALE = 0 }",
              "kehillah_din_cast_post_effect = { ROLE = b OTHER = a POSITION = kehillah_office_synagogue_gabbai_position }"],
        desc=[(B_GABBAI, desc74(B + ", the gabbai")),
              (None, desc74(B))],
        answers=[
            dict(line="“" + A_HE_U + " spoiled it, so " + A_HE + " replaces it, at " + A_HIS + " own cost.”",
                 flavor=A + " writes the sheet again, unpaid, and the spoiled one is buried.",
                 # wages: a craftsman who spoils the work pays for it (Bava Kamma 98b)
                 # way: the plain rule for a craftsman who spoils his work
                 skill="learning", way="law", topic="wages", plus=["just", "diligent"], minus=["compassionate"],
                 flow=dict(
                     outcome=f"{A} wrote the sheet again by the window of the study house, a month of mornings, unpaid. The spoiled one is in the ground.",
                     agrees=["When the carpenter hung my door crooked, he came back and hung it again. I did not pay him twice.",
                             f"It is a hard thing, but it was {A}’s pen."],
                     objects=["A year of letters, and one of them went wrong. How many have you got wrong since this morning?",
                              "A month is a long time to eat nothing. I would not want that sheet written by someone hungry."],
                     won="Give [kbd_litigant_a.GetHerHim] my room to write in, at least. It has the light.",
                     held="A whole year, and then one letter. I would have been proud of that.",
                     soured="Show me a page of yours. Any page.",
                     arrange=dict(skill="stewardship", price="purse", label="Buy the parchment myself.",
                                  tip="You buy the new parchment, so that the scribe gives only the work",
                                  yes=f"I bought the parchment myself, so that it was only the work that {A} gave. JUDGE picked out the skin.",
                                  no=f"I bought the parchment myself, so that it was only the work that {A} gave. JUDGE priced the month for me, and it came to rather more than the skin."),
                     party=dict(who="a", winner="b",
                                accept=f"{A} washed before each Name, and said it aloud before the ink went on.",
                                peace=f"{B} sat across from [kbd_litigant_a.GetHerHim] and checked each line as it dried.",
                                more=f"{A} went through the other columns again as well, and mended three small letters that nobody had seen.",
                                grief=f"{A} writes for other towns now, and for ours when there is time.",
                                effect="kehillah_din_cost_opinion_effect = { WHO = scope:kbd_litigant_a }")),
                 outcome=A + " works a month for nothing to write the sheet again, and the spoiled one is buried. The scroll is right.",
                 gain=["kehillah_din_gain_prestige_effect = { SIZE = minor }"],
                 cost=["kehillah_din_cost_opinion_effect = { WHO = scope:kbd_litigant_a }",
                       "kehillah_din_cost_household_effect = { WHO = scope:kbd_litigant_a }"]),
            dict(line="“The sheet is written again, and the fund pays for the parchment.”",
                 flavor=A + " starts work the next morning.",
                 # scribal: how a sheet with a spoiled Name is made good
                 # way: a payment from the fund
                 skill="diplomacy", way="arrangement", topic="scribal", plus=["forgiving", "generous"], minus=["greedy"],
                 flow=dict(
                     outcome=f"The fund bought a new skin, and {A} had it ruled by the next evening. The scroll was whole again before the holidays.",
                     agrees=["We want the scroll. Pay for the skin, and let us have it.",
                             f"{A} is offering to do it. I have known scribes who would have left town."],
                     objects=["That money was collected in pennies, from people who wanted one scroll. They have paid for it once and a half already.",
                              "If I paid for every mistake that was brought to this table, I would have no coat."],
                     won=f"The skin, then, and nothing else. The hours are {A}’s.",
                     held="I would have to stand up and tell them where their pennies went.",
                     soured="When my tailor cuts the cloth wrong, I shall send him to you.",
                     arrange=dict(skill="diplomacy", price="name", label="Ask those who gave.",
                                  tip="You go back to those who gave for the scroll and ask their leave",
                                  yes="I went back to the ones who had given for it, and asked their leave. JUDGE heard that only one had grumbled, and knew which.",
                                  no="I went back to the ones who had given for it, and asked their leave. JUDGE had already heard what the baker said, word for word."),
                     party=dict(who="b", winner="a",
                                accept=f"{B} chose the skin, and it was a good one.",
                                peace=f"{A} let {B} fill in the last letter, with a hand to steady the pen.",
                                more=f"{B} added the money for proper rollers.",
                                grief=f"{B} tells visitors what each column cost, and stops at the third.",
                                effect="kehillah_din_cost_opinion_small_effect = { WHO = scope:kbd_litigant_b }")),
                 outcome="The fund pays for new parchment, and " + A + " starts work the next morning. The scroll is soon finished.",
                 gain=["kehillah_din_gain_opinion_effect = { WHO = scope:kbd_litigant_a }"],
                 cost=["kehillah_din_cost_gold_effect = { SIZE = minor }"]),
            dict(line="“" + A_HE_U + " returns what " + A_HE + " was paid. Another scribe will finish it.”",
                 flavor=A + " counts out the coins before the court.",
                 # way: the money back, and another scribe
                 skill="stewardship", way="arrangement", topic="wages", plus=["greedy", "impatient"], minus=["forgiving"],
                 flow=dict(
                     outcome=f"{A} counted out the coins in front of us. The scroll is in its box, a sheet short, until we find another scribe.",
                     agrees=["I could not read from it now without looking for the next one.",
                             "Let someone else finish. It happens with houses too."],
                     objects=["And who finishes it? The nearest scribe has work until Passover, and he charges more.",
                              "A year at the desk, and you send [kbd_litigant_a.GetHerHim] home owing. In front of the children, too."],
                     won="Then it is your task to find the next one, and I will not hear about it at every meeting.",
                     held="We shall have most of a scroll and no scribe. I can count that far.",
                     soured="One bad letter, and you are done with a person. I will keep my pen in its case around you.",
                     arrange=dict(skill="diplomacy", price="name", label="Write round for a scribe.",
                                  tip="You write to every court you know for a scribe who can finish the scroll",
                                  yes="I wrote to four courts for a scribe, there at the table. JUDGE gave me a fifth name.",
                                  no="I wrote to four courts for a scribe, there at the table. “The good ones do not come for finishing,” JUDGE told me, while the ink dried."),
                     party=dict(who="a", winner="b",
                                accept=f"{A} left the ruling board and the good ink behind, for whoever comes.",
                                peace=f"{B} pushed two of the coins back across the table, for the first columns.",
                                more=f"{A} wrote out for the next scribe how each column had been spaced.",
                                grief=f"{A} has given up the pen, and sells eggs.",
                                effect="kehillah_din_cost_shame_effect = { WHO = scope:kbd_litigant_a }")),
                 outcome=A + " counts out the coins before the court, and the fund has its gold back. " + A + " is no longer the community’s scribe, and the scroll waits for a new one.",
                 gain=["kehillah_din_gain_gold_effect = { SIZE = minor }"],
                 cost=["kehillah_din_cost_shame_effect = { WHO = scope:kbd_litigant_a }",
                       "kehillah_din_case74_lose_post_effect = yes",
                       "kehillah_din_cost_prestige_effect = { SIZE = minor }"]),
        ],
    ),
    dict(
        n=100, file="events/kehillah_bet_din_merchant_qadi_events.txt", base="0100",
        title="Before the Lord’s Court",
        cast=["if = { limit = { kehillah_din_cast_c_parties_one_household_trigger = yes } kehillah_din_cast_match_or_create_effect = { ROLE = b OTHER = a TRIGGER = kehillah_din_cast_c_not_a_household_trigger FEMALE = 50 } }",
              "kehillah_din_cast_extra_lord_effect = { NAME = lord }"],
        extras=["lord"],
        draw=["kehillah_din_case100_has_lord_trigger = yes"],
        desc=(A + " lent " + B + " money, and " + B + " did not repay it. Twice " + A + " summoned " + B + " before "
              "this court, and twice " + B + " did not come. Then " + A + " went to the lord’s court, and " + LORD
              + " gave " + A_HIM + " " + B + "’s cart and horses, and fined " + B + " besides. Now " + B + " stands "
              "here, and asks the court to punish " + A + " for going to the gentiles.\n\n"
              "The court must decide what " + A + " owes for it."),
        answers=[
            dict(line="“Going to the gentiles’ court is forbidden. " + A_HE_U + " gives back what it took.”",
                 flavor="The cart and horses go back to " + B + ", and the debt stays unpaid.",
                 skill="learning", way="law", topic="kingdom", plus=["zealous", "brave"], minus=["craven"],
                 flow=dict(
                     outcome=f"The cart went back to {B}’s yard with both horses. {A} was left with the debt, and the bill for the hay.",
                     agrees=["If we let this pass, nobody will come to us who can reach the lord first.",
                             f"{A} should have called for {B} a third time. I would have, and I have less patience."],
                     objects=[f"Twice we called {B}’s name in this room, and nobody answered. I was here both times.",
                              f"{LORD} gave that judgment. Which of us goes up to the castle to say that it did not count?"],
                     won=f"Send them back. And then we call {B} a third time, about the debt, today.",
                     held=f"{B} did not know the way here when it was for the debt.",
                     soured=f"It is the lord you are angry with, and {A} who is to pay for it.",
                     arrange=dict(skill="stewardship", price="purse", label="Stand surety for the debt.",
                                  tip="You pledge your own money for what the debtor still owes",
                                  yes=f"I stood surety for {B}’s debt with my own money. JUDGE had nothing more to say against the horses going home.",
                                  no=f"I stood surety for {B}’s debt with my own money. JUDGE congratulated {B} on finding someone better to owe."),
                     party=dict(who="a", winner="b",
                                accept=f"{A} led the horses back, and they had been brushed.",
                                peace=f"{B} brought the first part of the debt that same week, in the same cart.",
                                more=f"{A} went up to the castle and asked for {B}’s fine to be lifted as well.",
                                grief=f"{A} says that next time [kbd_litigant_a.GetSheHe] will go straight up the hill.",
                                effect="kehillah_din_cost_opinion_effect = { WHO = scope:kbd_litigant_a }")),
                 outcome="The cart and horses go back to " + B + ", and the debt stays unpaid. This court’s authority stands, but " + LORD + " is angry that [kbd_lord.GetHerHis] judgment was undone.",
                 gain=["kehillah_din_gain_prestige_effect = { SIZE = minor }",
                       "kehillah_din_gain_pillar_effect = { PILLAR = stability SIZE = minor }"],
                 cost=["kehillah_din_case100_goods_back_effect = yes",
                       "kehillah_din_cost_opinion_effect = { WHO = scope:kbd_litigant_a }",
                       "kehillah_din_case100_lord_cost_effect = yes"]),
            dict(line="“" + B + " refused this court twice. " + A + " keeps what the lord gave " + A_HIM + ".”",
                 flavor=A + " keeps the cart and horses.",
                 # procedure: a man who will not answer a summons
                 skill="stewardship", way="law", topic="procedure", plus=["just", "impatient"], minus=["forgiving"],
                 flow=dict(
                     outcome=f"{A} drove home in {B}’s cart. People came to their doors to see who was holding the reins.",
                     agrees=["We called twice. I do not know what else a court can do with its voice.",
                             f"If {B} had come, {B} would still have a cart."],
                     objects=["The next one with a bad debt will not trouble to call at our door even once.",
                              "The debt was for so much. Are a cart and two horses so much? Nobody has asked."],
                     won="This time, because we were made fools of twice. Put both dates in the book.",
                     held="Then we may as well send our benches up to the castle.",
                     soured=f"{B} did not come when you called, and for that you have given away the court.",
                     arrange=dict(skill="diplomacy", price="name", label="Have a warning cried.",
                                  tip="You have it cried that nobody goes to the lord’s court without our leave",
                                  yes="I had it cried in the synagogue that nobody goes up to the castle without our leave. JUDGE said that it should have been cried ten years ago.",
                                  no=f"I had it cried in the synagogue that nobody goes up to the castle without our leave. “And whose leave did {A} have?” said JUDGE."),
                     party=dict(who="b", winner="a",
                                accept=f"{B} took the feed bags over, since they were no use without the horses.",
                                peace=f"{A} let {B} have the cart for the vintage, and it came back clean.",
                                more=f"{B} came in the next time we sat, unsummoned, to ask whether there was anything else.",
                                grief=f"{B} goes everywhere on foot, and takes care to pass {A}’s gate.",
                                effect="kehillah_din_cost_opinion_effect = { WHO = scope:kbd_litigant_b }")),
                 outcome=A + " keeps the cart and horses that " + LORD + " gave " + A_HIM + ", and the town learns that debts here are paid.",
                 gain=["kehillah_din_gain_opinion_effect = { WHO = scope:kbd_litigant_a }",
                       "kehillah_din_gain_earnings_effect = { SIZE = minor }"],
                 cost=["kehillah_din_cost_opinion_effect = { WHO = scope:kbd_litigant_b }",
                       "kehillah_din_cost_strict_effect = yes"]),
            dict(line="“" + A + " keeps what " + A_HE + " was owed. The rest goes back.”",
                 flavor="The cart is sold, and " + B + " gets the rest of the price.",
                 # loans: he keeps his debt and no more
                 # way: a settlement: he keeps the debt and returns the rest
                 skill="diplomacy", way="arrangement", topic="loans", plus=["forgiving", "calm"], minus=["wrathful"],
                 flow=dict(
                     outcome=f"The cart was sold in the square that afternoon. {A} took what was owed, and pushed the rest across to {B}.",
                     agrees=["How much was owed? Good. Then that is how much.",
                             "It was wrong to go there, and wrong to stay away from here. I am tired of both of them."],
                     objects=[f"So {A} went to the lord, and got paid, and nothing was said about it. I would have said something.",
                              f"What did {LORD}’s fine come to? Does that go back as well, or had you forgotten it?"],
                     won=f"Somebody says it to {A} while the money is being counted. I want it heard.",
                     held="There were three of us at this table, and we were walked past. I cannot sell that with the cart.",
                     soured="You did very well with the cart. I was asking about the court.",
                     arrange=dict(skill="stewardship", price="name", label="Sell the cart myself.",
                                  tip="You see to the sale in person, so that neither can complain of the price",
                                  yes=f"I stood in the square and sold the cart myself. JUDGE thought the price better than {B} deserved, and let it pass.",
                                  no="I stood in the square and sold the cart myself. JUDGE admired my voice, and voted no."),
                     party=dict(who="b", winner="a",
                                accept=f"{B} counted it, and said that it was more than the lord had left [kbd_litigant_b.GetHerHim].",
                                peace=f"{B} is buying a smaller cart, and {A} has gone along to look at the wheels.",
                                more=f"{B} has paid the beadle for his two wasted walks.",
                                grief=f"{B} tells people that this court sold [kbd_litigant_b.GetHerHis] cart, and leaves out the debt.",
                                effect="kehillah_din_cost_opinion_small_effect = { WHO = scope:kbd_litigant_b }")),
                 outcome="The cart is sold. " + A + " takes what " + A_HE + " was owed, and " + B + " gets the rest of the price.",
                 gain=["kehillah_din_gain_pillar_effect = { PILLAR = stability SIZE = minor }"],
                 cost=["kehillah_din_case100_price_rest_effect = yes",
                       "kehillah_din_cost_opinion_small_effect = { WHO = scope:kbd_litigant_a }",
                       "kehillah_din_cost_opinion_small_effect = { WHO = scope:kbd_litigant_b }"]),
        ],
    ),
    dict(
        n=114, file="events/kehillah_bet_din_convert_betrothal_events.txt", base="0114",
        title="The Convert’s Betrothal",
        cast=["kehillah_din_case114_cast_bride_effect = yes",
              "kehillah_din_case114_cast_convert_effect = yes",
              "kehillah_din_case114_cast_kinsman_effect = yes"],
        extras=["bride"],
        desc=[(B_BROTHER, desc114("brother")),
              (B_UNCLE, desc114("uncle")),
              (None, desc114("kinsman"))],
        answers=[
            dict(line="“He has lived as a Jew for two years. He is one. Let them marry.”",
                 flavor="The wedding goes ahead.",
                 # way: reads two years of living as a Jew as proof
                 skill="diplomacy", way="reading", topic="converts", plus=["trusting", "compassionate"], minus=["paranoid"],
                 flow=dict(
                     outcome=f"That same evening {A} and {DINAH} stood under the canopy, with whoever could be fetched.",
                     agrees=["He has fasted with us twice. I have stood next to him. What is he, if he is not a Jew?",
                             "If he was only after her, he has gone a long way round."],
                     objects=["No letter and no witness, only his own word, and it is his word about himself.",
                              f"{B} says that he knew her before. I would like somebody to ask her."],
                     won="I have thought back, and I have never once seen him late for prayers. Let them marry.",
                     held="A letter would be so easy to bring, if there were one.",
                     soured="We all like a wedding. Some of us will have to answer for the children.",
                     arrange=dict(skill="diplomacy", price="name", label="Ask his neighbors.",
                                  tip="You go along his street and ask what they have seen of him in two years",
                                  yes="I went along his street and asked. His landlady told me what he does on the eve of Passover, at length, and JUDGE was won by it.",
                                  no="I went along his street and asked. His landlady told me what he does on the eve of Passover, at length. JUDGE sent to ask her whether she had been there when he was received, and she had not."),
                     party=dict(who="b", winner="a",
                                accept=f"{B} did not come, but he sent the wine.",
                                peace=f"On the Sabbath after, {A} went to call on him, and was let in.",
                                more=f"{B} has given them the room over his storehouse, and refuses to discuss the rent.",
                                grief=f"{B} did not come. A place had been laid for him, and nobody sat in it.",
                                effect="kehillah_din_cost_opinion_effect = { WHO = scope:kbd_litigant_b }")),
                 outcome="The court holds that " + A + " is a Jew, and " + A + " and " + DINAH + " marry at once. " + B + " does not come to the wedding.",
                 gain=["kehillah_din_gain_prestige_effect = { SIZE = minor }",
                       "kehillah_din_gain_opinion_effect = { WHO = scope:kbd_litigant_a }",
                       "kehillah_din_case114_marry_effect = yes"],
                 cost=["kehillah_din_cost_opinion_effect = { WHO = scope:kbd_litigant_b }"]),
            dict(line="“Without three judges, nothing was done. Let him immerse again, before us.”",
                 flavor=A + " goes to the mikvah before this court, and marries after.",
                 skill="stewardship", way="law", topic="converts", plus=["patient", "diligent"], minus=["trusting"],
                 flow=dict(
                     outcome=f"{A} went down into the water before the three of us, and came up with his teeth chattering, and answered. He was married the same day.",
                     agrees=["It takes an hour, and then nobody can ever say it to his children.",
                             "If he means it, he will not mind getting wet."],
                     objects=["Two years of Sabbaths, and now he is to go down to the water like a stranger off the road.",
                              "What will he be saying the blessing over, if he was a Jew all along?"],
                     won="I am going down with him, and he is told that it is for the doubters.",
                     held="I have eaten at his table. What did I eat, if you are right?",
                     soured="Is there anything that you would believe without a paper to it?",
                     arrange=dict(skill="stewardship", price="purse", label="Give the wedding feast.",
                                  tip="You pay for the wedding feast, at your own house, the same evening",
                                  yes="I said that the feast would be at my house the same evening, so that people would talk about that and forget the water. JUDGE offered to see to the music.",
                                  no="I said that the feast would be at my house the same evening, so that people would talk about that and forget the water. JUDGE thought them quite able to talk about both."),
                     party=dict(who="a", winner="b",
                                accept="He said that the water had been colder the first time.",
                                peace=f"{B} was waiting at the top of the steps with the towel.",
                                more="He has offered to sit with the next one who comes to us, and tell him what the questions are.",
                                grief=f"{A} asks us, when we meet, whether he is still a Jew today.",
                                effect="kehillah_din_cost_shame_effect = { WHO = scope:kbd_litigant_a }")),
                 outcome=A + " immerses again before this court, and marries " + DINAH + " with no doubt left. Everyone saw that "
                         + A + "’s word was not enough.",
                 gain=["kehillah_din_gain_pillar_effect = { PILLAR = stability SIZE = minor }",
                       "kehillah_din_case114_marry_effect = yes"],
                 cost=["kehillah_din_cost_shame_effect = { WHO = scope:kbd_litigant_a }"]),
            dict(line="“He came for her sake. The betrothal is undone.”",
                 flavor=A + " may stay in the community, but not as " + DINAH + "’s husband.",
                 # marriage: the betrothal is what is undone
                 skill="learning", way="law", topic="marriage", plus=["zealous", "stubborn"], minus=["compassionate"],
                 flow=dict(
                     outcome=f"{DINAH} took off the ring and laid it on our table, and it lay there after they had both gone.",
                     agrees=["He knew her first, and then he found God. I would have liked it the other way about.",
                             "If he stays a Jew without her, I will dance at his next wedding."],
                     objects=["She has sewn her linen. Did anyone here think to ask her?",
                              "Suppose that he did come for her. He has been here two years, and nobody made him fast."],
                     won=f"She must be told today, and gently. I would rather it were not {B}.",
                     held="She was standing at the back the whole time. Nobody turned round.",
                     soured="You broke that as if it were a contract for wool.",
                     arrange=dict(skill="diplomacy", price="name", label="Tell her myself, in private.",
                                  tip="You speak to the bride alone, before it is said in court",
                                  yes=f"I told {DINAH} myself, in private, before it was said aloud. JUDGE had waited on the stairs, and signed when I came down.",
                                  no=f"I told {DINAH} myself, in private, before it was said aloud. JUDGE asked what she had said to me, and I had to repeat it."),
                     party=dict(who="a", winner="b",
                                accept=f"{A} was at prayers the next morning, in his usual place.",
                                peace=f"{B} moved over to make room for him.",
                                more=f"{A} finished the shelves he had promised for her house, and left them at the gate.",
                                grief=f"{A} is gone before the last blessing every time, so as not to meet her on the steps.",
                                effect="kehillah_din_cost_opinion_effect = { WHO = scope:kbd_litigant_a }")),
                 outcome="The betrothal is undone. " + A + " may stay in the community, but not as " + DINAH + "’s husband, and both of them blame the court.",
                 gain=["kehillah_din_gain_strict_effect = yes",
                       "kehillah_din_gain_opinion_effect = { WHO = scope:kbd_litigant_b }"],
                 cost=["kehillah_din_case114_betrothal_ends_effect = yes",
                       "kehillah_din_cost_opinion_effect = { WHO = scope:kbd_litigant_a }",
                       "kehillah_din_cost_opinion_effect = { WHO = scope:kbd_bride }"]),
        ],
    ),
]
