**Status:** SOURCE BUILT 2026-12-27, not checked with xTiger and not played. Replaces stage 6 of [the build note of 24 December](2026-12-24-synods-and-the-sanhedrin.md) and section 9 of [its spec](../spec/2026-12-24-synods-gaonic-rulings-and-the-sanhedrin.md), except Petition for Land and the alert *A Seat in the Land*.

# Restoring the Sanhedrin

Daniel's decisions, 27 December 2026: renewing ordination and restoring the court are one act; the heads of the rites approve it; the founding is a chain of events; there is no dissent system.

## Approval

- **Who counts.** Every rite of the Rabbinic faith that has a head (`kehillah_hc_has_head_trigger`). Every one of them must support the seeker (Daniel, 27 December). If he heads a rite, he counts for it. A rite without a head is not counted.
- **Asking.** *Ask for His Support* (`kehillah_seek_ordination_assent_interaction`) shows only on the head of a rite, to a player who is a rabbi, while no court sits. The studies and the tenet are named as requirements. There is no waiting time.
- **His reasons** are the parts of `kehillah_rd_stand_value`, and the window names each: nobody ordained so for centuries (-25), his opinion (up to 80 either way), learning against learning (2 a point, up to 30), tenets (25), friend or rival (40). Above 0 he agrees. A favor always wins.
- **The promise** is the man's own: his name on the seeker's list, and the rite he spoke for on him (`kehillah_rd_promised`). It stops counting the moment he dies or heads no rite, and the yearly look says so.
- **Nothing passes to a successor** (Daniel, 27 December). The promises end when the seeker dies, or within a month of stepping down as a ruler; moving to another seat keeps them. Whoever follows him asks each head anew.
- **Old saves.** Seven rabbis who had agreed still count as approval while they live and lead, for the man they agreed with and not for his heir. Fewer than seven count for Petition for Land only.
- **A Synod or a Gaon** no longer puts the question: `kehillah_rd_may_put_trigger` is always false. The options are still in the generated events, never shown, because the Synod's generator was not to be changed.

## The founding

`events/kehillah_sanhedrin_founding_events.txt`, all on one day.

| Event | What happens | What it changes |
|---|---|---|
| .0001 | The sages are gathered | Six of them get a part. If there are fewer heads, learned rabbis fill the places |
| .0002 | Who may ordain | A lasting modifier on the founder: prestige if the Nasi alone, piety if the College |
| .0003 | Where the court sits | The seat, if he also holds Jerusalem or Tiberias. Otherwise only prestige or piety |
| .0004 | Who sits first | The heads of the rites, the most learned, or those who gave their word |
| .0005 | Each head stands and declares | Those who promised declare for it. Only in an old save approved by seven rabbis can there be others, who declare by the same reasons as in the window |
| .0006 | Hidden: the existing restoring runs | |
| .0007 | The court's first day | 750 prestige and 750 piety |

Each answer pleases the one who argued for it and disappoints the other. The speakers are chosen with different first names where that is possible; those who share one are named with their towns (`KehillahFdName`).

## Choices that are not Daniel's

- The numbers above.
- Who may ordain changes no rule afterwards, only the modifier: he wanted no new system.
- After the first College is chosen, the existing yearly filling seats every rabbi within the court's reach, as before.
- A player who heads a rite and has not promised is not made to declare.

## What to play

- Right-click the head of a rite: the reasons, with and without a favor.
- The decision's window: one line for each head, and a quiet `error.log` while it is open.
- `event kehillah_sanhedrin_road_debug.2` (all heads promise), `.3` (one), `.4` (a year passes), `.5` (report), `.6` (the founding, from any county in the Land).
- The founding, and the same in Jerusalem.
