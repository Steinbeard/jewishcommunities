# Everyday events: memory, spacing and a deeper pool

**Status: BUILT 2026-12-19 in an unattended session, source-checked, NOT live-tested.** Daniel was
away; the decisions below were made without him and can be reverted. Depends on and extends
[2026-12-18-days-of-the-community.md](2026-12-18-days-of-the-community.md). It **supersedes** that
doc's "Gates" line on the repeat interval (two or three years; now five), its event table (ten
events; now twenty-two) and its "Open for Daniel: seven events repeat" item. Everything else there
still holds.

## The problem

A fifteen-year live test of Worms (1066-1081) found that by year six nearly every popup was a
repeat, and that several events forgot their own outcome:

- The same seven everyday events came six or seven times each, with identical text.
- **The Seat by the Ark** came four times about the same seat, after it had been sold, given to
  Nechemya and given to Asher, who then claimed it again.
- **A Letter in the Scroll** showed the same flaked vav in the Song at the Sea after the sheet had
  been paid for.
- **The Shochet's Knives** spoke of a Shochet grinding the knives "year after year" eight days after
  he was redeemed from captivity.
- **A Quarrel Brought to the Bimah** named "a dyer and a tanner" twice, with no portraits.
- **The Community Chest** said the taxes had come in better than planned while the chest fell from
  195 to 86.
- A wanderer taken in was announced as a householder "though already part of our community" seven
  weeks later.
- **A Place in the Quarter** showed post offers that could not be clicked, four times of five.
- Captives the community redeemed stayed in their captor's court.

## What was built

### Spacing: new first, then long-gap repeats

- `kehillah_days_repeat_years` is **5** (was 2).
- Every event calls `kehillah_days_mark_effect = { ID = nnnn }`, which sets a timed flag
  `kehillah_days_nnnn_recent` and a permanent flag `kehillah_days_nnnn_seen` on the leader.
- Every event has a `weight_multiplier` of 5 while this leader has not seen it. A new leader starts
  with nothing seen, so a successor meets the events afresh, but the outcomes stored on the title
  (below) still hold.
- The draw does not repeat to fill a quarter. With nothing eligible, the quarter passes.

**Pace.** The draw runs four times a year. A community like Worms has about twelve to fourteen of
the twenty-two events eligible at a time (the rest wait on a building, a post, a season or the
years). So: about four a year for the first three years, all new; then two to three a year, each
at least five years after its last showing, with empty quarters. That is fewer everyday popups
than the three to six a year the tester counted, on purpose. More events are the way to raise it,
not a shorter interval.

### Memory

| Event | What is kept | Where |
|---|---|---|
| `.0003` The Seat by the Ark | who was given the seat; the event stays away while he lives and is a courtier of the leader. If the seat was sold, 12 years (`kehillah_days_seat_sold_years`). A later vacancy reads "is empty again" and claims no deathbed promise. | title: `kehillah_days_seat_holder`, `kehillah_days_seat_sold`, `kehillah_days_seat_given` |
| `.0005` A Letter in the Scroll | a replaced sheet keeps the event away 8 years (`kehillah_days_scroll_rest_years`). The fault is one of five passages and letters, never the passage of the last fault. | title: `kehillah_days_scroll_sheet_new`, `kehillah_days_scroll_last` |
| `.0001` The Shochet's Knives | the Shochet must have held the post two years. The engine has no tenure read for a court position, so the quarterly pulse stamps the holder when it first sees him. The fee line now reads "is what it was when these blades were new", true of any holder. | holder: `kehillah_days_shochet_seen`, `kehillah_days_shochet_new` (2 years) |
| `kehillah_sermon.0020` A Quarrel Brought to the Bimah | two real courtiers in the portraits, named; men with a trade post preferred; one of three matters (a market pitch only if both hold trade posts, a raised wall, a sold pledge). Does not fire without two such men. | event scopes |
| `kehillah_budget.0001` The Community Chest | the chest at each review. "More in the chest" only if it holds over a tenth more than last time; "less in the chest" if under four fifths; "the dues now come to more" when only the budget capacity grew; otherwise the plain "it has been years". | title: `kehillah_budget_last_chest` |
| `kehillah_householder_audience.1` | someone who settled within the year gets "He has not been long in our street, but he has taken a house here". | character flag `kehillah_recent_arrival` (1 year), set by the arrival audience, the redeemed captive who stays, and the stranger before the Sabbath |

