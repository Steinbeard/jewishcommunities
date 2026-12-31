# Ways of reading: live-test checklist

**Status: READY, 2026-12-21.** One section per stage of the
[overnight build brief](../iteration/2026-12-21-overnight-build-brief.md). Lines marked **seen** passed
in the [playtest](2026-12-21-live-playtest-log.md); the rest have not been checked in the game.

How to use it: load a game as the Kehillah of Worms, open the console, and type the event named in
each section. The lines it writes to `debug.log` start with `WAYS` and the stage number. The checks
marked **eye** need you to look at the screen.

## Start here: the least certain checks

In this order. Each is explained in its stage's section below.

1. **An old save** (stages 1, 8, 9, 10). Load one from before 2026-12-21 and let one January pass.
   Homiletics becomes Midrash, held sparks become inspirations, and every rite gains a Guarded Study
   doctrine and a Canon. No old save has been loaded.
2. **Finish a commentary through the real scheme** (stage 8). The three titles, the manuscript's name
   and the Ledger entry. Only the debug route has been run.
3. **An AI author takes a niche you were working on** (stage 8).
4. **A Synod's motions on Guarded Study** (stage 9).
5. **A Karaite, Samaritan or Beta Israel player** (stages 4, 5, 9, 10): the canon slot, the standing
   text, sermons by Peshat, and defying the rite.
6. **Guarded Study against the tenets** (stage 9): each greys the other in the rite window.
7. **Tell a story of the sages in court** (stage 7), after studying Aggadah in the Talmud.
8. **The favour contracts** (stage 11): whether the choices are good ones.

## Stage 1: Homiletics folded into Midrash

- `event kehillah_ways_debug.1` gives you an old save's Homiletics and folds it. Every line should
  say `ok`, and Midrash on the Prophets should be at least 3.
- **eye** The Prophets' card lists Peshat, Remez, Midrash and Sod; the Writings' card lists Peshat,
  Midrash, Devotion and Sod. No card, tooltip or option says Homiletics.
- **eye** Sod on the Prophets or the Writings shows the line "Sod beyond the Torah" in its chance.
- **eye** Finish a step of Devotion on the Writings. The result shows its own passage (Psalm 51 at
  the first step), not a general line. `event kehillah_study_gallery.200` and `.300` page through
  every passage on the Prophets and the Writings.
- Load a save made before 2026-12-21 and let one January pass. Anyone who had Homiletics has at
  least that depth in Midrash on the same book, and no reward named for Homiletics is left.

## Stage 2: the grid of ways

- `event kehillah_ways_debug.2` prints your rite's grid. For Worms: Midrash, Iyyun and Devotion are
  1 or 2, and nothing is 3.
- **eye** Hover the subject line of a library card. The tooltip is a table: six ways down, Scripture,
  the Talmud and books of thought across. The rows line up; each way and each reading opens its own
  tooltip.
- **eye** Each way has its own colour and shape on the cards: plain sense a blue diamond, derash a
  teal triangle, philosophy a silver hexagon, the hidden a lilac star, law a clay square, devotion an
  ochre circle. The silver of Philosophy must not be mistaken for the grey of a locked reading.
- **eye** The Learning window's Readings tab has one heading per way, and the marks beside the
  readings match the cards.

## Stage 3: what opens a reading

- `event kehillah_ways_debug.3` reads the Guide for you. It must offer Philosophy and leave Remez
  closed, unless you hold Reasoned Theology.
- Take up Reasoned Theology yourself, then open the Torah's card. Remez is open, and its tooltip names
  the tenet as the reason. The same with Esotericism and Sod.
- **eye** The Kuzari's card says it teaches Devotion, argues for Sacred Homeland and Covenant
  Community, and argues against Reasoned Theology.
- **eye** The study panel's chance has no line "Commentaries mastered in this field". Writing a book
  still has it.

## Stage 4: Torah Tradition

- `event kehillah_ways_debug.4`: every line should say `ok`.
- **eye** Open your faith. The doctrine that was "Halakha Authority" is now "Torah Tradition", and
  yours reads "Rabbinic (Written and Oral Torah)". The long name fits its box in the
  rite window (**seen**).
- **eye** Haymanot shows "Orit Tradition" with the book icon, and its head of faith can be elected
  from men who are not Kohanim.
