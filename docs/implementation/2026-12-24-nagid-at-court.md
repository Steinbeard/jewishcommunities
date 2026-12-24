**Status:** BUILT 2026-12-24 at Daniel's request; no new xTiger errors, unit tests as before. Seen in game at
Granada the same day ([playtest](../testing/2026-12-24-pillars-and-contracts-playtest.md)). Records what
sections 2 to 6 of [Heads of the Jews, and the tribute](../spec/2026-12-24-heads-of-the-jews-and-tribute.md) really do. Where the
draft asked a question, its recommended answer was taken; see [Open choices](#open-choices).

# The Nagid at court: what is built

| | Now |
|---|---|
| **Greatness** | 40 while the leader holds the office: "Our leader is Nagid in Granada", with that court's own name for it. An Exilarch, who is his host's Nagid too, counts only as Exilarch |
| **The fee** | From the community's chest, as an Exilarch's gift is. The amount is as before, and never more than the chest holds |
| **His ruler's requests** | See below |
| **Something to lose** | Lie to him about whom you worked for, be caught, and the office is gone |
| **Favors** | A favor founds the office, saves it after a lie, or confirms an Exilarch |

## His ruler asks for what he does

Only the ruler who confirmed him, and only while he serves.

| He is his | Not asked for | Twice as often |
|---|---|---|
| Physician | A physician | Hebrew lessons, translations |
| Treasurer | A treasurer | Taxes |
| Envoy | | News of another lord, news of a distant realm |
| Vizier | A treasurer | Taxes, both kinds of news |

- **It comes from him.** Among the lords who could ask for that work, his own ruler is three times as likely to be the one.
- **The offer knows him:** "He asked me while I was counting his pulse."
- **The number of offers is the same,** and leadership style still weighs three times.

## Something to lose

- **The offer says it before he accepts,** when the asker is an enemy of the ruler he serves: whose Nagid he is, the chance that
  the ruler hears, the opinion, and that a lie can cost the office.
- **When the ruler hears** (`kehillah_work.0190`), honesty and a gift cost what they cost anyone. A denial that is caught loses
  the office, for three years at least.
- **A favor the ruler owed saves him,** and is spent.
- **An Exilarch keeps his title,** since it is inherited. His powers sleep until he is confirmed again. He may ask after a year,
  and the office lapses after three. Usually he is the same lord's Nagid too; that office goes with it, and comes back with the
  confirmation.
- **A ruler another person plays** never takes the office by himself, and a favor doesn't move him: he decides in his own event.

## Favors

- **Asking for the office** has a button for a favor, and the ruler then says yes. The other conditions still hold.
- **An Exilarch, or a prince restoring the office,** can remind his host of a favor before he sets out. The host then won't refuse or put
  him off. Only for a host the computer plays.

## Open choices

For Daniel, after seeing it in game:

1. **Is a caught lie the right way to lose the office?** The harsher way is that any work for his ruler's enemy risks it.
2. **Is 40 Greatness right?** It sits below the head of a rite (80), a Gaon (100) and an Exilarch (200).
3. **Should a favor be enough to found the office?** The other way is that it only helps.

## Not built

The tribute on Affluence, because it touches every community and wasn't asked for. The barons' demand waits for stage 4 of the
contracts.

## Where it is

- `kehillah_in_greatness_nagid_value`, and reason 19 in `scripts/kehillah_pillar_reasons.py`.
- `kehillah_ct_serves_as_trigger`, `kehillah_ct_asks_*_trigger` and `kehillah_ct_office_from_trigger` in
  `common/scripted_triggers/kehillah_contract_triggers.txt`.
- `kehillah_ct_denial_caught_effect` and `kehillah_ct_lose_office_effect`; hidden event `kehillah_work.0199`.
- To test: `kehillah_nagid_debug.2`, then `kehillah_work_debug.43`.
