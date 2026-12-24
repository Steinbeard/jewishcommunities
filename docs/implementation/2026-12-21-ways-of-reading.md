# Ways of reading, and the systems that read study: what was built

**Status: BUILT 2026-12-21, all eleven stages of the
[overnight build brief](../iteration/2026-12-21-overnight-build-brief.md).** xTiger shows no new error
against the baseline taken before the work. What was seen in the game is in the
[playtest log](../testing/2026-12-21-live-playtest-log.md); what needs a person's eye is in the
[checklist](../testing/2026-12-21-ways-of-reading-test-checklist.md). The design is the
[addendum](../spec/2026-12-20-ways-of-reading-addendum.md): its section 13 on writing, its section 12
on everything else. The [walkthrough page](../study-walkthrough/index.html) tells it as a story.

## Stages and commits

| Stage | What | Commit |
|---|---|---|
| 1 | Homiletics folded into Midrash | `38d01599` |
| 2 | Six ways of reading, and the grid | `6199a435` |
| 3 | What opens a reading | `1b829dac` |
| 4 | Torah Tradition; the Orit Tradition | `8bc0b26c` |
| 6 | Topics for cases and books | `221a0997` |
| 8 | Writing from inspirations | `2084f132` |
| 5 | Sermons from Midrash | `461dc86f` |
| 7 | Citations and ruling styles | `0387225e` |
| 9 | Forbidden and discouraged reading | `cf903690` |
| 10 | One Canon slot | `3f148b01` |
| 11 | Favour contracts, a prototype | `2f944715` |

## Where things are

- **Ways and readings:** `scripts/kehillah_reading_traditions.py`. The code still says "family" where
  the player sees "way".
- **Topics:** `scripts/kehillah_din_topics.py` holds the table of cases and books.
- **Inspirations and niches:** `scripts/kehillah_writing_niches.py` and `kehillah_writing_sparks.py`.
  Files and variables still say "spark".
- **Styles:** `common/scripted_triggers/kehillah_din_style_triggers.txt` and
  `kehillah_din_measure_citations_effect`.
- **Forbidden and discouraged:** `common/scripted_effects/kehillah_reading_stance_effects.txt`.
- **Canon:** `common/religion/doctrine_types/kehillah_canon_doctrines.txt`. `kehillah_rite_canon_effect`
  gives each rite its branch's canon every January.
- **Regenerating:** `python scripts/kehillah_regenerate.py`, then by hand
  `kehillah_generate_argument_panel_loc.py`, `kehillah_writing_ordinary_titles.py`,
  `kehillah_sefer_inspiration.py`, `kehillah_make_scheme_widget.py` and
  `kehillah_scheme_widget_sparks.py`.
- **Do not rerun** `scripts/kehillah_rewrite_docket_arguments.py`. It was a one-off, and it still holds
  the old citation screen.

## Departures from the specs

**Readings and doctrines**
- The rite readings tooltip is replaced by the grid, not kept beside it. Its Law row shows Pesak
  and Tradition as two lines.
- The Orit doctrine's id is `kehillah_orit_tradition_doctrine`. It keeps the modifier, cost and
  hostilities the Beta Israel had from the priestly doctrine. The vanilla Samaritan doctrine is
  overridden so that the two still regard each other as evil.
- Torah Tradition, Canon and Guarded Study doctrines cannot be learned passively by another rite.

**Topics and citations**
- There are 36 topics; the spec said about 35. I assigned topics to the works added in the catalog
  audit. Maggid Mishneh covers every topic but tithes, impurity and sorcery.
- The Mishnah alone is still a weaker source at court. The responsa no longer are. (Replaced 2026-12-22: broad books give fewer points a depth; see the addendum in 2026-12-22-bet-din-ruling-rework-plan.md.)
- The rule that a tradition with no Talmud cites from its own track is not built. Those judges cite
  codes only.
- Factor lines round, so the book's own line takes the remainder and the sum is right.

**Writing**
- Inspirations for a full niche ask that the author be deeper than every author in it. Counts of a
  niche run across all rites.
- A whole-Talmud commentary fills no single order's niche. The one niche "a code of the whole law"
  holds the historical codes; the niches for one domain of law hold only custom books.
