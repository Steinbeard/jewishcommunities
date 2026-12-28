# Who counts as a playable character

**Status:** built 2026-12-28 by reading only: not linted, not played. Nothing below has been seen in game except the fault itself.

## The fault

`common/scripted_triggers/kehillah_is_playable_character_override.txt` replaces the base game's `is_playable_character` and adds a branch for our government. The branch asked only for the flag `government_is_kehillah`. On a courtier, `government_has_flag` reads his leader's government, so every courtier of a community leader counted as playable. A tester measured it on CK3 1.21: 8 of 8 adults at Worms passed, none through the base game's part, and none of the Kaiser's courtiers did. The effect seen: the "Courtiers" rule of a feast skips playable characters, so a leader's own people were never asked.

Several files had already met it one at a time and added `is_ruler = yes` beside the trigger (passes 12 and 18, the 2026-12-26 tenet fix).

## The new condition

`is_playable_character` is true when any of these is:

1. the base game's 1.21 text, word for word (our copy was still 1.20's `exists = domicile`);
2. `is_ruler = yes` and the flag `government_is_kehillah`;
3. `is_ruler = no` and the character flag `kehillah_taking_office`.

For anybody who is a ruler, the answer is the same as before the change. Only non-rulers can answer differently, so only the moments when a non-ruler is asked matter.

| Moment | Is he a ruler then? | Conclusion |
|---|---|---|
| Bookmark generation (the old crash) | Yes: title history has already run. The base game's own trigger asks `is_ruler` of every bookmark character, landless ones too | Safe. No domicile is asked for, so its absence at that instant does not matter |
| `change_government` at the start or on gaining a title | Yes, he holds the title | Unchanged. Between title and government (up to a day, `kehillah_succession.0010`) our branch is false, as it was before (live log 2026-10-12, section G) |
| Death and "Continue as" | The successor is a courtier until the title is his | Covered by the flag, see below |
| `set_player_character` fallback in `kehillah_on_death_player_continuation` | No: the player is handed to a living courtier before the death | The one place that plainly needs a non-ruler to pass. Covered by the flag |
| Stepping down, exile, dissolution | For part of one effect the old leader holds nothing | No cover: the same tick, before a camp is made. He was not a courtier then either |
| A convert's "play on as the new leader" (`kehillah_conversion.0002`) | Yes, two days after the title passed | Safe |
| A leader changing seat | Always: the new title comes before the old one goes | Safe |
| An adventurer taking a seat | Always: he keeps the camp title until a Quarter stands | Safe; passes the base game's part by his domicile, ours afterwards |
| Regency, prison, landed leader, Nasi | Yes | Unchanged |

**The flag.** When a player who leads a community dies, `kehillah_on_death_mark_successor` gives the primary heir `kehillah_taking_office` for five days, and the continuation effect gives it to the successor it picks. The script of `is_character_allowed_to_be_player` would probably let such a courtier through anyway, as somebody who could become an adventurer, but Game Over is not the place to find out. The flag means nothing once he holds a title, so it cannot change what else happens on his first day.

The override is still needed: a leader who has lost his Quarter has no domicile and passes only by our branch.

## The mod's own uses

New: `common/scripted_triggers/kehillah_member_triggers.txt`. `kehillah_community_member_trigger` is a courtier of a community's leader. `kehillah_playable_or_community_member_trigger` is exactly what `is_playable_character` used to answer (children included).

(a) meant rulers, the fix is right; (b) members have been counting, kept by the new trigger; (c) copy of base-game script.

| File | Uses | Kind | Why |
|---|---|---|---|
| `kehillah_library_effects` | 2 | a | Spiritual Fulfillment; already had `is_ruler` |
| `kehillah_minds_effects` | 1 | a | Setting a personal tenet; already had `is_ruler` |
| `kehillah_reading_stance_effects` | 1 | a | Fulfillment; already had `is_ruler` |
| `kehillah_sefer_effects` | 4 | a | Three already had `is_ruler`. The fourth, `kehillah_sefer_teach_own_tenet_effect`, calls `add_known_tenet`, which the engine refuses to courtiers with an error |
| `kehillah_open_book_generated_effects` | 4 | a | Three already had `is_ruler`; the fourth is the same tenet effect for a book written in play |
| `kehillah_study_flow_generated_values` | 1 | a | A figure in the player's own study window |
| `kehillah_reading_read_generated_events` | 16 | a | Options in events that only a player is sent |
| `kehillah_conversion_events` | 1 | a | "a playable ruler" |
| `kehillah_kaifeng_debug_events`, `kehillah_sefer_v2_debug_events` | 2 | a | Test reports |
| `kehillah_minds_triggers` (`kehillah_minds_tenet_open_trigger`) | 2 | **b** | Decides whether a book can change a member's mind. Each changed mind counts toward the book's Authoritative gate and its reception, so the fix would have moved the standing of books |
| `kehillah_sefer_triggers` (`kehillah_sefer_author_knows_tenet_trigger`) | 1 | **b** | Feeds what a scholar may argue in a book, and the computer's weights for writing |
| `kehillah_peoplehood_decisions` | 2 | **b** | Members of a community may take up the Jewish culture where they live |
| `kehillah_tenet_polish_effects`, `kehillah_tenet_polish_on_actions` | 2 | **b** | The variable it sets on members is how `kehillah_founding.0001` tells a founder's old companions from newly made courtiers; without it their culture and rite would be overwritten |
| `hunt`, `pilgrimage`, `university_visit` | 6 | c | Also ask for a title above a barony, so members never passed |
| `kehillah_vanilla_task_overrides` | 1 | c | Same |
| `kehillah_imprison_decline_override` | 3 | c | Also ask for a title |
| `kehillah_convert_to_local_culture_override` | 2 | c | Asks for a capital |
| `zz_kehillah_treasury_withdrawal_override` | 1 | c | Asks for a treasury and an independent ruler |