- **eye** Samaritans still regard the Beta Israel as evil, and the reverse, as before.
- Restore the Kohen Gadol: your rite takes "Temple Priesthood", and the next head must be a Kohen.

## Stage 6: what a case is about

- `event kehillah_ways_debug.6` tries every case as a judge who has read only the Bavli's Nezikin. It
  lists the cases he has nothing for. Those must include 20, 28, 29, 45, 48, 49, 50 and 111 (taxes,
  offices and the kingdom), and no line may say `FAIL`. Check afterwards that your own books are all
  still marked as read.
- **eye** Open a case in a Bet Din. The text ends "The case turns on ...", naming one or two topics,
  each with a tooltip that says where the Talmud treats it. **Seen**, but not the tooltips.
- **eye** On a tax case with only the Talmud read, the citation options are grey and the tooltip names
  the topic.
- **eye** Hover the reward line of the Rif or the Responsa of the Maharam in the library. The study
  benefits end with what it is cited on at court.

## Stage 8: writing

- `event kehillah_ways_debug.8` on a scholar with an adult heir. It takes you to one step below the
  bottom of Nevi'im in Peshat, writes a commentary on it a day later, and has the heir read it. Look
  for `WAYS 8 wrote ...` with a title, and for "written help" that is higher after than before. No
  line may say `FAILED`. It replaces whatever holds your first Parshanut place, so use a test save.
- `event kehillah_writing_debug.3` gives six ideas as an AI scholar would find them and lists every
  place, with what each still needs. `kehillah_writing_debug.2` only lists.
- **eye** Learning window, Inspirations tab: up to six cards, two for each discipline, each with a
  short checklist, a Write button that is only live when the list is done, and Set Aside. **Seen**,
  except Set Aside and pressing Write.
- **eye** Finish a commentary. The title event offers three titles that read well and are not the same
  book name twice. The manuscript in your inventory takes the one you chose, and so does the Ledger.
- **eye** A title on a pattern reads "Minhat Meir", with "The Offering of Meir" beside it.
- **eye** Sefarim Ledger with no work selected: the right pane lists every kind of book and how many
  of its three places are taken. Close a work's card to come back to it.
- **eye** Finish a step on a core text. The result names the inspiration, or says there is no place.
- **eye** Hold an inspiration whose third place an AI author takes. The event names the author, the
  book and where a copy is, and the card gains the line about going deeper.
- **eye** A scholar who seeks a patron names a book that fits its niche in the inspiration window.
- **old save** Held sparks become inspirations at the first yearly pulse.

## Stage 5: sermons

- `event kehillah_ways_debug.5` on a Rabbanite logs a sermon for peace at each depth of Midrash on
  Nevi'im: the base must read 10, 14, 18, 22, 26, 30, and stop rising where the text's own limit is
  reached. `event kehillah_sermon_debug.1` logs your own depth and base on all three texts.