- "Three books of that kind read" asks for fewer where the catalog has few of the kind.
- There is no shelf bonus for a custom book the reader has not read, and a patron's money covers only
  books the scholar has not read.
- **100 slots remain for written books.** The brief asks for the boot cost first; see the playtest
  log. Slots of forgotten books are still reused, though their place in the niche is remembered.
- "Room to write" sits in the Ledger's empty card pane, not in a tab of its own.

**Sermons**
- The Diplomacy term in a sermon's strength is gone, and preaching practice now favours Midrash.
- Law texts add a small fixed amount and get no bonus from commentaries.
- The Samaritan Pentateuch and the Orit stand in for every part of Scripture for their own readers.

**Canon**
- The three restored doctrines sit 5 apart from their neighbours in divergence. Branches already differ
  by far more, so the canon alone makes nobody heretical.
- `is_shown` also accepts the faith's present branch. In the game the slot follows
  a change of Torah Tradition made in the same window: the new branch's canon appears, the old one goes
  grey, and the player must pick the new one before the rite can be created.

## Decided by Daniel, 2026-12-21

**Settled later the same day**
- **Host terms stay on day 3.** The nearby-community list, the charter's obligations and the map view each need a day of
  their own after the start before the terms can be shown.
- **Neighboring canons stay 5 apart.** They were not held heretical in their own time.
- **22. Failed dockets stay rarer.**
- **The dye chain is dropped.** Daniel will choose from the
  [fifteen contract types](../iteration/2026-12-21-contract-type-brainstorm.md).
- **The close of a sitting.** One line for Stability, with its cause, in place of two; one line for the guests and
  judges. The docket bar has a label, since it is empty at 0 and below.


Numbers are those of the list below, from which these were taken.

**Changed**
- **3. The Talmud is no special case.** Iyyun on the Talmud and the Mishnah was closed to Karaites and Samaritans by a
  rule of its own. Daniel, later the same day, after a first answer that made it a forbidden way with its own costs and
  its own depth: "I don't think we need an exception." Both the block and that answer are gone. These books follow the
  general rule. A Karaite may read them, by Iyyun, and pays no cost for the way of reading. They are no core texts
  of the rite, so they have no depth to step through, like any other book outside its canon.
- **5. A discouraged step costs no opinion.** It pays no Piety and has the lower chance.
- **6. The doctrine goes when the tenet comes.** A Synod's reform drops it on the spot, and the game's `on_rite_updated`
  covers every other route. Members get a message that names the tenet and the doctrine. January stays as the net for
  old saves.
- **10. The ruling's style is the one most of the winning judges used** whose arguments held. The presiding judge breaks
  a tie. If the presiding judge is not among them, the first of them does. A line under the three judges says which
  it was. (`kehillah_din_ruling_style_triggers.txt`)
- **12. Festivals come from the holiday system.** It keeps no dates, only the months in which each festival's scenes may
  fall, and who keeps it. Those are now shared triggers, `jewish_holiday_season_<festival>_trigger`, and the sermon
  reads them. Passover is March and April, Shavuot May and June, the New Year September, the Day of Atonement and Sukkot
  September and October. In September and October a law book on either subject will serve.
- **14. Historical authors take a place in the niche.** They did already: every one of their works counts from the day
  it is written, and one written into a full niche leaves it over-full. The assumption was worded wrongly. A test now
  holds it. The exceptions are the commentaries on the whole Talmud (Rabbenu Hananel, Rashi, the Tosafot, and the
  Arukh): they belong to no one order, so they neither count nor close.

**Stand, with an addition**
- **8.** A little-known book says so in the tooltip of the option that cites it, with the weight it adds and a hover that
  explains it.
- **19.** A restored Temple Priesthood holds a doctrine named No Canon Yet, whose text says why.

**Stand as starting values: untested numbers, to watch in play**
- 4 (25 Piety for a forbidden step), 9 (one inspiration in five from an innovative ruling, which could fill the six
  places), 11, 16 and 18.

**Stand:** 1, 2, 7, 13, 15, 17, 20, 21.

## Assumed, for Daniel to overturn

