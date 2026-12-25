**Status:** BUILT 2026-12-24 on the branch `feature/contract-variety`, CK3 1.21.2. Not yet seen in game. The design is
[More kinds of work](../spec/2026-12-24-more-kinds-of-work.md); what a contract is in general is in
[stage 1a](2026-12-24-kehillah-contracts-stage-1a.md) and [stage 2](2026-12-24-kehillah-contracts-stage-2.md).

# More kinds of work: how it is built

## Where it is

| File | What |
|---|---|
| `common/scripted_triggers/kehillah_contract_more_triggers.txt` | Who asks, and for what |
| `common/script_values/kehillah_contract_more_values.txt` | The numbers |
| `common/scripted_effects/kehillah_contract_more_effects.txt` | Offers, journeys, the pledge, verses, books, lessons, goods |
| `common/task_contracts/kehillah_more_task_contracts.txt` | Three new types: envoy, poem, tutor |
| `events/kehillah_work_more_events.txt` | Events `kehillah_work.0115`, `.0116`, `.0200` to `.0250` |
| `common/on_action/kehillah_contract_more_on_actions.txt` | A journey called off |
| `localization/english/kehillah_work_more_l_english.yml` | The texts |
| `localization/english/replace/kehillah_tutor_scene_l_english.yml` | Ten lines of the base game's lessons |

Every chain still ends in `kehillah_work.0900`, except the general lessons, which the base game ends itself.

## The Envoy

- A leader who goes himself makes a real journey (`start_travel_plan`, with a return trip). The arrival event knows only
  him, so the contract is kept on him in the variable `kehillah_ct_errand`. If he is still not there after 500 days, the
  contract ends. If he turns back before he was heard, it ends too.
- When a courtier goes, his letters come 50 to 90 days later. No travel is shown.
- If the war ends or the captive gets out before the envoy is heard, event `.0210` says so and the work ends. An offer nobody took
  up yet simply goes.
- Closing the travel planner without setting out brings the choice back (`.0200`). Turning back on the road ends the work.
- "Stay in his place" puts whoever went under house arrest at the foreign court. Every four to six months we hear
  whether the ransom came. The chance depends on the lord's character and his gold. The third time he is let go whatever
  happens.
  If the leader dies meanwhile, whoever sits there is released with the work.
- The war ends with the base game's own white peace, so only wars that allow one are offered.

## The poem

- The verses come from the base game's poem generator. Praise and victory use its poems of strife, which praise a
  hero. Its poems of legacy are never used, since some of them mock their subject. The couplets for flattery and for the
  plea are ours.
- The poet needs the poet trait and the lord's language. A practiced poet finds it easier.

## Books we know

- Ten books, each only if someone here has Read it and the lord doesn't have its language: Arabic for *Mekor Hayyim*,
  Saadia, Bahya, the *Kuzari*, the *Guide* and the *Theology of Aristotle*; Greek for Josephus; Hebrew for *Yosippon*,
  Benjamin of Tudela and *Sefer Hakhmoni*. The depth reached in the book makes the roll easier. Nothing about how depth
  is earned changes.
- The line that names Ibn Gabirol is left out if someone else wrote *Mekor Hayyim* in this game.
- The book offered instead of the fee is one our library could acquire and lacks. It is offered three times in five after
  a translation that went well, never after a letter.

## Lessons by subject

- A contract type of its own, because the base game's scenes finish a contract with `success_standard`,
  `success_critical` or `failure_standard`. Those are the names of its rewards.
- The scenes put a mark on the teacher. If the contract ends early we take it off.
- The three endings and the word for a helper are replaced for a community's leader only. For everyone else the text is
  the base game's own, copied. **To check at each CK3 update:** whether those lines changed.

## Goods

- The place is the nearest county to us, in the region known for the thing, that the game says can produce it. If our own
  county can, he asks for that. If the place is close to him he asks for something else.
- Trouble on the road weighs 15 against 85. War at the source adds 20 to it, an enemy of our lord there 15, distance 10
  or 20. At its worst that is 45 in 100. The tooltip shows each.

## What differs from the spec

- Gems come from Persia only and ivory from Africa only, so that each good has one country it is known for.
- Where no elephant would be kept, the wonder is a white bear.
- The communities the computer leads never use the origin of a good. It would change nothing in their one roll.

## Testing it

The console events are in `events/kehillah_work_debug_events.txt`: `event kehillah_work_debug.<n>`.

| n | What it does |
|---|---|
| 30 | Takes up every offer on the board |
| 11, 12, 13 | Every later offer has one, two or three stars; 10 undoes it |
| 51 | A vassal of our ruler is taken captive abroad |
| 61 | Our ruler goes to war with a neighbor |
| 50 | The Envoy, whatever errand is true; 52 the war, 53 the captive, 54 the gifts |
| 55 | A poem |
| 56 | A book we know |
| 57 | The chaplain's book |
| 58 | A child's lessons |
| 59 | Goods from where they are found |
| 60 | Our leader becomes a poet and has Read the *Kuzari* |

Events 50 to 54, 51 and 61 also waive the waiting (a year of war, three months of prison) for the rest of that game.
