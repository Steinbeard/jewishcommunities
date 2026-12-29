**Status:** built 2026-12-29 by reading only. No new xTiger reports, `scripts/test_kehillah_jobs.py` passes. Daniel has played with the large windows; **the second round below has not been seen in the game.**

**Changes** the opinion effects, windows and some lines of [The contracts, rebuilt](2026-12-27-contracts-rebuilt.md) and [Translations and lessons, redesigned](2026-12-27-scholarly-contracts-redesign.md). Everything else in them stands.

# Contracts: opinions in proportion, and windows like the game's own

Daniel: "you can really make your patrons opinion of you swing a ton by mildly criticizing his learning which feels wrong!! Also our events are normal window events, but in vanilla are contract events large windows? I feel like we're missing other details in the UI."

## Opinions

**What was wrong.** Remarks cost or gave 10 to 30 with the game's `pleased_opinion` and `disappointed_opinion`. These stack, and fade by one point in ten months, so -15 took over twelve years to go. Where a lord takes Hebrew lessons himself, one course could add up to about -75 or +75.

**Now there are three sizes** (`kehillah_ct_warms_effect`, `kehillah_ct_cools_effect` in `kehillah_job_effects.txt`; numbers in `kehillah_contract_opinion_values.txt`):

| Size | Change | Fades in | For |
|---|---|---|---|
| word | 5 | under two years | a remark, a courtesy, a small annoyance |
| deed | 10 | about three and a half years | something that cost them, or us, something |
| a real wrong or kindness | 15 to 30, written out | many years, the game's own modifiers | an open accusation, a forgery found out, a debt forgiven |

The same course now ends at about -25 at worst, or -35 with a proud lord. What a lord thinks at the end of the whole job (±15) is unchanged.

**"Does it go well?"** If the pupil does well, the truth pleases (word). If not, an honest, just or humble lord thinks better of us for saying so, a proud lord who is himself the pupil minds it (deed), and any other is a little disappointed (word).

**Other outcomes that did not fit what was chosen:**

- Refusing a lord's service no longer pleases him more than accepting it.
- Buying the steward a present no longer improves the lord's outlook on Jews.
- Letting a harmful bleeding go on no longer relieves stress; it troubles a compassionate leader.
- A lord who is told to keep to the loan's terms no longer likes us better for it.

**Closeness.** Two scenes asked whether a pupil's opinion was 20 or more. They now read `kehillah_sc_bond`, a count on the contract of how we treated that pupil (word 1, deed 2). A pupil is fond at 2; a child asks us to stay at 3.

## Windows

Vanilla uses both sizes. Its contracts nearest to ours, copying texts and teaching a child, use the large one in 11 of 13 events; `_events.info` names task contracts as a use of `big_event_window`.

- **Large window** for all the scenes of a job, the lessons and translations, the payment, a lord's offer of service, asking for a loan, and the envoy scenes (`kehillah_work.0200`-`.0209`, `.0245`). Letters and what happens years later stay small. ("Who goes?" and the report of somebody we sent were small too until the second round.)
- **People who are in the room stand in it.** In 22 scenes a third person who was a small picture is now a full figure in the middle. In three scenes (`.1221`, `.2021`, `.2022`) the full figure was somebody who was not there; it is now the person we talk to.
- **Poses** fit the scene; our leader no longer stands thinking in nearly every one.
- **A row of steps** above the choices shows which part of the work this is (`event_window_widget_kehillah_work_steps`). It uses the game's own controller for chains of events.

**Left out on purpose:**

- Skill icons on options. In the game the icon means "This option is available because of your skill". Ours are open to everybody, and the tooltip of the roll already names the skill.
- The panel with the reward: it reads a scheme, and our jobs are not schemes.
- The headers "Scheme Successful" and "Scheme Failed".

## Lines changed

| Key | Before | After |
|---|---|---|
| `kehillah_learned.0340.a` | Tell (lord) how it is. | Four versions: "Yes. You will soon read alone." / "Not yet. You still guess too many of the words." / "Yes. (Pupil) will soon read alone." / "Not yet. (Pupil) should know more by now." |
| `.0340.b` | Say that nobody ever learned faster, which is not true. | Claim, falsely, that nobody ever learned faster. |
| `.0440.a` | Tell (lord) how it is, with (child) listening. | "A great deal. Ask (child) anything you like." / "Less than I had hoped by now." |
| `.0440.b` | Say that there was never such a child, which is not true. | Claim, falsely, that I never had a better pupil. |
| `.0450.desc_0_flat` | I have told (lord) that there was never such a child, and he is ready to pay in full. (Child) has learned a little. ... | I told (lord) that I never had a better pupil, and he is ready to pay in full. In truth (child) has learned only a little. ... |
| `.0120.desc_1` | What we write here will be read for years, by people whom I will never meet. | The translation will be read for years, also by people who look for something to hold against us. I have to decide what we write. |
| `.0130.a` | Teach him, with the door open. | Teach him, and make no secret of it at home. |
| `kehillah_job.2121.a` | Try it in the meter of the Spanish poets. | Try the meter that the Jewish poets of Spain use. |
| `.2322.b` | Tell him how the prophet Nathan shamed King David. | Tell him of the rich man who took a poor man's only lamb. |
| `.2422.c` | ... I will ask him tomorrow morning. | ... I will ask tomorrow morning. |