**Readings**
1. The Kuzari's old Homiletics becomes Devotion, and it now argues for Sacred Homeland.
2. Devotion on the Writings is open to every Rabbanite. Sod on the Prophets and the Writings is 5
   harder than on the Torah.
4. Defying the rite costs what a banned book does, and each later step costs 25 Piety. AI characters
   never do it.
7. A rite reformed to the Orit Tradition is treated as Haymanot by the library. In old saves Haymanot
   moves to it, unless a Kohen Gadol was restored.

**Rulings**
9. Style rewards are small, go to the community that called the court, and are paid only when the
   argument holds: a minor gain in Stability; or a minor gain in Greatness and one chance in five of an
   inspiration; or 10 opinion from both parties.
11. An analogy uses the judge's average depth over his best four orders, less one.

**Writing**
13. A failed scheme keeps the inspiration.
15. Every finished book enters the Ledger. Quality decides only the manuscript and its reward.
16. A school is founded by a historical work, or by a commentary of depth 4 or more.
17. Written books on no core text help their readers across the whole way.
18. Books of commandments ask for Peshat on the Torah at 3 and two books of their kind.

**Found in play, for a decision**
- *Settled by the fix pass, item 3.* The chance that a citation holds stopped at 95, and Learning alone could reach it.

**Canon and contracts**
20. A Rabbinic rite with none takes the Babylonian canon, and Minhag Yerushalmi its own.
21. The favour contracts are a sketch for judging the idea. See
    [the proposal](../spec/2026-12-21-favour-contracts-proposal.md).

**From the fix pass**
22. One held argument on the winning side makes a ruling good, unless the facts fault it. Failed dockets will be rarer than before.
23. A poor ruling and a refused ruling cost no standing. The -4 and -5 were paid as Stability later. An appeal that the host's court upholds, after the sitting, still costs standing.
24. Fixed Affluence and Greatness costs with no spending behind them were removed as well. About thirty costs remain, for payments, repairs and support.
25. Traditional citations still add a little Stability when the argument holds.
26. Learning counts once, in the argument, and no longer again in the citation. The same +10 limit holds for Diplomacy and Stewardship.
27. The points in item 3 are starting values. All sit in `kehillah_din_argument_values.txt` and `kehillah_bet_din_sources_values.txt`.
28. The middling outcome is real, not only shown: 40% of what does not persuade, at half weight.
29. When the Mishnah is the volume a judge knows best, the line says it counts one depth lower. (Replaced 2026-12-22: broad books give fewer points a depth; see the addendum in 2026-12-22-bet-din-ruling-rework-plan.md.)
30. Rulings are strong, sound or weak in every text, where some said great, good or poor.
31. The citation options no longer name the book in the option's own text. It is the second or third line of the tooltip.
32. A case's source is shown only where the workbook calls the passage a direct parallel, or where the analogy is plain to
    a player. The 42 left out are listed under fix 7. The workbook's own sign-off by an expert is still open.
33. Lines that a writer can still work towards (Learning, a language to learn, books to read) do not hide a historical
    work from the card. Only lines about where the writer lives, or the writer's people, do.
34. A rite's record counts from the third depth, as elsewhere. So a book that asks only the second depth does not also
    ask the writer to be the first in the rite to reach it.
35. Daniel's missing job offer was a quarter with no post open that the newcomer could hold. Source gives no other cause,
    but Daniel's save was not examined.
<!--fp-->

## Fix pass, after the first playtest

| Item | Commit |
|---|---|
| 1 Bugs | `d115f203` |
| 2 One citation system | `8adfde1a` |
| 3 Odds | `45a17a53` |
| 4 Odds tooltips | `8cbeb399` |
| 5 Styles in the prose | `c6437f0c` |
| 6 One option layout | `6bfe349f` |
| 7 Case text | `6dace8f9` |
| 8 Inspiration screen | `9015c8d1` |
| 9 Householder and newcomer | `a072b7e2` |
| 10 Favour contracts | `30adc16b` |
| 11 Daniel's rulings on the assumptions | under "Decided by Daniel" above |

