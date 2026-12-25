**Status:** test record, 2026-12-24, CK3 1.21.2. The first playtest of
[Synods, the Gaon's rulings and the Sanhedrin](../implementation/2026-12-24-synods-and-the-sanhedrin.md). The numbers of the checks
are those of that note's [What to play](../implementation/2026-12-24-synods-and-the-sanhedrin.md#what-to-play).

# Synods, the Gaon's rulings and the Sanhedrin, played

**How:** a clean copy of `master` at `89bc9738` plus the fixes below. Worms, Lucena, Speyer, Constantinople, Tyre and Jerusalem in 1066,
the Gaon of the Shamiyyin at Giza and the leader of Tyre in 1178. The debug events set a stage; everything after that is the real chain of events,
played through the windows and options a player sees. The pictures are in [screenshots](screenshots/2026-12-24-synods-and-sanhedrin/).

## What works

| Check | Seen |
|---|---|
| **A Synod from call to ruling** (1 to 8, 10, 11) | Agenda, letters, opening, two debates, vote, changed rite. The panel's sides match the counts, and hovering a face gives its reasons |
| **A ban** (9) | Nine for, the accused against. He is under the full ban, only that matter is settled, and the roll call names both sides |
| **A guest's part** (11) | Invited 42 days ahead, asked for his side, heard on the benches. The rite's change arrives as a notice |
| **The Bet Din** (12) | A full docket, one intent, and nothing of a Synod |
| **Receiving a book** (15 to 17) | *Halakhot Gedolot* named in the option, the letters, the debate and the ruling, then Foundational in the rite. A mastered book that fits the question is named in the argument |
| **The Gaon's rulings** (18 to 25) | The forecast, the ruling, letters to those who refuse, winning them over, a ruling overturned, one settled ([picture](screenshots/2026-12-24-synods-and-sanhedrin/15-the-ruling-is-kept.jpg)) and one left to rest. A leader who refuses is asked again. In Minhag Bavli the forecast said 2 of 26, and 2 of 26 kept it |
| **The Assembly in exile** (26) | At Giza: its own name, no procession, one intent, and the ruling before the names ([picture](screenshots/2026-12-24-synods-and-sanhedrin/13-the-assembly-in-exile.jpg)). In Jerusalem the procession and the Mount are there |
| **An AI's Synod and Assembly** (27) | Through a landed stand-in. The AI Gaon ruled on a question that a player had brought him |
| **The court and the rites** (28 to 37) | The College from every land, a ruling for all rites, one rite refusing and won over, the last goal, a split ([picture](screenshots/2026-12-24-synods-and-sanhedrin/17-a-rite-divides.jpg)) |
| **Heading another rite** (34) | The letter reaches a player who heads his rite. He refused, was written to again, and accepted ([picture](screenshots/2026-12-24-synods-and-sanhedrin/11-the-letter-to-another-rite.jpg)) |
| **A question from another rite** (36) | Sepharad asked for Covenant Community. The College ruled seven to none, and Sepharad took it up |
| **A session with a full quorum** | Alexandria, Tyre and Pumbedita came. Four for, none against; Bavli and Sepharad kept the ruling at once ([picture](screenshots/2026-12-24-synods-and-sanhedrin/08-sanhedrin-rules-every-rite-keeps.jpg)), and the last goal followed ([picture](screenshots/2026-12-24-synods-and-sanhedrin/09-one-law-for-all-israel.jpg)) |
| **The road** (38 to 43, 45 to 48) | Every step with its count, seven assents, the opponent's letter and all four answers, and the seven in the College |
| **The petition for land** (46) | Hidden before the first assent. Its page names what the liege weighs ([picture](screenshots/2026-12-24-synods-and-sanhedrin/16-petition-for-land.jpg)), and a refusal is told |

## The voting panel

Daniel found it rough, so it was redrawn: [before](screenshots/2026-12-24-synods-and-sanhedrin/02-voting-panel-before.jpg),
[after](screenshots/2026-12-24-synods-and-sanhedrin/03-voting-panel-after.jpg). The bar shows how much of the room stands on each side, and its
mark shows what carries the question: half, or [two thirds](screenshots/2026-12-24-synods-and-sanhedrin/07-sanhedrin-sits-two-thirds.jpg) where the
whole faith is bound. The faces are sorted by how firmly they stand. The host stands with those in favor from the start, so the panel, the text and
the [roll call](screenshots/2026-12-24-synods-and-sanhedrin/05-ruling-and-roll-call.jpg) give the same count.

## The probes' answers

| Question | Answer |
|---|---|
| Our copy of the side panel shows and updates | Yes |
| Three lists fit | Yes, nine to thirteen delegates |
| The landed stand-in hands over to an AI head | Yes. The host plans within two weeks, and it isn't certain. A stand-in who is on the road isn't picked |
| Supporters pass to an heir | Yes. The event names who stayed and who must be asked again, and the decision's count agrees (check 44) |

## Found and fixed

**A player could lose the game or the feature.**

- **Losing the last county ended the game.** A landed Kehillah leader, the Nasi above all, was put on a theocratic government at once.
  He now returns to his community.
- **A rite could leave the faith by itself.** When its practice differed enough from the main rite, the engine made it a faith of its
  own. Rites now stay within the faith; only giving up the Oral Torah takes one out.
- **AI courts never sat.** Not one of 541 attempts since November had begun. The condition that counts the judges looked at the landed
  stand-in, not at the community's leader. Now 26 of 35 attempts led to a sitting. The AI's Synods had the same fault.
- **The Sanhedrin lapsed, or passed on, in the wrong cases** when Jerusalem changed hands.
- **The College could not meet.** The session waited four months, and most members live farther away. It waits eight now.
- **Vanilla ended polygamy in the Nasi's rite** within a year of the restoration, with an event that asks nobody. The mod held that event off
  for the general rite only, and the main rite is the Nasi's own once the court stands.

**What the windows said.**

- 42 texts of reasons showed no number, here and in older parts of the mod. Some notices printed a raw key.
- The panel's hover was empty; a delegate who had chosen his side stayed under Undecided; the accused stood under Against with +30.
- The one who hears a ruling by letter now sees what changed and who voted how.
- The conclusion said that a ruling rides home when there was none.
- *A Ruling from the Mount* was the title in exile too. The pages on belief had no portrait.
- A player was invited twice to the same sitting.
- The letter that asks again claimed that all others had agreed.
- A threat replaced persuasion, so it could be worth less than nothing.
- A split rite is named after its founder's town, as *Minhag Troyes*. The game writes such a name down once and can't read an event's
  people while it does, so for a while it was *Minhag ERROR*.
- A question that was lost, or put to too few, counted as a success and was answered with *So it is written*.
- A Nasi who is his own lord got a charter letter from himself.
- Vanilla's decisions to permit or forbid a tenet are hidden from the Nasi: they went past the College.

- The last goal paid again for each ruling that every rite kept. It comes once for each court now, and later ones are a short message.
- Asked about another rite's belief, the Nasi read of *our foundations*.
- A teaching the main rite rests on was *unknown to the faith* in every other rite. It is *a foundation of the faith*.
- The petition for land gave its odds without a reason, and a refusal came without a word.
- Each leader who refused a Gaon had an alert of his own: twenty-four in Minhag Bavli. They are one entry in the current situation
  ([picture](screenshots/2026-12-24-synods-and-sanhedrin/18-your-ruling-is-refused.jpg)).

**In the log.** Several conditions filled `error.log` in every frame of an open window. People on the road were seated and refused by
the game. AI leaders were first refused as guests of their own sittings. An open letter from the Nasi wrote 240 errors a second, and the pages
that ask whether a question waits wrote more than 20,000 while they were open. All are gone.

## Fourteen years with nobody playing

From September 1066, at full speed, no crash.

| Gathering | Tried | Began | Remark |
|---|---|---|---|
| Bet Din | 208 | 190 | 147 with a full bench |
| The Gaon's Assembly | 4 | 4 | One Gaon in 1066, and he could never pay before this day's fix |
| Synod | 0 | 0 | Each rite's head has a chance of 5% a year with nothing waiting, 35% with a matter, and an AI leader brings one 2% of the years |

- **A Synod about every fifteen years in each rite** is what those numbers come to. They are guesses: `kehillah_synod_ai_yearly_chance` and
  `kehillah_matter_ai_yearly_chance` in `kehillah_motion_values.txt`.
- **News of other courts:** 44 of 61 leaders have more than forty communities within their diplomatic range, so a player hears of some eight
  Bet Dins a year. Before this day the courts never sat, so nobody heard of any.
- **Also mended:** a judge who dies before a case opens is no longer asked for his books, and a host no longer earns his own regard for a passage.
- **Left alone:** `add_known_tenet` complains now and then that a reader without land or office isn't playable. He loses nothing but the tenet.

## Not seen

Checked in source and by the tests, but nobody has reached them in play:

- An AI's Synod that nobody helped along. Fourteen years brought none, as above; the one that was played was started by a debug event.
- The Nasi's death with an elected successor.
- A member of the College from far away who keeps his seat for years.
- A session of the College with too few to rule, and the answer that follows it.
- An intent that fails.
- Arguing from a book about that same book.
- A petition for land put to a liege who is a player.
- Two short messages, added late: that the liege granted the land, and that a later ruling was kept by every rite. The grant itself
  was seen, and so was the goal not coming twice.
- The words *a foundation of the faith* on the Synod's page. The game confirmed the condition behind them, nothing more.

