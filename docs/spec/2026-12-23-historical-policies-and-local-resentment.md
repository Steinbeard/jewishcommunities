**Status:** built 2026-12-23 at Daniel's request ("Start on both"); xTiger reports nothing new on the
touched files; **not live-tested, no soak yet**. Adds to the [settlement law](2026-10-28-jewish-settlement-law.md)
(game-start rungs), the [V17/V31 policy review](v31-host-teachings-stances-and-factions.md) (a new
restrictive pressure) and the [V41 danger of violence](v41-danger-incidents-and-the-pogrom-unfolding.md)
(new terms). Nothing in those documents is superseded except where named below.

# Historical settlement policies, and local resentment

## Why

Daniel, 2026-12-18: the Almoravids starting at Tolerated was surprising, so seed historical
policies. And crises, once too common, now seem too rare; the fix should not be a higher chance
everywhere but "things happen dynamically in the world that increase risk".

What the code showed:
- Every eligible realm started at the law's default, Tolerated. Nothing read the ruler or the date.
- The danger of violence is mostly the community's own state. A community with all three pillars
  near 600 scores about 6 before its lord, which is near the 1% a year floor.
- The faith's "recent incidents" pressure is fed almost only by incidents and court preaching, and
  decays by a fifth a year, so a quiet region stays quiet.
- War and plague count only while they last. `kehillah_safety_local_hostility`, a danger row meant
  for local agitation, is set only by the Granada story.

## 1. Historical policies at game start

`kehillah_seed_historical_settlement_policies_effect` (`common/scripted_effects/kehillah_historical_policy_effects.txt`)
runs in `kehillah_on_game_start` after the laws are normalized and before the start-up charters are
predicted, so the first charters already follow the seeded policy. It uses
`kehillah_set_settlement_law_effect` (no notices, no cooldown, no piety), and only for a ruler who
can hold the law. A Favored seed also takes the "beyond the teaching" modifier.

| Start | Realm | Rung | Grounds |
|---|---|---|---|
| 867 | The Abbasid caliph (`e_arabia`) | Restricted | al-Mutawakkil's dhimmi decrees, 850-54 |
| 1178 | Every independent Masmudi (Almohad) ruler | Banned (decreed) | conversion, exile or death from the 1140s |
| 1178 | `k_england` | Favored | Henry II's protection; Jewries spreading to new towns |
| 1178 | `k_castille` | Favored | Alfonso VIII's Jewish almojarifes |
| 1178 | `e_hre` | Favored | Barbarossa's Worms privilege, 1157 |

Left at Tolerated on purpose:
- **Granada 1066** is already Favored by `kehillah_nagid.0090`.
- **The 1066 Almoravids:** a Cold ruler already bends every charter term one rung worse, and
  Restricted on top of that would give Fez a Banned-grade charter from day one. They harden in play
  instead (section 2).
- **Byzantium 867:** Basil I's forced baptisms come in 873-74.
- **France 1178:** Philip II's expulsion is 1182, after the start.

The list is from general knowledge and is meant to be checked against sources before release.
Debug: `kehillah_resent_debug.3` seeds again and logs every realm not at Tolerated.

## 2. Reform movements in the policy review

`kehillah_policy_pressure_reform_value` (`kehillah_expulsion_values.txt`): +3 for the Almoravid
reform modifier and +2 for the generic reformist one. It is part of the restrictive pressure and
counts as one of the distinct pressures for a ban.

Before this, Abu Bakr's zeal (+1) and Cold outlook (+1) were cancelled by his justice (-2), and the
review needs a net 4, so the Almoravids never hardened. With +3 his net is 3: one more push (a
zealous chaplain, a grievance, a worse outlook from court preaching) lowers him to Restricted. That
is deliberate: the reform movement makes it likely, not certain. A review that lowers the policy for
this reason records it as "zeal"; no new reason text was added.

## 3. Local resentment

`kehillah_resentment_quarterly_effect` (`kehillah_resentment_effects.txt`) runs in the quarterly
pulse just before the incident director. Each cause is its own variable on the community title and
its own row in the danger tooltip, so the player sees why the town has turned:

| Cause | Starts when | Adds | Again after | Toast |
|---|---|---|---|---|
| Talk of poisoned wells | an epidemic is in the county | 15 | 5 years | yes |
| Bitterness after the fighting | the community's province is occupied or raided | 12 | 3 years | yes |
| What the holy war's preachers left | the county's faith has a great holy war | 10 | 10 years | yes |
| Envy of the Jews' favour at court | the realm is Favored, or a Jew sits on the lord's council | +1 a quarter, to 10 | while it lasts | no |

Every cause fades by x0.92 a quarter (about a quarter of its strength gone a year; spent after five
or six), and one cause never holds more than 25. Plague and war keep their existing "hard times" rows
while they last; resentment is what they leave behind. Danger is added point for point, so a plague
adds about 1.5 percentage points to each quarter's incident chance, falling over the following years.

The causes are also part of the safety dashboard's popular-pressure row.

Not built, on purpose: **violence in a nearby community**. A pogrom already gives its neighbours the
"Year of the Decrees" lull (danger -15) by design; spreading resentment would contradict it. Revisit
only with that lull.

Debug: `kehillah_resent_debug.1` logs each cause, the danger, the chance and the host's rung; `.2`
runs one quarter of resentment now.

## Next (not built)

**Preaching movements:** a real preacher, a selected character, who travels between towns. Each stay
raises a new resentment cause. Their success may win over a ruler (outlook) or harden the faith's
teaching, and the community can have them condemned, answer them, or keep them out. Build after the
soak below shows the new crisis rate.

## Checks owed

1. A fresh 1178 start: `kehillah_resent_debug.3` lists the Masmudi rulers as Banned, and England,
   Castile and the Empire as Favored; their communities' first charters match.
2. A fresh 1066 start: the Almoravids are Tolerated; Fez's letter is the Cold one.
3. `.2` in a county with an epidemic: the plague row appears in the danger tooltip, and the toast
   names the county.
4. A 20-30 year soak against the same seed without this change: incidents per community, and
   whether they now cluster after plagues, wars and crusades.
