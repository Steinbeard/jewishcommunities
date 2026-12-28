# A granted county that cost the community, and a schism that did not happen

**Status:** built 2026-12-28 on a branch, by reading only. Nothing here has been run: no game, no xTiger, no unit tests. Reported by the live test of `25be72e7` (starts .33, .40, .41, .50, .70, .25).

## 1. Orleans: the leader got the county and lost the community

**Cause.** `d_kehillah_orleans` still had `require_landless = yes`. With it the game destroys the title as soon as its holder gains land (seen live on Worms, 2026-10-19). It was taken off the community titles that day; Auxerre, Orleans and Rouen still carried it. Worms and Tudela don't have it. The king of France, his government and the order of the steps have nothing to do with it: he holds Orleans himself, as the emperor holds Worms.

The log agrees. When the government is looked at, the leader's first title is no longer a community, so neither "accepted" nor "REFUSED" is written.

**Changed**
- The line is gone from all three titles. It is read from the files, so old saves should have the change too.
- `kehillah_grant_community_county_effect` now asks whether he still holds the community. If not, the county and the community go back in one change, `kehillah_succession.0010` builds his Quarter the next day, and the player reads "The Grant Is Undone".
- `kehillah_liege_can_grant_county_trigger` read the lord through `root`. In `kehillah_synod.0006` root is the lord, so a **player** lord was never asked for land. It now reads the leader's own lord.

**Unproven**
- The undoing has never run, and with the three titles mended it should not run for them.
- **Communities founded in play.** They are made with `create_adventurer_title`. In 1.21 the game has a title type for adventurers with `require_landless = yes` (`common/title_types/00_title_types.txt`, not there in 1.20). If founded communities get that type, a grant destroys them and the undoing catches it. A rising that wins land, a claim or an inheritance has no such guard. No trigger can read the property, so this needs a test.

**Later the same day:** communities founded in play no longer get an adventurer's title, so a grant should not destroy them ([record](2026-12-28-founded-community-title-type.md)). Those in older saves are still refused the petition.

## 2. "A Faith of Our Own" and "A Rite Torn Away"

**Cause.** A rite becomes a faith at distance 100 from the main rite. Our effects change the rites one after another, so those not yet changed stand further off for a moment. Sepharad stands at 65 from Ashkenaz.

| Moment | What changes | Distance on the way |
|---|---|---|
| The Sanhedrin has lapsed, and the High Priest takes the headship the next day | No head (10) to a spiritual head (30): the game adds the two, 40 | 65 + 40 = 105. Worked out from the doctrine files; the test's own log is gone |
| The High Priest is seated under a Nasi | Only the restorer's rite takes the authority of Kohanim. Finished, it adds nothing (50 - 50) | **Not proven.** If the game drops the old doctrine before it adds the new one, 65 + 50 = 115 for a moment. Ashkenaz passed on 2026-12-25, when it stood nearer to the main rite |

The rule "one doctrine at a time" (2026-12-24) counted 20 for a doctrine. It missed the 40.

**Changed**
- Between `kehillah_rites_remember_effect` and `kehillah_rites_keep_together_effect` the game may not split rites at all: `disable_rite_divergence` and `enable_rite_divergence`, new in 1.21, which the base game uses while it sets up a new game. The same for other Jewish faiths (`kehillah_faith_rites_remember_effect`, `kehillah_faith_rites_bring_back_effect`). Rulings and their undoing go through the same pair. No split, so no message and no empty faith.
- **Every remember needs its keep together in the same effect.** Otherwise no rite in the world could split any more.
- A second line, because the game's own description says a rite "may still diverge later when the manager updates". For two days after our change:
  - the base game's message is not sent for a rite torn from that faith. This needs a copy of `events/religion_events/faith_creation_events.txt` with one condition added to `faith_creation.1002`. It is in `vanilla-overrides.md`;
  - `kehillah_rite_kinship.0001` brings the rite back the next day. In this case an empty faith would still be left.

