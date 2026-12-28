# The Gaonate and the heads of the rites: review, 28 December 2026

Read-only. Nothing was changed, run or launched. Based on `master` and the test records on disk. "I infer" marks what I concluded without reading it in a file or seeing it in a test.

Short file names used below:

- **rite_head_effects** = `common/scripted_effects/kehillah_rite_head_effects.txt`
- **rite_head_triggers** = `common/scripted_triggers/kehillah_rite_head_triggers.txt`
- **gaonate_effects / gaonate_triggers** = `common/scripted_effects/kehillah_gaonate_effects.txt`, `common/scripted_triggers/kehillah_gaonate_triggers.txt`
- **main_effects** = `common/scripted_effects/kehillah_scripted_effects.txt`
- **exilarch_effects** = `common/scripted_effects/kehillah_exilarch_effects.txt`
- **synod_on_actions** = `common/on_action/kehillah_synod_on_actions.txt`
- **release test** = `docs/testing/2026-12-27-release-branch-live-test.md`

## The main point: there are two systems, and the old one is disconnected

| | Old (October to 14 December) | Current (from 14 December) |
|---|---|---|
| What it is | One title, `d_kehillah_gaonate`, "The Headship of the Sages" | A variable on each rite: a community (Gaonic rites) or a person (the others) |
| How many heads | One in all of Rabbinic Judaism | One per rite |
| How it is given | Letter on merit, or the senior Gaon | Automatically, to the best qualified leader |
| Who reads it | The base game's own "head of rite"; the Rabbenu style; a few small rules | Synods, bans, Sanhedrin approval, Gaonic rulings, Greatness, the faith window |

Commit `c2dcf45a` (14 December, 23:56) removed the calls to the old system. Its files are still there and look alive. The merit trigger you asked about belongs to the old one.

## 1. How a rite gets a head today

**Only by automatic choice.** `kehillah_choose_rite_leader_effect` (rite_head_effects 48-117) runs:

- on day three of a new game (`common/on_action/kehillah_on_actions.txt` ~367; `events/kehillah_exilarch_events.txt` 599-607; exilarch_effects 1237);
- once a year (synod_on_actions 72-76);
- when a rite is created (synod_on_actions 248-260);
- when a person who heads a rite dies (synod_on_actions 264-269; see fault 1);
- one day after a Gaonic academy gets a new leader (`events/kehillah_exilarch_events.txt` 580-595);
- when a yeshiva becomes a Gaonate (`common/scripted_effects/kehillah_academy_effects.txt` 448-456).

**Who qualifies** (rite_head_triggers 33-64). Always alive, adult, capable and of that rite, and:

| Kind of rite | Also needed | Who wins |
|---|---|---|
| Gaonic | Leads a community whose yeshiva is a Gaonate; is a rabbi | The present academy keeps it while its leader qualifies; otherwise the most famous yeshiva. In Yerushalmi the Land of Israel's name adds 20 (rite_head_effects 53-83) |
| Scholarly | Rabbi, Learning 15 or more, leads a community or holds land | Highest merit: Learning x3, piety level x5, mastered works x2 (up to 30), half the yeshiva's fame (up to 60) (`common/script_values/kehillah_rite_leadership_values.txt` 1-16). A rival needs 10 more than the present head (rite_head_effects 103-115) |
| Lay | Leads a community or holds land; prestige level 2 | Diplomacy plus prestige level x12 (same file) |

**Which rites**

| Rite | Kind | Source |
|---|---|---|
| Minhag Bavli (`rabbinism`; called "Bavel" in some places) | Gaonic | `common/religion/rite_types/kehillah_talmud_torah_rites.txt` 22 |
| Minhag Yerushalmi | Gaonic | `kehillah_minhag_yerushalmi_rites.txt` 27 |
| Minhag Ashkenaz | Scholarly | `kehillah_minhag_ashkenaz_rites.txt` 28 |
| Minhag Sepharad | Scholarly | `kehillah_minhag_sepharad_rites.txt` 26 |
| Yordei Merkavah (`merkabah`) | Scholarly, also open to adventurers and merchants | `kehillah_jewish_visual_rite_overrides.txt` 24 |
| Karaite, Haymanot, Malabar, Samaritan, Kabar, custom rites | Lay by default | `common/religion/religion_types/kehillah_judaism_reserved_names.txt` 34 |

