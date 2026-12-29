# A ruler and his Jews: the tallage and the pressures

**Status:** items 1 and 2 are built (the price of expulsion shown first, `fd95167e`; decree fines paid to the ruler, `1e040fe0`). **The tallage (section 3) is dropped** (Daniel, 2026-12-28: "I don't think we need to build that new tallage system now. The ruler already gets tribute through his charters"). **The pressure events (section 4) are built, not linted and not played** ([how they work](../implementation/2026-12-28-ruler-pressure-events.md)). Builds on [realm-wide crises](2026-12-28-realm-wide-crises.md).

## The aim

Daniel: "I want most players to want to keep their Jews but to understand pressures to get rid of them", "or pressure to oppress them without expelling."

So a player ruler should feel three things:

1. His Jews are worth keeping: they pay, lend and serve, and he can see how much.
2. Squeezing them pays at once and costs later.
3. People around him press him to squeeze or to expel, and refusing them has a price.

## 3. The tallage

A player ruler may levy a tallage on one community: gold now, taken from its chest.

- **Where:** a character interaction on the community's leader, for an independent ruler whose realm holds the community. It replaces, for a player, the automatic "Lord's Demands" that computer rulers make.
- **Sizes:** light, heavy, ruinous. A share of the community's chest, with a floor of some months of its income.
- **What he gets:** the gold, at once.
- **What it costs:** the community's Affluence and Stability, by size; its tribute falls for some years, because a poorer community pays less; its leader and other Jewish leaders think worse of him; a ruinous tallage may make families leave.
- **Limits:** once in some years for each community. The teaching and the charter do not forbid it, but a protective ruler who levies heavily is seen to break his word (the existing ruler's-deeds record).
- **The community's side:** its leader gets an event and may pay, plead for a lighter sum through the Shtadlan, or refuse and take a worse charter term. This reuses the existing demands event where it can.
- **Shown before he acts:** the gold, and each cost, as tooltip lines.

Computer rulers keep the existing automatic demands.

## 4. Pressure on a player ruler

Events to a player ruler who hosts Jewish communities, each from a real character at his court or in his realm, each with a price either way. At most one in some years. How often depends on the people around him (a zealous chaplain, indebted vassals, a war going badly), not on his own outlook.

| Who presses | What he asks | Yield | Refuse |
|---|---|---|---|
| His court chaplain, zealous or under a strict teaching | Enforce the mark or the servants' decree | Piety and the chaplain's goodwill; the decree is proclaimed and its crisis opens | Piety lost; the chaplain and zealous vassals think worse of him |
| A vassal in debt to a Jewish lender | Cancel the debts owed to Jews in the realm | The vassal's goodwill; lenders ruined, Affluence falls, no loans for some years | The vassal thinks worse of him |
| His powerful vassals, when he needs money or is losing a war | A grant of gold in return for expelling the Jews of the realm (England, 1290) | The gold, and the expulsion with all it costs | Their goodwill |
| A preacher before a crusade | Let him preach in the towns | Piety; Danger rises in his communities | Piety lost |

- Each event has at most four options, one of which is always a middle way where history gives one (a fine in place of a decree, a delay, a smaller gift from the Jews in place of expulsion).
- The asking character is a real, selected character in the portrait. If none fits, the event does not fire.
- What each option does is shown through tooltips, not prose.
- A Kehillah player in his realm hears of what he chose through the existing news.

## Smallest playable version

The first two pressure events (the chaplain, the indebted vassal), if Daniel wants them. No tallage.

## Not in this spec

Pawning the Jews' revenue to a lord, an exchequer of the Jews, buying up vassals' debts, seizing a synagogue: later.
