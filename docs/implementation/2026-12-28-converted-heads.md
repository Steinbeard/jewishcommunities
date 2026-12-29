# Converted heads: why Jerusalem ended, and the stand-in (2026-12-28)

**Status:** built, not linted, not played.

In an unattended run from 1066 to 1080 (`soak/run10`), five computer-led heads left Judaism: Palermo, Jerusalem, Tyre, Alexandria and Damascus. Jerusalem had no Jewish heir and was dissolved.

## What converted the heads

**Their wives' baptism.** A pogrom baptized the wife, and the game itself then converted the husband the next day.

- Vanilla's `on_rite_change` fires `faith_conversion.0003`, which gives the new rite to a convert's spouses and children if they hold no land (`is_landed = no`). The head of a community holds a landless title, so he counts.
- The run's saves show it in all five cases. The quarter was struck, a wife of the head was baptized that day (she has the forced convert trait), the head's conversion is dated one day later, and those of his unbaptized kin the day after that.

| Community | Struck, wife baptized | Head converted |
|---|---|---|
| Palermo | 14 Aug 1071 | 15 Aug |
| Jerusalem | 19 Apr 1072 | 20 Apr |
| Tyre | 11 Jul 1074 | 12 Jul |
| Alexandria | 19 Oct 1074 | 20 Oct |
| Damascus | 25 Apr 1078 | 26 Apr |

How sure: the wife, the dates and the vanilla code agree in five of five. It has not been reproduced in a running game.

**What it was not:**

- *The baptism scene* (`kehillah_pogrom.0030` / `.0031`). A computer head never sees it: `kehillah_mob_tick_effect` starts the scenes only for a player and calls `kehillah_pogrom_effect` directly for everyone else. The effect that baptizes a head, `kehillah_pogrom_leader_baptized_effect`, logs a line; that line appears 0 times in 11 pogroms, and none of the five heads has the forced convert trait it gives. The options do lack `ai_chance`, but adding it would change nothing for a computer head, so it was not added.
- *Demand Conversion.* It always leaves a five-year "convert" modifier on an adult and cuts his piety. Eliyahu ha-Kohen of Jerusalem had neither in the 1075 save.

## What changed

1. **A head is not carried off by his wife's or parent's conversion.** `kehillah_conversion_guard_kin_effect` lends vanilla's own `ai_will_not_convert` flag for five days to a computer head, and to the appointment heir at his court, when a spouse or parent changes religion. Vanilla's event already exempts bearers of that flag. It is called before every forced baptism (`kehillah_anus_baptize_effect`), and from `on_rite_change` for other causes. No vanilla file is overridden. Because the flag also refuses demands to convert, a demand sent in those five days fails; at other times demands work as before.
2. **A stand-in when there is no Jewish heir.** `kehillah_conversion.0001` now looks among the community's own Jews: adult, free, able, ruling nothing, and of a sex the seat allows. The Dayyan comes first, then other officers, then rabbis, then learning (`kehillah_departure_stand_in_value`). He is seated by the ordinary `kehillah_step_down_effect`, with all its side steps. The community dissolves only if no such Jew is left. Each branch logs a line.

A head's own forced baptism (a player's choice in the scenes), the host's "convert or leave" demand, and a player lord's demands are unchanged.

## Seen in passing, not changed

- **Refusing arrest** (`kehillah_arrest_refused_effect`) checks that an heir exists, not that he is a Jew. With a non-Jewish heir the step-down refuses, but the exile notice is still sent.
- **The ban** (`kehillah_cherem.0011`) with no Jewish heir leaves the head in office. It does not dissolve the community.
- **Death.** The engine seats the heir itself. A non-Jewish one is caught by the quarterly sweep, which now finds a stand-in. What happens when the pool is empty was not checked.
- **Other relatives.** Unbaptized children and spouses who are neither head nor heir still follow a baptized parent or spouse. In the run two of the head of Jerusalem's sons stayed at court as Muslims with the Rabbi trait. With the head guarded this happens less often, but it can still happen through the mother.

## Test checklist

- `event kehillah_conversion_debug.6`: a computer head's wife is baptized. Five days later `debug.log` should say `kehillah_conversion_debug.7: PASS`.
- `event kehillah_conversion_debug.5`, leading a community with other Jewish adults: "no Jewish heir, a stand-in was found", then "STEPPED DOWN to the stand-in". The Quarter, chest and residents should stay with the community.
- The same with no other Jewish adult at court: "NO JEWISH ADULT LEFT, the community dissolved".
- An unattended run: after a pogrom, no head converts the next day.
- `error.log`: no lines from `kehillah_conversion` or `kehillah_departure`.
