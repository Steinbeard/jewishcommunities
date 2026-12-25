**Status:** BUILT 2026-12-25, Daniel's request; no new xTiger reports, unit tests as before, **not yet seen in game**
(checklist in section 6). It supersedes the player's side of asking in [she'elot](2026-11-22-sheelot.md) (sections 4, 9
and 14): the random case, the wait, and the reward. Who may be asked, the tie ("follows the rulings of") and letters
sent **to** the player stay.

# Choose your she'elah

## 1. What was wrong

Daniel, asking at game start from the right-click menu: "got a response on a random bet din case with 0 context".

| Problem | Cause in the code |
|---|---|
| The reply answered a question you never saw | One of 14 docket cases was drawn in secret, and the reply showed only the answer |
| The reply was slow | 10 to 25 days for the letter, then 10 to 25 for the answer |
| 75 Prestige bought something unknown | The reward appeared only on the reply |

## 2. The flow

1. **Send a She'elah** opens an event at once (`kehillah_sheelah.0004`). Nothing is paid yet.
2. It describes **three matters** before the court, one drawn from each group below. Each option shows its Prestige
   cost, its reward, the chance of a helpful answer and the reasons for it. A fourth option writes nothing, for free.
3. **Three days later** the reply comes. It first recalls the question, then answers it.

The one-year cooldown starts when a question is sent. The case asked last is not offered again for five years.

## 3. The rewards

Daniel, 2026-12-25: "keep it to stability, with three variations of the effect". (The first draft had one reward for
each pillar. Affluence and Greatness no longer take points from events.)

**How the three differ is Claude's choice:** the harder the question, the larger the reward and the smaller the chance.

| Question | Cases | Stability | Chance before other reasons |
|---|---|---|---|
| Easy | shared wall, lessons in the courtyard, slaughterer's knife, alley on Shabbat | Minor (10) | 75% |
| Middling | dowry, second wife, amulet, charity fund, lost purse, geese from shells | Moderate (20) | 50% |
| Hard | drowned husband, refused get, silversmith's claim, ransom | Major (35) | 35% |

A helpful answer also draws us toward following the answerer's rulings, as before, and pleases the answerer. An
unhelpful one gives nothing and takes nothing more.

## 4. Helpful or not

The numbers are weights, so each reason moves the chance a little less than its size.

| Reason | Weight |
|---|---|
| Compassionate, Patient, Diligent, Humble | +10 each to a helpful answer |
| Callous, Impatient, Lazy, Arrogant | +10 each to an unhelpful one |
| They taught you | +20 to a helpful answer |
| They or their Dayyan have mastered a book on this question | +15 to a helpful answer |
| Their opinion of you | up to 15 either way |

An unhelpful reply reads by character: scornful (Arrogant, Callous), a single line (Impatient, Lazy), or a long letter
that never decides.

## 5. Scope

- **Passage letters** (the interaction's other option) also come back in three days.
- **If another player is asked,** they get the old letter event and answer it themselves. No odds are shown.
- **AI communities** ask as before, with a random case.
- **Where it lives:** `kehillah_sheelah_events.txt` (.0004, .0005, .0002), `kehillah_sheelah_effects.txt`,
  `kehillah_sheelah_odds_modifiers.txt`, sizes in `kehillah_sheelah_values.txt`; test `test_kehillah_choose_sheelah.py`.

## 6. To check in game

`event kehillah_sheelah_debug.4` opens the choice at once, whatever the cooldown.

1. Three matters in the text, and three options that match them.
2. Each option's tooltip: 75 Prestige, the chance with its reasons, and the size of the Stability bonus.
3. The fourth option costs nothing and leaves the interaction usable.
4. The reply after three days recalls the question. A helpful one gives the size that was promised.
5. An unhelpful reply reads by character.
