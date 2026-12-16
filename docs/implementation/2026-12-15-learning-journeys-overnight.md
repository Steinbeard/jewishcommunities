**Status:** BUILT, 2026-12-15 overnight run (interactive session, at Daniel's "Start overnight run").
Slices 1, 2, 3a and 3b of [Learning journeys](../spec/2026-12-15-learning-journeys.md) section 14.14
are built and live-checked; slices 4-6 are not started. This records what the code does and where
it departs from the spec.

# Learning journeys: the overnight build

## What was built

| Slice | Commit | Spec | What it does |
|---|---|---|---|
| 1. The building is the yeshiva | 9609270b | 14.1-14.4 | Found a Yeshiva retired; its gates moved into the Yeshiva tier's can_construct. Rank read from the building (`kehillah_yeshiva_rank_value`: 1 Yeshiva, 2 Academy, 3 Metivta). Fame gates the Academy (80) and the Metivta (140) and no longer feeds Greatness. The quarter district mirrors the Beit Midrash line (`kehillah_qd_beit_midrash_01-05`). Start ranks: Jerusalem 1066 and Sura/Pumbedita 867 Metivtot; Lucena 1066 and Baghdad 1178 Academies. |
| 2. The regency | 435f163e | 13.6, 14.8 | Vanilla `temporary_regency` for a Kehillah leader who sets out or is imprisoned, ended on return and on release (`kehillah_regency_on_actions.txt`). |
| 3a. Gaonates by name | 5f7ed421 | 14.10-14.13 | A Gaonate is Sura, Pumbedita or the Land of Israel. A named seat is filled yearly when its community has a Metivta and a rabbi of a Rabbanite rite leads it, vacant otherwise. A fallen name is taken up by a qualifying community at or near the site. Proclaim and Restore a Gaonate retired. The Kallah is Babylonian only. 1178 compromise: representative Gaonim at Kufa and Anbar. |
| 3b. The Mount of Olives | the commit after 5f7ed421 | 14.13 | `activity_kehillah_mount_of_olives`: the Land of Israel's Gaon, at Sukkot (August-October). It has three phases: the Procession, the Proclamation of the Year, and Titles and Bans, which includes the optional ban on the Karaites. The close reuses the Kallah's host rewards and adds the gifts. |

## Departures from the spec

1. **The 1066 vacant seats are held names, not scattered records (14.10).** The spec put a
   fallen-Gaonate record (`kehillah_scattered_*`) on Kufa's and Anbar's counties. Instead, the
   living communities of Sura and Pumbedita keep the name with no geonic mark. That is a vacant
   seat, which the yearly check fills once the community has a Metivta and a rabbi leads it. The
   outcome is the one the spec wanted: each is first in line for its own name, and the name is
   never lost. A seat that falls while vacant is still remembered (the scatter now keeps any
   named academy).
2. **The Land of Israel in 1178 is a vacant name at Jerusalem, not a fallen record (14.12, 14.13).**
   The mod has a Jerusalem community in 1178 (holder 9001054), so the seed of fallen names
   skips it. Jerusalem now starts in 1178 as a Yeshiva (fame 20) holding the name with the seat
   vacant. The first live check found it starting as a living Metivta; that was fixed before the
   3a commit.
3. **Taking up a fallen name needs the full seat conditions.** The spec asks only for a Metivta in
   range (14.11). The build also asks for a rabbi leader, so taking up a name always fills the
   seat. Otherwise the news of a restored Gaonate would go out with nobody in the seat.
4. **The Mount of Olives is player-only for now.** An AI Gaon of the Land of Israel does not
   convene it. The Kallah's landed stand-in pattern would be the way to add that.
5. **The Assembly's season and timing.** Players plan it in July to September, and guests have
   one month to arrive, so it meets in August to October. The live check found that the Kallah's
   two-month arrival put it in December.
6. **Placeholder art.** The Mount of Olives uses copies of the Kallah's activity, header and
   phase icons (`gfx/interface/.../*mount_of_olives*`, `phase_kehillah_olives_*`).
7. **The retired map buildings stay defined.** `kehillah_quarter_yeshiva_01/_02` are kept but
   inert (`can_construct_potential = { always = no }`), and the mirror sync removes them from old
   saves.
8. **The Exilarch's electors** rank yeshivot by `kehillah_exilarch_geonim_order_value`, which adds
   1000 for a geonic mark. Sura and Pumbedita in 1066 lose that bonus, so they now rank by fame.
   This was not live-checked.

## Not built, held for Daniel

- **Candidacy weighting for geonic seats (14.11).** It changes succession, which is the area with
  crash history, and needs Daniel's playtest.
- **The rosh yeshiva invitations (section 8).**
- **Syphon Treasury (13.6 item 3).** It is left as vanilla's: an AI regent can use it at swing 0.
- **Baghdad in 1178 (14.13).** RESOLVED 2026-12-16: see the addendum below.
- **Slices 4-6:** the Yeshiva Visit term, book visits, and disciples and students. Each replaces
  a live system (Study at a Yeshiva, Learn Torah journeys, background enrolment). I stopped
  before them rather than leave one half-converted overnight.
  BUILT 2026-12-16 in an interactive session: see the slice 4-6 sections below.

## Addendum 2026-12-16: the 1178 start reworked (Daniel)

This supersedes the 1178 placements in spec 14.13 and in slice 3a above. Daniel's direction: put
the historical people where the mechanics need them, and use a nearby county "like a suburb" when
two playable leaders share one city.

| Seat in 1178 | Before | Now |
|---|---|---|
| Baghdad | Samuel ben Eli, an Academy | Samuel of Mosul (9000618), made Exilarch by the game start |
| Pumbedita (Anbar) | Nahum, an invented Gaon | Samuel ben Eli (9001122), Gaon; his academy claimed Pumbedita's succession |
| Sura (Kufa) | Yosef, an invented Gaon | Yosef, leader of a small community; the seat stands vacant |
| Jerusalem | Shlomo, the name held with the seat vacant | No community; destroyed in 1099, with no refounding |
| Damascus | Shmuel, a representative leader | Ezra ben Abraham (9001462), Gaon of Eretz HaTzvi |
| Giza, new title `d_kehillah_fustat_shamiyyin` | none | Sar Shalom ben Moses ha-Levi (9000978), the Fustat claimant |

**How it works:**
- **Exilarch.** The game start already installs a Davidic Baghdad leader as Exilarch when the
  office is empty (the 867 path). Samuel was given diplomacy 11 and an education trait. The
  office record now places him at 1178.10.2 instead of 1179.1.1.
- **Mosul.** Zakkai ha-Nasi (9001221), Davidic, already leads Mosul in 1178 with the regional
  nasi style. The rival claimant of 1174, David ben Hodaya, is not modelled.
- **Two Gaonim of Eretz HaTzvi.** Both seats hold the name `eretz_yisrael` and are seeded as
  Metivtot. The yearly check treats each seat on its own, so no new mechanism was needed. The
  academy's display name changed from "the Land of Israel" to "Eretz HaTzvi" in every bookmark.
- **Ezra's family.** His brother Sar Shalom ben Abraham (9001463) is his av bet din. Their father
  Abraham ben Mazhir (9001464) is dead. Their dates are estimates.
- **The archive title.** The Palestinian Gaonate archive title used to give Sar Shalom ben Moses
  its seat at the 1178 start, because its vacancy fell before 1178.10.1. That is fixed.
- **The Mount of Olives.** It now needs the host's quarter to be in Jerusalem, so neither Gaon in
  exile can hold it in 1178.
- **Destruction records.** I checked all 71 communities living in 1178. The Almohad losses
  already have records; Jerusalem was the only one still counted as living.
- **Bookmark.** Samuel ben Eli's bookmark entry now shows Pumbedita.
- **Generated list.** `kehillah_history_character_triggers.txt` was regenerated with the new
  characters. Another session has uncommitted work in that file, so it is not in this commit.

**Fustat's own name (2026-12-16, Daniel).** The Shamiyyin seat holds a fourth geonic name,
`land_of_israel`, shown as "the Gaonate of the Land of Israel". Damascus keeps "Eretz HaTzvi".
Historically both men claimed the same academy, so the two labels are a readability liberty. The
geonic-name triggers, the name custom loc and the Mount of Olives accept both. A fallen
`land_of_israel` seat leaves a record that a community nearby can take up, as with the others.
Another session's uncommitted rite-head election gives +20 to `eretz_yisrael` for the Yerushalmi
rite; it does not count `land_of_israel`, which favours Damascus. That may be what we want.

**Ideas for later (not built):**
- An anti-Exilarch, like an anti-pope: a rival Davidic claimant recognised by part of the world.
- The Fustat feud: Sar Shalom against Maimonides (the *Megillat Zuta* quarrel) as gameplay.
- Rival claims to one geonic name as a mechanic. Today two holders simply coexist.
- Maimonides leads Fustat in 1178, but the Geniza evidence makes Sar Shalom head of Egypt's Jews
  from 1171. Not changed.


**Live-test checklist (new 1178 game, `bm_1178_kehillah`):**
1. The bookmark screen shows Shmuel ben Eli under "Gaon, Kehillah of Pumbedita". His pin sits
   near Baghdad.
2. Samuel of Mosul leads the Kehillah of Baghdad and holds the Exilarchate.
3. Shmuel ben Eli is Gaon of Pumbedita, has a Metivta, and can host the Kallah.
4. Sura has a small yeshiva, holds the name, and its seat is vacant.
5. Ezra leads Damascus as Gaon of Eretz HaTzvi. Sar Shalom ben Moses leads the Kehillah of the
   Shamiyyin at Giza as Gaon of the Land of Israel.
6. Ezra's brother Sar Shalom is in his court.
7. Sar Shalom ben Moses does not also hold the archive title "Palestinian Gaonate".
8. Jerusalem has no community, and the ledger lists it as destroyed in 1099.
9. Neither Gaon can plan the Assembly on the Mount of Olives.
10. In 1066, Jerusalem's Gaon can still plan it.
11. error.log has no new `kehillah` lines after a month of play.

## Slice 4, 2026-12-16: the Yeshiva Visit term

**Status:** built, source-checked and xTiger-clean; not live-tested (Daniel tests at the end).

The spec's 14.9 item 3: a term with a teacher (12.2), cohorts, semicha by academy (14.6), shiur
quality by tier (12.4).

**How it works:**
- The old "Study at a Yeshiva" planner (`activity_kehillah_yeshiva_study`) is now the term. Its
  name is "Yeshiva Visit: A Term"; the decision is "Go Up for a Yeshiva Term".
- The calendar is two terms a year: winter (November to February) and summer (May to July). The
  months between are the kallah months. Terms are numbered in `kehillah_yeshiva_next_term_value`
  (summer of year Y is 2Y; the winter that opens in November of Y is 2Y+1).
- A player who arrives joins the term in progress, or the next to open. Arriving late is allowed.
  His cohort is the term he arrived for (`kehillah_yeshiva_cohort`).
- The stay holds him to the end of that term. The activity's monthly pulse checks it
  (`kehillah_yeshiva_term_end_check_effect`). At the end he is counted a term. If he is ready he
  receives semicha at once. Otherwise the new event `kehillah_yeshiva.0330` asks him to stay for
  the next term or go home. Going home keeps his place on the roll and his count of terms.
- Semicha needs two terms (`kehillah_yeshiva_semicha_min_terms`) and the old mastery. Seasons no
  longer count towards it.
- A student who studies at home, in his own community's yeshiva, is counted by the quarterly study
  tick, the same way.
- Only a yeshiva with a teacher who holds semicha takes students for a term: the leader, or his
  rosh yeshiva (`kehillah_yeshiva_runs_terms_trigger`, 12.3). It needs tier 3 or higher (13.4).
- A geonic academy names its graduate a Haver. He gets the existing `kehillah_olives_haver_modifier`,
  and the semicha event reads his name "among its Haverim". Elsewhere the teacher's words stay as
  they were. The Rabbi trait and its rights are the same either way (14.6).
- The study-scheme bonus on the benches is now by tier: Yeshiva +10, Academy +15, Metivta +20.
  It was a flat +15.

**Departures from the spec:**
- **Two activity types, not one with two intents.** The planner's `is_location_valid` cannot read
  the chosen intent, so the term and the book visit cannot show different destinations from one
  activity. They stay `activity_kehillah_yeshiva_study` (the term) and
  `activity_kehillah_learn_torah_journey` (books). Both are named as Yeshiva Visits.
- **Karaites' Maskil event (14.7) waits for slice 5.** The spec gives Karaites only the book
  visit (12.5), so they never enter a term. Their teacher's recognition belongs with book visits.
- **The cohort is recorded, not yet used.** `kehillah_study_peers_trigger` still reads the whole
  roll. Slice 6 brings the AI students who would make a cohort different from the roll.
- **The Haver modifier is the Mount of Olives one, renamed in its description.** It is one mark
  for any geonic academy's Haver, rather than a second modifier with the same effect.
- **The leave and return decisions stay.** "Leave the Yeshiva" and "Return to the Yeshiva" still
  work, and the quarter count still drives the season events. Only the name and the semicha rule
  changed. This is the reversible choice; retiring them can follow once the term is live-tested.

**Old saves (spec section 9):** a student enrolled before this change has no count of terms. He
starts counting from the next term to end, so he needs two more terms for semicha.

**Live-test checklist (slice 4):**
1. Worms 1066: the decision reads "Go Up for a Yeshiva Term", and the planner's title is "Yeshiva
   Visit: A Term".
2. The planner pins only yeshivot whose leader or rosh yeshiva holds semicha.
3. Arrive in August or later: the event at the end of February asks whether to stay. Arrive in
   March to July: it asks at the start of August.
4. "I will keep my place on the benches" keeps him there through the next term. Check that the
   stay does not end early: the second `progress_activity_phase_after` call must reset the
   phase's timer, as the semicha "linger" option already relies on.
5. "I will go home" sends him home, and the study tooltip still shows his terms.
6. After two terms with enough mastery, semicha comes at the term's end. At Pumbedita (1178) or
   another geonic academy, the event reads "among its Haverim" and he gains "Haver of the Academy".
7. Studying a sefer on the benches shows the tier line ("The benches of a Metivta") in the scheme's
   success breakdown.
8. error.log has no new `kehillah` lines.

## Slice 5, 2026-12-16: book visits

**Status:** built, source-checked and xTiger-clean; not live-tested (Daniel tests at the end).

The spec's 14.9 item 4: book visits without the always-offered copy (section 4), open to every Jew
(section 1). Two additions: Daniel's temple holdings (below), and the Karaite Maskil (14.7), moved
here from slice 4.

**How it works:**
- **Who goes.** Any adult Jew can plan the book visit (`kehillah_journey_visitor_trigger`): a
  Kehillah leader, a landed Jewish ruler or an adventurer, rabbi or not. Before, only Kehillah
  rabbis and Karaites could. Studying a book abroad already worked for non-rabbis
  (`kehillah_study_non_rabbi_xp_effect`).
- **The copy is occasional.** After studying, `kehillah_journey_copy_offer_effect` checks three
  things:
  - the visitor has a library of his own, a Kehillah's or a landed one (`var:kehillah_own_library`);
  - that library has no acquisition underway;
  - the host's library holds books his own lacks.
  If all three hold, the event comes up half the time (`kehillah_journey_copy_offer_chance`).
- **The copy event.** `kehillah_learn_torah_journey.0006`, rewritten, names up to two of those
  books, foundational works first. Choosing one opens the ordinary Acquire Books route choice
  (`kehillah_library.0005`): buy it, have their scribes copy it, or borrow the exemplar for his own
  sofer.
- **What was retired.** The old self-copy and hired-scribe stays, `kehillah_journey_carry_copy_effect`,
  `kehillah_journey_can_carry_copy_trigger` and their four values.
- **Temple holdings (Daniel, 2026-12-16: "include temple holdings that are advanced enough as
  valid read book targets").** Section 3 of the spec already named them. A landed library can be
  a destination when:
  - it is a temple holding with at least a **House of Study** (`kehillah_temple_beit_midrash_02`,
    the level that can seat a yeshiva);
  - it is held by a Jew and is not sealed;
  - it holds a work the visitor has not mastered.
  It shows in the planner, scored by its unmastered works, and in the start check. A plan made in
  the Library's "Held in Other Libraries" roster now works for it too. The arrival event finds it
  when no Kehillah sits in that province, and its holder is the host in the portraits.
  **The threshold is one line** in `kehillah_journey_landed_library_trigger`. A plain Beit Midrash
  (`_01`) would match the Kehillah side, where a Beit Midrash already allows book visits (13.4).
- **The Maskil (14.7).** A Karaite who visits a Karaite teacher's library counts the visit
  (`kehillah_maskil_visits`). On the second (`kehillah_maskil_min_visits`), with Learning at the
  ordination floor, the teacher names him maskil (`kehillah_learn_torah_journey.0020`). He gains
  Religious Scholar (`lifestyle_scholar`), or 20 XP in it if he has it already. There is no Rabbi
  trait and no semicha event.

**Departures from the spec:**
- **Two suggestions, not "two or three".** The event reuses the planning event's two offer slots
  and their names.
- **All three acquisition routes, not only sofer-borrows.** Section 4 names the sofer-borrows
  route. The event opens the ordinary route choice instead, so a visitor without his own scribe
  can still buy or commission the copy. Nothing new is built for the copy.
- **The Maskil counts visits, not terms.** Karaites have no term (12.5). Two visits with a Karaite
  teacher stand in for 14.7's "same terms-and-depth rule".
- **The 23 works.** Destinations are still judged by the 23 works the Yeshiva Visit has always
  checked, not the whole catalog. Temple libraries use the same list
  (`kehillah_journey_library_has_unmastered_trigger`). Widening it to the catalog is a separate
  change.

**Old saves:** nothing stored changes shape. A visit in progress when the save loads finishes
under the new copy rule.

**Live-test checklist (slice 5):**
1. A landed Jewish ruler (or a non-rabbi Kehillah leader) sees "Plan a Yeshiva Visit" and can
   start the book visit.
2. A Christian ruler does not see it.
3. A temple holding with a House of Study and an unmastered work is pinned in the planner. One with
   only a Beit Midrash is not.
4. Arrive at a temple holding: the arrival event shows its holder and offers its books.
5. After studying, with your library lacking books the host holds, the copy event comes up about
   half the time. It names two books, and each opens "How Shall We Acquire It?".
6. With an acquisition already underway, the copy event never comes up, and the visit ends after
   the study.
7. A Karaite visiting a Karaite teacher twice, with Learning 8 or more, is named maskil and gains
   Religious Scholar.
8. error.log has no new `kehillah` lines, in particular no "Failed to fetch variable" from the
   planner's tooltips.

## Slice 6, 2026-12-16: disciples and students

**Status:** built, source-checked and xTiger-clean; not live-tested (Daniel tests at the end).

The spec's 14.9 item 5: Disciples (12.6), the student cap (6.3), AI students as guests from the
catchment (13.5).

**How it works:**
- **The Disciple** (`kehillah_disciple`, 12.6). It is a new relation pair:
  - The teacher holds "Disciple" toward a few students. Its tooltip names the concept, *talmid
    muvhak*.
  - The student's side (`kehillah_disciple_teacher`) is hidden, so a disciple sees his teacher as
    Teacher, the same as any student.
  - Every student, disciple or not, keeps the Student relation (`kehillah_talmid`).
- **How a Disciple is named.** Each quarter, the yeshiva's teacher (its rosh yeshiva, or the leader
  who teaches) may name one, while he has fewer than three (`kehillah_disciple_cap`). He picks his
  most learned student who:
  - has been on the benches a year (`kehillah_disciple_min_quarters`);
  - is present;
  - is nobody's disciple yet.
  A player teacher is asked in the new event `kehillah_yeshiva.0340`, "A Student Stands Out".
  Turning him down keeps that student from being asked about for two years. An AI teacher names
  his disciple without an event. The player as a student is never told whether he is a disciple
  (12.6).
- **The cap** (`kehillah_yeshiva_student_cap_value`, 6.3) is the travelling students a yeshiva
  takes: 4 at a Yeshiva, 8 at an Academy, 16 at a Metivta, plus one for every 5 Greatness. A
  Metivta at Greatness 100 takes 36. Arrivals stop when the roll is full. The community's own
  bachurim still enrol from home and are not held back by it.
- **AI students as guests** (13.5). A travelling student is now a real bachur, a young unmarried
  courtier with no post, from a community that is all of these:
  - AI-led;
  - of the same faith;
  - within the yeshiva's reach (or the nearby band);
  - without a yeshiva of its own.
  He comes as a **guest** (`add_visiting_courtier`), and his teacher's Student relation, a special
  guest, keeps him at the court. His home is recorded (`kehillah_student_home`). When he is
  ordained, he takes a Dayyan's seat if one is open, as before; otherwise he goes home. A Lamdan
  goes home too. A generated student, as before but now also a guest, comes only when no
  community can send one. If he has nowhere to go, he stays on as a courtier, as travelling
  students always did.

**Departures from the spec:**
- **No Disciple row in the Relationships tab.** Disciples show as a relation on the character and
  in his tooltip. They are also counted among the Students row, which already lists every
  `kehillah_talmid`. A separate row would need another change to `window_character.gui`.
- **No count and list in the Learning window** ("34 students; 6 have semicha"). The cap is
  enforced but not yet shown. Section 13.2's "N of M places filled" belongs with that window.
- **What a Disciple does is not built yet.** The spec gives disciples more she'elot, the carrying
  on of the teacher's school, and full events for their milestones. The relation and the naming are
  in place for those to read; each is a small follow-up.
- **A notification for every other student** (12.6) is the existing arrival news, unchanged.
- **The courtiers' auto-enrolment** is kept. Section 7 retired it, but 13.5 rebuilt it as
  guests. The home bachurim are not travelling students, so they stay as they were.
- **Players' courtiers never travel.** Only AI-led communities send students, so nobody leaves a
  player's court without the player's say.

**Old saves:** a travelling student enrolled before this is a courtier, not a guest. He has no
home recorded and stays where he is when he leaves. The cap counts him.

**Live-test checklist (slice 6):**
1. At a Yeshiva-tier community, over a few years, travelling students arrive from nearby
   communities without a yeshiva. Each shows in the court window as a guest (the teacher's
   "Student"), not a courtier, and the community he came from has one bachur fewer.
2. Arrivals stop once the roll reaches the cap (4 plus Greatness ÷ 5 at a Yeshiva).
3. A player rosh yeshiva (or a teaching leader) gets "A Student Stands Out" for a student with a
   year on the benches. Accepting shows "Disciple" on that student. The student's own view still
   shows only "Teacher".
4. No more than three Disciples at once. A refused student is not asked about again for two years.
5. A guest student ordained without a Dayyan's seat to go to returns to his home community's court.
6. A guest who becomes a Lamdan returns home too.
7. Guests do not wander off before graduating. Watch one through a year.
8. error.log has no new `kehillah` lines.

## Follow-up, 2026-12-16: pace of study; the copy event starts the sofer

**Status:** built, source-checked and xTiger-clean; not live-tested.

Daniel's review of slices 4 to 6:

> "Can we make getting semicha easier or harder depending on personality traits and learning?"

**Pace of study** (`kehillah_yeshiva_aptitude_value`, 50 to 200, usual 100):
- Learning: 3 a point above or below 10 (-30 to +45).
- Diligent +20, lazy -20; patient +10, impatient -10; ambitious +10.
- Intelligence: quick +10, intelligent +20, genius +30. Slow -15, stupid -25, imbecile -35.

It works on both kinds of student:
- A player student's mastery each season is scaled by it (`kehillah_yeshiva_paced_season_mastery_value`).
  A genius with Learning 20 masters at about twice the usual rate; a lazy, slow one at about half.
- An AI student's seasons before the yearly ordination are 8 × 100 ÷ pace
  (`kehillah_yeshiva_paced_quarters_value`), 4 to 14. The Lamdan limit stays 16.
- The two-term minimum and the Learning floor are unchanged, so no one is ordained in one term.

The yeshiva progress line shows the pace as quick, steady or slow (`KehillahYeshivaPace`; quick at
130 and above, slow below 80).

> "This should be an opportunity to have your sofer immediately start copying the book that's
> mentioned, maybe for a discount relative to the normal flow?"

**The copy event** (`kehillah_learn_torah_journey.0006`) no longer opens Acquire Books' route
choice:
- Choosing a book has your sofer borrow the host's exemplar and start the copy at once
  (`kehillah_journey_start_sofer_copy_effect`). This is Acquire Books' borrow route
  (`kehillah_library.0005`, option c), at half its price (`kehillah_journey_copy_discount = 0.5`).
- It takes the same time: about 18 months, or 9 with a Scriptorium or a Great House of Study.
- The event comes only when your library has a copyist: a Sofer's Workshop in the quarter, or a
  Beit Midrash on a landed library (`kehillah_journey_has_copyist_trigger`).
- The host is grateful (+10), as with the borrow route.

**The temple threshold** stays at a House of Study (Daniel, same day: "a mid-tier house of study
is an okay limit").

**Live-test checklist (follow-up):**
1. A genius, diligent student with high Learning shows "quick" and reaches semicha in about two
   terms. A slow, lazy one shows "slow".
2. The copy event offers only when the library has a Sofer's Workshop. Choosing a book takes half
   the usual borrow price, and the library's bookcase shows the copy in progress.
3. The copy arrives (`kehillah_library.0003`) after the stated time.

## Follow-up, 2026-12-16: the semicha estimate; up to three teachers

**Status:** built, source-checked and xTiger-clean; not live-tested.

> "Do we show progress towards semicha in the activity anywhere? Does vanilla show progress in any
> activity? And do we show players an accurate estimate of how long it might take them?"
>
> "I thought we agreed to take away the 1 teacher limit?" (then: "Yes.")

**The estimate.** Before this, mastery and terms showed only in the yeshiva events' text, with no
estimate of when the student would be ready.
- **Where it shows.** The term's activity window now has a progress panel, as vanilla's University
  Visit and Imperial Examination do (`activity_window_widgets`, the summary slot):
  - a bar for mastery toward semicha;
  - the line "Toward semicha: by the summer of 1068, if you stay on the benches".
  The tooltip gives mastery and the mastery gained a season, the pace of study, the seasons still
  to study, the terms completed, and the Learning needed. The same "Semicha: ..." phrase is added
  to the progress text of the yeshiva events.
- **How it is worked out.** It uses the yeshiva's own sums (`kehillah_yeshiva_update_estimate_effect`):
  - mastery left ÷ the season's mastery at his pace (the head's teaching in his focus, as the
    tick computes it), rounded up to seasons;
  - the end of the term that completes his two terms (a winter term ends in February, a summer
    term in July);
  - whichever comes later. If his Learning is below the floor, it says so instead.
- **Why stored.** It is computed in script on arrival, at each season's study and each month of
  the term, and stored on the student (`var:kehillah_yeshiva_est_*`). The window only reads those
  variables. Script values the GUI evaluates log errors when they touch unset variables, and the
  season's mastery needs the head's teaching saved as a scope.
- **Caveats.** It assumes he stays on the benches. Event rewards bring it sooner, as the tooltip
  says.
- **A bug fixed on the way.** A student who left and came back had the first term-end after his
  return counted even if he was away for it. Arrival now sets the last counted term to the last
  finished one.

**Up to three teachers** (learning journeys 6.5, which settles teachers-and-she'elot 3.2; the
2026-12-13 one-teacher rule is superseded):
- **Taking a teacher**, by asking or by enrolling at a yeshiva, keeps the others up to three
  (`kehillah_depth_max_teachers`). A fourth makes the least learned of the others a former teacher.
  Only that one is offended.
- **The primary teacher** (`var:kehillah_primary_teacher`) is the one taken last. If he dies or
  leaves, the most learned living teacher takes his place (`kehillah_depth_ensure_primary_teacher_effect`).
  The yeshiva events that name "your teacher" (`kehillah_yeshiva.0313`, `.0316`) use him. She'elot
  will too once they go to teachers.
- **No stacking.** The study bonus is unchanged: the best teacher present, never a sum.
  Received traditions remain the deepest received.
- **Old saves.** The old trim to one teacher at each step of depth now trims to three and sets a
  primary (`kehillah_depth_cap_teachers_effect`).
- The character window's row reads "Teachers" and shows each teacher's portrait.

**Live-test checklist (estimate and teachers):**
1. Start a term. The activity window shows the bar and "Toward semicha: by the <season> of
   <year>". The tooltip's numbers match the yeshiva event's progress text. The year prints as
   "1068", with no thousands separator.
2. Over a season, the bar moves and the estimate holds or moves sooner. A slow, lazy student's
   estimate is later than a quick one's.
3. With Learning under 8, the line says "once your Learning reaches 8".
4. Leave for a term and come back: the term you missed is not counted.
5. Ask a second and a third scholar to take you as talmid. All three show in the Teachers row,
   and the interaction says the new one becomes primary. Ask a fourth: the tooltip names the
   least learned, who becomes a former teacher and is offended.
6. The Teachers row with three portraits fits beside the other relation rows.
7. error.log has no new `kehillah` lines after hovering the panel for a while.

## Ready-to-build batch, 2026-12-16 (Daniel: "Please build everything you listed under ready to build")

**Status:** built, source-checked and xTiger-clean; not live-tested. One commit per part.

> "The teacher bonuses are per study track right? Is it best teacher for the study track or always
> the same teacher who's used for a bonus?"

Answer, from the code: a course's teacher bonus is worked out per text and per reading (peshat,
midrash, iyyun and so on), not per track. For each, it takes the **best teacher present** for that
reading (`kehillah_reading_<work>_<reading>_teacher_rebbe`, the highest reach among the student's
present teachers), never a sum. The yeshiva's own seasonal study is separate: it follows the
yeshiva head's depth in the student's chosen track.

