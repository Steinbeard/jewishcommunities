# Days of the Community

**Status: BUILT 2026-12-18 in an unattended session, for Daniel's review. xTiger-clean; live test
recorded in [the playtest log](../testing/2026-12-18-shabbat-opus-playtest-log.md).** Daniel asked
the session to build improvements it judged worthwhile and said they can be reverted. To remove
this one, delete the four `kehillah_days_*` files listed below; nothing else refers to them.

## The problem

A live playtest of Worms 1066 (2026-12-18) found long stretches with nothing to decide:
November-December 1066, and June-December 1068 with no mod event at all. A survey of the
on_actions confirmed it is structural. For a peaceful Worms player the recurring sources are:

| Source | Expected a year |
|---|---|
| A holiday scene | 0.6 |
| A task-contract offer | 0.2 at most |
| An incident (danger-driven) | 0.01-0.3 |
| The mutual-aid emissary | 0.1, then nothing for 3 years |
| A she'elah letter | 0-1 |
| A student's letter | 0, or 0.4-0.7 once a student exists |
| Everything else | about 0 |

That is 1 to 1.5 popups in a typical year. The older yearly pools (`kehillah_yearly_pulse`,
`kehillah_dispute_pulse`, the responsa pulse) were retired when the Bet Din and the she'elah
replaced them, and nothing took their place as ordinary, unprompted business.

## What was built

A quarterly draw of small matters that reach the leader between the larger events.

- **The draw.** `kehillah_days_pulse` hangs on `quarterly_playable_pulse`, for a player Kehillah
  leader only. Each quarter it has an 80% chance to pick one event, delivered 5 to 75 days later.
  That is about 3.2 a year before gates.
- **Gates.** The leader is at home (not travelling, not in an activity), free, and the community
  has no mob threat or running crisis. Each event needs its people to exist, and does not return
  for three years (`kehillah_days_repeat_years`).
- **People.** Every person in an event is a living character with a portrait: an officer by his
  post, a householder of the community, the holder of the county, the leader's own child. Nothing
  names the host's faith, so the events work under any host.
- **Money.** Communal costs come from the chest (`treasury_or_gold`). Personal choices cost the
  leader's own gold, which the playtest found had no use at all in two years of play.
- **Pillars.** Changes go through `kehillah_change_pillar_effect`, so they print as sizes.

| Event | People | The choice |
|---|---|---|
| `.0001` The Shochet's Knives | the Shochet | the chest pays; a higher fee on meat; make do |
| `.0002` A Stranger Before the Sabbath | a scholar on the road (created); a householder | take him in, and he joins the court; a householder hosts him; the hostel bench |
| `.0003` The Seat by the Ark | two householders of different houses | the father's promise; the man who knows the service; sell the seat |
| `.0004` A Due at the Gate | the lord of the county; the Shtadlan | pay for the year; send the Shtadlan (Diplomacy against the lord); a gift in person; let the carters carry |
| `.0005` A Letter in the Scroll | the Sofer | the chest replaces the sheet; the leader pays; mend the one letter |
| `.0006` A Boy at His Books | a householder and his son of 8-14 | the community keeps him at study; he learns in the leader's house; his father's trade |
| `.0007` The First Letters | the leader's child of 5-7; the Dayyan | teach the child himself; the Dayyan teaches; another year |

`.0002` also answers a second finding: at the start about eleven posts stand empty and every
courtier is already employed. A learned stranger who stays is one more pair of hands.

## Changes after the first live run (2026-12-18, pass 3)

- The pulse calls the draw (`kehillah_days_draw`) through a delayed `trigger_event`; a delay
  inside `random_events` did not spread the events. Chance 80%, repeat interval three years.
- The Shtadlan in `.0004` is the council's chancellor; the court post of that name is retired.
- A householder is 25 or older and not a councillor. `.0003`'s elder is at least ten years older
  and clearly the lesser scholar. `.0006`'s father is not a scholar. `.0007` is for sons.
- Options that were strictly best now carry a price.

## Changes after the second live run (2026-12-18, pass 4)

Four events arrived in 26 months, with five empty quarters in a row. Added `.0008` Oil for the
Winter, `.0009` Talk in the Courtyard and `.0010` A Wagon for the Fair, each cast from a council
seat so it is nearly always available. Repeat interval two years. Personal-gold costs cut to 5
and 8, because the leader's gold stays under 10.

## Files

- `events/kehillah_days_events.txt`
- `common/on_action/kehillah_days_on_actions.txt`
- `common/script_values/kehillah_days_values.txt` (all costs, sizes and the repeat interval)
- `localization/english/kehillah_days_l_english.yml`

Any event can be fired from the console: `event kehillah_days.0001`.

## Open for Daniel

- **Seven events repeat.** With a three-year interval the pool can supply about 2.3 a year at
  most, and Worms starts without a Shochet or Sofer, so fewer. It needs to roughly double. Candidates not built:
  the mikveh in a dry summer, lamps for the winter, a wedding without a dowry, the Dayyan asking
  leave to travel, a death in a householder's family.
- **The prose is mine, unreviewed.** It follows the standing notes (concrete, first person, real
  characters, options in the world's voice), but none of it has had your eye.
- **Historical details to check:** the scroll's flaked vav at the Song at the Sea; a child
  beginning with the letters and then Leviticus; a seat by the ark held as a family's property.
- **Rates and costs are first guesses**, all in the values file.
