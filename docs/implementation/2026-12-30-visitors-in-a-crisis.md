**Status:** BUILT 2026-12-30 at Daniel's request. xTiger reports nothing in these files; the tests pass; not played. Needs a restart, and a crisis that began after it.
It extends [the quarter as a place](2026-12-27-the-quarter-as-a-place.md) and [nearby communities in a crisis](2026-11-11-crisis-neighbours.md).

# Visitors in a crisis

A Jewish adventurer or merchant who visits a community in danger can now help it, once while the town is being stirred up and once while armed men come.

## Who takes part

The crisis window's group is now "Nearby communities and travelers". It also holds Jewish adventurers and merchants within the same distance as the communities (`squared_distance_medium`), and those whose home this community is, wherever they are. All of them are looked for when the crisis is synced; players also each month (`kehillah_visit_crisis_refresh_travellers_effect`). Computer travellers are only listed: they do not visit or help.

## What he can do

"Tell me how I can help you" stands in the street in place of the market, which is shut. If he brings letters or goods, the market is offered as well and prayer is not, so there are never more than four choices.

| Stage | Adventurer | Merchant |
|---|---|---|
| Unrest | Stand watch (Martial, 12 or 6 against); answer the agitator (Learning or Diplomacy, 20 or 12 against) | Money for the gate (12, no roll); talk to the town's merchants (Diplomacy, 12 or 6 against) |
| Armed men | Hold the gate (Martial, 20, or a wound); take families out (Intrigue, 12 or 6 against) | Food and guards (12, no roll); silver to the host (Diplomacy, 20 or 6 against; paid either way) |

The numbers are points in the crisis's own race to 100, the same as a leader's actions. Costs: `kehillah_visit_crisis_gift_value` (at least 40 gold) and `kehillah_visit_crisis_stores_value` (at least 75).

## What he gets

- **At once:** 10 opinion from the leader and a little prestige, if it goes well.
- **When the danger passes or the quarter holds:** a message, the leader's gratitude (20), prestige and piety. The community remembers him for good (`kehillah_visit_saved_by`): its leader greets him as the one who helped, and he has 10 more support if he seeks to lead it.
- **When the quarter is struck:** a message, the leader's gratitude and a little piety.

Only a visitor whose help went well is thanked.

## Text that follows the crisis

- **The street** opens by cause (ten, and a general one), by armed men on the way or at the gates, and then with what came of his help (fourteen).
- **The house and the synagogue** have lines for each stage.
- **The help pages** change with who he is, how near the crisis is to either end, and who is preaching.

## Alerts

`common/important_actions/kehillah_visit_crisis_actions.txt`: while he can still help a community near him, or his home. On the way a click moves the map there; in the town it opens the visit.

## Left out

Joining the war against the host with his own troops; helping after an attack; trials of the Talmud and decrees; computer visitors.

## To look at in the game

Use a save you can throw away, as a Jewish adventurer near a community.

1. `event kehillah_visit_debug.43` starts trouble in a community near you. After a few days, is there an alert, and are you in the crisis window's group?
2. `event kehillah_visit_debug.45` opens the visit there. Does the leader name the cause? Is the market gone, and "Tell me how I can help you" there?
3. Help. Does the tooltip show the chances and the push, and does the street then tell what happened? Is the choice greyed out afterwards?
4. `event kehillah_visit_debug.44`, a few days, then `.45`: the texts and choices for armed men.
5. `event kehillah_visit_debug.46`, a few days: the message of thanks. Visit again: does the leader remember it?
6. The same as a merchant.
7. Can you really enter the town by Visit Local Settlement while the host stands outside it?
8. `error.log` has no new lines naming `kehillah_visit_crisis` or `kehillah_crisis_travellers`.