**The other routes you named**

- **Merit letter: dead.** `kehillah_synod.0005` is an empty hidden event (`events/kehillah_synod_events.txt` 79-82), and `kehillah_head_of_rite_yearly_effect` (gaonate_effects 155-184) has no caller.
- **Synod: no.** ROADMAP 255: Synods "no longer appoint heads".
- **History:** only the old title has holders by date (section 3).
- **Inheritance:** yes for Gaonic rites, because the office belongs to the academy. No for the others.

**What the dead merit route asked for** (gaonate_triggers 34-89):

- an adult, capable leader of a Rabbinic community;
- piety level 3 in a rite that recognises Gaonic authority (4 otherwise; `common/script_values/kehillah_gaonate_values.txt` 4-10);
- a yeshiva of the top rank with a qualified head;
- two of the three rabbinic studies at 100;
- the rite has the doctrine "Recognition of the Sages";
- the rite has no head, and nobody anywhere holds the title.

## 2. The suspected fault

**It was real in the old system. It does not affect play now.**

- **Can two rites have heads at once?** Yes. Each rite carries its own office (rite_head_effects 85, 115). In 1066 three do.
- **How does the base game decide?** The faith names one title: `head_of_rite = d_kehillah_gaonate` (`common/religion/faith_types/kehillah_judaism_faith_names.txt` 26-30). Its holder is head of his own rite only. A live test on 19 October confirmed that (`docs/testing/2026-10-19-synod-sanhedrin-live-test-log.md` 103-138).
- **Did one holder leave the other rites headless?** Under the old system, yes, for as long as he lived (gaonate_triggers 87-88).
- **What do the academy titles do?** Nothing for headship. `d_kehillah_sura_academy`, `d_kehillah_pumbedita_academy` and `d_kehillah_palestinian_gaonate` are archive titles. The playable seats use community titles (`common/landed_titles/kehillah_historical_gaonate_titles.txt` 1-28; `kehillah_sanhedrin_landed_titles.txt` 27-39), and history empties them at each start (`history/titles/kehillah_historical_gaonate_history.txt` 34, 95, 117, 135, 149). What counts is the Gaonic mark on the community's yeshiva.

**Can the Sanhedrin approval involve more than one head?** Yes. It counts every Rabbinic rite with a head in the current system (`common/script_values/kehillah_sanhedrin_road_values.txt` 33-43; `common/scripted_triggers/kehillah_sanhedrin_rites_triggers.txt` 27-42). On 27 December all three heads of 1066 were asked and promised (release test 44), and the decision listed Ashkenaz, Sepharad and Yerushalmi by name (picture 30).

**A rite with no head** is not asked and not counted (`common/scripted_triggers/kehillah_sanhedrin_road_triggers.txt` 98-104). If you head a rite yourself, you count for it. If no rite has a head, approval is impossible, except in saves from before 27 December with the old seven rabbis (same file 105-109).

## 3. Who heads what at each start

| | 867 | 1066 | 1178 |
|---|---|---|---|
| **Old title** (`history/titles/kehillah_gaonate_title_history.txt` 6-11) | Amram of Sura | Nobody | Shmuel ben Eli |
| **Bavli** | Sura (Amram): fame 150 against Pumbedita's 145 (`kehillah_yeshiva_values.txt` 44; `kehillah_academy_values.txt` 149) | Vacant: Sura and Pumbedita have the names but no Gaonate (main_effects 1656-1662, 1695-1698) | Contested, see below |
| **Yerushalmi** | Not confirmed | Eliyahu ha-Kohen of Jerusalem (picture 30) | I infer the rite is never founded, see below |
| **Ashkenaz** | No such rite before 1000 | Isaac ha-Levi of Worms (ROADMAP 251) | Not tested. Candidates include the Ri at Troyes |
| **Sepharad** | No such rite before 1000 | Isaac ibn Ghiyyat of Lucena (ROADMAP 251) | Vacant on day one; I infer the Rambam from day three |

