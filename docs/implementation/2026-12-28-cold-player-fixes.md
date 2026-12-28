# Fixes from the cold playthrough of Worms (2026-12-28)

**Status:** built, read through, not yet played or validated with xTiger.

- **Grave news** (`events/kehillah_grave_news_events.txt`, console: `kehillah_grave_news_debug.0001`, `.0003`, `.0004`): an attack on another community in range, a preacher who turns our own lord, and a new first in line for the seat are now short events for a player. A flag keeps each kind rare (60 days, two years, one year); in that time the same news is a line in the feed, and a change of heir is held back. The heir is compared once a quarter, because no finer pulse exists.
- **Bet Din gold** (`kehillah_din_cost_gold_effect`, `kehillah_din_gain_gold_effect`) moves the community's chest. Only case 18, whose text says that each judge pays from his own purse, uses `kehillah_din_cost_purse_effect`.
- **Whom Would I Send:** naming a man who lives there rests on his learning, not the leader's, and can leave the lord worse served. Saying that we have nobody earns nothing.
- **Names:** a Jewish newborn who has the name of a living parent takes the name of a dead ancestor, or of someone of the same people at the mother's court (`kehillah_birth_not_named_for_parent_effect`). The base game's event in which a spouse proposes a name (`birth.9002`) can still offer a living father's name; stopping that would mean replacing the event.
- **A holiday guest** is never an officer, a student, a disciple or a kinsman (`jewish_holiday_stranger_trigger`). If nobody fits, no guest scene is drawn.
- **Gaps in My Sources** alternates between two tellings for the same author. The choices and their sizes are the same.