### Part 1: letters

- **Passage letters go to your teachers and rite heads** (teachers-and-she'elot section 8). The
  "Send a She'elah" passage option is offered to:
  - a current teacher, or a living former teacher (`kehillah_study_help_is_teacher_of_trigger`);
  - the head of the student's rite, or of his faith's main rite, if a rabbi with clerical
    authority (`kehillah_study_help_is_rite_head_for_trigger`; a lay rite head is not asked).
  Any other rabbi is no longer offered. A teacher asks no gift; a rite head keeps the gold gift.
- **An AI teacher answers his own student fully more often** (+60, and half his opinion of the
  student) and never declines him (`kehillah_sheelah.0011`).
- **Students write to you first** (3.3). An AI community choosing a posek for a case adds weight
  6 for a posek whose student leads it or is a rabbi at its court, and 4 more if that student is
  his disciple.
- **A student's letter to a player teacher** (`kehillah_sheelah.0031`, from
  `common/on_action/kehillah_student_letter_on_actions.txt`). Once a year, a player who teaches may
  hear from a student: a disciple 70% of years, else any student 40%. The letter asks about a work
  the player has mastered. Explain (Learning experience both ways, respect), write out the whole
  argument (Learning 15; more of both, some stress), or let him work it out (his opinion falls).
