# The pressures on a player ruler

**Status:** built 2026-12-28 on the branch `ruler-pressures`, by reading only. **Not linted, not played.** Builds section 4 of [the spec](../spec/2026-12-28-ruler-pressures.md). The tallage (section 3) is dropped and not built.

## What it does

Once a year, a player who is an independent, non-Jewish ruler with a Jewish community in his realm may be pressed by someone around him. After one event nobody comes for eight years. Computer rulers get none of this; they have the turns (`kehillah_ruler_turn_effects.txt`). No event comes once he has banned the Jews.

| Event | Who comes | When | Chance a year | Choices |
|---|---|---|---|---|
| `kehillah_ruler_pressure.0001` | his court chaplain, of his own faith | the chaplain is zealous, or the ruler's rite teaches strictly or exclusion; and a decree can still be passed | 6%, +8 if he is zealous, +4 for the teaching | proclaim the mark or the servants' decree; a fine; refuse |
| `.0002` | a vassal who owes a Jewish lender (the lender is shown too); if none, a powerful vassal who is Cold or Hostile | always | 10% | cancel the debts; delay and lower them; refuse |
| `.0003` | his strongest powerful vassal who is not Protective | he has under about three months' income or is losing a war, is not Protective, and may change the settlement law | 12%, +12 in a losing war | take the grant and expel; a gift from the Jews; refuse |
| `.0004` | a theocratic vassal of his faith, or his chaplain | his faith has a great holy war, gathering or fought | 30% | let him preach; not a word against the Jews; forbid |

**What it reuses.** The decrees are passed as laws, so the realm's crisis opens a day later as from the laws tab. The ban is the settlement law, so the edict, hearing, seizures and news follow. Cancelled loans are voided as at an expulsion. Danger rises through "what the holy war's preachers left behind", which fades by itself. Refusing the vassals' offer counts as the existing deed "pledged".

A Kehillah player in the realm gets a line in the feed for each choice. For a decree or a ban he gets the events those already have.

**Files:** `common/script_values/`, `scripted_triggers/` and `scripted_effects/kehillah_ruler_pressure_*.txt`, `events/kehillah_ruler_pressure_events.txt` and `_debug_events.txt`, `localization/english/kehillah_ruler_pressure_l_english.yml`, and one line in `common/on_action/kehillah_outlook_on_actions.txt`. Every number is in the values file. Options only show what they do; hidden events (`.0011` to `.0043`) do it.

## Where it departs from the spec

- **"No loans for some years"** after a cancellation is not built. The lenders' loss is Affluence for five years, and the loans themselves.
- **The ruler's own debts** to the communities of his realm are cancelled with the rest, because the existing effect does that. The tooltip says so. A Bond Chest still saves half, once.
- **The gift in place of expulsion** also costs a little of the asking vassal's opinion, since he too was refused.

## Assumptions to check with Daniel

- The grant (about a year's income) is not taken from the vassals' own gold: it is a tax they allow him.
- The offer waits for the five-year rest on the settlement law. If he accepts, the law goes straight to Banned from wherever it stood, not one step at a time.
- A Muslim ruler can be asked for the servants' decree too, as on his laws tab. If both decrees are possible, one is chosen by chance.
- The fine is a tenth of each chest and the gift a quarter. If they come to under 10 gold in all, the option is not shown. A leader's own purse is never touched.
- A second blow to Affluence counts only if it is worse than the one still felt (existing rule of `kehillah_plunder_effect`).
- The decree's crisis chooses its own instigator, so its text may name someone other than the chaplain who asked.

## To test

As an independent Christian or Muslim ruler with a community. Console: `event kehillah_ruler_pressure_debug.N`. These skip the conditions of the times and the rest; `debug.log` says "nobody fits" if so.

1. `.1`: the chaplain in the portrait; the text and first option name the same decree. Proclaim it: the law is on, and the crisis opens a day later. Piety is gained once.
2. `.1` again on a fresh start: the fine. The gold received is about what the tooltip said, and comes from the chests.
3. `.2` with an indebted vassal (lend first): his lender is shown. Cancel: his loan and the ruler's are gone. Delay: he owes a fifth less.
4. `.2` with no debtor but a Cold powerful vassal: the other text, no lender.
5. `.3`: the grant. Law Banned, every community gets the edict. Then the gift, and the refusal, on fresh starts.
6. `.4`: let him preach. Danger rises in each community, with its own line in the breakdown. The holy war has the right name for the faith.
7. `.10` ends the rest. Without it the yearly roll brings nothing for eight years.
8. No new lines in `error.log` while the options are open, above all in `.0002`.
