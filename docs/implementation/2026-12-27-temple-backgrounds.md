# The rebuilt Temple: backgrounds and events

**Status:** built 2026-12-27; tests and xTiger clean on the changed files; **not yet seen in the game.**

Daniel asked for event backgrounds of the Beit HaMikdash, for the events of its restoration and for
Jerusalem once it stands, and for a sacrifice during the pilgrimage.

## The pictures

| Background | Shows | Light on characters |
|---|---|---|
| `kehillah_temple_court_background` | The outer court, the Temple above the inner wall | `environment_event_bp1_courtyard_mena` |
| `kehillah_temple_altar_background` | The great altar in front of the building, its ramp and the basin | `environment_event_courtyard` |
| `kehillah_temple_hall_background` | The heikhal: menorah, table, incense altar, curtain | `environment_event_temple` |

- Offerings are made at the altar outside. The heikhal has only the incense altar, and only priests go in.
- Each falls back to vanilla's Jerusalem, with the Dome, until `temple_in_jerusalem_01` is built.
- Painted with Codex's image tool from vanilla's backgrounds and our Jerusalem Quarter's Temple. The sources
  are `scripts/activity_art_sources/kehillah_scene_temple_*.png` on Daniel's machine;
  `scripts/kehillah_activity_art.py` converts them.

## Where they are used

- **The service is restored** (new, `kehillah_revival.0042`, from the decision): the altar.
- **The Temple is finished** (new, `kehillah_revival.0043`, for a Jewish holder of Jerusalem): the court.
  If the service has not been restored, the text says so.
- **A High Priest is seated** (new, `kehillah_kohen_gadol.0003`, only once the Temple stands): the hall if
  the restorer is that Kohen, otherwise the court, because he may not go in. Before, the restorer was the
  one player who heard nothing.
- **Pilgrimage to Jerusalem:** the window, its header for Jewish pilgrims, and every vanilla event with the
  `pilgrimage_destination` theme. Vanilla's `holy_site_jerusalem` background as well.
- Vanilla's arrival text said the Third Temple "is prophesied to be rebuilt". Once it stands, it says so.

## The sacrifice

`kehillah_revival.0045`, three days after a Jewish pilgrim arrives in Jerusalem. It needs the Temple built
**and** its service restored, with a Kohen there. The pilgrim need not hold the Temple Service tenet.

| Choice | Cost | Piety | Also |
|---|---|---|---|
| A bull | medium gold | 250 | |
| A lamb | minor gold | 100 | stress -20 |
| Serve at the altar (a Kohen) | none | 100 | prestige 100 |
| Only watch | none | 25 | |

- Each offering gives the three-year modifier, and counts once a year.
- The **Offer Sacrifice** intent adds 100 piety and is completed there; the personal tenet adds 100.
- When this event was shown, the old payment at the end of the pilgrimage is skipped. It still serves
  Samaritans at Gerizim, "obligatory" pilgrimages, and a service restored with only the Dome.

The numbers are first guesses, set around the old reward of 200.

## To test (disposable save)

1. `event kehillah_revival_debug.0004`, wait two days: `debug.log` should say `the Temple stands=yes`. The
   upgrade obeys the building's own conditions, so it may say no; then build it with instant build.
2. `event kehillah_revival.0042` and `event kehillah_revival.0043`: the altar and the court.
3. Take the decision to restore the Kohen Gadol as a Kohen: the hall.
4. Go on pilgrimage to Jerusalem from another capital: the arrival text, the window, then the altar.
   Check the faces for light, and that nobody covers the menorah or the altar.