- **Not built:** the passage letter's answer chance is not shown as a number in the interaction,
  and a full answer from a teacher does not yet move the student toward the teacher's strongest
  reading (3.1).
- The reading hint now names your teachers and the rite heads.

**Live-test checklist (part 1):**
1. Reading a Talmud text with a teacher alive: "Send a She'elah" shows on the teacher, and the
   tooltip says he asks no gift. It does not show on an unrelated rabbi.
2. It shows on the head of your rite (Geonic: the seat's holder). Sending costs the gift.
3. Right-click a few characters with the menu open; error.log gains no "var" lines from the rite
   head check.
4. Debug: set a player as teacher of an AI student, fire the yearly pulse
   (`trigger_event` via `kehillah_student_letter_effect`), and see "A Letter from Your Student"
   name a work the player has mastered.

### Part 2: what a Disciple does

Learning journeys 6.3 and 12.6 (`common/scripted_effects/kehillah_disciple_effects.txt`,
`common/on_action/kehillah_disciple_on_actions.txt`):
- **Letters** (part 1): a disciple writes to a player teacher 70% of years against 40% for another
  student, and weighs 4 more when his community picks a posek.
- **Milestones.** A player teacher gets a full event when his disciple:
  - is ordained (`kehillah_yeshiva.0341`, from `kehillah_grant_semicha_effect`, so every route to
    semicha that uses it): bless him (piety), or send a gift (gold, prestige, more of his regard);
  - comes to lead a Kehillah (`kehillah_yeshiva.0342`, on title gain).

  For any other student the same news is a notice under the yeshiva news filter, which the player
  can mute.
- **The school carried on.** When a teacher dies, his most learned living disciple who could take a
  talmid (ordained, or Learning 12) carries on his school. Every student of his with no other
  living teacher takes the disciple as teacher, and a disciple with no school takes the dead
  teacher's. A player heir is told in `kehillah_yeshiva.0343`; a player student gets a notice.
- **Not built:** first teshuvah and a book written as milestones (there is no single moment for
  either yet), and preferring a disciple as the next rosh yeshiva (that belongs with the rosh
  yeshiva work, spec section 8).

**Live-test checklist (part 2):**
1. Debug: make the player teacher of an AI student, name him Disciple (`kehillah_yeshiva.0340`),
   ordain him. "Your Disciple Is Ordained" fires. Ordain a non-disciple student: a notice instead.
2. Give the disciple a Kehillah title: "Your Disciple Leads a Community" fires once.
3. Kill an AI teacher with a disciple and two students: both students show the disciple as Teacher.
   With the player as the disciple, "The School Passes to You" shows the number.

### Part 3: the roll in the Learning window

Learning journeys 6.3 and 13.2. The Learning window's Students section
(`gui/kehillah_learning_window.gui`, built by `kehillah_learning_build_effect`) now shows:
- **"Yeshiva roll: 12 of 16"** for a Kehillah leader with a yeshiva, or for its rosh yeshiva. Its
  tooltip says places grow with tier and Greatness, and that no student arrives while it is full.
- **"Students who hold semicha: N"**, of his current students.
- **His Disciples first**, marked "Disciple", then the other students and former students.

The window reads only values the build effect sets on the viewer, as before.

**Live-test checklist (part 3):**
1. Open the Learning window on a leader with a Yeshiva: the roll line matches the students
   present. On a leader without one, no roll line.
2. A named Disciple shows in his own row above the students, marked "Disciple".
3. With no students at all, "No students yet." still shows; with only a Disciple, it does not.

### Part 4: sending a student to a yeshiva abroad

> "How can a player's children become rabbis? Can you send them to a yeshiva? What about other
> courtiers?"

New interaction **Send to a Yeshiva Abroad**
(`common/character_interactions/kehillah_yeshiva_abroad_interactions.txt`):
- **Who:** any Jewish player ruler, a Kehillah leader or landed, can use it on a courtier who
  could study (a son, or anyone else who is able, unpostered and not yet ordained).
- **Where:** the best yeshiva that runs terms, has a place, is not dormant and reaches him. Best
  means highest rank, then most fame (`kehillah_yeshiva_abroad_score_value`). Reach uses the
  yeshiva's own bands, measured from where the ruler is, so a landed ruler with no domicile counts:
  - an Illustrious yeshiva reaches anywhere;
  - a Renowned one reaches the large band;
  - any yeshiva reaches the medium band.

  A leader with his own yeshiva may still send abroad; his own is never chosen.
- **Cost:** 25 gold × era, paid to the host leader for his keep.
- **Terms:** he goes as a guest, like a travelling student (13.5). On semicha he always comes home,
  never placed at another community, and the family gets a "Home with Semicha" notice. A student
  who runs out of years comes home a Lamdan, as before.
- **Not built:** calling a student home early, and the AI sending its own sons abroad; AI
  communities still use the catchment rule.

**Live-test checklist (part 4):**
1. As Worms, right-click an unmarried son of 16+ with Learning 9+: "Send to a Yeshiva Abroad"
   shows. Its tooltip names the yeshiva and its leader. Check the name is not blank: the scope is
   saved in on_accept.
2. Accept: the gold goes, and he appears as a guest at that court and on its roll.
3. Debug-ordain him through the term tick: he returns to Worms' court with the Rabbi trait, and the
   notice fires.
4. With no yeshiva in reach, the option shows greyed with "A yeshiva of your faith within reach has
   a place free".

### Part 5: book visits use the whole catalogue

Until now the Yeshiva Visit judged a library only by the 23 works it began with: the activity's
can-start and location checks, the planner's province score, and the temple-holding helpers.
A library holding only later works looked empty.
- `kehillah_journey_library_has_unmastered_trigger` and
  `kehillah_journey_landed_library_score_value` now loop over the library's own
  `kehillah_library_works` list, so every one of the 195 catalogue works counts. The activity's
  three hard-coded 23-work blocks call them instead (about 350 lines gone).
- **On arrival** with no book planned, the host's shelves suggest two works the visitor has not
  mastered, drawn from everything it holds ("Take down the Sefer ha-Chinukh"). These sit beside the
  three track options, which still list their older works.
- The generated study effect now takes the work as a parameter
  (`kehillah_journey_study_chosen_work_effect = { WORK = ... }`). The planned-book effect is a thin
  wrapper over it. The generator `scripts/kehillah_library_catalog.py` was changed to match, and
  only its journey-effects output was regenerated.
- **Not changed:** the three track menus (.0002–.0004) still list their hand-picked works.

**Live-test checklist (part 5):**
1. Give a community library only a later work (say the Sefer ha-Chinukh), with nothing else the
   player lacks. The Yeshiva Visit can start, and that community shows on the planner map.
2. Arrive with no planned book. Two "Take down …" options name real works, not blank text, and
   taking one starts its study as the planned book does.
3. A planned visit still shows "Take up …, the book you came for", and works.

### Part 6: women students and rabbis, by the rite's doctrine

> "Can we put female students and rabbis gated by the appropriate faith doctrine?"

New `kehillah_clerical_gender_eligible_trigger` (`kehillah_ordination_triggers.txt`) asks the
character's own rite `rite_has_allowed_gender_for_clergy`. That is the 1.21 test the officer posts
already use, and the clerical-gender doctrine (male only / either / female only) decides it.
- **Where it applies:**
  - yeshiva enrolment (it replaces `is_male = yes`), so sending, auto-enrolment, travelling students
    and Send Abroad all follow it;
  - the ordination candidate, foundation and guardian checks;
  - the Bet Din: lay judges, Seek Semicha and the semicha offer;
  - scholar guests.
- **Default unchanged:** Judaism's default, male only, gives the old behaviour, and the egalitarian
  game rule still opens rabbinic office to everyone, as before.
- **Not touched:** leadership succession and the endorsement interaction keep
  `kehillah_leadership_gender_eligible_trigger`. That is a government-law question in the highest-
  risk subsystem, not a clergy one.
- **Generated students:** a student the yeshiva generates is a woman 0%, 50% or 100% of the time,
  following the host rite's doctrine, as vanilla generates clergy.
- **Loc:** the enrolment loc, semicha, and "A Student Stands Out" no longer assume "he". "Keep Him
  Home" is now "Keep Home from the Yeshiva".

The rest of the yeshiva and journey prose still says "he" in many places; it reads correctly under
Judaism's default doctrine and needs a sweep before a reformed faith with clerical gender "either"
is played.

**Live-test checklist (part 6):**
1. Default Judaism: a daughter of 16 with Learning 9+ gets no "Send to the Yeshiva".
2. Reform the faith (or set the rite's doctrine in the console) to clerical gender "either". The
   same daughter can be sent, and her tooltip pronouns read "she" and "her".
3. Under "either", a generated travelling student is sometimes a woman, and the roll and Learning
   window show her.

### Follow-up, 2026-12-16: a yeshiva's rite, and no yeshiva of another faith

> "yeshiva study should influence your rite! It would make sense for a student to visit a Bavli
> yeshiva and come back Bavli right? Oh I'm realizing students really shouldn't go to yeshivot of
> another Jewish faith though. Maybe they can go for the reading intent??"

- **Rite pull** (`kehillah_yeshiva_rite_pull_effect`):
  - **When:** a student leaving a yeshiva whose community's leader keeps another rite of the
    student's own faith.
  - **Every such student** comes to know that rite.
  - **An AI student** takes it up always with semicha, and half the time as a Lamdan.
  - **A player student** chooses, two days after leaving (`kehillah_yeshiva.0344`, "The Customs
    of …").

  This works alongside the community-level pull of she'elot (`kehillah_sheelah.0021`), and uses
  the same effects.
- **No yeshiva of another faith.** The player's study planner, travelling students and Send
  Abroad already required the same faith. Three paths did not, and now do:
  - auto-enrolment at the student's own court;
  - Send to the Yeshiva;
  - a kallah's disciples.
- **The reading intent across faiths needs nothing new.** The book visit has no faith check:
  any Jew may study another Jewish faith's library as a guest. That is the "visit for reading"
  path Daniel describes, and it changes no one's rite.

**Live-test checklist:**
1. Enrol an AI Ashkenazi student at a yeshiva led by someone of another rite of the same faith, and
   ordain him. He comes home in its rite.
2. A player student who graduates there gets "The Customs of …". The first option changes the
   rite, the second keeps it, and the yeshiva's rite now shows as known either way.
3. A courtier of another faith at a yeshiva court is never auto-enrolled, and "Send to the
   Yeshiva" does not show on him.

### Follow-up, 2026-12-16: one Yeshiva Visit (supersedes "Two activity types, not one" above)

> "We have two activities for Enrolling in Semicha and Yeshiva visit??? I thought we combined
> them!! ... Definitely merge the two yeshiva journeys"

**The departure was wrong.** The planner cannot change destinations by *intent*, but it can by
*special option*. `is_location_valid` sees `scope:special_option`, which is how vanilla's hunt
shows falconry and legendary hunts different places.

**What changed:**
- **One activity** (`activity_kehillah_learn_torah_journey`, still "Yeshiva Visit"). The planner
  asks the purpose first:
  - **A Term under a Teacher** (`kehillah_visit_term`): yeshivot of your faith that run terms, or
    your own if you are enrolled.
  - **A Book in Its Library** (`kehillah_visit_book`): any library with a work you have not
    mastered, or the one picked in the Library.

  Each option shows why it is unavailable. The term's stay, enrolment, term-end check and
  portraits are unchanged, and now run under the term option.
- **The old term activity** (`activity_kehillah_yeshiva_study`) and its header art are deleted.
  Every check of it now reads `kehillah_yeshiva_term_visit_trigger`.
- **The book visit's one-year wait** is a host variable (`kehillah_book_visit_cooldown`), no longer
  the activity cooldown, so it never blocks a student's next term.
- **One decision: Plan a Yeshiva Visit** opens the planner.
  - Go Up for a Yeshiva Term and Return to the Yeshiva are retired. Leave the Yeshiva stays.
  - Lost: Return's "major" notice to a student who was drawn away from the benches.
  - `kehillah_learn_torah_journey.0010` (book suggestions before travel) is no longer called. The
    arrival event already suggests books.
- **The intent** reads "Learn". The semicha progress widget shows to an enrolled student.
- **Option art** is copied from vanilla: imperial examination (learning) and pious pilgrimage.

**Live-test checklist:**
1. Plan a Yeshiva Visit: the planner asks the purpose.
   - A Term pins only yeshivot that run terms.
   - A Book pins libraries.
   - An enrolled student sees only his own yeshiva for a term.
2. Go for a term. You enrol on arrival, the term runs, and the end-of-term event fires. Semicha's
   road home ends the stay.
3. Go for a book. One course, then home, and a second book visit waits a year. A term is still
   allowed in that year.
4. Check `error.log` after opening the planner: no lines about missing option art or loc.