The five scroll faults: the Song at the Sea (a vav read as a yod), the Ten Words (a heh read as a
chet), the blessing of the priests (a bet read as a kaf), Jacob's blessing of his sons (a final nun
read as a vav), the Song of Moses (a dalet read as a resh).

### New everyday events

All in `events/kehillah_days_events.txt`, same structure as `.0001`-`.0010`. Nothing names the
host's faith or the weather. Season gates use the Jewish calendar's place in the year, which is the
same on the Rhine and the Nile.

| Id | Title | Premise | People | Eligible when |
|---|---|---|---|---|
| `.0011` | The Cord Across the Street | Friday afternoon; a cart has taken down the eruv cord | the Dayyan | a Dayyan; the leader is not a Karaite |
| `.0012` | The Honours of the Festival | the Gabbai would sell the festival honours; a householder objects | the Gabbai, a householder | August or September; a Gabbai; a male householder |
| `.0013` | The Mark in the Pool | the mikvah's water has dropped below the measure; the channel is silted | the Mikvah Attendant | a mikvah built; the post filled |
| `.0014` | A Bill in a Strange Hand | a merchant presents a bill of exchange drawn on the community in a hand nobody can read | a merchant (created), the Gabbai | **four years of the draw**; a Gabbai; 30 in the chest |
| `.0015` | Linen for the Dead | the burial society has two shrouds left | the head of the burial society, or the Gabbai | the post filled, or the burial society built and a Gabbai |
| `.0016` | A Bride Without a Dowry | a parent has nothing to give with a daughter | an unmarried woman of 16-30, her father or mother | such a woman with a parent at court; once for each woman |
| `.0017` | The Count of the Households | the lord's clerk wants every hearth written in a roll | the lord of the county, the Shtadlan | **six households or six years of the draw**; the lord is not a Protector |
| `.0018` | The Watch at the Mill | the Passover wheat goes to the town's mill; the Dayyan wants the stones watched | the Dayyan | February or March; a Dayyan |
| `.0019` | A Share of the Wall | a householder in mid-street disputes paying for the wall by means | the Gabbai, a householder | **the quarter's wall built**; a Gabbai; a male householder |
| `.0020` | The Stairs to My Room | the oldest councillor can no longer do all his work alone | a councillor of 60 or more | such a councillor (so it comes as the board ages) |
| `.0021` | A Full Chest | the chest is full and householders ask for lower dues | the Gabbai | 150 or more in the chest; a Gabbai |
| `.0022` | The End of the Sabbath | a newcomer ends the Sabbath later than the town does | someone who settled within the year, the Dayyan | a male courtier with `kehillah_recent_arrival`; a Dayyan |

Rolls (`.0011.c`, `.0014.b`, `.0016.c`, `.0017.b`, `.0022.c`) are skill duels with a toast for
each outcome, as in `.0004` and `.0010`. Costs and sizes are in
`common/script_values/kehillah_days_values.txt`.

"Years of the draw" is counted from the first quarterly pulse in the community
(`kehillah_days_since_year` on the title), not from the community's founding date, which for Worms
is centuries before 1066. In a save made before this change it counts from the next pulse.

### A Place in the Quarter: dead offers

Cause, as far as source reading can settle it: a vanilla event option's button is enabled by
`EventOption.IsValid` (`gui/shared/event_windows.gui`), a second evaluation of the option's
`trigger` after the list of options is built. Each offer's trigger ran the whole candidate trigger
again, which saves temporary scopes (`employee`, `liege`) and reads them back through the court
position's own rules. An option that is listed but then fails that second evaluation is exactly
what was seen: no highlight, no tooltip, no click, no shortcut. Why the second evaluation fails
could not be proved without the game.