**The vacancy at 1178 looks like a matter of timing.** Picture 393 shows Minhag Sepharad with "Head of Rite: Vacant" on 1 October 1178. That is the first day of that start, and offices are only chosen on day three. After that the Rambam should win:

- he gets the rabbi trait at the start (`common/scripted_effects/kehillah_vanilla_historical_effects.txt` 63);
- he has Learning 41 and leads Fustat (picture 392);
- Fustat follows Sepharad (release test 714).

Nobody has looked after day three, so this is inference.

**Also in picture 392: he is styled "Parnas Moshe", not "Rav".** Style follows the rabbi trait (main_effects 2529-2536). The likely cause is that his style is set before he receives the trait, and the effect that grants it does not refresh the style (`kehillah_scholar_effects.txt` 27-40).

**1178 has a problem with the Land of Israel.** Jerusalem has no community then (main_effects 1616-1618), and the Yerushalmi rite is founded from Jerusalem's leader (`common/scripted_effects/kehillah_synod_effects.txt` 129-174). So:

- the Gaonim of Damascus and Giza start in the Bavli rite. A picture from 24 December shows Giza's Gaon as Bavli (`2026-12-24-synods-and-sanhedrin/14-the-forecast.jpg`);
- all three Gaonates start with fame 150 (`kehillah_yeshiva_values.txt` 415, 418), so which one heads Bavli may rest on a tie;
- the base game would still call Shmuel ben Eli the head, so the two systems can disagree.

**What the specs say**

- `docs/spec/v47-gaon-and-the-seat-of-the-sanhedrin.md` 121-140: an office in 867, no heads in 1066, the Baghdad office in 1178. It places the Rambam in Fustat but does not make him a head.
- `docs/spec/2026-12-24-synods-gaonic-rulings-and-the-sanhedrin.md` section 8.3: Bavli is Sura and Pumbedita in 867, nobody in 1066, Pumbedita in 1178. Yerushalmi is Jerusalem in 1066, Damascus and Giza in 1178.
- "No heads in 1066" is therefore no longer true for Ashkenaz and Sepharad. I found no spec that names a head for Sepharad in 1178.

## 4. "Establish the Office of the Gaon"

- **Switched off** in `cc6715b6`, 6 December 2026, 03:01: "The senior Gaon heads the rite... Establish the Office of the Gaon retired". The reason is in `common/decisions/kehillah_gaonate_decisions.txt` 17-21: the senior Gaon was to become head by himself.
- **That replacement was itself disconnected** eight days later, in `c2dcf45a`.
- **Its effect still happens, by another road.** In Gaonic rites the office stays with the academy if the successor is a rabbi of the rite. Otherwise it goes to another Gaonate, or stands vacant.

**When a head dies today**

| Kind | What happens |
|---|---|
| Gaonic | The academy's new leader is checked a day after he takes office |
| Scholarly or lay | Meant to be refilled the same day. From the code it is not (fault 1): the rite stays vacant until the next yearly check |
| The old title | Destroyed (`destroy_on_succession = yes`, `kehillah_sanhedrin_landed_titles.txt` 76), and nothing gives it out again |

## 5. What the head can do

**Works in the current system**