**1. Bugs.**
- Guarded Study: the religion held the default doctrine, but `rite_has_doctrine` looks at the rite alone,
  so every rite was given it on day one. Every Jewish rite and faith now defines it. The canon seeding had
  no such fault: every rite but the priestly one, which has no canon, already defines its canon.
- Failed dockets: each case's score was added correctly. The threshold was at fault. A held argument is
  worth 20 and a good ruling began at 30, so a case the judge won alone, with "You argued it well" on the
  screen, counted -1. A good ruling now begins at 16, and each ruling says what it counted and where the
  docket stands.

**2. One citation system.**
- The old choice of authority (`kehillah_din_cite.0001`, with its Stability gain and its 25% "unease") could
  no longer be reached: nothing opened it. It is deleted, with the third judge's old events, the "by
  conviction" place, their constants and about 1,400 lines of text.
- The Stability penalties Daniel saw had another cause. About 150 fixed losses sat in the case events, one
  for nearly every direction a court could rule in, whatever the ruling's quality. They are gone. Costs to
  Affluence stay only where the ruling spends money, and each says on what.
- A poor ruling, and a loser who refuses the ruling, no longer lower the court's standing. A failed docket
  still does, and that is the only way a sitting costs Stability.
- The recording option names each cause: "For a sound ruling, Greatness: Minor bonus". So does the closing
  screen: "The docket failed, and the court lost standing".

**3. Odds.** Two sums, each point shown:
- An argument starts at 45 (40 for the learned one). Its skill gives 1 per point from 10, at most 10 either way
  (was 2, at most 20). Nature gives 8 or 5 as before, Iyyun on the topic 3 per depth, the Dayyan's preparation and
  an unqualified judge what they did.
- A source adds its points straight to that: half a point per step of the book's standing in the rite (0-5), 4 per
  depth in the law of the case (0-20), 3, 6 or 9 for the best commentary read, and 3 for a Traditional ruling.
- The total stops at 90 and never falls below 10. A judge of Learning 25 with no study of the topic holds a
  learned argument half the time; with the topic at Expert and a large commentary, he reaches the ceiling.

**4. Odds tooltips.** Each option of the argument and citation screens now shows vanilla's list of outcomes:
"It persuades the court", "A middling argument", "It fails", each with its chance. What raises the chance stands
under the first, one line each with its points; what lowers it, or is missing, under the last. Readings, depths,
topics, books, traits and styles are links. The two sums add up to the chance shown.
- The middling outcome is new, after Daniel's sketch. Of what does not persuade, four parts in ten are middling.
  A middling argument weighs 10 (one that persuades 20, one that fails 2). Its source earns no citation, and its
  style pays nothing.
- One set of effects in `kehillah_din_argument_effects.txt` serves all 114 cases, where each case had its own copy.

**5. Styles in the prose.** The ruling screen now reads "a strong innovative ruling" (strong, sound or weak, then the
style of the first judge on the winning side whose cited argument persuaded). Beside each judge: "argued it well, on
innovative grounds". The same three words serve the docket's score and the reward lines.

*Will an Ashkenazi judge nearly always rule innovatively?* If he has only studied as his rite teaches, yes. Minhag
Ashkenaz holds Iyyun and Aggadah on the Talmud (its tenets favour both). Pesak it does not hold.
- **Innovative** is open to him from his first depth of Iyyun, on the case's order or by analogy. Iyyun counts twice:
  4 per depth in the citation, and 3 per depth in the learned argument.
- **Traditional** is always open, for he can cite the Talmud as the most established book. Without Pesak it gains only
  the book's standing and 3. Two routes make it strong. Any code on the topic counts as the first depth of Pesak, or
  the second when the code is Authoritative in his rite. And reading a code can teach him Pesak, which he can then
  deepen on the orders his court needs. *Religious Legal Pronouncements*, held by him or adopted by the rite at a Synod,
  opens Pesak too.
- **Conciliatory** is open to him from Aggadah, which his rite also holds.
- An Ashkenazi judge at Iyyun III on a loans case gains 12 for depth on innovative grounds, and nothing for depth on
  traditional ones. With one code read he gains 4 or 8 there, and 3 for the style. So codes narrow the gap and
  Pesak closes it.
- AI judges do not weigh the odds. They choose Traditional about twice as often as Innovative, whatever their rite.