Sabbath and Torah are linked to the glossary in four descriptions.

## What to look at in the game

1. `event kehillah_learned_debug.3`, then `.21` to `.25`: the lessons. Is the window large, does everybody fit, and is the text clear of the figures?
2. The row of steps: does it stand above the choices, and is the right part marked? **This is the least certain part.**
3. `.24` (Does It Go Well?): does the name of the first choice fit how the pupil is doing? How large is the change of opinion in its tooltip?
4. `event kehillah_work_debug.32` to `.35`: scenes of other jobs. Do any two figures overlap, or does a pose look silly?
5. `error.log` after a few windows, for the row of steps above all.

# Second round, the same day: after Daniel played it

**Rare Goods made no sense.** Daniel was asked to fetch amber for Prince Robert from Auxerre, which Robert rules. The job took any Jewish community at the right distance and never asked whose land it was in.

- The town is now outside the lord's own lands and those of his vassals (`kehillah_job_market_trigger`, `kehillah_job_in_own_lands_trigger`). With no such town he does not ask. The place is judged by who holds the county, so it can still be in the same kingdom.
- An offer not yet taken up that breaks this rule is withdrawn at the next quarterly check. Jobs already in hand go on.
- The offer says only what he wants, why he cannot get it at home, and why he asks us: we write to Jews in many other towns. It names no town, but says how far away the seller is.
- The letter from the other community, with the town and the seller, comes in "Who Goes?". That text also names the town where the lord lives.

**The payment did not know who had done the work.** It was one chain, not two, but "What Is Owed" always put our leader in the lord's hall telling the news. If somebody was sent, including an envoy, our leader is now at home, a messenger comes from the lord, and that person stands on the right with the lord as a small picture (`scope:kehillah_job_by_other`, texts `kehillah_job.0900.sent_*`). If they died and the work was not done, it says so. The report "(Name) Is Back" has its own texts for news and for goods.

**One window size** from "Who Goes?" to the payment, and in the scenes of an empty post and an old debt.

**Titles name the job**, as vanilla's do ("Transport Contract: ...", "Transcription: The Final Push"): "Amber: Who Goes?", "Hebrew Lessons: A Dangerous Question", "News of Duke Konan: Questions at the Gate". The names are `kehillah_job_name_*`. Titles that already say what the work is have no prefix.

**Icons in one style.** Every kind of contract has its own painted object from the game. Before, one flat black camel stood for four kinds, some icons had a disc of their own, and two showed four strips of a picture sheet.

**How many at once: not changed** (it was in the third round, below). At most two of the lords' jobs in hand (`kehillah_ct_accepted_max`), and our leader can be on the road for only one. Calls for help from other communities and requests for library books are not counted.

## What to look at

1. A new offer of Rare Goods: is the seller's town outside the lord's lands, and is the reason clear?
2. "Who Goes?": does the title fit, and do the person who could go and the small pictures stand well?
3. Send somebody: the report, then the payment. Is our leader at home in both, and is the right person shown?

# Third round, the same day: one contract at a time, and one sign for all of them

Daniel: "I feel like you should only be able to have 1 contract at a time", and "is there a way to be able to tell that every event is part of a contract?"

**One at a time** (`kehillah_ct_accepted_max = 1`). In vanilla a governor may hold one; adventurers have no such rule, and most of their contracts are schemes. Sending somebody counts as holding it. Calls for help from other communities and requests for library books are not counted: work for a lord should not keep us from ransoming a captive. A save with two in hand finishes both.

**One sign.** Vanilla has none for all its contracts: it puts the contract in the title, and the header follows the subject. Ours have both:

- An orange header, which no other event of the mod uses, and a sealed scroll (`type_kehillah_contract.dds`, the game's diplomacy sign with its leaves recoloured). Two lines under `theme`: `override_icon` and `override_header_background`. **Every new scene of a contract needs them.**
- A title that begins with the contract: "Amber Contract: Who Goes?", "Hebrew Contract: A Dangerous Question", "Call for Help: A Captive to Redeem". The names are `kehillah_job_name_*`; this replaces the shorter names of the second round, and the titles that had no prefix now have one.

Letters that come after the contract is over have neither.

**To look at:** the header and the scroll in any contract scene; a long title, such as `kehillah_learned.0120`; and a second offer while one is in hand, which should be refused.
