# Bet Din topics: what a case is about, and what a book covers

**Status: BUILT 2026-12-21, with departures listed in the [implementation note](../implementation/2026-12-21-ways-of-reading.md). The original status follows.**

**Status: PROPOSAL, not built, 2026-12-14 (Daniel's request).** Nothing here is in the code yet. It comes after the [study rework](2026-12-14-study-rework.md).

**What it changes, once built:**

- **The case-to-order mapping.** Each case now names one order: `kehillah_din_case_N_pick_effect` in
  `common/scripted_effects/kehillah_din_citation_effects.txt`. Batches of cases were wired in by
  `scripts/kehillah_wire_docket_batch*.py`. Once this is built, each case names one or two topics instead.
- **The catalog's `sedarim` field.** For every source that is not a Talmud volume, this field in
  `scripts/kehillah_library_catalog.json`, read by `work_sedarim` and `covers_cond` in
  `scripts/kehillah_library_catalog.py`, is replaced by a `topics` field. `write_citation_files`
  generates one topic-based picker instead of six order-based ones.

`CITE_WEAKER_WORKS` stays. Its contents are discussed in section 5.

**Depends on:**

- `docs/spec/2026-12-14-book-rewards-review.md` (draft), for what codes and responsa should be:
  - codes are stronger citations;
  - responsa are narrower;
  - depth in the Law family strengthens a ruling.

  That draft's D3 table lists "Bet Din orders" for each code. This doc replaces that column with topics.
- `docs/spec/2026-11-23-bet-din-citation-strength-and-risk.md`. Section 1 says what still stands.

## 0. The idea in one paragraph

A case is about something specific: a Shabbat boundary, a slaughterer's knife, a tax assessment, a
witness's interest. The six orders of the Mishnah are too coarse for that:

- any code "covers Nezikin", so it can be cited on a tax case and on a damaged olive press alike;
- the Responsa of the Rashba cover all of Moed, which they barely touch.

**About 35 topics in 8 domains** replace the order as the unit of coverage:

- each case is tagged with **one or two topics**;
- each source declares the **topics it covers**;
- each topic lists the **order or orders it lives in**, so the Talmud volumes and the Mishnah still
  cover topics automatically, with no per-topic data on them;
- a few topics have **no order**: communal taxes, offices, the law of the kingdom. Only codes,
  responsa and books written in play can cover those, which gives the later literature a real job.

The topics carry no doctrine of their own. A Karaite code and a Rabbanite code can both cover
Shabbat, and the faith filter stays where it is today. The same topics can later tag she'elot,
kashrut questions and sermons.

## 1. What still stands from the 2026-11-23 citation spec

Everything in its "As built" section stands, unchanged:

- **Strength and reliability:** the measure, `kehillah_din_cite_measure_effect`, and the roll,
  `kehillah_din_cite_roll_effect`, with the numbers in `kehillah_bet_din_sources_values.txt`.
- **The three picks:** grounded, innovative and conviction.
- **The greyed-out cite option**, with `kehillah_din_no_source_tt`.
- **The citation log** in the conclusion.
- **The Mishnah's one-step penalty.**

This doc changes only **which works are candidates** for a case: the coverage test. It does not
change how they are ranked or rolled. The spec's "Not done" items stay open.

The book-rewards draft wants two more things. Both are follow-ups, not part of this doc:

- a **stronger citation for codes**;
- **Law depth strengthening a ruling**.

Topics make the first easier to tune: a code that covers a case's own topic is a precise citation.

## 2. The topics

There are 35 topics. "Orders" is what makes the Talmud and the Mishnah cover a topic. "none" means
only non-Talmud sources can.

| Id | Display name | Domain | Orders (main tractates) |
|---|---|---|---|
| `shabbat` | Shabbat and the eruv | Sabbath and calendar | Moed (Shabbat, Eruvin) |
| `pesach` | Passover | Sabbath and calendar | Moed (Pesachim) |
| `festivals` | The festivals | Sabbath and calendar | Moed (Sukkah, Beitzah, Megillah, Moed Katan) |
| `high_holy_days` | Rosh Hashanah and Yom Kippur | Sabbath and calendar | Moed (Rosh Hashanah, Yoma) |
| `fasts` | Fast days | Sabbath and calendar | Moed (Taanit) |
| `prayer` | Prayer and the public reading | Prayer and sacred objects | Zeraim (Berakhot), Moed (Megillah) |
| `scribal` | Torah scrolls, mezuzot and the scribe's craft | Prayer and sacred objects | Kodashim (Menachot), Moed (Megillah, Shabbat) |
| `synagogue` | The synagogue and its property | Prayer and sacred objects | Moed (Megillah ch. 3) |
| `schools` | Schools and teachers | Prayer and sacred objects | Nezikin (Bava Batra 21) |
| `kashrut` | Slaughter and forbidden foods | Food | Kodashim (Hullin) |
| `gentile_wine` | Gentile wine and handled wine | Food | Nezikin (Avodah Zarah) |
| `tithes` | Tithes, priestly gifts and the laws of the land | Land and gifts | Zeraim |
| `charity` | Charity and communal funds | Land and gifts | Zeraim (Peah), Nezikin (Bava Batra 8–11) |
| `niddah` | Niddah and the mikvah | Purity | Tahorot (Niddah, Mikvaot) |
| `impurity` | Impurity of the dead and of the priests | Purity | Tahorot (Oholot) |
| `marriage` | Betrothal, marriage and the ketubah | Family | Nashim (Kiddushin, Ketubot) |
| `divorce` | Divorce and the agunah | Family | Nashim (Gittin, Yevamot) |
| `lineage` | Lineage: mamzerut and priestly descent | Family | Nashim (Kiddushin 4, Yevamot) |
| `maintenance` | Maintenance and custody | Family | Nashim (Ketubot) |
| `inheritance` | Inheritance and estates | Family | Nezikin (Bava Batra 8–9) |
| `converts` | Converts and apostates | Family | Nashim (Yevamot) |
| `loans` | Loans, debts and interest | Civil law | Nezikin (Bava Metzia 5, Bava Batra 10) |
| `trade` | Sales, leases and partnerships | Civil law | Nezikin (Bava Metzia 4, Bava Batra 5) |
| `damages` | Damages and injury | Civil law | Nezikin (Bava Kamma) |
| `property` | Lost property, bailees and ownerless goods | Civil law | Nezikin (Bava Metzia 1–3) |
| `neighbours` | Neighbours and shared spaces | Civil law | Nezikin (Bava Batra 1–2) |
| `wages` | Workers and wages | Civil law | Nezikin (Bava Metzia 7, 9) |
| `oaths` | Oaths and vows | The court and the community | Nezikin (Shevuot), Nashim (Nedarim) |
| `witnesses` | Witnesses and deeds | The court and the community | Nezikin (Sanhedrin 3, Makkot, Bava Batra 10) |
| `procedure` | Judges and procedure | The court and the community | Nezikin (Sanhedrin) |
| `taxes` | Communal taxes and assessments | The court and the community | none |
| `offices` | Communal offices and elections | The court and the community | none |
| `cherem` | The ban | The court and the community | Moed (Moed Katan 15–17) |
| `captives` | Captives and ransom | The court and the community | Nashim (Gittin 45), Nezikin (Bava Batra 8) |
| `kingdom` | The law of the kingdom and gentile courts | The court and the community | none |
| `sorcery` | Sorcery, idolatry and amulets | The court and the community | Nezikin (Sanhedrin 7, Avodah Zarah), Moed (Shabbat 6) |

Notes on the borderline choices:

- **`taxes`, `offices` and `kingdom` are "none" on purpose.** The Talmud has a few lines on each:
  Bava Batra 7b–8a on town levies, and Shmuel's "the law of the kingdom is the law" in Nedarim 28a,
  Gittin 10b, Bava Kamma 113a and Bava Batra 54b. But the law a medieval court applied came from
  takkanot and responsa. Marking them "none" is the lever that makes codes and responsa matter. If
  that proves too harsh in play, give `taxes` Nezikin (Bava Batra 7b) and nothing else changes.
- **`cherem` is Moed**, not "none". The laws of niddui are in Moed Katan 15a–17a. The communal ban
  of the herem ha-yishuv kind is later, so codes and responsa still add a lot here.
- **`oaths` includes vows.** That is why a charity pledge, case 78, reaches Nashim through Nedarim.
- **`schools`** sits in the prayer domain because it is a communal institution. Its Talmud home is
  Bava Batra 21a, which discusses a schoolroom in a shared courtyard: case 10 almost word for word.
- **`impurity` has no case today.** It stays for priestly-descent questions, she'elot and the Karaite
  codes, where purity law is large.

## 3. The 114 cases

The case names are the `kehillah_bet_din_caseN_good_log_title` text. The topics were chosen from each
case's opening description.

The **Flag** column:

- **wrong**: the current order does not fit the case.
- **partly**: the main subject lives in another order, but the secondary topic keeps the current
  order in play.
- **no order**: neither topic has an order, so after this change no Talmud volume or Mishnah can
  be cited. Only codes, responsa and written books can.

| # | Case | Now | Primary | Secondary | Flag |
|---|---|---|---|---|---|
| 1 | A Dowry Beyond Reach | nashim | marriage | maintenance | |
| 2 | The Agunah's Plea | nashim | divorce | witnesses | |
| 3 | The Second Wife | nashim | marriage | cherem | |
| 4 | The Recalcitrant Husband | nashim | divorce | | |
| 5 | A Cursed Amulet | moed | sorcery | scribal | |
| 6 | The Silversmiths' Quarrel | nezikin | damages | witnesses | |
| 7 | A Captive's Ransom | nashim | captives | charity | |
| 8 | The Charity Chest | nezikin | charity | offices | |
| 9 | A Shared Courtyard | nezikin | neighbours | | |
| 10 | The Schoolroom Next Door | nezikin | neighbours | schools | |
| 11 | The Butcher's Knife | kodashim | kashrut | trade | |
| 12 | The Shabbat Passage | moed | shabbat | neighbours | |
| 13 | The Marked Purse | nezikin | property | | |
| 14 | The Goose on the Driftwood | kodashim | kashrut | | |
| 15 | The Failing Mikvah | tahorot | niddah | charity | |
| 16 | The Brother and His Half-Sisters | nezikin | inheritance | maintenance | |
| 17 | The Rented House of the Orphans | nezikin | trade | inheritance | |
| 18 | The Aid Refused to a Stranger | zeraim | charity | | |
| 19 | The Baker's Missing Capital | nezikin | trade | loans | |
| 20 | The Taxpayer Between Two Communities | nezikin | taxes | | no order |
| 21 | The Scholar Who Changed the Prayers | zeraim | prayer | | |
| 22 | The Synagogue Roof and the Sacred Fund | moed | synagogue | charity | |
| 23 | The Child's Maintenance After Divorce | nashim | maintenance | divorce | |
| 24 | The Caravan That Returned Empty | nezikin | trade | oaths | |
| 25 | The Wife's Property and the Creditor | nashim | marriage | loans | |
| 26 | The Uncle Who Controls the Estate | nezikin | inheritance | maintenance | |
| 27 | The Loan Written in Two Languages | nezikin | loans | witnesses | |
| 28 | The Richest Man's Tax Exemption | nezikin | taxes | kingdom | no order |
| 29 | The Keeper of the Chest (2026-12-22; was The Election of the New Parnas) | zeraim, nezikin | offices | charity | |
| 30 | The Scholar's Unpaid Salary | nezikin | wages | schools | |
| 31 | Two Congregations, One Synagogue | moed | synagogue | prayer (2026-12-22) | |
| 32 | The Community That Refuses Its Refugees | zeraim | charity | | |
| 33 | The Tanner and the Courtyard | nezikin | neighbours | | |
| 34 | The Rumor Against the Slaughterer | kodashim | kashrut | damages | |
| 35 | The Estate's Hidden Vineyard | nezikin | inheritance | witnesses | |
| 36 | The Poor Cousin's Maintenance | nezikin | inheritance | maintenance | |
| 37 | The Pepper Cargo's Sea Loss | nezikin | trade | oaths | |
| 38 | The Pearl Seller's Hidden Flaw | nezikin | trade | | |
| 39 | The Salt Monopoly | nezikin | trade | kingdom | |
| 40 | The Broken Olive Press | nezikin | damages | trade | |
| 41 | The Shared Well | nezikin | neighbours | | |
| 42 | The Smoke From the Bakery | nezikin | neighbours | | |
| 43 | The Poor Man's Wedding Contribution | zeraim | charity | taxes | |
| 44 | The Reader's Disputed Accent | zeraim | prayer | | |
| 45 | The Physician's Tax Relief | nezikin | taxes | | no order |
| 46 | The Restricted Relief Fund | zeraim | charity | | |
| 47 | The Unauthorized Synagogue Sale | moed | synagogue | offices | |
| 48 | The Elders' Secret Assessment | nezikin | taxes | offices | no order |
| 49 | The Community's Traveling Envoy | nezikin | offices | kingdom | no order |
| 50 | The Ruler's Double Tax Demand | nezikin | kingdom | taxes | no order |
| 51 | The Exclusion of a Newcomer | nezikin | trade | kingdom | |
| 52 | The Communal Ledger Destroyed | nezikin | taxes | witnesses | |
| 53 | The Majority and the School | moed | schools | offices | **wrong** |
| 54 | The Appointment by Hereditary Claim | nezikin | offices | inheritance | |
| 55 | The Rival Charitable Societies | zeraim | charity | offices | |
| 56 | The Ransom Subscription | nashim | captives | charity | |
| 57 | The Courtier's Sealed Privilege | nezikin | kingdom | procedure | |
| 58 | The Outsider's Appeal | nezikin | procedure | | |
| 59 | The Community That Divided | nezikin | loans | taxes | |
| 60 | The Drought Assessment | nezikin | taxes | charity | |
| 61 | The Missing Torah Scroll | moed | scribal | property | |
| 62 | The Ruined Mezuzot | moed | scribal | trade | |
| 63 | The Ritual Slaughterer's Apprentice | kodashim | kashrut | | |
| 64 | The Community's Divided Eruv | moed | shabbat | | |
| 65 | The Synagogue Seat Inherited | moed | synagogue | inheritance | |
| 66 | The Holiday Wine Scandal | moed | gentile_wine | festivals | partly |
| 67 | The Shofar With a Crack | moed | high_holy_days | | |
| 68 | The Sabbath Market Stall | moed | shabbat | trade | |
| 69 | The Cantor's Prior Ban | nezikin | cherem | prayer | partly |
| 70 | The Torah Reader's Wage | moed | wages | synagogue | partly |
| 71 | The Doubtful Fowl | kodashim | kashrut | | |
| 72 | The Paschal Oven | moed | pesach | | |
| 73 | The Ownerless Prayer Book | nezikin | property | scribal | |
| 74 | The Scribe's Incorrect Divine Name | moed | scribal | trade | |
| 75 | The Festival Charity Meal | zeraim | charity | festivals | |
| 76 | The Conflicting Fast-Day Customs | moed | fasts | | |
| 77 | The Rav Who Issued a Private Ban | nashim | cherem | procedure | **wrong** |
| 78 | The Widow's Public Charity Pledge | nashim | charity | oaths | |
| 79 | The Witness Who Changed His Story | nezikin | witnesses | | |
| 80 | The Judge's Brother-in-Law | nezikin | procedure | witnesses | |
| 81 | The Missing Witness Across the Border | nezikin | witnesses | loans | |
| 82 | The Confession Extracted in Fear | nezikin | procedure | witnesses | |
| 83 | The False Oath Allegation | nezikin | oaths | loans | |
| 84 | The Missing Court Seal | nezikin | witnesses | trade | |
| 85 | The Shopkeeper's Son as Witness | nezikin | witnesses | | |
| 86 | The Witness Who Cannot Hear | nezikin | witnesses | trade | |
| 87 | The Unavailable Defendant | nezikin | procedure | | |
| 88 | The Unqualified Third Judge | nezikin | procedure | | |
| 89 | The Written Confession | nezikin | witnesses | loans | |
| 90 | The Oath to Settle Accounts | nezikin | oaths | trade | |
| 91 | The Two Courts' Opposing Rulings | nezikin | procedure | | |
| 92 | The Unopened Letter | nezikin | witnesses | inheritance | |
| 93 | The Witness Who Benefited | nezikin | witnesses | | |
| 94 | The Poor Litigant's Hearing | nezikin | procedure | loans | |
| 95 | The Communal Officer on Trial | nezikin | procedure | offices | |
| 96 | The Oath in an Unfamiliar Language | nezikin | oaths | | |
| 97 | The Judge Who Heard One Side | nezikin | procedure | | |
| 98 | The Disputed Court Fee | nezikin | procedure | | |
| 99 | The Captives from a Border Raid | nashim | captives | | |
| 100 | The Merchant Before the Qadi | nezikin | kingdom | procedure | |
| 101 | The Christian Lord's Debt Claim | nezikin | kingdom | loans | |
| 102 | The Converted Husband's Property | nashim | converts | marriage | |
| 103 | The Refugee's Unfinished Loan | nezikin | loans | | |
| 104 | The Prisoner's Uncertain Release | nashim | captives | | |
| 105 | The Accusation of Sorcery | nezikin | sorcery | witnesses | |
| 106 | The Child Returned from Captivity | nezikin | maintenance | captives | partly |
| 107 | The Refugees' Wedding Contracts | nashim | marriage | witnesses | |
| 108 | The Sold Property After an Expulsion | nezikin | trade | kingdom | |
| 109 | The Woman Converted Under Duress | nezikin | converts | witnesses | partly |
| 110 | The Unredeemed Captive | nashim | captives | charity | |
| 111 | The Widow Against the Tax Farmer | nezikin | taxes | kingdom | no order |
| 112 | The Wounded Traveler | nezikin | damages | | |
| 113 | The Christian Court's Property Judgment | nezikin | kingdom | procedure | |
| 114 | The Disputed Convert's Betrothal | nashim | converts | marriage | |

### 3.1 What the flags say

**Wrong (2).**

- **Case 53, The Majority and the School: Moed.** Closing the communal school is a schools question,
  and that is Nezikin, Bava Batra 21a. Nothing in the case concerns the calendar.
- **Case 77, The Rav Who Issued a Private Ban: Nashim.** A scholar's ban is the laws of niddui,
  Moed Katan, which is Moed. Nothing in the case is about family law.

**Partly (5).** The main subject is elsewhere, but the secondary topic keeps the old order:

- **66, The Holiday Wine Scandal:** handled wine is Avodah Zarah, in Nezikin. The festival keeps Moed.
- **69, The Cantor's Prior Ban:** the ban is Moed. Prayer keeps Moed and adds Zeraim, but Nezikin is
  lost.
- **70, The Torah Reader's Wage:** the wage contract is Bava Metzia, in Nezikin. The synagogue keeps
  Moed.
- **106, The Child Returned from Captivity:** custody is Ketubot, in Nashim. Captives keeps both
  Nashim and Nezikin.
- **109, The Woman Converted Under Duress:** converts are Nashim. Witnesses keeps Nezikin.

**No order (8): cases 20, 28, 29, 45, 48, 49, 50, 111.** All are communal taxes, offices or the
lord's demands. Today any judge who has mastered Bavli Nezikin can cite on them. After this change
only a code, a responsum or a written book can. That is the intended effect, but it is a big change
for a young community. See open question 1.

**Changed coverage without a flag.** Many cases gain a second order through their secondary topic.
For example, case 12, The Shabbat Passage, now also takes Nezikin works through `neighbours`. The
generator's coverage report shows the full before-and-after (section 6.5).

### 3.2 Counts

Cases per topic (primary + secondary), to check no topic is dead weight:

| Topic | Cases | Topic | Cases | Topic | Cases |
|---|---|---|---|---|---|
| witnesses | 18 | trade | 16 | charity | 14 |
| procedure | 14 | kingdom | 11 | loans | 10 |
| taxes | 10 | offices | 9 | inheritance | 8 |
| marriage | 6 | maintenance | 6 | captives | 6 |
| neighbours | 6 | oaths | 6 | scribal | 5 |
| kashrut | 5 | synagogue | 5 | damages | 4 |
| divorce | 3 | cherem | 3 | schools | 3 |
| shabbat | 3 | property | 3 | prayer | 3 |
| converts | 3 | sorcery | 2 | wages | 2 |
| festivals | 2 | niddah | 1 | gentile_wine | 1 |
| high_holy_days | 1 | pesach | 1 | fasts | 1 |
| lineage | 0 | tithes | 0 | impurity | 0 |

The docket is mostly civil and communal law, which fits a medieval Bet Din. Three topics have no case:

- `lineage`, `tithes` and `impurity`;
- they cost nothing to keep, and future cases or she'elot can use them;
- a future docket batch should add at least a lineage case (a mamzer accusation, a kohen's marriage)
  and a tithes case (produce from the Land, or a gift to a kohen).

## 4. Sources and their topics

### 4.1 Covered automatically by order

These carry **no `topics` field**. They cover every topic whose orders include theirs.

- **Bavli volumes:** each order's volume.
  - Zeraim: prayer, tithes, charity.
  - Moed: shabbat, pesach, festivals, high_holy_days, fasts, prayer, scribal, synagogue, cherem,
    sorcery.
  - Nashim: marriage, divorce, lineage, maintenance, converts, oaths, captives.
  - Nezikin: schools, gentile_wine, charity, inheritance, loans, trade, damages, property,
    neighbours, wages, oaths, witnesses, procedure, captives, sorcery.
  - Kodashim: scribal, kashrut.
  - Tahorot: niddah, impurity.
- **Yerushalmi volumes:** the same, for its four orders.
- **The Mishnah** and **the Tosefta:** every topic that has an order, as all six orders do today. The
  Mishnah stays in `CITE_WEAKER_WORKS`.

### 4.2 Sources with a `topics` list

"Today" is the current `sedarim` value. The proposed lists follow what each work actually treats,
not what its genre suggests.

**Midrash halakha.**

| Work | Today | Proposed topics | Basis |
|---|---|---|---|
| Mekhilta | Moed, Nashim, Nezikin | shabbat, pesach, festivals, kashrut, maintenance, loans, damages, property, oaths, witnesses, procedure | Exodus: Passover, Shabbat, the festival cycle, meat in milk (23:19), the wife's due (21:10), Mishpatim's loans, damages and bailees, the bailee's oath, the judges and witnesses of 23:1–8 |
| Sifra | Kodashim, Tahorot | kashrut, niddah, impurity, lineage, high_holy_days, festivals, tithes, charity, loans, trade, wages | Leviticus: forbidden foods (11), purity (12–15), the priests (21), Yom Kippur (16), the festivals (23), the tithe of 27, the gleanings (19), interest and fair dealing (25), wages (19:13) |
| Sifre Numbers | Zeraim, Moed, Nashim, Nezikin | tithes, impurity, festivals, prayer, marriage, inheritance, oaths | Numbers: priestly gifts (18), the red heifer (19), the offerings of the festivals (28–29), the priestly blessing (6), the sotah (5), the daughters of Zelophehad (27, 36), vows (30) |
| Sifre Deuteronomy | Zeraim, Moed, Nashim, Nezikin | prayer, scribal, kashrut, tithes, charity, pesach, festivals, marriage, divorce, lineage, inheritance, loans, wages, witnesses, procedure | Deuteronomy: the Shema, mezuzah and the scroll; forbidden foods (14); tithes and release (14–15); the festivals (16); marriage, divorce and the assembly (22–24); the firstborn's share (21); interest and wages (23–24); witnesses and judges (16–19) |

**Liturgy and custom.**

| Work | Today | Proposed topics |
|---|---|---|
| Seder Rav Amram | Zeraim, Moed | prayer, synagogue, shabbat, pesach, festivals, high_holy_days, fasts |
| Machzor Vitry | Zeraim, Moed | prayer, synagogue, shabbat, pesach, festivals, high_holy_days, fasts, marriage (the wedding blessings and ketubah forms) |
| Sefer ha-Manhig | Moed | prayer, synagogue, shabbat, pesach, festivals, high_holy_days, fasts |

**Commentaries on the Talmud and Mishnah.**

| Work | Today | Proposed topics |
|---|---|---|
| Rashi on the Talmud | all six | every topic with an order except tithes and impurity. Rashi on the Bavli has Berakhot alone in Zeraim, and Niddah alone in Tahorot. |
| Tosafot | Moed, Nashim, Nezikin, Kodashim | every topic with an order in Zeraim (Berakhot only), Moed, Nashim, Nezikin or Kodashim: that is, all except tithes, niddah and impurity |
| Rabbenu Hananel | Moed, Nashim, Nezikin | every topic with an order in Moed, Nashim or Nezikin, plus prayer (his Berakhot) |
| Isaac of Siponto on Zeraim | Zeraim | tithes, charity, prayer |

These could stay order-based: generated from the topic table and the orders they comment on. That
is how the generator should build them, so no list is kept by hand (section 6.1).

**Rabbanite codes.**

| Work | Today | Proposed topics | Note |
|---|---|---|---|
| Halakhot Gedolot | all six | every topic with an order | the geonic code follows the Talmud's tractates |
| Halakhot of the Rif | all six | every topic with an order except tithes and impurity | the Rif omits Zeraim except Berakhot, and Kodashim and Tahorot except Hullin and Niddah |
| Mishneh Torah | all six | **all 35**, including taxes, offices, cherem and kingdom | the only complete code of the period: tax and "law of the kingdom" in Gezelah 5; judges, bans and courts in Sanhedrin and Talmud Torah |
| Sefer Mitzvot Gadol | all six | every topic with an order, plus cherem | arranged by commandment, so little communal law |
| Or Zarua | all six | every topic with an order, plus taxes, offices, cherem and kingdom | the Ashkenazi compendium is full of communal responsa |
| Sefer ha-Chinukh | all six | every topic with an order | commandments only |
| Arba'ah Turim | all six | **all 35** | Orah Hayyim, Yoreh De'ah, Even ha-Ezer and Hoshen Mishpat cover every domain; taxes and the kingdom in Hoshen Mishpat 163 and 369 |
| Maggid Mishneh | all six | the Mishneh Torah's topics, minus tithes, impurity and sorcery | it covers only some books of the Mishneh Torah: see open question 4 |

**Karaite and Beta Israel codes.** They cover what Karaite law treats at length: the calendar,
Shabbat, food, purity, marriage and inheritance. They do not cover the Rabbanite communal
institutions.

| Work | Today | Proposed topics |
|---|---|---|
| Sefer ha-Mitzvot of Anan | all six | shabbat, pesach, festivals, high_holy_days, fasts, prayer, kashrut, niddah, impurity, marriage, divorce, lineage, inheritance, damages, loans, witnesses, oaths |
| Kitab al-Anwar | all six | Anan's list plus converts and sorcery. Qirqisani treats sectarian and gentile questions at length. |
| Levi ben Yefet's Sefer ha-Mitzvot | all six | Anan's list plus trade and property |
| Eshkol ha-Kofer | all six | Anan's list plus tithes and sorcery |
| Te'ezaza Sanbat | Moed | shabbat |

**Responsa: narrow by content.**

| Work | Today | Proposed topics | Basis |
|---|---|---|---|
| Responsa of the Maharam | Moed, Nashim, Nezikin | taxes, offices, cherem, kingdom, marriage, divorce | Meir of Rothenburg's best-known rulings are on: communal taxation and majority rule; the takkanot and bans of the Rhineland communities; the Jews' standing before lords; marriage and divorce |
| Responsa of the Rashba | Moed, Nashim, Nezikin | trade, loans, witnesses, taxes, offices, kingdom | Rashba's thousands of answers lean heavily on: commerce and deeds; the Aragonese communities' tax and takkanah disputes; relations with royal officials |

Both now **lose Moed**, which they hardly touch. Both **gain the "no order" topics**, the only place
besides the Mishneh Torah, the Tur and Or Zarua where those topics can be cited. A narrow responsum
that hits a tax case is exactly the "precise but narrow" source the rewards draft asks for.

### 4.3 Counts

- **Sources with a hand-kept `topics` list:** 22.
  - 4 midrash halakha;
  - 3 liturgy;
  - 8 Rabbanite codes, the Maggid Mishneh and Or Zarua among them;
  - 5 Karaite and Beta Israel codes;
  - 2 responsa.
- **Sources whose topics are generated from orders:** 4 commentaries.
- **Sources covered automatically through their order:** the Mishnah, the Tosefta, and the 10 Talmud
  volumes.

## 5. Weaker and stronger citations

- **`CITE_WEAKER_WORKS`** keeps the Mishnah. The book-rewards draft wants the responsa there too.
  With topics, the responsa are already narrow. Making them weaker as well would make them rarely
  worth citing. **Recommendation:** leave them at full strength, and let narrowness be their cost.
  See open question 2.
- **Codes as stronger citations** (book-rewards draft, Part C) is a follow-up. One way to do it is
  through topics: a code citing on a case's **primary** topic gets the strength bonus, and one citing
  on the secondary topic does not. This needs the case to pass both topics separately, which the
  build below does.
- **Law-family depth strengthening a ruling** is independent of topics. It belongs in the measure
  step, `kehillah_din_cite_measure_effect`.

## 6. Build notes

### 6.1 The generator owns the tables

Add three tables to `scripts/kehillah_library_catalog.py`, beside `SEDARIM`. The 114 hand-wired
`kehillah_din_case_N_pick_effect` lines then become generated output, not edits made by batch scripts.

- **`TOPICS`:** an ordered list of `(id, domain, orders)`, following section 2.
- **`DOMAINS`:** the 8 domain ids, for loc and the coverage report.
- **`CASE_TOPICS`:** `{case_number: (primary, secondary_or_None)}`, following section 3. Since 2026-12-29 each
  answer of the forty rewritten cases has a topic of its own and the case's topics, one to three, are made from
  them: [answer topics](../implementation/2026-12-29-bet-din-answer-topics-and-sway.md).

Future `kehillah_wire_docket_batch*.py` scripts add a line to `CASE_TOPICS`, not a pick line.

Coverage is computed by one function. `work_topics(f, w)` replaces `work_sedarim`:

- **Talmud volume:** every topic whose orders include its order.
- **Mishnah or Tosefta:** every topic with an order.
- **A work with `"topics_from_orders": [...]`** (the four commentaries): every topic whose orders
  meet that list.
- **Otherwise:** `w["topics"]`.

### 6.2 Catalog data

- In `kehillah_library_catalog.json`, replace `sedarim` with `topics` on the 22 works in section 4.2.
- Replace it with `topics_from_orders` on the four commentaries.
- Remove it from the Mishnah and the Tosefta. They become a special case in `work_topics`, as the
  Talmud volumes are now.
- Keep `sedarim` readable for one release, for anything else that reads it. Grep first; today only
  the citation writer and the gloss dispatch use it.

### 6.3 The picker reads topics

Two kinds of output replace today's six `kehillah_din_covers_<seder>_trigger` triggers and six
`kehillah_din_pick_citations_<seder>_effect` effects.

**First, the case effect sets its topics and calls one picker:**

```
kehillah_din_case_12_pick_effect = {
	kehillah_din_pick_citations_effect = { T1 = shabbat T2 = neighbours }
}
```

A case with one topic passes `T2 = none`.

**Second, one picker effect.** Inside it, each work's candidacy test is one generated line block:

```
# work_mishneh_torah: covers every topic
# work_responsa_maharam:
OR = { flag:$T1$ = flag:taxes flag:$T1$ = flag:offices ... flag:$T2$ = flag:taxes ... }
```

It is better to generate a per-work scripted trigger that takes the two topics:

```
kehillah_din_<f>_covers_trigger = { OR = { flag:$T1$ = flag:x ... } }
```

The picker then calls it with `T1 = $T1$ T2 = $T2$`. Works that cover every topic skip the OR
entirely.

**The cost is small, and it is script, not GUI.**

- About 45 citeable catalog works, each with a trigger of at most 70 short lines.
- That is roughly 2–3 k lines in all, against the six order-copies of the pick effect today.
- Check the generated file size against today's before committing.

Grounded, innovative and conviction ranking, `kehillah_din_cite_measure_effect` and the roll are
unchanged. They receive the same candidate scopes as before.

### 6.4 Books written in play

Authored works today:

- a Talmudics book has `global_var:kehillah_wk_<slot>_seder`, set by
  `kehillah_sefer_gloss_seder_dispatch_effect` from the work it glosses;
- old saves fall back to Nezikin through `kehillah_din_seder_migrate_effect`.

Proposed, by `AUTHORED_KINDS`:

| Kind | Topics |
|---|---|
| 2 Commentary on the Talmud, 7 Novellae on the Talmud | Keep `_seder`. The authored work covers every topic of that order: generated, the same expansion as a Talmud volume. No new variable. |
| 4 Code of Law | Two new globals, `kehillah_wk_<slot>_topic_1` and `_topic_2`, holding flags. Set at writing, from the author's two most-cited topics (6.5's tally). Fallback: the two topics of the author's most recent cases. A code written by a judge who has ruled on taxes covers taxes. |
| 3 Responsa | The same two globals, but **one** topic only: his most-cited topic. Narrow, like the catalog responsa. |
| 1, 5, 6, 8 (Torah commentary, philosophy, piyyutim, polemic) | No court topics. Piyyutim may later carry `prayer` and `festivals` for she'elot and sermons, but not for the Bet Din. |

The authored test in the per-work trigger becomes:

```
OR = {
	global_var:kehillah_wk_<f>_topic_1 ?= flag:$T1$
	global_var:kehillah_wk_<f>_topic_2 ?= flag:$T1$
	... the same for $T2$ ...
	AND = { has_global_variable = kehillah_wk_<f>_seder  <seder→topics expansion> }
}
```

Open question 3 asks whether the author should pick the topics instead.

### 6.5 The judge's topic tally (small, optional)

Kind 4 and kind 3 need "his most-cited topics". The cheapest version keeps one character variable
per topic on judges, `kehillah_din_ruled_<topic>`, raised by 1 each time he sits on a case with that
topic. That is up to 35 variables, set only on characters who sit on the Bet Din.

The cheaper alternative is a short **variable list** of the last 6 case topics, `kehillah_din_recent_topics`,
holding flags. Prefer the list: it is bounded, and it needs no per-topic values.

### 6.6 Loc and GUI

- **Loc:** one key per topic, `kehillah_din_topic_<id>`, plus one per domain,
  `kehillah_din_domain_<id>`. That is about 43 short keys, in a generated `kehillah_din_topics_l_english.yml`.
- **No per-case GUI, no per-topic GUI.** This follows the memory lesson, where 1 MB of generated
  .gui led to a 26 GB boot. Where the UI shows a topic, it uses one shared text widget and a computed
  key, `Localize(Concatenate('kehillah_din_topic_', ...))`, never one widget per topic. Two places
  can show topics:
  - **The case opening:** a line such as "A question of Shabbat and the eruv". It is in-world, it
    links the concept tooltip, and it is one key with the topic as an argument.
  - **The library book card:** "Cited at court on: …". It is computed from a generated per-work
    `kehillah_lib_topics_<f>` loc string: one string per work, about 45 strings in all.
- **Effects stay in vanilla tooltips.** The greyed-out cite option, `kehillah_din_no_source_tt`,
  should name the topic: "No judge has studied a work on Communal taxes". It uses the same computed
  key, and has no prose about odds.

### 6.7 Checking coverage

**Offline, in the generator (cheapest, do first).** A `--coverage` flag prints:

- cases per topic;
- works per topic;
- for each case, before and after, the number of catalog works that can be cited, split into
  Talmud and Mishnah versus everything else;
- every case whose topics no catalog work at all covers. There should be none: the Mishneh Torah and
  the Tur cover everything.

This answers most balance questions without booting the game.

**Live, a debug event.** Add `kehillah_debug.<next>` to `events/kehillah_debug_events.txt`.

- **Scope:** the player as judge.
- **What it does:** for each of the 114 cases, it runs that case's covers test against the player's
  mastered works, and `debug_log`s each case number with the count of candidates.
- **What it is for:** it proves that the generated triggers match the generator's coverage report.
- **How to run it:** through `ck3_script` or `ck3_events` (docs/testing/xtiger-mcp-guide.md). Run it
  once with a judge who has mastered only Bavli Nezikin: the 8 "no order" cases should log 0.

### 6.8 Save compatibility

- Authored `_seder` globals are kept, so nothing is lost.
- Authored codes and responsa written before this change have no `_topic_*` globals. A one-time
  migration effect gives each existing code or responsa slot the topics of its `_seder` (codes) or
  `nezikin`'s `loans` (responsa). It follows the pattern of `kehillah_din_seder_migrate_effect`.

## 7. Beyond the Bet Din (not part of this build)

- **She'elot** (`kehillah_sheelah_interactions.txt`): a question carries one topic, and the answer's
  quality comes from mastered works on that topic.
- **Kashrut supervision:** the `kashrut` and `gentile_wine` topics.
- **Sermons:** `SERMON_TOPICS` maps sermon themes to work kinds. A festival sermon could also accept
  works covering `festivals`.

All of these reuse `TOPICS` and `work_topics` with no new data.

## 8. Open questions

1. **The "no order" cases.** The eight tax, office and lord cases (20, 28, 29, 45, 48, 49, 50 and 111)
   become uncitable for a judge who knows only the Talmud. Accept that, or give `taxes` a token
   Nezikin order (Bava Batra 7b)?
2. **Should responsa stay in `CITE_WEAKER_WORKS`?** They are now narrow; being weaker as well may be
   double punishment. Recommendation: not weaker.
3. **Authored codes' topics:** from the judge's own docket (automatic, as in 6.4), or picked by the
   author in the writing event (more control, one more choice)?
4. **The Maggid Mishneh's scope.** It survives only for some books of the Mishneh Torah: Zemanim,
   Nashim, Kedushah, Kinyan, Mishpatim and others. The list in 4.2 is an approximation. Check before
   building.
5. **Kitab al-Anwar and the other Karaite codes** get no communal topics. Correct for Karaite law, but
   their only Bet Din use would then be in family and calendar cases. Fine, since a Rabbanite court
   citing them is rare anyway?
6. **About 35 topics** is a little over the "about 30" first proposed. Candidates to merge:
   - `fasts` into `high_holy_days`;
   - `impurity` into `niddah`;
   - `gentile_wine` into `kashrut`.

   Each merge loses some precision for future she'elot.
7. **Three topics have no case** (`lineage`, `tithes`, `impurity`). Add cases for them in a later
   docket batch, or drop them?

**Addendum, 2026-12-22 (Daniel):** the topic names in this doc are superseded. They are now short (Divorce, Witnesses,
Communal Funds, Captives, Prayer, Education and so on), and each topic's tooltip says what it covers. The names and the
coverage lines are kept in `scripts/kehillah_din_topics.py` (`TOPICS`, `TOPIC_COVERS`). The ids are unchanged.