**6. One option layout.** The citation screen offers the same four options in the same order for every case: his own
judgment, settled law, reasoning, a story of the sages. A style he has no source for stands greyed in its own place,
with the reason. The names no longer change with the source. A tax, office or kingdom case differs only in its factor
lines, where an analogy or a code is named as the source.

**7. The cases rewritten.** All 114 cases have new text: the opening, the options, the outcomes, the facts and the
log. Each opening says what happened, what each side claims, and ends with what the court must decide. The outcomes say
what was done and no more. The sentences that judged the ruling after the facts are gone: one shared line says whether
the facts support it.
- Cases 97 and 1-9 keep their own structure, and have the same treatment.
- The text of record is now the localization. `scripts/kehillah_docket_batch*_data.py` holds the old wording: do not
  regenerate from it.
- **Sources.** 72 cases have linked words in the opening. On hover they show the source that the repo records, in
  `localization/english/kehillah_din_case_sources_l_english.yml`. Eleven of these cite a medieval record: seven documents of
  the Cairo Geniza close to the case (16, 17, 19, 22, 23, 24, 26), two that only resemble it (37, 100), the Gerona and Perpignan
  responsa of 1346 (20), and a responsum of Rabbi Meir of Rothenburg (25). The rest cite the Talmud or the Mishnah
  passage the workbook checked.
- **No source.** 42 cases have none: 21, 27, 29, 31, 36, 39, 43, 46, 49, 50, 51, 53, 54, 57, 58, 59, 61, 62, 65, 66,
  69, 70, 72, 74, 75, 77, 87, 91, 92, 94, 96, 98, 101, 102, 103, 105, 106, 108, 109, 111, 113, 114. For these the
  workbook records only a loose or procedural analogy (for example Shabbat 7:2, the kinds of work, for spoiled mezuzot),
  and no document. Showing it as the source of the case would mislead.

**8. The Inspiration screen.** `scripts/kehillah_writing_sparks.py` (`gui`, `niche_lines`, `niche_home`).
- **One list.** A commentary asked three things about one depth: a depth, "deeper than your rite had gone, or to the
  bottom", and "deeper than every author". It now asks one depth, the largest of the three, worked out from the record.
  An example is "Expert in Derash on the Torah". The line "a place among the lasting works", which was always ticked, is
  gone. Other books show "deeper than any author" only when their niche is full.
- **The historical work** is one line under the list, "Could become ...". What it was, and what it asks beyond an
  ordinary book, are on its hover. A historical author's own book (Rashi's on the Torah) lists only what that book asks.