The offers now read only what the ranking stored on the newcomer (`kehillah_roster_fit`,
`kehillah_arrival_job_2`) and whether the post is still empty. The ranking in `immediate` already
ran the candidate trigger as an effect limit, and the appointment still checks the native rules.
The audience also offers **two** posts, not three, so the window has at most four options, the
number vanilla plans for (`EVENT_OPTIONS_SHOWN_HIDE_UNAVAILABLE = 4`). `OFFER_VARS` in
`scripts/kehillah_arrival_audiences.py` sets it. The generator was first brought into line with
the hand-patched event file (it reproduced it byte for byte) and then re-run.

### Redeemed captives

`kehillah_aid_complete_effect` released the captive and nothing more. A captive who was his
captor's own courtier, or who had no court and was lodged there, stayed his captor's man. Now, if
he is still in his captor's court after release: one with a community goes back to it; one without
takes to the road where he was held and is listed as a wanderer. The patron's "The Redeemed"
(`kehillah_mutual_aid.0003`) can then settle him, as its text says, and if the patron lets him go
he is on the road, not in the captor's hall.

## Not built

- The student letters and "let the shelf choose" repeating the same books: investigated only, the
  study system is being reworked elsewhere. Findings are in the session report.
- A convert's kinsman, a lost child at the fair, the melamed's pay: left out. The first two need a
  host-faith framing that would have to be written per host; the third overlaps `.0006`.

## Files

- `events/kehillah_days_events.txt`, `events/kehillah_days_debug_events.txt` (new)
- `common/on_action/kehillah_days_on_actions.txt`, `common/script_values/kehillah_days_values.txt`
- `common/scripted_effects/kehillah_days_effects.txt` (new),
  `common/scripted_triggers/kehillah_days_triggers.txt` (new)
- `localization/english/kehillah_days_l_english.yml`
- `events/kehillah_sermon_events.txt`, `localization/english/kehillah_sermon_dvar_l_english.yml`
- `events/kehillah_treasury_budget_events.txt`,
  `localization/english/kehillah_treasury_budget_l_english.yml`
- `events/kehillah_householder_audience_events.txt`,
  `localization/english/kehillah_householder_audience_l_english.yml`
- `scripts/kehillah_arrival_audiences.py`, `scripts/test_kehillah_arrival_audiences.py`,
  `events/kehillah_arrival_events.txt`, `common/scripted_effects/kehillah_arrival_effects.txt`
- `common/scripted_effects/kehillah_mutual_aid_effects.txt`, `events/kehillah_mutual_aid_events.txt`

## Console

`event kehillah_days.0001` to `.0022` fire each event. `event kehillah_days_debug.1` forgets every
cooldown and stored outcome; `.2` makes the community ten years into the draw and the Shochet
settled; `.3` logs what the draw remembers; `.4` runs the real draw; `.5` marks a courtier as newly
arrived.

## To check first in a live test

1. A Place in the Quarter: are the offers clickable now. This is the one fix whose cause is
   inferred.
2. Redeem a captive held by an adventurer: does he leave the camp, and does "The Redeemed" then
   seat him.
3. `event kehillah_days.0005` twice: two different passages. Pay for the sheet, then
   `event kehillah_days_debug.4` many times: the scroll does not return.
4. Give the seat in `.0003`, then run the draw: it does not return while the man is at court.
5. The new events' tooltips and toasts, and `error.log` while each is open.

## Open for Daniel

- The prose of the twelve new events is unreviewed.
- Historical details to check: selling festival honours as early as 1066; the mill watch for
  Passover wheat; ending the Sabbath at full dark as a regional custom; the five letter confusions.
- Two offers in an audience, not three: a cap chosen for the window, easy to raise.
- The pace is lower than before. If it feels thin, add events before shortening the interval.
