"""The seventy-seven older Bet Din cases, kept as text only (2026-12-31).

NOTHING READS THIS FILE. These cases were written before the case flow (docs/implementation/2026-12-31-bet-din-case-flow-default.md):
one screen a case, with two or three answers. They had not been drawn since 2026-12-22, and their events were removed on 2026-12-31.
What is here is all that was written for them, so that any of them can be made a case of the flow later: give it the fields of
scripts/kehillah_din_ruling_cases_data*.py (its flow= texts, its topics, gains and costs), under its old number, and run the generators.

n         the number the case had, which no other case may take
topics    what it is about, first and second (scripts/kehillah_din_topics.py)
desc      the case as the judge read it
answers   the rulings he could give
outcomes  what was told once the court had ruled, in the order of the answers
source    the hover of the underlined word in desc
more      whatever else its closing could say, under the name it had there: a fact that came out, a different ending
"""
CASES = [
    dict(
        n=1,
        title='A Dowry Beyond Reach',
        topics=('marriage', 'maintenance'),
        desc="[kbd_litigant_a.GetFirstName]'s father promised [kbd_litigant_b.GetFirstName]'s family a #tooltip:kehillah_din_source_1 #L dowry#!#! when the match was made. His harvest has since failed and he can pay only half. [kbd_litigant_b.GetFirstName]'s family refuses to set a wedding day until it has the rest. The bride asks not to be kept waiting for a debt that is her father's.\n\nThe court must decide whether the full dowry is owed before the wedding.",
        answers=[
            "Hold [kbd_litigant_a.GetFirstName]'s family to the letter of the agreement.",
            'Settle on a smaller dowry that both families accept.',
        ],
        outcomes=[
            "The bride's father owes the full dowry. The wedding waits until it is paid.",
            'The families agree on a smaller dowry and set a wedding day.',
        ],
        more={
            'great.tt': 'The judges explain their reasons, and both sides accept them',
            'good.tt': 'The judges explain their reasons',
            'poor.tt': 'The judges do not explain their reasons well',
        },
        source={
            'hover': '#T Source#!\nThe Talmud (Ketubot 109a): a bride whose father cannot pay the dowry he promised may say, my father made the promise; marry me or release me.',
        },
    ),
    dict(
        n=3,
        title='The Second Wife',
        topics=('marriage', 'cherem'),
        desc='A merchant has taken a second wife. His first wife says he no longer gives her enough food and clothing, and she asks for the #tooltip:kehillah_din_source_3 #L maintenance#!#! he owes her. Her relatives ask for more: a ban on second marriages for the whole community. The merchant answers that he has broken no law.\n\nThe court must decide whether to issue the ban, or only to hold him to what he owes his first wife.',
        answers=[
            'Forbid any man of this community from taking a second wife.',
            "Issue no ban. Hold him to his first wife's maintenance.",
        ],
        outcomes=[
            'The court calls for a ban on second marriages, but its argument is too weak for the community to accept it.',
            'The court issues no ban. The merchant must give his first wife the food and clothing that he owes her.',
        ],
        more={
            'herem.tt': "Every marriage contract written in this community will include the husband's oath not to take a second wife",
            'good.tt': 'The judges explain their reasons',
            'poor.tt': 'The judges do not explain their reasons well',
            'outcome_1_great': "The court bans second marriages in this community. Every marriage contract written here will include the husband's oath not to take a second wife.",
        },
        source={
            'hover': '#T Source#!\nThe Mekhilta: a second marriage does not reduce what a man owes his first wife.',
        },
    ),
    dict(
        n=6,
        title="The Silversmiths' Quarrel",
        topics=('damages', 'witnesses'),
        desc="A mob broke into [kbd_litigant_a.GetFirstName]'s silver shop and carried off the stock. A witness heard someone in the crowd shout the name of [kbd_litigant_b.GetFirstName], a rival silversmith. [kbd_litigant_a.GetFirstName] says [kbd_litigant_b.GetFirstName] sent the mob, and demands payment. [kbd_litigant_b.GetFirstName] denies it.\n\nThe court must decide whether this #tooltip:kehillah_din_source_6 #L claim#!#! is proved.",
        answers=[
            'Rule it mesirah: a Jew handed over to a mob by another.',
            'Rule it gerama: indirect damage, which must be paid for.',
            'Dismiss the charge. A shouted name proves nothing.',
        ],
        outcomes=[
            'The court rules that [kbd_litigant_b.GetFirstName] sent the mob. [kbd_litigant_b.GetSheHe|U] is placed in [kehillah_cherem|E] and must pay for the loss.',
            'The court rules that [kbd_litigant_b.GetFirstName] caused the damage without intending it, and must pay for the loss.',
            'The charge is not proved. No one pays for the damage to the shop.',
        ],
        more={
            'great.tt': 'The judges explain their reasons, and both sides accept them',
            'good.tt': 'The judges explain their reasons',
            'poor.tt': 'The judges do not explain their reasons well',
            'mesirah.tt': '[kbd_litigant_b.GetFirstName] is placed in cherem as an informer, and must pay [kbd_litigant_a.GetFirstName] for the loss',
            'gerama.tt': '[kbd_litigant_b.GetFirstName] must pay [kbd_litigant_a.GetFirstName] for the loss',
            'dismissed.tt': 'The charge is dismissed, and [kbd_litigant_a.GetFirstName] is paid nothing',
        },
        source={
            'hover': '#T Source#!\nThe Talmud (Bava Kamma 46a): the one who claims from another must bring the proof.',
        },
    ),
    dict(
        n=8,
        title='The Charity Chest',
        topics=('charity', 'offices'),
        desc='[kbd_litigant_a.GetFirstName] both collects money for the poor and decides who receives it. [kbd_litigant_b.GetFirstName], a donor, has stopped giving until the accounts are shown. [kbd_litigant_a.GetFirstName] refuses to show them, because they name the families who live on charity.\n\nThe court must decide who may handle the #tooltip:kehillah_din_source_8 #L charity fund#!#!.',
        answers=[
            'Appoint separate collectors and distributors.',
            "Pay for this week's bread and examine the accounts in private.",
            'Leave the collector in charge.',
        ],
        outcomes=[
            'Two people will collect the fund and three others will distribute it. The accounts are examined in the meantime.',
            "The community pays for this week's bread. The court examines the accounts in private.",
            'The collector keeps the fund. Some donors go on refusing to give.',
        ],
        more={
            'outcome_2_unfunded': "The court promised to pay for this week's bread, but there is no money. The families receive nothing.",
        },
        source={
            'hover': '#T Source#!\nThe Talmud (Bava Batra 8b): two collect for the charity fund, and three distribute it.',
        },
    ),
    dict(
        n=9,
        title='A Shared Courtyard',
        topics=('neighbours', None),
        desc="The screen that divided the courtyard between [kbd_litigant_a.GetFirstName]'s house and [kbd_litigant_b.GetFirstName]'s has fallen down. Each household can now see into the other. [kbd_litigant_a.GetFirstName] wants a stone wall and asks [kbd_litigant_b.GetFirstName] to pay half. [kbd_litigant_b.GetFirstName] says a wall costs more than the household can afford.\n\nThe court must decide what #tooltip:kehillah_din_source_9 #L partition#!#! the two owe each other, and who pays for it.",
        answers=[
            'Divide the cost of a proper partition.',
            'Arrange a cheaper screen by agreement.',
            'Require no new partition.',
        ],
        outcomes=[
            'The two households share the cost of a stone wall.',
            'The two households put up another screen, which costs less than a wall.',
            'No one has to build anything. Each household can still see into the other.',
        ],
        more={
            'quality_great': '\n\nThe judges explain their reasons, and both households accept them.',
            'quality_good': '\n\nThe judges explain their reasons. Both households will comply.',
            'quality_poor': '\n\nThe judges do not explain their reasons well, and both households leave dissatisfied.',
        },
        source={
            'hover': '#T Source#!\nThe Talmud (Bava Batra 2b) asks whether being seen by a neighbor counts as damage.',
        },
    ),
    dict(
        n=10,
        title='The Schoolroom Next Door',
        topics=('neighbours', 'schools'),
        desc="[kbd_litigant_a.GetFirstName] teaches children in a room on a shared courtyard. The pupils wait outside [kbd_litigant_b.GetFirstName]'s door every morning, and [kbd_litigant_b.GetFirstName] asks the court to close the #tooltip:kehillah_din_source_10 #L schoolroom#!#!. [kbd_litigant_a.GetFirstName] says several of the children have no other teacher.\n\nThe court must decide whether the lessons may stay in the courtyard.",
        answers=[
            "Keep the schoolroom, but the pupils may not wait at the neighbor's door.",
            'Find another room at communal expense.',
            'Close the schoolroom in this courtyard.',
        ],
        outcomes=[
            "The schoolroom stays open. [kbd_litigant_a.GetFirstName] must keep the waiting pupils away from [kbd_litigant_b.GetFirstName]'s door.",
            'The community pays for a room elsewhere. The lessons continue there.',
            'The schoolroom closes. The children who studied there have no teacher for now.',
        ],
        source={
            'hover': '#T Source#!\nThe Talmud (Bava Batra 21a) discusses when neighbors may object to a schoolroom in their courtyard.',
        },
    ),
    dict(
        n=12,
        title='The Shabbat Passage',
        topics=('shabbat', 'neighbours'),
        desc='On Shabbat nothing may be carried through an alley unless its #tooltip:kehillah_din_source_12 #L entrance#!#! is marked off like a doorway. This one was, and the families who live there carry their food through it. Then builders widened the entrance. [kbd_litigant_a.GetFirstName] says the families should go on as before. [kbd_litigant_b.GetFirstName], who owns the wall beside it, will not let anyone fix a beam to the stone.\n\nThe court must decide whether the families may still carry there, and who must repair the entrance.',
        answers=[
            'Measure the entrance and pay for a proper doorway.',
            'Stop carrying there until a new entrance is agreed.',
            'Let the families use the alley as before.',
        ],
        outcomes=[
            "The entrance is measured and a proper doorway built at the community's expense. The families may carry again.",
            'The families stop carrying through the alley until the entrance is repaired.',
            'The families go on carrying. The entrance is not repaired.',
        ],
        source={
            'hover': '#T Source#!\nThe Mishnah (Eruvin 1:1): how high and how wide the entrance of an alley may be, if people are to carry through it on Shabbat.',
        },
    ),
    dict(
        n=17,
        title='The Rented House of the Orphans',
        topics=('trade', 'inheritance'),
        desc='[kbd_litigant_a.GetFirstName] represents the guardians of orphans who own a house. [kbd_litigant_b.GetFirstName] offers to #tooltip:kehillah_din_source_17 #L rent#!#! it, and pledges a workshop as security in case the rent is not paid. No one has checked that [kbd_litigant_b.GetFirstName] owns the workshop. The orphans live on the rent.\n\nThe court must decide whether to accept the lease.',
        answers=[
            'Accept the lease and the pledge as offered.',
            'Check who owns the workshop, then write the lease in two copies.',
            'Refuse this lease and look for another tenant.',
        ],
        outcomes=[
            'The lease is signed and the rent begins. The ownership of the workshop was not checked.',
            'The court checks the workshop, and writes the rent and the pledge into two copies of the lease.',
            'The court refuses the lease. The house stands empty until another tenant is found.',
        ],
        more={
            'security_gap': '\n\nThe workshop turns out to belong to someone else.',
            'security_sound': "\n\nThe workshop is [kbd_litigant_b.GetFirstName]'s own.",
        },
        source={
            'hover': '#T Source#!\nThe Cairo Genizah keeps a record of a case like this one: a court secured the rent of a house that orphans had inherited with a pledged sugar workshop, and had the agreement copied (T-S 12.554).',
        },
    ),
    dict(
        n=19,
        title="The Baker's Missing Capital",
        topics=('trade', 'loans'),
        desc='[kbd_litigant_a.GetFirstName] and [kbd_litigant_b.GetFirstName] are partners in a bakery. Their #tooltip:kehillah_din_source_19 #L capital is gone#!#! and their grain supplier has not been paid. [kbd_litigant_a.GetFirstName] says [kbd_litigant_b.GetFirstName] should bear the debt. [kbd_litigant_b.GetFirstName] says that poor sales used up the money. The account book stops before the last delivery.\n\nThe court must decide which partner owes the supplier.',
        answers=[
            'Pay the supplier, and charge the debt to the second partner.',
            "Pay the supplier a part, and audit the partners' accounts.",
            'Split the debt evenly and end the partnership.',
        ],
        outcomes=[
            'The community pays the supplier, and [kbd_litigant_b.GetFirstName] must repay it. The accounts were not examined.',
            'The supplier is paid a part of the debt. An auditor compares the deliveries with the money each partner took out.',
            'Each partner pays half and the bakery closes.',
        ],
        more={
            'fact_true': 'The audit finds money that [kbd_litigant_a.GetFirstName] took out and never recorded.',
            'fact_false': "The books agree with the supplier's receipts. [kbd_litigant_a.GetFirstName] took out nothing.",
        },
        source={
            'hover': '#T Source#!\nThe Cairo Genizah keeps a record of a case like this one: the partners of a bakery settled their quarrel over the capital they had lost (ENA 4011.56).',
        },
    ),
    dict(
        n=20,
        title='The Taxpayer Between Two Communities',
        topics=('taxes', None),
        desc='[kbd_litigant_a.GetFirstName] collects taxes for this community and asks [kbd_litigant_b.GetFirstName], a newcomer, for a household levy. [kbd_litigant_b.GetFirstName] says it was #tooltip:kehillah_din_source_20 #L already paid#!#! in the town [kbd_litigant_b.GetFirstName] came from, but the receipt is in a chest still on the road.\n\nThe court must decide whether [kbd_litigant_b.GetFirstName] owes the levy here as well.',
        answers=[
            'Charge the newcomer the full levy.',
            'Cover the urgent costs, and write to the other town for its record.',
            'Accept a smaller payment and close the matter.',
        ],
        outcomes=[
            'The full levy stands. The community covers it for now.',
            'The community covers the urgent costs, and the court writes to the other town.',
            '[kbd_litigant_b.GetFirstName] pays a smaller sum. Neither town may ask again.',
        ],
        more={
            'fact_true': 'The other town confirms that [kbd_litigant_b.GetFirstName] paid the levy there.',
            'fact_false': 'The other town has no record of a payment.',
        },
        source={
            'hover': '#T Source#!\nIn 1346, scholars wrote eight responsa on whether a man who had moved between Gerona and Perpignan still owed a tax.',
        },
    ),
    dict(
        n=22,
        title='The Synagogue Roof and the Sacred Fund',
        topics=('synagogue', 'charity'),
        desc='The synagogue roof leaks and the rains are near. [kbd_litigant_a.GetFirstName] asks that it be repaired from a #tooltip:kehillah_din_source_22 #L fund#!#! that [kbd_litigant_b.GetFirstName] keeps. [kbd_litigant_b.GetFirstName] says the donor may have given the money for the poor. The deed is held elsewhere.\n\nThe court must decide whether the fund may pay for the roof.',
        answers=[
            'Repair the roof from the fund.',
            'Patch the roof for now, and read the deed.',
            'Leave the fund alone, and ask households to pay for the roof.',
        ],
        outcomes=[
            'The roof is repaired from the fund. The deed was not read first.',
            'The roof is patched. The court sends for the deed before it touches the fund.',
            'The fund stays closed. The roof leaks until households have paid for the repair.',
        ],
        more={
            'fact_true': 'The deed keeps the money for the poor.',
            'fact_false': 'The deed allows repairs to the synagogue.',
        },
        source={
            'hover': '#T Source#!\nThe Cairo Genizah keeps a record of a case like this one: a letter from Ascalon deals with synagogue repairs and the money of an endowment (T-S 8J41.11).\nThe Mishnah (Megillah 3:1): what may be bought with the money when holy property is sold.',
        },
    ),
    dict(
        n=24,
        title='The Caravan That Returned Empty',
        topics=('trade', 'oaths'),
        desc="[kbd_litigant_a.GetFirstName] took [kbd_litigant_b.GetFirstName]'s money on a trading journey and came back #tooltip:kehillah_din_source_24 #L almost empty-handed#!#!. [kbd_litigant_a.GetFirstName] says the goods sold badly. [kbd_litigant_b.GetFirstName] accuses [kbd_litigant_a.GetFirstName] of keeping a part of the sales. The record lists what was loaded, but not everything that was sold.\n\nThe court must decide whether [kbd_litigant_a.GetFirstName] owes [kbd_litigant_b.GetFirstName] anything.",
        answers=[
            "Clear the trader, and make up a part of the investor's loss.",
            'Pay the investor a part, and trace the sales along the route.',
            'Order the trader to repay the investor in full.',
        ],
        outcomes=[
            '[kbd_litigant_a.GetFirstName] owes nothing. The community pays [kbd_litigant_b.GetFirstName] a part of the loss.',
            'The community pays [kbd_litigant_b.GetFirstName] a part of the claim. The court writes to the towns where the caravan stopped.',
            '[kbd_litigant_a.GetFirstName] must repay everything [kbd_litigant_b.GetFirstName] put in.',
        ],
        more={
            'fact_true': "A buyer's receipt shows a sale that [kbd_litigant_a.GetFirstName] never reported.",
            'fact_false': 'The receipts confirm that the journey lost money.',
        },
        source={
            'hover': '#T Source#!\nThe Cairo Genizah keeps a record of a case like this one: two brothers gave an account of what their trading partnership had earned (T-S 28.17).',
        },
    ),
    dict(
        n=25,
        title="The Wife's Goods",
        topics=('marriage', 'loans'),
        desc="[kbd_litigant_a.GetFirstName] lent money to a man who has not repaid it, and asks the court for goods from his house. [kbd_litigant_b.GetFirstName] speaks for the man's wife. She says the goods came with her into the marriage, are #tooltip:kehillah_din_source_25 #L her own property#!#!, and were never pledged for the loan.\n\nThe court must decide whether her goods can be taken for her husband's debt.",
        answers=[
            'Give the goods to the lender.',
            'Hold the goods, and read the marriage inventory.',
            'Leave the goods with the wife, and pay the lender a part.',
        ],
        outcomes=[
            'The lender takes the goods. The wife still says that they were hers.',
            'The court holds the goods while it reads the inventory and hears the witnesses.',
            'The wife keeps the goods. The community pays the lender a part of the debt.',
        ],
        more={
            'fact_true': 'The witnesses confirm that the goods belonged to the wife alone.',
            'fact_false': 'The inventory shows that the goods were pledged for the loan.',
        },
        source={
            'hover': "#T Source#!\nRabbi Meir of Rothenburg answered a question about a wife whose property was drawn into a dispute between two Jewish merchants.\nThe Mishnah (Ketubot 9:1): what a husband may still claim from his wife's property after he has renounced it.",
        },
    ),
    dict(
        n=26,
        title='The Uncle Who Controls the Estate',
        topics=('inheritance', 'maintenance'),
        desc='[kbd_litigant_a.GetFirstName] speaks for a man who manages the estate of his orphaned nephews and nieces. It earns #tooltip:kehillah_din_source_26 #L rent and income from silk#!#!. [kbd_litigant_b.GetFirstName] speaks for their widowed mother, who says the money he promised for their food has not come. His books show nothing missing, but some tenants say they paid more than he wrote down.\n\nThe court must decide whether to trust the uncle with the estate.',
        answers=[
            "Accept the uncle's books and dismiss the complaint.",
            'Support the children for now, and question the tenants.',
            'Remove the uncle at once.',
        ],
        outcomes=[
            'The uncle keeps the estate. The mother must wait for his next payment.',
            "The community feeds the children while the court compares the tenants' payments with the books.",
            'The uncle is removed, and the estate passes to a new guardian.',
        ],
        more={
            'fact_true': "The tenants' receipts show rent that the uncle left out of his books.",
            'fact_false': "The tenants' receipts agree with the uncle's books.",
        },
        source={
            'hover': "#T Source#!\nThe Cairo Genizah keeps a record of a case like this one: in January 1151, after a widow's petition, an uncle undertook to support her orphaned children from rent and the profits of silk (Bodl. MS heb. a 3/5).",
        },
    ),
    dict(
        n=30,
        title="The Scholar's Unpaid Salary",
        topics=('wages', 'schools'),
        desc="[kbd_litigant_a.GetFirstName] speaks for the officers of the community, who stopped a #tooltip:kehillah_din_source_30 #L teacher's wages#!#! after parents complained of missed lessons. [kbd_litigant_b.GetFirstName] speaks for the teacher, who says only a few days were lost, all to illness.\n\nThe court must decide how much the teacher is owed.",
        answers=[
            'Pay nothing, and hire another teacher.',
            'Pay a part now, and ask the parents and pupils how many lessons were held.',
            'Pay the full wage and keep the teacher.',
        ],
        outcomes=[
            'The teacher is paid nothing. The officers look for another.',
            'The teacher is paid a part of the wage while the court counts the lessons.',
            'The teacher is paid in full and stays for another term.',
        ],
        more={
            'fact_true': 'The pupils confirm that most of the lessons were held.',
            'fact_false': 'The teacher missed several weeks and sent no substitute.',
        },
        source={
            'hover': '#T Source#!\nThe Mishnah (Bava Metzia 7:1): an employer may not demand hours that local custom does not allow.',
        },
    ),
    dict(
        n=34,
        title='The Rumor Against the Slaughterer',
        topics=('kashrut', 'damages'),
        desc="[kbd_litigant_a.GetFirstName] speaks for the community's #tooltip:kehillah_din_source_34 #L slaughterer#!#!, who has lost customers since [kbd_litigant_b.GetFirstName], a butcher, told people that his knife is unfit. [kbd_litigant_b.GetFirstName] says the bad cut was seen in the open market. No one kept the carcass.\n\nThe court must decide whether to clear the slaughterer.",
        answers=[
            'Clear the slaughterer and rebuke the butcher.',
            'Inspect the knife, and hear those who were at the market.',
            'Suspend the slaughterer.',
        ],
        outcomes=[
            'The slaughterer is cleared. [kbd_litigant_b.GetFirstName] is ordered to stop repeating the charge.',
            'The court inspects the knife and hears the witnesses.',
            'The slaughterer is suspended, and someone else takes over the work.',
        ],
        more={
            'fact_true': 'The inspection finds a flaw in the knife.',
            'fact_false': 'The knife is sound, and the witnesses disagree about what they saw.',
        },
        source={
            'hover': '#T Source#!\nThe Mishnah (Chullin 1:1): who is fit to slaughter.',
        },
    ),
    dict(
        n=35,
        title="The Estate's Hidden Vineyard",
        topics=('inheritance', 'witnesses'),
        desc='[kbd_litigant_a.GetFirstName] speaks for a man who says his late father gave him a #tooltip:kehillah_din_source_35 #L vineyard#!#!. He holds the key and has paid the workers, but he has no deed. [kbd_litigant_b.GetFirstName] speaks for his brothers and sisters, who found the vineyard missing from the list of the estate. The harvest is near.\n\nThe court must decide whose vineyard it is.',
        answers=[
            'Give the vineyard to the son who claims it.',
            'Hold the harvest, and look for witnesses to the gift.',
            'Divide the vineyard among all of the heirs.',
        ],
        outcomes=[
            'The son receives the vineyard and its harvest.',
            'The court holds the harvest for the estate and calls the witnesses whom he named.',
            'The vineyard is divided among the heirs.',
        ],
        more={
            'fact_true': 'No witness or deed supports the gift.',
            'fact_false': 'Two witnesses confirm that the father gave it to him.',
        },
        source={
            'hover': '#T Source#!\nThe Mishnah (Bava Batra 3:1): when long possession of land counts as proof of ownership.',
        },
    ),
    dict(
        n=36,
        title='The Promise to a Cousin',
        topics=('inheritance', 'maintenance'),
        desc="A man has died, and his disabled cousin says that the dead man promised to support him for life. [kbd_litigant_b.GetFirstName] speaks for the cousin, who has nowhere to live this winter. [kbd_litigant_a.GetFirstName] speaks for the dead man's children. They will give the cousin something now, but they do not want to pay for him out of the estate as long as he lives.\n\nThe court must decide whether the promise binds the estate.",
        answers=[
            'Order one payment and no more.',
            'Shelter the cousin for now, and look for proof of the promise.',
            'Order the estate to support the cousin for life.',
        ],
        outcomes=[
            'The cousin receives one payment. The estate owes nothing more.',
            'The cousin is given shelter while the court questions those who knew of the promise.',
            'The estate must support the cousin for life.',
        ],
        more={
            'fact_true': 'A witness and an entry in the accounts confirm the promise.',
            'fact_false': 'No one can confirm the promise, and the estate is in debt.',
        },
    ),
    dict(
        n=38,
        title='The Mended Pearl',
        topics=('trade', None),
        desc='[kbd_litigant_a.GetFirstName] sold [kbd_litigant_b.GetFirstName] a pearl. [kbd_litigant_b.GetFirstName] says it was #tooltip:kehillah_din_source_38 #L sold as flawless#!#!, and that lamplight later showed where it had been broken and joined. [kbd_litigant_a.GetFirstName] answers that the join was plain to see. [kbd_litigant_b.GetFirstName] wants the money back.\n\nThe court must decide whether the sale stands.',
        answers=[
            'Uphold the sale.',
            'Have other merchants examine the pearl.',
            'Cancel the sale and return the money.',
        ],
        outcomes=[
            'The sale stands and [kbd_litigant_b.GetFirstName] keeps the pearl.',
            'The court holds the pearl until two merchants have examined it.',
            'The sale is canceled and [kbd_litigant_b.GetFirstName] gets the money back.',
        ],
        more={
            'fact_true': 'The join had been hidden under a coating.',
            'fact_false': 'The join was plain to see, and [kbd_litigant_a.GetFirstName] had mentioned it.',
        },
        source={
            'hover': '#T Source#!\nThe Mishnah (Bava Metzia 4:11): a seller may not mix one kind of produce with another.',
        },
    ),
    dict(
        n=39,
        title='The Salt Monopoly',
        topics=('trade', 'kingdom'),
        desc='[kbd_litigant_a.GetFirstName] speaks for a merchant whom the ruler has granted the sole right to sell salt. [kbd_litigant_b.GetFirstName] speaks for the other salt sellers, whose stalls have been shut. The grant may cover one season or several. No one agrees on how to read it.\n\nThe court must decide who may sell salt.',
        answers=[
            "Uphold the merchant's sole right.",
            'Let the others sell for now, and read the grant with witnesses.',
            'Set the grant aside and open every stall.',
        ],
        outcomes=[
            'The other stalls stay shut.',
            'The other sellers may trade while the court reads the grant.',
            'Every seller may trade again.',
        ],
        more={
            'fact_true': 'The grant covered one season, and that season is over.',
            'fact_false': 'The grant covers this season.',
        },
    ),
    dict(
        n=40,
        title='The Broken Olive Press',
        topics=('damages', 'trade'),
        desc='[kbd_litigant_b.GetFirstName] #tooltip:kehillah_din_source_40 #L rented#!#! an olive press from [kbd_litigant_a.GetFirstName] for the harvest, and its axle broke halfway through. [kbd_litigant_a.GetFirstName] says [kbd_litigant_b.GetFirstName] overloaded it. [kbd_litigant_b.GetFirstName] says the wood was already cracked. The olives will spoil if the press stands idle.\n\nThe court must decide who pays for the repair.',
        answers=[
            'Charge the renter for a new axle.',
            'Repair the press now, and have a woodworker examine the axle.',
            'Charge the owner for a new axle.',
        ],
        outcomes=[
            '[kbd_litigant_b.GetFirstName] pays for a new axle.',
            'The community pays for the repair. A woodworker examines the broken axle.',
            '[kbd_litigant_a.GetFirstName] pays for a new axle.',
        ],
        more={
            'fact_true': 'The axle had an old crack inside.',
            'fact_false': '[kbd_litigant_b.GetFirstName] had loaded the press past the agreed weight.',
        },
        source={
            'hover': '#T Source#!\nThe Mishnah (Bava Metzia 8:9): what an owner owes when a rented house collapses.',
        },
    ),
    dict(
        n=41,
        title='The Shared Well',
        topics=('neighbours', None),
        desc='[kbd_litigant_a.GetFirstName] speaks for the households that pay for the upkeep of a #tooltip:kehillah_din_source_41 #L well#!#! in their courtyard. [kbd_litigant_b.GetFirstName] keeps a shop next door and draws water from the well too. The well has begun to run dry. [kbd_litigant_b.GetFirstName] says an old agreement gives the shop a right to it.\n\nThe court must decide whether the shop may use the well.',
        answers=[
            'Forbid the shop to use the well.',
            'Measure what each side draws, and look for the agreement.',
            'Let the shop draw as much as it likes.',
        ],
        outcomes=[
            'The shop may not use the well. The households pay for its repair.',
            'The court measures what each side draws while it looks for the agreement.',
            'The shop may draw freely. The households still pay for the upkeep.',
        ],
        more={
            'fact_true': 'The agreement gives the shop a fixed share of the water.',
            'fact_false': 'The agreement gives the water to the households alone.',
        },
        source={
            'hover': "#T Source#!\nThe Mishnah (Bava Batra 2:11): how far a tree must stand from a neighbor's cistern.",
        },
    ),
    dict(
        n=42,
        title='The Smoke From the Bakery',
        topics=('neighbours', None),
        desc='[kbd_litigant_a.GetFirstName] has put a larger oven into a #tooltip:kehillah_din_source_42 #L bakery#!#!. [kbd_litigant_b.GetFirstName] speaks for the neighbors, whose rooms now fill with smoke. [kbd_litigant_a.GetFirstName] says the bakery was there first. A mason has offered to build a flue, but cannot promise that it will help.\n\nThe court must decide whether the new oven may stay.',
        answers=[
            'Let the oven stay as it is.',
            'Build the flue, and see whether the rooms clear.',
            'Close the new oven.',
        ],
        outcomes=[
            'The oven stays, and so does the smoke.',
            'The community pays for the flue. The court will visit the rooms on a baking day.',
            'The new oven is closed. [kbd_litigant_a.GetFirstName] goes back to the old one.',
        ],
        more={
            'fact_true': 'The flue does not clear the smoke.',
            'fact_false': 'The flue clears the smoke.',
        },
        source={
            'hover': "#T Source#!\nThe Mishnah (Bava Batra 2:3): no one may open a baker's or a dyer's shop beneath a neighbor's storeroom.",
        },
    ),
    dict(
        n=43,
        title="The Poor Man's Wedding Contribution",
        topics=('charity', 'taxes'),
        desc='[kbd_litigant_a.GetFirstName] asks every household to give money for a wedding in a prominent family, and says the honor of the community is at stake. [kbd_litigant_b.GetFirstName] speaks for poorer neighbors who cannot afford it and say the family should pay for its own feast.\n\nThe court must decide whether the collection is binding.',
        answers=[
            'Make every household pay.',
            'Pay for a modest meal, and find out what was promised.',
            'Forbid the collection.',
        ],
        outcomes=[
            'Every household must pay its share of the wedding.',
            'The community pays for a modest meal. The court asks to see the pledge.',
            'No one has to pay. The family bears the cost of the feast.',
        ],
        more={
            'fact_true': 'The family alone had promised to pay.',
            'fact_false': 'The whole community had promised, for its poor couples as well.',
        },
    ),
    dict(
        n=45,
        title="The Physician's Tax Relief",
        topics=('taxes', None),
        desc="[kbd_litigant_a.GetFirstName], a physician, treats the poor without pay and asks to be excused from this year's #tooltip:kehillah_din_source_45 #L levy#!#! in return. [kbd_litigant_b.GetFirstName] speaks for the assessors, who say that the work cannot be measured and that others would have to pay the difference.\n\nThe court must decide whether the physician pays.",
        answers=[
            'Excuse the physician from the levy.',
            'Lower the levy for now, and ask the patients.',
            'Charge the physician the full levy.',
        ],
        outcomes=[
            'The physician pays nothing this year.',
            'The physician pays less while the court asks the patients who was treated without pay.',
            'The physician pays the full levy.',
        ],
        more={
            'fact_true': 'Some patients did pay, and others on the list were never treated.',
            'fact_false': 'The patients confirm that the physician treats the poor without pay.',
        },
        source={
            'hover': '#T Source#!\nThe Mishnah (Bava Batra 1:5): the residents of a town may compel one another to pay for its wall, its gates and their bar.',
        },
    ),
    dict(
        n=46,
        title='The Restricted Relief Fund',
        topics=('charity', None),
        desc='The town is under siege and children are hungry. [kbd_litigant_a.GetFirstName] asks to feed them from a fund that [kbd_litigant_b.GetFirstName] keeps. [kbd_litigant_b.GetFirstName] says the donor gave it for widows, who also need bread. No one has read the deed since the siege began.\n\nThe court must decide whether the fund may feed the children.',
        answers=[
            'Open the fund to every hungry child.',
            'Feed the children from the general stores, and read the deed.',
            'Keep the fund for widows alone.',
        ],
        outcomes=[
            "The children are fed from the widows' fund.",
            'The children are fed from the general stores while the court reads the deed.',
            'The fund feeds widows and no one else.',
        ],
        more={
            'fact_true': 'The deed names widows only.',
            'fact_false': 'The deed allows help to anyone in an emergency.',
        },
    ),
    dict(
        n=48,
        title="The Elders' Secret Assessment",
        topics=('taxes', 'offices'),
        desc='[kbd_litigant_a.GetFirstName] speaks for the assessors, who divided an emergency #tooltip:kehillah_din_source_48 #L levy#!#! among the households and will not say how. [kbd_litigant_b.GetFirstName] speaks for households that were charged far more than they expected. The assessors say that an answer would reveal the private accounts of traders.\n\nThe court must decide whether the assessment stands.',
        answers=[
            'Collect the levy as it was assessed.',
            'Cover the urgent costs, and let independent elders check the list.',
            "Publish everyone's accounts and assess the levy again.",
        ],
        outcomes=[
            'Every household pays what it was charged.',
            'The community covers the urgent costs while independent elders check the list.',
            'The accounts are read out in public and a new list is drawn up.',
        ],
        more={
            'fact_true': 'The assessors charged their own friends too little.',
            'fact_false': 'The list follows the rule that the assessors had announced.',
        },
        source={
            'hover': '#T Source#!\nThe Mishnah (Bava Batra 1:5): the residents of a town may compel one another to pay for its wall, its gates and their bar.',
        },
    ),
    dict(
        n=49,
        title="The Envoy's Expenses",
        topics=('offices', 'kingdom'),
        desc='[kbd_litigant_a.GetFirstName] traveled to ask the ruler for protection, and spent more than the elders had allowed. [kbd_litigant_b.GetFirstName], the treasurer, refuses to pay the difference. The ruler did grant the protection.\n\nThe court must decide how much of the money [kbd_litigant_a.GetFirstName] gets back.',
        answers=[
            'Repay everything.',
            'Repay the plain necessities, and check the receipts.',
            'Repay only what was agreed.',
        ],
        outcomes=[
            '[kbd_litigant_a.GetFirstName] is repaid in full.',
            '[kbd_litigant_a.GetFirstName] is repaid for food and lodging. The court checks the other receipts.',
            '[kbd_litigant_a.GetFirstName] is repaid the agreed sum and bears the rest.',
        ],
        more={
            'fact_true': "Several of the costs were gifts to [kbd_litigant_a.GetFirstName]'s own friends.",
            'fact_false': 'The ruler kept [kbd_litigant_a.GetFirstName] waiting, and the stay cost more than planned.',
        },
    ),
    dict(
        n=50,
        title='The Tax Demanded Twice',
        topics=('kingdom', 'taxes'),
        desc="The ruler's new tax collector demands a tax that the community says it paid to the last one. [kbd_litigant_a.GetFirstName] wants to pay again before the collector seizes property. [kbd_litigant_b.GetFirstName] speaks for households that refuse to pay twice. The receipt is with a merchant abroad.\n\nThe court must decide whether to pay.",
        answers=[
            'Pay the tax again.',
            'Give the collector a pledge, and send for the receipt.',
            'Refuse to pay.',
        ],
        outcomes=[
            'The community pays the collector.',
            'The collector accepts a pledge while a messenger fetches the receipt.',
            'The community refuses. The collector will take the matter to the ruler.',
        ],
        more={
            'fact_true': 'The receipt is real, and it covers this tax.',
            'fact_false': 'The receipt is for another year.',
        },
    ),
    dict(
        n=51,
        title="The Newcomer's Stall",
        topics=('trade', 'kingdom'),
        desc="[kbd_litigant_b.GetFirstName], a newcomer, opened a stall to sell shoes. [kbd_litigant_a.GetFirstName] speaks for the town's shoemakers, who closed it. They say an old privilege reserves the trade for them. No one has read out the privilege.\n\nThe court must decide whether [kbd_litigant_b.GetFirstName] may sell here.",
        answers=[
            "Uphold the shoemakers' privilege.",
            'Let the newcomer sell for now, and read the privilege.',
            'Open the trade to everyone.',
        ],
        outcomes=[
            "[kbd_litigant_b.GetFirstName]'s stall stays closed.",
            '[kbd_litigant_b.GetFirstName] may sell while the court sends for the privilege.',
            'Anyone may sell shoes.',
        ],
        more={
            'fact_true': 'The privilege is about apprentices, not about sales.',
            'fact_false': "The privilege does reserve the trade for the town's shoemakers.",
        },
    ),
    dict(
        n=52,
        title='The Burned Ledger',
        topics=('taxes', 'witnesses'),
        desc="A fire destroyed the treasurer's record of who had paid this year's tax. [kbd_litigant_a.GetFirstName] speaks for the treasurer, who wants to collect it again. [kbd_litigant_b.GetFirstName] speaks for households that say they have paid. Some have receipts and others have #tooltip:kehillah_din_source_52 #L witnesses#!#! only.\n\nThe court must decide who still owes money.",
        answers=[
            'Collect the tax again from everyone.',
            'Hear those with receipts or witnesses, and rebuild the record.',
            "Cancel what is left of this year's tax.",
        ],
        outcomes=[
            'Every household must pay again.',
            'The community covers the urgent costs while the record is rebuilt.',
            'No one pays any more this year.',
        ],
        more={
            'fact_true': 'Several families show receipts from before the fire.',
            'fact_false': 'Much of the tax was still unpaid when the record burned.',
        },
        source={
            'hover': '#T Source#!\nThe Mishnah (Sanhedrin 3:6): how the witnesses to a claim are warned and questioned.',
        },
    ),
    dict(
        n=53,
        title='The Vote to Close the School',
        topics=('schools', 'offices'),
        desc="Rich families have voted to close the community's school and hire private teachers. [kbd_litigant_a.GetFirstName] speaks for them. [kbd_litigant_b.GetFirstName] speaks for parents who cannot pay a private teacher. No one has shown the court how many pupils the school still has.\n\nThe court must decide whether a majority may close the school.",
        answers=[
            'Close the school.',
            'Keep it open for a term, and count the pupils.',
            'Keep the school open for good.',
        ],
        outcomes=[
            'The school closes at the end of the week.',
            'The community pays for one more term. The court asks for the list of pupils.',
            'The school stays open and keeps its old budget.',
        ],
        more={
            'fact_true': 'The school is full, and its pupils have no other teacher.',
            'fact_false': 'Few pupils are left, and another school has opened nearby.',
        },
    ),
    dict(
        n=54,
        title='The Appointment by Hereditary Claim',
        topics=('offices', 'inheritance'),
        desc='A leader of the community has died. [kbd_litigant_a.GetFirstName] speaks for his son, who says the office is his by inheritance. [kbd_litigant_b.GetFirstName] speaks for the elders, who have chosen someone else. The founding charter would settle it, but no one has read it in years.\n\nThe court must decide who holds the office.',
        answers=[
            'Give the office to the son.',
            'Appoint someone for now, and read the charter.',
            "Give the office to the elders' choice.",
        ],
        outcomes=[
            "The son takes his father's office.",
            'Someone else keeps the seal while the court reads the charter.',
            "The elders' candidate takes the office.",
        ],
        more={
            'fact_true': 'The charter lets the elders choose.',
            'fact_false': "The charter gives the office to the founder's heirs.",
        },
    ),
    dict(
        n=55,
        title='The Rival Charitable Societies',
        topics=('charity', 'offices'),
        desc='A burial society has split in two, and both halves claim its #tooltip:kehillah_din_source_55 #L fund#!#!. [kbd_litigant_a.GetFirstName] speaks for the old society and [kbd_litigant_b.GetFirstName] for the new one. The deed names the trustees who control the money, and each side says that those men are its own.\n\nThe court must decide which society controls the fund.',
        answers=[
            'Give the fund to the old society.',
            "Pay for this month's burials, and read the deed.",
            'Give the fund to the new society.',
        ],
        outcomes=[
            'The old society controls the fund.',
            'The community pays for the burials while the court reads the deed.',
            'The new society controls the fund.',
        ],
        more={
            'fact_true': 'The trustees named in the deed left to found the new society.',
            'fact_false': 'The trustees named in the deed are still in the old society.',
        },
        source={
            'hover': '#T Source#!\nThe Talmud (Bava Batra 8b) discusses how a communal fund is collected, and who may change its purpose.',
        },
    ),
    dict(
        n=56,
        title='The Ransom Subscription',
        topics=('captives', 'charity'),
        desc="The community promised a captive's #tooltip:kehillah_din_source_56 #L ransom#!#!. [kbd_litigant_a.GetFirstName] speaks for donors who now say that they never bound themselves to pay. [kbd_litigant_b.GetFirstName] speaks for the collectors, who gave their word on the strength of those pledges. One page of the pledge book is in dispute.\n\nThe court must decide whether the donors must pay.",
        answers=[
            'Release the donors.',
            'Pay a part of the ransom now, and read the pledge book.',
            'Make the donors pay in full.',
        ],
        outcomes=[
            'The donors owe nothing. The collectors must find the money elsewhere.',
            'The community pays a part of the ransom while the court reads the pledges.',
            'Every donor in the book must pay what is written there.',
        ],
        more={
            'fact_true': 'The donors signed without any condition.',
            'fact_false': 'The donors signed on condition that others give the same, and no one else gave.',
        },
        source={
            'hover': '#T Source#!\nThe Mishnah (Gittin 4:6): captives are not redeemed for more than their worth, for the public good.',
        },
    ),
    dict(
        n=57,
        title="The Courtier's Sealed Privilege",
        topics=('kingdom', 'procedure'),
        desc='[kbd_litigant_a.GetFirstName], a courtier, owes a debt but shows a royal seal and says that no Jewish court may judge [kbd_litigant_a.GetFirstName]. [kbd_litigant_b.GetFirstName] speaks for the lender, who believes the seal is a copy. The lender wants a hearing this week.\n\nThe court must decide whether it may hear the case.',
        answers=[
            'Accept the seal and dismiss the case.',
            "Keep the claim open, and compare the seal with the ruler's records.",
            'Ignore the seal and hear the case.',
        ],
        outcomes=[
            'The case is dismissed.',
            'The claim stays open while the court has the seal compared.',
            "The court hears the case without [kbd_litigant_a.GetFirstName]'s consent.",
        ],
        more={
            'fact_true': "The seal does not match the one in the ruler's records.",
            'fact_false': 'The seal is real, and so is the privilege.',
        },
    ),
    dict(
        n=58,
        title="The Outsider's Appeal",
        topics=('procedure', None),
        desc='[kbd_litigant_a.GetFirstName] lost a case over a house and wants a scholar in another city to hear it again. [kbd_litigant_b.GetFirstName], who won, says the ruling is final and another hearing would cost more than the house. One page of the record is missing.\n\nThe court must decide whether to allow the appeal.',
        answers=[
            'Refuse the appeal and enforce the ruling.',
            'Wait, and find out what the missing page said.',
            'Hold a new hearing before other judges.',
        ],
        outcomes=[
            'The first ruling is enforced.',
            'The ruling is not enforced until the missing page has been rewritten from memory by those who were there.',
            'Other judges will hear the case from the beginning.',
        ],
        more={
            'fact_true': 'The first court never heard an important witness.',
            'fact_false': 'The first court heard both sides and wrote down its reasons.',
        },
    ),
    dict(
        n=59,
        title='The Community That Divided',
        topics=('loans', 'taxes'),
        desc='The community has split, and each half now keeps its own money. [kbd_litigant_a.GetFirstName] speaks for one half, which says the other should pay the debts from before the split. [kbd_litigant_b.GetFirstName] says both halves borrowed that money together.\n\nThe court must decide who pays the old debts.',
        answers=[
            'Charge the other side with the debts.',
            'Keep paying for now, and find out who agreed to each loan.',
            'Cancel all of the old debts.',
        ],
        outcomes=[
            "[kbd_litigant_b.GetFirstName]'s side must pay the old debts alone.",
            'Both sides go on paying while the court reads the loan contracts.',
            'The court declares the old debts void. The creditors have not agreed to it.',
        ],
        more={
            'fact_true': 'Both sides signed the loans.',
            'fact_false': "[kbd_litigant_b.GetFirstName]'s side alone borrowed the money, for its own hall.",
        },
    ),
    dict(
        n=60,
        title='The Drought Assessment',
        topics=('taxes', 'charity'),
        desc='A drought has ruined some of the farmers. The elders have put a #tooltip:kehillah_din_source_60 #L levy#!#! on landowners whose fields still have water. [kbd_litigant_a.GetFirstName] speaks for those landowners, who say they never voted for it. [kbd_litigant_b.GetFirstName] speaks for the farmers, who have no seed to plant.\n\nThe court must decide whether the elders could impose the levy.',
        answers=[
            'Cancel the levy and return the money.',
            "Give out seed now, and read the elders' mandate.",
            'Enforce the levy.',
        ],
        outcomes=[
            'The levy is canceled and the money returned.',
            "The community pays for the seed. The landowners are shown the elders' mandate.",
            'The landowners must pay the full levy.',
        ],
        more={
            'fact_true': 'The mandate lets the elders impose a levy after a drought.',
            'fact_false': 'The mandate requires a vote, and there was none.',
        },
        source={
            'hover': '#T Source#!\nThe Mishnah (Bava Batra 1:5): the residents of a town may compel one another to pay for its wall, its gates and their bar.',
        },
    ),
    dict(
        n=62,
        title='The Ruined Mezuzot',
        topics=('scribal', 'trade'),
        desc='[kbd_litigant_a.GetFirstName] sold mezuzot to several households. [kbd_litigant_b.GetFirstName] speaks for the buyers, who say the ink ran after the first rain, and that a mezuzah with a spoiled letter is not valid. [kbd_litigant_a.GetFirstName] blames damp doorposts. The buyers want their money back.\n\nThe court must decide whether the mezuzot were faulty when they were sold.',
        answers=[
            'Uphold the sales.',
            'Replace the worst ones, and test some that were never hung.',
            'Return the money, and bar the seller from the trade.',
        ],
        outcomes=[
            'The sales stand. The buyers must dry out their doorposts.',
            'The community replaces the ruined mezuzot. A scribe tests the ones that [kbd_litigant_a.GetFirstName] still has.',
            'Every buyer gets the money back. [kbd_litigant_a.GetFirstName] may no longer sell mezuzot.',
        ],
        more={
            'fact_true': 'The ink runs on the unused ones as well.',
            'fact_false': 'The unused ones are sound. A leaking roof ruined the others.',
        },
    ),
    dict(
        n=63,
        title="The Ritual Slaughterer's Apprentice",
        topics=('kashrut', None),
        desc='An #tooltip:kehillah_din_source_63 #L apprentice slaughterer#!#! killed a bird while the master was away. [kbd_litigant_a.GetFirstName] speaks for the apprentice, who says that the cut was clean. [kbd_litigant_b.GetFirstName] bought the bird, and asks whether it may be eaten, since no one had examined the cut.\n\nThe court must decide whether the bird is fit to eat.',
        answers=[
            "Accept the apprentice's word.",
            'Have the bird examined.',
            'Forbid the bird, and bar the apprentice from the work.',
        ],
        outcomes=[
            '[kbd_litigant_b.GetFirstName] may eat the bird.',
            'An examiner looks at the cut and asks what the apprentice has learned.',
            'The bird is forbidden. The apprentice may not slaughter again.',
        ],
        more={
            'fact_true': 'The examiner finds that the cut was not valid.',
            'fact_false': 'The examiner finds that the cut was valid.',
        },
        source={
            'hover': '#T Source#!\nThe Mishnah (Chullin 1:1): who is fit to slaughter.',
        },
    ),
    dict(
        n=64,
        title="The Community's Divided Eruv",
        topics=('shabbat', None),
        desc='The households of a courtyard rely on an #tooltip:kehillah_din_source_64 #L eruv#!#!, a boundary that lets them carry between their homes on Shabbat. [kbd_litigant_a.GetFirstName] says it was checked this week. [kbd_litigant_b.GetFirstName] says there is a gap where the carts pass.\n\nThe court must decide whether the families may carry this Shabbat.',
        answers=[
            'Rule the eruv valid.',
            'Inspect the gap, and repair it if need be.',
            'Forbid carrying this Shabbat.',
        ],
        outcomes=[
            'The families may carry. No one inspected the cart passage.',
            'An examiner walks the boundary and has any gap repaired.',
            'No one may carry between the homes this Shabbat.',
        ],
        more={
            'fact_true': 'The examiner finds a gap in the boundary.',
            'fact_false': 'The examiner finds no gap in the boundary.',
        },
        source={
            'hover': '#T Source#!\nThe Mishnah (Eruvin 1:1): how the entrance of a shared alley must be built, if people are to carry through it on Shabbat.',
        },
    ),
    dict(
        n=65,
        title='The Inherited Seat',
        topics=('synagogue', 'inheritance'),
        desc='[kbd_litigant_a.GetFirstName] says that [kbd_litigant_a.GetSheHe] inherited a seat of honor in the synagogue. [kbd_litigant_b.GetFirstName] speaks for members who want the seats of honor given out anew. The record shows that [kbd_litigant_a.GetFirstNamePossessive] family gave money, but not whether the money bought the seat.\n\nThe court must decide who sits there.',
        answers=[
            'Give the seat to the heir.',
            'Give the heir a seat for now, and read the terms of the gift.',
            'Give out all of the seats of honor anew.',
        ],
        outcomes=[
            'The seat goes to [kbd_litigant_a.GetFirstName].',
            '[kbd_litigant_a.GetFirstName] sits elsewhere while the court looks for the terms of the gift.',
            'All of the seats of honor are given out anew.',
        ],
        more={
            'fact_true': 'The gift was for the synagogue. It did not buy a seat.',
            'fact_false': 'The gift did buy the seat for the family.',
        },
    ),
    dict(
        n=70,
        title="The Torah Reader's Wage",
        topics=('wages', 'synagogue'),
        desc='The synagogue was closed for repairs during a holiday season. [kbd_litigant_a.GetFirstName] speaks for the officers, who refuse to pay the Torah reader for that time. [kbd_litigant_b.GetFirstName] speaks for the reader, who was ready to work and turned down other offers.\n\nThe court must decide whether the reader is paid for a season without readings.',
        answers=[
            'Pay nothing for the time the synagogue was closed.',
            'Pay a part now, and read the contract.',
            'Pay the full season.',
        ],
        outcomes=[
            'The reader is not paid for the time of the repairs.',
            'The reader is paid a part while the court reads the contract.',
            'The reader is paid in full.',
        ],
        more={
            'fact_true': 'The reader was in town and ready to read on every date.',
            'fact_false': 'The reader was out of town for a part of the season.',
        },
    ),
    dict(
        n=71,
        title='The Doubtful Fowl',
        topics=('kashrut', None),
        desc='[kbd_litigant_a.GetFirstName] sold a #tooltip:kehillah_din_source_71 #L slaughtered bird#!#! before the inspector had seen it. [kbd_litigant_b.GetFirstName], the buyer, found an injury on it and wants the money back, because an injured bird may be forbidden. [kbd_litigant_a.GetFirstName] says the mark means nothing.\n\nThe court must decide whether the bird is fit to eat.',
        answers=[
            'Uphold the sale.',
            'Have the inspector examine the bird.',
            'Forbid the bird and return the money.',
        ],
        outcomes=[
            'The sale stands. No one examined the bird.',
            'The inspector examines the bird before the court rules.',
            'The bird is forbidden, and [kbd_litigant_b.GetFirstName] gets the money back.',
        ],
        more={
            'fact_true': 'The inspector finds an injury that makes the bird forbidden.',
            'fact_false': 'The inspector finds the mark harmless.',
        },
        source={
            'hover': '#T Source#!\nThe Mishnah (Chullin 2:1): what must be cut for the slaughter of a bird to be valid.',
        },
    ),
    dict(
        n=73,
        title='The Ownerless Prayer Book',
        topics=('property', 'scribal'),
        desc='[kbd_litigant_a.GetFirstName] found a prayer book in a ruined house and wants to give it to the synagogue. [kbd_litigant_b.GetFirstName] says it belongs to a family that fled. There is a faint #tooltip:kehillah_din_source_73 #L mark#!#! inside the cover that no one has been able to read.\n\nThe court must decide who gets the book.',
        answers=[
            'Give the book to the synagogue.',
            'Keep the book safe, and have a scribe read the mark.',
            'Give the book to the family that fled.',
        ],
        outcomes=[
            'The book goes to the synagogue.',
            'The court keeps the book while a scribe reads the mark.',
            '[kbd_litigant_b.GetFirstName] takes the book for the family.',
        ],
        more={
            'fact_true': 'The mark is the name of the family that fled.',
            'fact_false': 'The mark is the name of the scribe who copied it.',
        },
        source={
            'hover': '#T Source#!\nThe Mishnah (Bava Metzia 2:2): which found objects must be announced to find their owner.',
        },
    ),
    dict(
        n=77,
        title="The Scholar's Ban",
        topics=('cherem', 'procedure'),
        desc='A tradesman insulted a scholar, and the scholar put him under a ban. [kbd_litigant_a.GetFirstName] speaks for the scholar. [kbd_litigant_b.GetFirstName] speaks for the tradesman, who says that there was no warning and no hearing, and that his customers no longer deal with him.\n\nThe court must decide whether the ban stands.',
        answers=[
            'Uphold the ban.',
            'Suspend the ban, and hear witnesses.',
            'Lift the ban and close the matter.',
        ],
        outcomes=[
            'The ban stands.',
            'The ban is suspended while the court hears both sides.',
            'The ban is lifted. The scholar may not raise the matter again.',
        ],
        more={
            'fact_true': 'There was no warning and no hearing.',
            'fact_false': 'There had been a warning, and a hearing before witnesses.',
        },
    ),
    dict(
        n=78,
        title="The Widow's Pledge",
        topics=('charity', 'oaths'),
        desc='[kbd_litigant_a.GetFirstName] speaks for the charity collectors, who wrote down a large #tooltip:kehillah_din_source_78 #L pledge#!#! that a widow made at the festival. [kbd_litigant_b.GetFirstName] speaks for the widow, who says she misunderstood the sum and would have to sell her household goods to pay it.\n\nThe court must decide whether the pledge binds her.',
        answers=[
            'Collect the full pledge.',
            'Hear the widow and the witnesses in private.',
            'Release her from the pledge.',
        ],
        outcomes=[
            'She must pay the full sum.',
            'The community covers the sum for now, and the court hears the widow in private.',
            'She owes nothing.',
        ],
        more={
            'fact_true': 'The witnesses disagree about the sum, and she had meant a smaller one.',
            'fact_false': 'Two witnesses heard her pledge the full sum.',
        },
        source={
            'hover': '#T Source#!\nThe Mishnah (Nedarim 1:1): which expressions bind a person like a vow.',
        },
    ),
    dict(
        n=81,
        title='The Missing Witness Across the Border',
        topics=('witnesses', 'loans'),
        desc='[kbd_litigant_a.GetFirstName] claims a debt from [kbd_litigant_b.GetFirstName] and shows a letter from a #tooltip:kehillah_din_source_81 #L witness#!#! in another city. [kbd_litigant_b.GetFirstName] says that anyone could have written it. The witness cannot come before the caravan leaves.\n\nThe court must decide whether the letter counts as testimony.',
        answers=[
            'Accept the letter and award the debt.',
            "Take security for the debt, and ask the other city's court to confirm the letter.",
            'Reject the letter.',
        ],
        outcomes=[
            '[kbd_litigant_b.GetFirstName] must pay the debt.',
            '[kbd_litigant_b.GetFirstName] leaves a pledge while the other court is asked to confirm the letter.',
            "[kbd_litigant_a.GetFirstName]'s claim is dismissed.",
        ],
        more={
            'fact_true': 'The other court cannot confirm who wrote the letter.',
            'fact_false': 'The other court confirms the witness and his seal.',
        },
        source={
            'hover': '#T Source#!\nThe Mishnah (Sanhedrin 3:6): how the witnesses to a claim are warned and questioned.',
        },
    ),
    dict(
        n=82,
        title='The Signed Confession',
        topics=('procedure', 'witnesses'),
        desc='[kbd_litigant_a.GetFirstName] was robbed and shows a confession signed by the accused. [kbd_litigant_b.GetFirstName] speaks for the accused, who says that officers threatened him until he signed. The stolen goods have not been found.\n\nThe court must decide whether the #tooltip:kehillah_din_source_82 #L confession#!#! can be used.',
        answers=[
            'Accept the confession.',
            'Set it aside, question the officers, and look for the goods.',
            'Dismiss the charge.',
        ],
        outcomes=[
            'The accused must repay what was stolen.',
            'The court questions the officers and searches for the goods.',
            'The charge is dismissed.',
        ],
        more={
            'fact_true': 'The officers had threatened him.',
            'fact_false': 'He signed freely, and the goods were where he said.',
        },
        source={
            'hover': '#T Source#!\nThe Mishnah (Sanhedrin 4:1): every case needs inquiry and examination.',
        },
    ),
    dict(
        n=83,
        title='The False Oath Allegation',
        topics=('oaths', 'loans'),
        desc='[kbd_litigant_a.GetFirstName] lent money to [kbd_litigant_b.GetFirstName]. [kbd_litigant_b.GetFirstName] #tooltip:kehillah_din_source_83 #L swore an oath#!#! that it was repaid. [kbd_litigant_a.GetFirstName] now says that the oath was false. [kbd_litigant_b.GetFirstName] answers that it was about a different payment. The two witnesses remember different words.\n\nThe court must decide whether [kbd_litigant_b.GetFirstName] still owes the money.',
        answers=[
            'Rule the oath false, and collect the debt.',
            'Hear the witnesses apart, and compare both payments.',
            'Clear the borrower of the debt.',
        ],
        outcomes=[
            'The oath is ruled false, and [kbd_litigant_b.GetFirstName] must pay.',
            'The court hears each witness alone and traces both payments.',
            '[kbd_litigant_b.GetFirstName] owes nothing.',
        ],
        more={
            'fact_true': 'The oath was about a different payment.',
            'fact_false': 'The records show that this loan was never repaid.',
        },
        source={
            'hover': '#T Source#!\nThe Mishnah (Shevuot 7:1): who swears and is free of a claim, and who swears and is paid.',
        },
    ),
    dict(
        n=84,
        title='The Missing Court Seal',
        topics=('witnesses', 'trade'),
        desc="[kbd_litigant_a.GetFirstName] and [kbd_litigant_b.GetFirstName] each hold a #tooltip:kehillah_din_source_84 #L deed#!#! to the same house. [kbd_litigant_a.GetFirstName]'s deed is signed by witnesses, but lacks the court's seal. [kbd_litigant_b.GetFirstName] has already begun to repair the house.\n\nThe court must decide which deed is valid.",
        answers=[
            'Accept the deed without a seal.',
            'Stop the work, and examine both deeds and their witnesses.',
            'Reject the deed without a seal.',
        ],
        outcomes=[
            'The house goes to [kbd_litigant_a.GetFirstName].',
            'The work stops while the court examines both deeds.',
            'The house goes to [kbd_litigant_b.GetFirstName].',
        ],
        more={
            'fact_true': "In this district such a sale needs the court's seal.",
            'fact_false': 'The witnesses confirm that the sale was valid without a seal.',
        },
        source={
            'hover': '#T Source#!\nThe Mishnah (Bava Batra 10:1): where the witnesses sign a deed.',
        },
    ),
    dict(
        n=85,
        title="The Shopkeeper's Son as Witness",
        topics=('witnesses', None),
        desc="[kbd_litigant_a.GetFirstName], a shopkeeper, says that [kbd_litigant_b.GetFirstName] owes money, and calls a #tooltip:kehillah_din_source_85 #L son#!#! as witness. [kbd_litigant_b.GetFirstName] says that the son will inherit the shop and gains from the claim. No one has opened the shop's books.\n\nThe court must decide whether the son's testimony counts.",
        answers=[
            "Accept the son's testimony.",
            'Open the books, and look for another witness.',
            "Reject the son's testimony and dismiss the debt.",
        ],
        outcomes=[
            '[kbd_litigant_b.GetFirstName] must pay the debt.',
            'The court compares the books with what others remember.',
            'The debt is dismissed.',
        ],
        more={
            'fact_true': 'The son owns a share of the debt.',
            'fact_false': 'The son has no share in it, and other receipts support him.',
        },
        source={
            'hover': '#T Source#!\nThe Mishnah (Sanhedrin 3:4): close relatives may be neither witnesses nor judges in a case.',
        },
    ),
    dict(
        n=86,
        title='The Witness Who Cannot Hear',
        topics=('witnesses', 'trade'),
        desc="[kbd_litigant_a.GetFirstName] and [kbd_litigant_b.GetFirstName] agreed on a sale in the market and now dispute the price. [kbd_litigant_a.GetFirstName]'s #tooltip:kehillah_din_source_86 #L witness#!#! is old. [kbd_litigant_b.GetFirstName] says that he could not have heard the price above the crowd. The witness is sure he saw them shake hands.\n\nThe court must decide what his testimony proves.",
        answers=[
            'Accept the price that he names.',
            'Ask him what he saw and what he heard.',
            'Reject his testimony.',
        ],
        outcomes=[
            'The sale stands at the price he named.',
            'The court asks him what he saw, what he heard, and who else was there.',
            'His testimony is rejected.',
        ],
        more={
            'fact_true': 'He saw the sale but misheard the price.',
            'fact_false': 'He heard the price before the crowd came.',
        },
        source={
            'hover': '#T Source#!\nThe Mishnah (Sanhedrin 3:6): how the witnesses to a claim are warned and questioned.',
        },
    ),
    dict(
        n=87,
        title='The Unavailable Defendant',
        topics=('procedure', None),
        desc='[kbd_litigant_b.GetFirstName] has a claim against a trader who left town the night before the hearing. [kbd_litigant_a.GetFirstName], a relative, offers to answer for him and shows a sealed letter. [kbd_litigant_b.GetFirstName] fears another delay.\n\nThe court must decide whether [kbd_litigant_a.GetFirstName] may speak for the absent trader.',
        answers=[
            'Let the relative speak for the trader.',
            'Open the letter, and take security for the claim.',
            'Rule against the trader for his absence.',
        ],
        outcomes=[
            '[kbd_litigant_a.GetFirstName] answers for the trader and the case is heard.',
            'The court takes security for the claim and reads the letter.',
            'The trader loses the case.',
        ],
        more={
            'fact_true': 'The letter allows [kbd_litigant_a.GetFirstName] only to deliver papers.',
            'fact_false': 'The letter allows [kbd_litigant_a.GetFirstName] to answer for the trader.',
        },
    ),
    dict(
        n=88,
        title='The Unqualified Third Judge',
        topics=('procedure', None),
        desc='[kbd_litigant_a.GetFirstName] wants a debt judged today by the #tooltip:kehillah_din_source_88 #L three judges#!#! on the bench. [kbd_litigant_b.GetFirstName] says that the third has never studied the laws of debt. A replacement would delay the other cases that are waiting.\n\nThe court must decide whether the third judge is fit to sit.',
        answers=[
            'Keep the three judges.',
            'Test the third judge, and replace him if need be.',
            'Cancel everything these judges have ruled.',
        ],
        outcomes=[
            'The same three judges hear the case.',
            'The other two examine the third judge before the hearing.',
            'Every earlier ruling of these three is canceled.',
        ],
        more={
            'fact_true': 'The third judge does not know the laws of debt.',
            'fact_false': 'The third judge knows the laws well enough.',
        },
        source={
            'hover': '#T Source#!\nThe Mishnah (Sanhedrin 1:1): claims of money are judged by three.',
        },
    ),
    dict(
        n=89,
        title='The Written Confession',
        topics=('witnesses', 'loans'),
        desc='[kbd_litigant_a.GetFirstName] holds a paper on which [kbd_litigant_b.GetFirstName], a merchant, signed for a debt. [kbd_litigant_b.GetFirstName] #tooltip:kehillah_din_source_89 #L admits the debt#!#! but says that a second demand was written in the margin later. The ink of the margin looks different.\n\nThe court must decide how much [kbd_litigant_b.GetFirstName] owes.',
        answers=[
            'Enforce everything on the paper.',
            'Secure the debt that is admitted, and question the scribe.',
            'Reject the whole paper.',
        ],
        outcomes=[
            '[kbd_litigant_b.GetFirstName] must pay both demands.',
            '[kbd_litigant_b.GetFirstName] leaves a pledge for the first debt. The court questions the scribe and the witnesses.',
            '[kbd_litigant_b.GetFirstName] owes nothing.',
        ],
        more={
            'fact_true': 'The margin was written after [kbd_litigant_b.GetFirstName] signed.',
            'fact_false': 'Witnesses saw [kbd_litigant_b.GetFirstName] sign the whole paper, margin included.',
        },
        source={
            'hover': '#T Source#!\nThe Mishnah (Shevuot 6:1): when a debtor who admits a part of a claim must swear about the rest.',
        },
    ),
    dict(
        n=90,
        title="The Partners' Oath",
        topics=('oaths', 'trade'),
        desc='[kbd_litigant_a.GetFirstName] and [kbd_litigant_b.GetFirstName] are ending a partnership. By their contract each must #tooltip:kehillah_din_source_90 #L swear#!#! that nothing is owed to the other. [kbd_litigant_b.GetFirstName] refuses. The page about one cargo is missing from their books, and [kbd_litigant_b.GetSheHe] will not swear to something [kbd_litigant_b.GetSheHe] cannot check.\n\nThe court must decide whether [kbd_litigant_b.GetFirstName] must swear.',
        answers=[
            'Require the oath today.',
            'Wait, and look for the page.',
            'Require no oath, and cancel what is owed.',
        ],
        outcomes=[
            '[kbd_litigant_b.GetFirstName] swears and the accounts are closed.',
            'The accounts stay open while the court looks for the page.',
            'No one swears and no one pays.',
        ],
        more={
            'fact_true': 'The page records a cargo that both of them still dispute.',
            'fact_false': 'The page shows that [kbd_litigant_b.GetFirstName] owes [kbd_litigant_a.GetFirstName] money.',
        },
        source={
            'hover': '#T Source#!\nThe Mishnah (Shevuot 7:1): who swears and is free of a claim, and who swears and is paid.',
        },
    ),
    dict(
        n=91,
        title="The Two Courts' Opposing Rulings",
        topics=('procedure', None),
        desc='[kbd_litigant_a.GetFirstName] and [kbd_litigant_b.GetFirstName] claim the same goods. This court once awarded them to [kbd_litigant_a.GetFirstName]. A court in another city awarded them to [kbd_litigant_b.GetFirstName]. The dates on both rulings are smudged.\n\nThe court must decide which ruling stands.',
        answers=[
            'Enforce the ruling of this court.',
            'Hold the goods, and compare both records.',
            'Enforce the ruling of the other city.',
        ],
        outcomes=[
            'The goods go to [kbd_litigant_a.GetFirstName].',
            'The court holds the goods while it compares the two records.',
            'The goods go to [kbd_litigant_b.GetFirstName].',
        ],
        more={
            'fact_true': 'The other city heard the case first, with both sides present.',
            'fact_false': 'This court heard the case first, with both sides present.',
        },
    ),
    dict(
        n=92,
        title='The Unopened Letter',
        topics=('witnesses', 'inheritance'),
        desc="A merchant has died. [kbd_litigant_a.GetFirstName] carries a sealed letter about his accounts and tells the court what it says, but will not open it, because the seal is someone else's. [kbd_litigant_b.GetFirstName] says that the letter may show a debt to the estate.\n\nThe court must decide what to do with the letter.",
        answers=[
            "Accept the bearer's account of the letter.",
            'Keep the letter, and ask the owner of the seal to open it.',
            'Ignore the letter.',
        ],
        outcomes=[
            'The court rules on what [kbd_litigant_a.GetFirstName] says is in the letter.',
            'The court keeps the letter until the owner of the seal agrees to open it.',
            'The letter is given back unread.',
        ],
        more={
            'fact_true': 'The letter does not say what [kbd_litigant_a.GetFirstName] claimed.',
            'fact_false': 'The letter settles what the estate is owed.',
        },
    ),
    dict(
        n=93,
        title='The Witness Who Benefited',
        topics=('witnesses', None),
        desc='[kbd_litigant_a.GetFirstName] claims a house from [kbd_litigant_b.GetFirstName] and brings a witness to the sale. [kbd_litigant_b.GetFirstName] says that the witness was #tooltip:kehillah_din_source_93 #L promised a share#!#! of the house if [kbd_litigant_a.GetFirstName] wins, and that a note proves it.\n\nThe court must decide whether to believe the witness.',
        answers=[
            'Accept the witness, and award the house on his word.',
            'Look for the note, and for other proof.',
            'Reject the witness and dismiss the claim.',
        ],
        outcomes=[
            'The house goes to [kbd_litigant_a.GetFirstName].',
            'The court asks for the note and for other witnesses.',
            '[kbd_litigant_b.GetFirstName] keeps the house.',
        ],
        more={
            'fact_true': 'The note exists, and promises the witness a share.',
            'fact_false': 'There is no such note, and other records confirm the sale.',
        },
        source={
            'hover': '#T Source#!\nThe Mishnah (Sanhedrin 3:3): who is unfit to be a witness.',
        },
    ),
    dict(
        n=94,
        title="The Poor Litigant's Hearing",
        topics=('procedure', 'loans'),
        desc='[kbd_litigant_a.GetFirstName] demands that [kbd_litigant_b.GetFirstName] repay a loan today. [kbd_litigant_b.GetFirstName] says that a part was repaid and that old records prove it, but cannot pay for copies. [kbd_litigant_a.GetFirstName] says this is only a way to gain time.\n\nThe court must decide whether to wait for the records.',
        answers=[
            "Rule today on the lender's papers.",
            'Set a date, and pay for the copies.',
            'Dismiss the claim.',
        ],
        outcomes=[
            '[kbd_litigant_b.GetFirstName] must repay the full loan.',
            'The community pays for the copies. The case will be heard on a fixed day.',
            "[kbd_litigant_a.GetFirstName]'s claim is dismissed.",
        ],
        more={
            'fact_true': 'The records show that [kbd_litigant_b.GetFirstName] repaid a part of the loan.',
            'fact_false': 'The records show no payment.',
        },
    ),
    dict(
        n=95,
        title='The Communal Officer on Trial',
        topics=('procedure', 'offices'),
        desc="[kbd_litigant_a.GetFirstName] accuses [kbd_litigant_b.GetFirstName], the community's treasurer, of hiding a payment. [kbd_litigant_b.GetFirstName] agrees to be judged, but has proposed two #tooltip:kehillah_din_source_95 #L close friends#!#! as judges.\n\nThe court must decide who will judge the treasurer.",
        answers=[
            'Accept the judges whom the treasurer proposed.',
            'Choose other judges, and have the accounts read.',
            'Dismiss the treasurer without a hearing.',
        ],
        outcomes=[
            "[kbd_litigant_b.GetFirstName]'s friends hear the charge.",
            'Other judges read the accounts and hear both sides.',
            '[kbd_litigant_b.GetFirstName] loses the office.',
        ],
        more={
            'fact_true': 'The two friends have money in common with [kbd_litigant_b.GetFirstName].',
            'fact_false': 'The accounts clear [kbd_litigant_b.GetFirstName].',
        },
        source={
            'hover': '#T Source#!\nThe Mishnah (Sanhedrin 3:4): close relatives may be neither witnesses nor judges in a case.',
        },
    ),
    dict(
        n=96,
        title='The Oath in an Unfamiliar Language',
        topics=('oaths', None),
        desc='[kbd_litigant_a.GetFirstName] says that [kbd_litigant_b.GetFirstName] still owes money and demands an oath. [kbd_litigant_b.GetFirstName] will swear, but speaks a language that the clerk barely knows. The interpreter has not arrived.\n\nThe court must decide whether to take the oath now.',
        answers=[
            'Take the oath as the clerk understands it.',
            'Wait for the interpreter.',
            'Refuse the oath, and award the money to the claimant.',
        ],
        outcomes=[
            '[kbd_litigant_b.GetFirstName] swears, and the claim is dismissed.',
            'The claim is written in both languages before [kbd_litigant_b.GetFirstName] swears.',
            '[kbd_litigant_b.GetFirstName] must pay without having sworn.',
        ],
        more={
            'fact_true': '[kbd_litigant_b.GetFirstName] had said that a part was paid, and the clerk heard a denial of the whole debt.',
            'fact_false': '[kbd_litigant_b.GetFirstName] understands the claim and can answer it.',
        },
    ),
    dict(
        n=97,
        title='The Judge Who Heard One Side',
        topics=('procedure', None),
        desc='[kbd_litigant_a.GetFirstName] is to be heard in a dispute over a sale, and visited one of the judges before the hearing. [kbd_litigant_b.GetFirstName] fears that the judge has #tooltip:kehillah_din_source_97 #L already taken a side#!#!. The judge says that the visit was short.\n\nThe court must decide whether that judge may hear the case.',
        answers=[
            'Keep the judge.',
            'Ask what was said, and replace the judge if need be.',
            'Dismiss the claim.',
        ],
        outcomes=[
        ],
        more={
            'ruling_1_advice': 'The judge stays. It turns out that the visit was about the case, and that the judge had advised [kbd_litigant_a.GetFirstName].',
            'ruling_1_schedule': 'The judge stays. It turns out that the visit was only about the date of the hearing.',
            'ruling_2_advice': 'The judge admits to having advised [kbd_litigant_a.GetFirstName]. Another judge will hear the case.',
            'ruling_2_schedule': 'The visit was only about the date of the hearing. The judge stays.',
            'ruling_3_advice': 'The claim is dismissed. The judge had advised [kbd_litigant_a.GetFirstName], but another judge could have heard the case.',
            'ruling_3_schedule': 'The claim is dismissed, though the visit was only about the date of the hearing.',
        },
        source={
            'hover': '#T Source#!\nThe Mishnah (Avot 1:8): a judge must not act as an advocate for either side.',
        },
    ),
    dict(
        n=98,
        title='The Disputed Court Fee',
        topics=('procedure', None),
        desc='[kbd_litigant_a.GetFirstName] wants the court to hear a small debt. The clerk asks a fee larger than the debt itself. [kbd_litigant_b.GetFirstName] speaks for the clerk, who says that it is the custom. No list of fees has been posted.\n\nThe court must decide whether [kbd_litigant_a.GetFirstName] must pay it.',
        answers=[
            'Collect the fee before the hearing.',
            'Hear the case, and ask who approved the fee.',
            'Abolish all court fees.',
        ],
        outcomes=[
            '[kbd_litigant_a.GetFirstName] must pay before the case is heard.',
            'The case is heard. The officers find out who set the fee.',
            'No one pays a fee any more.',
        ],
        more={
            'fact_true': 'The clerk raised the fee without asking anyone.',
            'fact_false': 'The community had approved a modest fee.',
        },
    ),
    dict(
        n=99,
        title='The Captives from a Border Raid',
        topics=('captives', None),
        desc='[kbd_litigant_a.GetFirstName] brings news that neighbors were taken in a border raid. A go-between names the price of their #tooltip:kehillah_din_source_99 #L ransom#!#!. [kbd_litigant_b.GetFirstName], who keeps the money, fears that he will ask for more once he is paid. The families fear that the captives will be moved.\n\nThe court must decide whether to pay.',
        answers=[
            'Pay the full price now.',
            'Pay for a messenger, and check who is being held.',
            'Refuse to pay.',
        ],
        outcomes=[
            'The go-between receives the full price.',
            'A messenger finds out who is held, and bargains over the price.',
            'The court refuses to pay.',
        ],
        more={
            'fact_true': 'Some of the captives he named are already free.',
            'fact_false': 'The captives and the price are as he said.',
        },
        source={
            'hover': '#T Source#!\nThe Mishnah (Gittin 4:6): captives are not redeemed for more than their worth, for the public good.',
        },
    ),
    dict(
        n=101,
        title="The Christian Lord's Debt Claim",
        topics=('kingdom', 'loans'),
        desc="[kbd_litigant_a.GetFirstName] brings a demand from a Christian lord for a debt that [kbd_litigant_b.GetFirstName] owes him. It bears a seal. [kbd_litigant_b.GetFirstName] says that it was paid to the lord's steward, who wrote a receipt. A refusal could anger the lord against the whole community.\n\nThe court must decide whether [kbd_litigant_b.GetFirstName] still owes the money.",
        answers=[
            "Pay the lord from the community's funds.",
            'Ask the steward about the receipt.',
            'Reject the demand.',
        ],
        outcomes=[
            'The community pays the lord.',
            'The court writes to the steward about the receipt.',
            'The court tells the lord that nothing is owed.',
        ],
        more={
            'fact_true': 'The receipt covers this debt.',
            'fact_false': 'The receipt is for another loan.',
        },
    ),
    dict(
        n=102,
        title="The Converted Husband's Property",
        topics=('converts', 'marriage'),
        desc='[kbd_litigant_a.GetFirstName] and [kbd_litigant_b.GetFirstName] were married, and one of them has converted to another faith. [kbd_litigant_a.GetFirstName] claims the goods of the house. [kbd_litigant_b.GetFirstName] shows the marriage agreement and says that some of the goods were reserved for [kbd_litigant_b.GetFirstName].\n\nThe court must decide who owns the goods.',
        answers=[
            'Give all of the goods to the claimant.',
            'List the goods, and compare them with the agreement.',
            'Leave the goods with whoever holds them now.',
        ],
        outcomes=[
            '[kbd_litigant_a.GetFirstName] receives all of the goods.',
            'The court lists every item and reads the agreement.',
            'Each keeps what each now holds.',
        ],
        more={
            'fact_true': 'The agreement reserves several items for [kbd_litigant_b.GetFirstName].',
            'fact_false': 'The agreement gives the disputed goods to [kbd_litigant_a.GetFirstName].',
        },
    ),
    dict(
        n=103,
        title="The Refugee's Unfinished Loan",
        topics=('loans', None),
        desc='[kbd_litigant_a.GetFirstName] lent money to [kbd_litigant_b.GetFirstName] before both fled their town. [kbd_litigant_b.GetFirstName] says that a part was repaid on the road. The account book was lost in the flight.\n\nThe court must decide how much [kbd_litigant_b.GetFirstName] still owes.',
        answers=[
            'Order the full loan repaid.',
            'Look for witnesses and notes from the road.',
            'Cancel the loan.',
        ],
        outcomes=[
            '[kbd_litigant_b.GetFirstName] must repay the full loan.',
            'The court questions others who were on the road.',
            '[kbd_litigant_b.GetFirstName] owes nothing.',
        ],
        more={
            'fact_true': 'A note written on the road proves that a large part was repaid.',
            'fact_false': 'Witnesses confirm that nothing was repaid.',
        },
    ),
    dict(
        n=104,
        title="The Prisoner's Uncertain Release",
        topics=('captives', None),
        desc='[kbd_litigant_a.GetFirstName] has collected money to free a #tooltip:kehillah_din_source_104 #L prisoner#!#!. A messenger promises to arrange it. [kbd_litigant_b.GetFirstName] says that he has nothing in writing to show for it. The prisoner may be moved tomorrow.\n\nThe court must decide whether to trust the messenger with the money.',
        answers=[
            'Give the messenger all of the money.',
            'Ask the jailer, and pay in parts.',
            'Return the money to the donors.',
        ],
        outcomes=[
            'The messenger leaves with all of the money.',
            'The court asks the jailer first, and pays as each promise is kept.',
            'The donors get their money back.',
        ],
        more={
            'fact_true': 'The messenger has no power to free the prisoner.',
            'fact_false': 'The jailer confirms the offer.',
        },
        source={
            'hover': '#T Source#!\nThe Mishnah (Gittin 4:6): captives are not redeemed for more than their worth, for the public good.',
        },
    ),
    dict(
        n=107,
        title="The Refugees' Wedding Contracts",
        topics=('marriage', 'witnesses'),
        desc='Two refugee families arranged a marriage and lost the #tooltip:kehillah_din_source_107 #L contract#!#! on the road. [kbd_litigant_a.GetFirstName] brings a new copy. [kbd_litigant_b.GetFirstName] says that the sum in it is higher than the one agreed. The wedding is close.\n\nThe court must decide what the contract says.',
        answers=[
            'Approve the new copy.',
            'Hear witnesses, and write a new contract.',
            'Reject the copy and forbid the wedding.',
        ],
        outcomes=[
            "[kbd_litigant_a.GetFirstName]'s copy becomes the contract.",
            'The court hears the witnesses and writes a contract that both families accept.',
            'The wedding may not take place for now.',
        ],
        more={
            'fact_true': "The new copy raises the sum without [kbd_litigant_b.GetFirstName]'s consent.",
            'fact_false': 'The witnesses confirm the sum in the new copy.',
        },
        source={
            'hover': "#T Source#!\nThe Mishnah (Ketubot 1:2): the sum of a bride's marriage settlement.",
        },
    ),
    dict(
        n=108,
        title='The Sold Property After an Expulsion',
        topics=('trade', 'kingdom'),
        desc="[kbd_litigant_a.GetFirstName] sold a house while fleeing an expulsion. [kbd_litigant_b.GetFirstName] bought it and holds the deed. [kbd_litigant_a.GetFirstName] says that the threat of confiscation forced a sale far below the house's value, and wants it back. [kbd_litigant_b.GetFirstName] says that [kbd_litigant_a.GetFirstName] named the price.\n\nThe court must decide whether the sale stands.",
        answers=[
            'Uphold the sale.',
            'Hear the witnesses to the sale.',
            'Cancel every sale made during the expulsion.',
        ],
        outcomes=[
            '[kbd_litigant_b.GetFirstName] keeps the house.',
            '[kbd_litigant_b.GetFirstName] stays in the house while the court hears the witnesses.',
            'Every sale made during the expulsion is canceled, this one included.',
        ],
        more={
            'fact_true': '[kbd_litigant_b.GetFirstName] had used the threat of confiscation to lower the price.',
            'fact_false': '[kbd_litigant_a.GetFirstName] had set the price before the expulsion was announced.',
        },
    ),
    dict(
        n=110,
        title='The Unredeemed Captive',
        topics=('captives', 'charity'),
        desc="The community raised money for a captive's #tooltip:kehillah_din_source_110 #L ransom#!#! and the first attempt failed. [kbd_litigant_a.GetFirstName] asks why the captive is still held. [kbd_litigant_b.GetFirstName], who keeps the money, wants to spend it on the poor. Now a stranger has written that he can free the captive for the money.\n\nThe court must decide what to do with it.",
        answers=[
            'Send the money on the new offer.',
            'Check the offer, and keep the money for the captive.',
            'Give the money to the poor.',
        ],
        outcomes=[
            'All of the money is sent.',
            'The money is kept while the court finds out who sent the offer.',
            'The money goes to the poor.',
        ],
        more={
            'fact_true': 'The one who sent the offer cannot free the captive.',
            'fact_false': 'The one who sent the offer does hold the captive.',
        },
        source={
            'hover': '#T Source#!\nThe Mishnah (Gittin 4:6): captives are not redeemed for more than their worth, for the public good.',
        },
    ),
    dict(
        n=111,
        title='The Widow Against the Tax Farmer',
        topics=('taxes', 'kingdom'),
        desc="[kbd_litigant_a.GetFirstName] collects taxes and demands one on a widow's rooms. [kbd_litigant_b.GetFirstName] speaks for the widow and says that the community exempted her. The list of exemptions is with the last collector. [kbd_litigant_a.GetFirstName] threatens to seize her goods this week.\n\nThe court must decide whether she owes the tax.",
        answers=[
            'Collect the tax.',
            'Stop the seizure, and send for the list.',
            'Exempt every widow.',
        ],
        outcomes=[
            'The widow must pay.',
            'Nothing may be seized until the court has the list.',
            'No widow pays the tax.',
        ],
        more={
            'fact_true': 'The list exempts her rooms.',
            'fact_false': 'The list exempts a different house.',
        },
    ),
    dict(
        n=112,
        title='The Wounded Traveler',
        topics=('damages', None),
        desc='A cart struck a traveler at dusk. [kbd_litigant_a.GetFirstName] speaks for the traveler and demands #tooltip:kehillah_din_source_112 #L damages#!#!. [kbd_litigant_b.GetFirstName] drove the cart, and says that the traveler was already injured. A healer has written notes on the wound.\n\nThe court must decide how much [kbd_litigant_b.GetFirstName] owes.',
        answers=[
            'Charge the driver with all of the injuries.',
            "Pay for the traveler's care, and question the healer.",
            'Dismiss the claim.',
        ],
        outcomes=[
            '[kbd_litigant_b.GetFirstName] must pay for every injury.',
            'The community pays for the care while the court questions the healer and the witnesses.',
            '[kbd_litigant_b.GetFirstName] owes nothing.',
        ],
        more={
            'fact_true': 'The healer had treated the worst of the wounds before the accident.',
            'fact_false': 'Witnesses saw the cart cause the wound.',
        },
        source={
            'hover': '#T Source#!\nThe Mishnah (Bava Kamma 8:1): one who wounds another owes for damage, pain, healing, lost work and shame.',
        },
    ),
    dict(
        n=113,
        title="The Christian Court's Property Judgment",
        topics=('kingdom', 'procedure'),
        desc="[kbd_litigant_a.GetFirstName] claims a shop and shows a judgment from a Christian court. [kbd_litigant_b.GetFirstName] says that the court read only [kbd_litigant_a.GetFirstName]'s deed and never summoned [kbd_litigant_b.GetFirstName].\n\nThe court must decide whether to honor the judgment.",
        answers=[
            'Honor the judgment.',
            'Read its record, and both deeds.',
            'Reject the judgment, because it comes from a Christian court.',
        ],
        outcomes=[
            'The shop goes to [kbd_litigant_a.GetFirstName].',
            "The court reads the record of that hearing and [kbd_litigant_b.GetFirstName]'s deed.",
            'The judgment is ignored.',
        ],
        more={
            'fact_true': 'The Christian court never summoned [kbd_litigant_b.GetFirstName].',
            'fact_false': 'The Christian court heard both sides and read both deeds.',
        },
    ),
]