- **Layout.** Three columns, one for each discipline, two places in each, no scroll bar. The tabs now sit above the
  picture, so they do not move when the Inspirations tab hides the picture and its text. The text is on the tab's hover.
  An empty place is a bare cell.
  **Superseded 2026-12-22** (Daniel: "This UI really needs some love"): one row for each discipline, two wide cards in
  each, as tall as their lists. An open place is a pale card, "No inspiration yet". It scrolls only when the lists are
  long, as Rashi's own seven-line books can be. Tests and xTiger checked; not yet seen in game.
  **Fixed 2026-12-23** (Daniel's screenshot: rows pushed right, second cards off the page): vanilla's `expand` grows
  sideways as well as down, so headings and cards now have fixed widths, two cards of 272 to a row. Seen in game the
  same day: open, held and long cards, and scrolling. The crosses lost their 60% opacity, which hid them on the dark cards.
  **Redesigned 2026-12-23** (Daniel: "I feel like this could look better still"): each inspiration is a full-width row
  with a manuscript's picture, the historical work it could become or else the book it came from
  (`kehillah_sefer_portrait_<work>`; loose leaves when no catalogued book gave it). Open places are thin strips, one for an
  empty discipline, with "n of 2" in its tinted heading. A gold frame marks a book ready to write, and an empty tab says how
  inspirations come. Two columns with the picture on top, and with it at the side, were tried in game and set aside: the
  first took too much height, the second squeezed the text. Seen in game: Rashi's own seven lines, responsa, ready, empty.
- **The whole Learning window (2026-12-23,** Daniel: "a little unpolished and rough. Text is hard to read and the UI doesn't
  feel so cohesive"**).** Every tab now uses the Inspirations look, from shared types at the top of
  `gui/kehillah_learning_window.gui`: `kehillah_learning_heading` (tinted band; on Readings, the colour of the way's own
  mark), `kehillah_learning_empty_strip`, `kehillah_learning_stat`, and one dark plate, all 550 wide. The grey `#weak` text
  could hardly be read on the plates, so a plate maps it to the lighter grey (`format_override`). The band with the portrait
  is lower and the same on all four tabs, with three figures (works, readings, inspirations) and the chavruta; what a tab
  holds moved to the tab's hover. Core texts and other books show their manuscript; teachers, their portrait. Readings not
  begun have a heading and marks. Seen in game on Rashi, Rav Isaac of Worms, Rav Yitzhak and a scholar lent two books.
- **The Greek midrash.** It is Midrash Lekach Tov. Its author must know Greek or live in the Balkans, but the card named
  it to anyone who read the Torah by Derash. The same held for every work tied to a place. A work is now named only to
  a writer who meets its lines about tongue-or-country and, for Sefer Hasidim, culture.
- **The Rashi link** was never a link to a character: it opened the description of the book, so it works in an 867 start.
  Its label did name him before he was born. A book known by its author is now called what it is ("the great plain-sense
  commentary on the Torah").

**9. Two events.**
- **"A House Among the Householders"** now gives the reason `kehillah_householder_trigger` found, in one sentence: raised
  to head a household because the community was short of families; settled this year, with a spouse or alone; grown and
  married; or 25 or older and unmarried. What a householder is, and does for the community, is on the linked word.
- **The person another community sends** is `kehillah_arrival.1`, "A Place in the Quarter". It offers the two open posts
  that suit the person best. When it offers none, either every post is filled or none of the open ones can be held by that
  person, and until now nothing said so. The text now says which. The sentence reads what the ranking stored, so it
  cannot disagree with the offers. I found no case in source where a fitting open post is hidden. The refugees' audience
  (`kehillah_arrival.2`) has the same line.

**10. Favour contracts.** "Which he has not done before" is gone from the lord's scene, and "who has never written to
you before" from the scholar's letter, for the same reason. The chains are otherwise untouched.
- **Does such a contract appear on the map? From source, yes, at least while it is offered.** Every contract is made with
  a `location`; these use the patron's own. The game's map layer (`gui/map_icon_layer.gui`) draws a pin on each province
  that holds one of the player's contracts (`ProvinceIcon.HasTaskContract`, `task_contract_location_icon`). The pin shows
  the contract's difficulty and opens it on a click. It asks nothing about `travel`, and hides only for a nomad ruler.
- What source cannot settle: whether the engine still lists a contract there once it has been accepted. The debug events
  accept theirs at once, so that is the state the live pass sees.

## Old saves

Most repairs wait for the first January after loading: Homiletics becomes Midrash, held sparks become
inspirations, written responsa borrow topics, and rites gain Guarded Study and a Canon. Custom-book
bonuses under the old scheme are dropped. No old save has been loaded to test this.

## Learned about the engine

- Accepting a task contract starts a new chain, and saved scopes do not follow. Keep people as
  variables on the contract.
- In `debug_log`, `ROOT.Char` prints blank; use `THIS.Char`.
- A failed `custom_description` prints `NOT_<key>`. Give every such key a `NOT_` text; xTiger does not
  notice one that is missing.
- A greyed option needs `show_as_unavailable`, or a failed trigger hides it.

## Left as found

- 71 raw screenshots (628 MB) under `docs/testing/screenshots/2026-12-15-study-rework*` are not
  committed. They are in the backup made before the work:
  `C:\Users\Daniel\Documents\claude-automation\backups\jewishcommunities-pre-ways-of-reading-2026-12-21.tar.gz`.
- `sofer-tiger-validation.tmp` went in with the checkpoint commit, as the brief asked for the whole
  state unchanged.
- Some script tests failed before the work and still do. None is new. The employment and
  business-position tests rewrite a live effects file, so do not run them in the live checkout or
  beside each other.