- Scholarly head: calls Synods (`common/scripted_triggers/kehillah_synod_triggers.txt` 103-108).
- Gaonic head: rules alone at his Kallah or Assembly, once in ten years (`kehillah_reception_triggers.txt` 66).
- Bans and lifting them; a Gaon may ban leaders (`common/character_interactions/kehillah_cherem_interactions.txt` 49-81; `kehillah_cherem_effects.txt` 251, 453).
- Judges books (`kehillah_sefer_triggers.txt` 413), and is brought matters and questions (`kehillah_matter_interactions.txt` 21; `kehillah_sheelah_triggers.txt` 47, 210-229).
- Gives or withholds approval for the Sanhedrin, and answers its rulings for his rite.
- +10 opinion within the faith and +1 prestige a month (`common/modifiers/kehillah_sefer_modifiers.txt` 32-36).
- Greatness +80 for his community, 100 for a Gaon's (`kehillah_record_values.txt` 127-138).
- Lay heads have no religious authority (rite_head_triggers 112-114).

**Promised or once built, and missing now**

- The letter offering the headship, with the choice to decline.
- The style Rabbenu for heads (fault 2).
- Any message that you became head or stopped being head. The only such text sits in the dead code.
- `docs/release-notes-0.1.md` 106 still advertises "Voice of the Generation".

## 6. Testing

**The last live test of heads of rites: 27 December 2026** (release test)

| Build | What was seen |
|---|---|
| `79ec187d` and the builds up to `fe7d9b32` | All three heads of 1066 were asked for real and promised. A promise ended with a message when the man died (picture 20). The Sanhedrin was founded at Tiberias with the real button (23-28). In `fe7d9b32` the decision lists each head by name (30) and each stands up to speak (47-49); the promises there were set by debug |
| `ea1bd0f4`, evening | Founding at Jerusalem as Elijah ha-Kohen, 14 May 1067. The other two heads declared for the court (148-150). Promises and learning were set by debug |

Picture 47 also shows Gaon Netira of Jerusalem speaking for Yerushalmi in October 1071. In 1066 it was Elijah. I infer that the Gaonic office did pass to a successor in play, though no tester checked it.

**On 28 December** the 1178 start was opened on `70f2ded1` to check customs (release test 714). The faith window in picture 393 shows Sepharad's head as vacant. The log does not mention it.

**Earlier tests**

| Date | What | System |
|---|---|---|
| 19 Oct | Headship by letter accepted by a player (Rabbenu) and an AI (Gaon); the office through two successors (ROADMAP 1935-1944) | Old |
| 5-6 Dec | Sura and Pumbedita are Gaonates in 867; a 50-year run where the headship lapsed (`2026-12-06-exilarchate-soak.md` 28, 134) | Old |
| 8 Dec | Daniel confirmed Amram heads Bavli in 867 (ROADMAP 718-728) | Old |
| 14-18 Dec | Isaac ha-Levi and Isaac ibn Ghiyyat chosen in a 1066 save, from the log only (ROADMAP 251) | Current |
| 24 Dec | Synods, the Gaon's rulings (Jerusalem, Giza), the rites answering the Sanhedrin (`2026-12-24-synods-and-sanhedrin-live-test.md`) | Current |

**Never seen in play, as far as any record shows**

- The faith window showing a head by name (only "Vacant" has been seen).
- A scholarly head dying and being replaced.
- A Gaonic office moving to a different academy.
- Any head at 867 or 1178 checked after day three in the current system.
- A rival displacing a head.
- Lay heads and a head of Yordei Merkavah.
- Rabbenu since 14 December, and Rabbenu in Sepharad ever.
- An AI head calling a Synod unprompted: none in a 14-year run on 24 December.

**Changed since the last test (`ea1bd0f4`)**

- `39870c74`, 28 Dec 07:39: Maghrebi and Provencal Jews keep Minhag Sepharad. This changes who can head Sepharad.
- `3590646e`, 28 Dec 09:12: the head of Sepharad is styled Rabbenu. Marked not yet played. **From the code it has no effect** (fault 2).
- `c19bbfe9`, 28 Dec 09:38: 22 more communities, and seeding changes for the Yerushalmi rite.
- The rule that chooses heads has not changed since `0e75a97d` (18 December).