- **eye** Choose a sermon's subject. Each option's tooltip names the study it draws on ("Your Midrash
  on Nevi'im: Versed", or "You have not studied Nevi'im beyond a first reading."), and the size of the
  gain differs between subjects when your depths do.
- **eye** Have the Dayyan preach. The same line gives the Dayyan's name and depth, not yours.
- **eye** A Karaite community's sermon speaks of Peshat instead.
- **eye** Choose the text. A code you have read (say, on charity, for a sermon on tzedakah) can be
  quoted "for what it rules". A commentary you have read on the text is named in the tooltip.

## Stage 7: citations and ruling styles

- (Removed 2026-12-31 with the old Bet Din screens.) `event kehillah_ways_debug.7` on a Rabbanite who has read some Talmud. For six cases it logs what
  he could cite in each style, how he comes to it, his depth and the chance it holds. Case 20 (taxes)
  must show Pesak 0 and Iyyun 0, "Innovative by analogy" if he has gone deeper in Iyyun anywhere, and
  Traditional only if he has read a code. More depth means a higher chance until
  the limit of 95, which a judge with Learning above 30 reaches with any book.
- **eye** The citation screen now has up to four choices: a traditional source, an innovative one,
  a story of the sages, and none. Each of the first three is grey, with a reason, when you have no source for
  it. **Seen** for the traditional and the story; hover the reason on the innovative one.
- **eye** Hover a citation. There is one line for each cause (your argument, the book, your own
  study, a commentary, the style), and the lines add up to the chance shown, unless the line about
  the limit appears.
- **eye** On a tax case the traditional option says no part of the Talmud treats taxes at length.
- **eye** The outcome part of each tooltip shows what the style pays if it holds: Stability by size,
  Greatness by size and perhaps an inspiration, or the good opinion of both parties.
- **eye** The panel summary names each judge's style after "held" or "failed", and the ruling's own.
- **eye** An AI judge should pick the conciliatory option now and then, more often if he is
  compassionate or forgiving.
- The responsa of Rashba and Maharam are no longer weaker than other books at court.

## Stage 9: forbidden and discouraged

- `event kehillah_ways_debug.9` on any Jewish ruler logs Philosophy and Remez as discouraged (cells 6),
  then Mysticism and Sod, and puts the doctrine back. On a Karaite it also takes up Midrash against
  the rite and closes it again; the costs stay, so use a test save. No line may say `FAIL`.
- **eye** Reform a rite: Guarded Study shows three doctrines. "Wary of Philosophy" is greyed out while
  the tenet for philosophy is selected, and the tenet while the doctrine is. The same for "Wary of the
  Hidden" and Esotericism.
- **eye** At a Synod, Rite practice offers up to two more motions, on Guarded Study, and a passed one
  changes the doctrine.
- **eye** With a wary rite, the grid of readings says "Discouraged", and the study chance has a line
  "Your rite discourages this reading".
- **eye** Finish a step in a discouraged reading: no Piety, and your scholars think less of you.
- **eye** As a Karaite, finish a book of Midrash. The event offers "It is true, whatever our teachers
  say." with its costs. Afterwards the Torah offers Midrash, its icon is dim, and the grid says
  "Rejected, open to you".
- **eye** A step in it costs Piety and raises the cherem trait as a Banned book does.
- **old save** After one January, every Jewish rite holds "No Restriction".

## Stage 10: one Canon slot

- `event kehillah_ways_debug.10` names the canon of every Jewish rite. No line may say `FAIL`.
- **seen** Reform a Rabbinic rite. The Canon slot shows the Chariot, Babylonian and
  Land of Israel canons only, never Scripture Alone, the Samaritan or the Orit canon.
- **seen** In the same window change Torah Tradition to the Karaite one. The Canon slot
  must now offer Scripture Alone. The old canon stays selected and blocks the rite
  until you pick the new one.
- **eye** Reform a Karaite, a Malabar, a Samaritan and a Haymanot rite: each shows its own canon only.
- **eye** Hover the standing of a book as a Karaite, a Samaritan and a Beta Israel ruler. The text
  names Scripture Alone, the Samaritan Canon or the Orit Canon.
- **eye** No rite has split from its faith, or been called heretical, because of its canon.
- **old save** After one January, Karaite, Malabar, Samaritan and Haymanot rites hold their canon.

## Stage 11: contracts that end in a favour (prototype)

- `event kehillah_favour_debug.1` (the Scholar), `.2` (the Courtier), `.3` (the Merchant), on a
  Kehillah's leader. Each casts its people from the two households and starts a real contract; the
  first event comes a day later, and the last about seven weeks after that. `FAVOUR <n> UNRUN` means
  there was nobody to cast, or that another chain is still open: run one at a time. They cannot start any other way.
- **eye** Judge the choices more than the numbers: in each chain, were there two options you wanted?
- **eye** The last event offers the favour (a hook on the patron) beside another use for it.
- **eye** The contract closes with the native message, and nothing is left in the Contracts list.

# Fix pass after the first playtest

One section per item of the pass. Where a check says "live pass", the automated pass has looked at it.

## Fix 1. Bugs
- [ ] New game as Worms: no "doctrine changed" notification on the first days.
- [ ] Faith window: the Torah Tradition doctrines read Rabbinic, Scripturalist and Samaritan, with no parentheses.
- [ ] Bet Din: under "How the judges argued", each ruling has a "How it counts" line. Add the three up: the
      closing screen must agree (below 1 is a failed docket).
- [ ] A case you argued well and won is never counted as poor, unless "The court ruled against what the facts proved".

## Fix 2. One citation system
- [ ] Rule on a case: the recording option lists "For a strong / sound / weak ruling, ..." and, where the court spent
      money, what it was spent on. No line takes Stability.
- [ ] Close a docket that did not fail: no line takes Stability.
- [ ] Close a failed docket (`event kehillah_din_argument_debug` helps): one line takes it, and opens "The docket failed".
- [ ] No screen asks "On Whose Authority?".

## Fix 3. Odds
- [ ] A judge with Learning 20 or more and no study of the topic: the learned argument stands near 50%, not 90%.
- [ ] The same judge with Pesak or Iyyun at Expert on the topic: the citation adds about 16 for that depth.
- [ ] No chance above 90%, with or without a citation.

## Fix 4. Odds tooltips
- [ ] **eye** Argument options: three outcomes with chances that add to 100, factors beneath with points, none in prose.
- [ ] **eye** Citation options: "Studied Iyyun IV on ... in Talmud Bavli: ..." with a link on the reading, the depth,
      the topic and the volume. The points add up to the chance shown.
- [ ] Hover a depth (IV): its name and place among the five.
- [ ] After a middling argument the ruling screen says "argued it passably".

## Fix 5. Styles in the prose
- [ ] **eye** A ruling won on a cited argument reads "a strong innovative ruling", or "a sound traditional ruling".
- [ ] **eye** A ruling with no source behind it reads "a sound ruling", with no gap where the style would stand.
- [ ] Beside each judge: "argued it well, on traditional grounds".

## Fix 6. One option layout
- [ ] **eye** Compare a loans case and a tax case: the same four options, in the same order, with the same words.
- [ ] In the tax case, the lines under "It persuades the court" name the analogy, or the code.

## Fix 7. The case text
- [ ] **eye** Read ten cases across the docket. Who claims what, and what must the court decide? Anything still clever?
- [ ] **eye** The linked words in an opening show the source on hover, and nothing breaks where there is none.
- [ ] The ruling screen repeats the option's wording beside each judge, with no blank or ERROR where a name would be.

## Fix 8. The Inspiration screen
- [ ] **eye** Learning window, Inspirations: three columns, two rows, no scroll bar, nothing cut off. Try a work of
  philosophy (the longest list) and Rashi's own commentary in 1066.
- [ ] **eye** Empty places are bare cells. The tabs do not move between tabs.
- [ ] One depth is asked for, and it is one past the rite's record where the rite has gone that deep.
- [ ] "Could become ..." opens a hover with a description and a ticked list.
- [ ] An Ashkenazi with a Derash inspiration on the Torah is not offered Midrash Lekach Tov. One who knows Greek is.

## Fix 9. The householder and the newcomer
- [ ] "A House Among the Householders" gives a reason that is true of the man (his age, his marriage, or when he came).
- [ ] "A Place in the Quarter" with a building's post empty: the text says there is work, and a post is offered.
- [ ] The same event with every post filled: the text says so, and no post is offered.

## Fix 10. Favour contracts
- [ ] **eye** Run `event kehillah_favour_debug.1`, then look at the patron's home on the map. Is there a contract pin?
  Source says an offered contract has one; an accepted one is the open question.
- [ ] Run the lord's chain twice. No line claims that something is happening for the first time.

## Fix 11. Daniel's rulings on the assumptions
Two live passes are recorded in [the fix pass log](2026-12-21-fix-pass-live-log.md), with what neither could check.
- [ ] As a Karaite, read a volume of the Talmud: it opens like any book outside your canon, by Iyyun, with no depth track
      and no extra cost for the way of reading. (`event kehillah_ways_debug.11`)
- [ ] Discouraged study: no Piety, and nobody at court thinks less of you.
- [ ] A Synod adopts Hokhmah in a rite Wary of Philosophy: the doctrine goes at once, and a message says why
      (`event kehillah_ways_debug.12`).
- [ ] **eye** A ruling two judges won on innovative grounds and you on traditional ones reads "innovative", and a line under
      the judges says why.
- [ ] **eye** Citing a little-known book: its tooltip says so.
- [ ] A sermon on the portion in March or April offers a book on the laws of Passover.
- [ ] A restored priesthood: the Canon slot reads "No Canon Yet" (`event kehillah_ways_debug.13`, on a save you will not keep).
