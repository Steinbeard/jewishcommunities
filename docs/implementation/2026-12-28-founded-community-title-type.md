**Status: BUILT, 2026-12-28. Its core was tried by hand in the game once and worked; this build of it is linted (xTiger, nothing new) and NOT PLAYED.** A community founded in play gets a title that is not an adventurer's, so that its leader can hold land like the leader of a community of the map. Follows [the land grant fixes](2026-12-28-land-grant-and-schism-fixes.md), section 1.

# The title of a community founded in play

## Cause

Foundings used `create_adventurer_title`. It gives the base game's `title_type_landless_adventurer`, which has `require_landless = yes` and `destroy_if_invalid_heir = yes`. When the leader gained a county, the game destroyed the community; a player got Game Over. The communities of the map are ordinary titles with neither rule.

## What failed first

The first attempt (branch `worktree-agent-a7fda332528897002`, never merged) made an adventurer title for the government and the Quarter, then the community's own title with `create_dynamic_title` and a title type of ours, then destroyed the adventurer title. **Played, and it fails:** the Quarter is there after each step until the adventurer title is destroyed, and gone right after, in any order and even days later. The Quarter belongs to the title it was made with. The title type of that attempt is not in the mod.

## What is built

`kehillah_create_settled_community_title_effect` (`common/scripted_effects/kehillah_community_title_effects.txt`), for every founding of a settled community:

1. `create_domicile_title`: title, Kehillah government and Quarter in one step. No adventurer title, nothing destroyed.
2. At once, before anything else: registered in `kehillah_registered_communities`, and marked `kehillah_settled_title_type`.
3. Its county, and the rules and colour of the map's community titles, set by effect.
4. It becomes his first title, the Quarter moves to the county if it stands elsewhere, and the appointment law is set if missing.

**The order matters.** `is_kehillah_title_trigger` is false for a title that isn't registered. The tester granted a county before registering, and `kehillah_reconcile_landed_government_effect` did nothing: Quarter and government were lost. The callers no longer register the title themselves.

| Founding | Goes through |
|---|---|
| Found a Jewish Community; exiles who settle | `kehillah_found_community_effect` |
| Fallen rulers and the towns they lost (two places in `kehillah_revolt_effects.txt`) | `kehillah_found_community_effect` |
| A player who takes the invitation to London | `kehillah_found_community_effect` |
| Send Out Settlers, player and computer | `kehillah_found_with_founder_effect` |
| Invitations and their settlers; wanderers | `kehillah_found_with_founder_effect` |
| London, York, Lincoln and Norwich, by the computer | the effect itself, `kehillah_norman_conquest_effects.txt` |

The academies found no community of their own: they sit on existing ones. Arms, pillars, library, charter and the marks `kehillah_founded_in_play` and `kehillah_naturally_founded` are as before.

**Left on `create_adventurer_title`:** the camps of those who take to the road, the Messiah's camp, and the scaffolds that give a new leader a Quarter (`kehillah_succession.0010`, `kehillah_synod.0003`, a claimed seat). See the risk below.

**Petition for Land** is open to titles with `kehillah_settled_title_type`. Communities founded in older saves keep the adventurer's title and stay refused; the reason is shown only to them.

**News of a founding.** `kehillah_notify_founding_players_effect` asked for the new community's county inside a loop, and logged an error for a leader without a Quarter. It now looks the place and realm up once, and skips what is missing.

## Which title type it is

`create_domicile_title` takes no title type, no base game file uses it, and the effect list doesn't say which it gives. **Not settled by reading.** What is known:

- It isn't one with `require_landless` in force: the tester's founder held a county for five weeks and kept the community.
- The key tells the type, as `common/title_types/_title_types.info` explains. `x_d_misc_<n>` is the default type (the High Priest's title, made without a type, has such a key), which has no destroy rules. `x_d_laamp_<n>` would be the adventurer's. The debug reports print the key.
- To not depend on it, `destroy_if_invalid_heir` and `destroy_on_succession` are turned off by effect. The base game only ever turns the first one on; that `no` is obeyed is not proven.
- `require_landless`, `ruler_uses_title_name` and `de_jure_drift_disabled` have no effect to set them.

## Tried, and not

Tried once, by hand, Worms 1066, a computer's man: title landless, Quarter at once, county granted, and after five weeks still Quarter, landed Kehillah government, community and county.

**Untested:**
- this build as a whole, and every founding path in it
- a player as founder. His camp's title is destroyed after the community is made; the Quarter should belong to the new title and stay
- founding by hand, with the decision's tooltip and window
- saving and loading
- **the leader's death.** If the Quarter doesn't pass with the title, `kehillah_succession.0010` builds one with an adventurer title and destroys it. On communities of the map that works; the finding above says it may not here
- settlers, and the English communities
- name, article, arms and colour; whether the leader is styled as before (the map's titles have `ruler_uses_title_name = no`)
- an older save with a founded community

## Test

All lines are in `debug.log` with `KEHILLAH_FOUNDED`. No line may say FAIL. Watch `error.log` too. `.45` to `.47` speak of the community founded last by `.44` or `.48`, whoever is played.

**A. The computer's man**, Worms 1066
1. `event kehillah_endgame_debug.44`: founds, and reports. Note the title's key. Expected: landless, a county, a Quarter, "on the Kehillah government", the appointment law, "he holds no land".
2. Unpause three days, then `.45`: the same.
3. `.46`: grants the county; reports at once and after 1, 2 and 35 days. From the second day: "on the landed Kehillah government", "he holds land", all else the same. "No charter with a lord yet": wait and fire again. "His lord cannot give this county": `.44` again.
4. Save, load, `.45`: the same.

**B. The leader's death.** `.44`, three days, `.47`: he dies; reports after 1, 3 and 35 days. The heir has the community, a Quarter from the third day at the latest, and the Kehillah government. Once more after `.46`, with a landed leader.

**C. The player.** `.43`, three days, then `.48`: your camp moves and the community is founded the next day. Then `.45`, `.46`, and two months without Game Over.

**D. By hand.** Found a Jewish Community: hover it and open its window first, `error.log` must not grow. Name, arms, Quarter, laws and heir look like those of Worms. Then Send Out Settlers, and the English communities.

**E. An older save** with a founded community: Petition for Land is refused with its reason.

## What still differs from a community of the map

- **Key.** A number. The few places that name a community by key (its history, the Worms, Speyer and Mainz bond) can't mean a founded one.
- **Name and arms.** Written and drawn at founding; no adjective of its own.
- **History.** It begins with the founder.
- **Start.** Pillars at the baseline, an empty docket, a small library, the Quarter's first buildings only.