## 7. Faults in order, with the smallest fix

1. **When a scholarly or lay head dies, his rite is probably headless until the next yearly check.** The death hook runs while he is still alive (`common/on_action/kehillah_on_actions.txt` 1165 says so, and the base game's `death.txt` 1). He still qualifies, so he is chosen again. Until the yearly check the rite can call no Synod and does not count for the Sanhedrin, which makes approval easier. Read in code, not seen.
   *Fix:* on death, fire a hidden event one day later on another leader of the rite, which makes the choice then.
2. **No head is ever styled Rabbenu**, including after today's change. The style asks the old system (main_effects 2541-2564), and nobody in Ashkenaz or Sepharad can hold the old title any more.
   *Fix:* ask `kehillah_is_rite_head_trigger` instead, and refresh the style of the old and new head whenever the head changes.
3. **1178: the Gaonim of the Land of Israel sit in the Bavli rite** and compete with Shmuel ben Eli, against the spec.
   *Fix:* when Jerusalem has no community, found Yerushalmi from Damascus and Giza.
4. **The old system is still in the files and misleads.** The base game's head can differ from the mod's at 867 and 1178. The book opinion effects (`kehillah_book_read_extras_effects.txt` 50, 59) and a feast rule (`kehillah_feast_table_events.txt` 2046) still read it.
   *Fix:* point those at the current system, then delete the three uncalled yearly effects, the decision, the merit trigger and event .0005.
5. **Becoming head is silent.**
   *Fix:* one message when the player gains or loses the office. Whether to restore the choice to decline is Daniel's decision.
6. **For the first two days every office shows as vacant.**
   *Fix:* also run the choice on day one, after the academies are marked.
7. **The Rambam is "Parnas" at the start.**
   *Fix:* refresh the style after the rabbi trait is granted.
8. **The Sanhedrin decision does not mention rites without a head.**
   *Fix:* one line naming them.
9. **"Rav Isaac of Qabra" in the text, Lucena on the portrait** (release test 290).
   *Fix:* name the community he leads.
10. **Stale documents:** v47 on 1066, the ROADMAP section of 8 December, and release notes line 106.

## Ten-step live test

Use a throwaway save. Results of the debug events are in `debug.log`.

1. **1178, Fustat, day one.** Open the faith window. Expect Sepharad vacant and the leader styled Parnas.
2. **Let four days pass** and open it again. Expect the Rambam as head. Note his style.
3. `event kehillah_rite_head_debug.2`: logs the head or vacancy of every rite. Note who heads Bavli and whether Yerushalmi appears.
4. `event kehillah_synod_debug.7`: logs the base game's heads and the style flags. Compare with step 3.
5. **1066, Worms, day four.** Repeat steps 3 and 4. Expect Ashkenaz, Sepharad and Yerushalmi to have heads and Bavli none. Look at each in the faith window.
6. **Kill the head of Sepharad** by console, let two days pass, run `kehillah_rite_head_debug.2`. Expect "vacant" if fault 1 is right.
7. **Open Restore the Sanhedrin** while Sepharad is vacant. Expect only the other rites listed. `event kehillah_sanhedrin_road_debug.5` reports each head's answer.
8. **Let the next yearly check pass** and run step 3 again. Expect a new head. Note his style and whether any message came.
9. **Kill the Gaon of Jerusalem,** let three days pass, run `event kehillah_rite_head_debug.1`. Expect his successor if he is a rabbi, otherwise vacant.
10. **As an ordinary leader in Ashkenaz,** `event kehillah_sitting_debug.2` makes you head. Check the style, the faith window and `event kehillah_sitting_debug.1` (may I call a Synod). Then pass a year and see whether you keep the office.

Not covered: 867, lay heads and Yordei Merkavah. For 867, repeat step 3 on day four.