32 uses are (a), 7 (b), 13 (c). Four more lines are only comments.

**An indirect use.** Five of our activities (Bet Din sitting, Kallah, Mount of Olives, Synod, Sanhedrin) use the base game's `activity_guest_shared_ai_accept_modifier`, which makes a playable guest of lower rank likelier to come: +15 for a member asked by a leader of duchy rank. `kehillah_member_guest_rank_modifier` gives members the same line, so attendance stays as it was. No other base-game trigger, value or modifier built on `is_playable_character` is used by our files, except a bribe's size in `00_invite_agent_to_scheme.txt` (c). Base-game effects built on it are used in five of our files, two of them copies of base-game events (an affair, a nickname, a culture conversion, a capture in war, an illness). They follow the base game now; none touches books or study. A look at effects nested deeper than two calls was not made.

**Two places where (b) keeps something odd**, for a later decision:

- A member who takes a tenet from a book holds it as a leaning, but `kehillah_minds_tenet_open_trigger` does not look at a member's leanings. The same book can win him again, and may count each time.
- A courtier is marked as knowing the common tenets although the engine refuses to teach him. If he later leads, the mark stops him from learning them.

## What changes in the base game for a community's members

They are now ordinary courtiers, as everywhere else.

| System | Change |
|---|---|
| Feasts, weddings, hunts | Asked through "Courtiers" and "Knights". Their chance to accept a base-game feast loses the +15 for rank |
| Imprisoning | No longer put under house arrest for being "playable": dungeon, unless family or spouse of their leader. Their leader no longer hears of it by the same rule |
| Prisoners, released | Their leader can now banish a jailed member (before, he had to be a vassal). A greedy computer leader may banish a rich one, as other lords do |
| Prisoners, conversion | A captor may now demand conversion as the price of release. Before, "not your vassal" blocked it |
| Prisoners, execution | A captor of a hostile faith may execute any member without a further reason; before, not one who mattered to him |
| Prisoners held long | Computer captors' counts of years served now apply |
| Marriage | Their leader may break a member's betrothal. The alert about unmarried children treats a leader's child as a courtier |
| Schemes | They can no longer start abduction, elopement or fabricated hooks. They count as their leader's people when he is at war; AI seduction of lowborn members follows the normal limits |
| Wards and guardians | A child of the community can travel to a guardian's court and stay; before, the journey was called off. A guardian from the community goes to his ward |
| Hostages | A member can be a hostage; before, he was freed at once as "landed" |
| Court positions | Wet nurse, cave hermit, master assassin and bookmaker are open to them, each with its own conditions |
| Events | No longer offered a court physician of their own in illness events; not found as "rulers" by stress, stewardship and travel events; can be chosen as an unlanded sibling, courtier or victim (`intrigue_dread_4001`) |
| Titles | Losing a title removes a former ruler's concubines, in a community as elsewhere |
| Texts | A lowborn member is "man" or "woman", not "lord" or "lady"; petitions and local roles call him a courtier |

**No new hold for a host lord.** A lord may imprison his own vassals, courtiers and guests. A community's members are courtiers of an independent leader, before and now, so nothing here lets him arrest, marry off or recruit them.

**To watch:** a member already in a lord's prison (after a riot, a war or a journey) can now be offered release for baptism, can be executed as a hostile unbeliever, and sits in the dungeon. That is how the base game treats every Jewish courtier elsewhere, and it suits the subject, but the mod's own rules on forced baptism were written for leaders. Children sent away as wards may take their guardian's faith.

## Seen on the way, not changed

`kehillah_imprison_decline_override.txt` makes the same mistake without this trigger: its second entry asks only for the flag and `is_landed = no`. A leader who arrests his own courtier reads that the courtier "has no successor to leave the community to". Both Kehillah entries need `is_ruler = yes`. In the same way, "a fellow community" and "a leader" (+10) in the guest odds of the Bet Din sitting and the Kallah go to members too.

## Generators

`kehillah_tenet_polish_build.py` was changed and rerun; only the intended lines moved. `kehillah_synod_build.py` was changed to match the edited files; its `--check` says up to date. Nothing needs to be rerun.

## To play

1. A fresh start from the bookmark at Worms, and at one other seat: no crash on Play, no Game Over in the first month.
2. An adventurer start.
3. The leader's death and "Continue as", once with a rabbi and once with a lay leader; play on for a month. `debug.log` says which path was taken.
4. A leader who changes seat; the old seat's new leader.
5. A seat taken by an adventurer.
6. A feast at Worms: the "Courtiers" rule lists the community's people.
7. A member in prison: the leader imprisons one and opens the release window. If possible, one held by a lord.
8. A member's marriage, and breaking a betrothal.
9. `is_playable_character` by console on the leader (yes) and three courtiers (no).
10. A Kallah or a sitting: about as many guests as before.