**Unproven**
- That the two effects do what the game says of them outside the start of a game.
- A rite that a player reforms past 100 in the game's own window within those two days also returns, without a message, if it keeps the Oral Torah.
- Empty faiths already in a save stay there.
- xTiger is made for 1.20 and may not know the two effects.

## 3. The Land of Israel: nobody can petition

`Petition for Land` needs the lord above all others in that place (the community's suzerain) to hold the county himself, and not as his capital. From the game's title history:

| Community | County | Held by, 1066 | Held by, 1178 |
|---|---|---|---|
| Tyre | Acre | Badr, whose only county it is | Joscelin, whose only county it is |
| Jerusalem | Jerusalem | Abu Mansur al-Nizar, emir of Palestine, whose only county it is | (no community) |
| Ramla (Karaite) | Jaffa | Abdul-Haq, whose only county it is | (no community) |
| Ascalon (Karaite) | Ghazza | (no community) | Sibylla, who also holds Jaffa |

In 1066 all are under al-Mustansir of Egypt, who holds none of the eight counties of the Land. In 1178 the king of Jerusalem holds only Jerusalem.

**For Daniel to decide; the rule is unchanged.** Asking the man who holds the county is the smallest change in script, but in 1066 each of them would give away his only county. Asking the suzerain to grant a county that a vassal holds, at much worse odds and with the vassal's anger, fits the map better.

Debug start .40 now writes in the log which communities in the Land may petition, or that none may.

## 4. Small

- **.70 and .71:** the challenger is strong before the dispute opens, so the opening event tells of a strong claim.
- **`KEHILLAH_MESSIAH: ENDED`** names only the ending. Man, region and supporters are in the scopes under it. The old line could not print them and wrote an error for each.
- **.90** (new) writes each Rabbinic rite's distance from the main one.

## Test

Watch `debug.log` and `error.log`. Fire the events in the console, then unpause for three days.

1. **Orleans, 1066:** `event kehillah_endgame_debug.41`. Expect "county granted", "to landed government, accepted", "Quarter kept through the grant", and the next day "on the landed government" and "has a domicile". The same at Rouen and Auxerre if their lord holds the county.
2. **A founded community:** found one in a county its suzerain holds himself, then .41. Either the lines of step 1, or "the community was LOST in the grant, the grant is undone" and "the community is his again", with the community, the Quarter and no county three days later. Anything else, above all a Game Over, is a fault.
3. **The petition to a player lord:** play the king of France and fire `kehillah_synod.0006` with the leader of Orleans saved as `scope:kehillah_land_petitioner` (a script in the `run` folder). The event must open.
4. **The High Priest under a Nasi:** `event kehillah_endgame_debug.12` at Mainz, a few days, then play Mahdia: `.90`, `.33`, three days, `.90`. No "A Faith of Our Own"; no "KEHILLAH_RITES: a rite is brought back"; the distances before and after are the same or nearly so.
5. **The Sanhedrin lapses:** go on from step 4 and take the seat's county for a ruler who is not Rabbinic, or fire `.50` as the tester did. "KEHILLAH_SANHEDRIN: lapsed", the next day "the High Priest heads his faith". No "A Rite Torn Away", and no second Rabbinic faith in the list of faiths.
6. **If these lines come, the first line did not hold:** "a rite was torn off by our own change, it returns tomorrow", "a torn rite is brought back a day later", "WARNING a rite still stands 100 or more from the main rite".
7. **error.log:** nothing about rite divergence being disabled "at this point". That would mean a remember without its keep together.
8. **Rites can still split:** in a long observer run, some other religion's rite still becomes a faith.
9. **.40** at Tyre: "NO community in the Land may petition".
10. **.70** at Baghdad: the opening event says the claim is a strong one.
11. **.25** where a movement runs: "KEHILLAH_MESSIAH: ENDED renounced", with no new error.
