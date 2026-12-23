# Everyday events: conflicts with other systems, fixed

**Status: BUILT 2026-12-23 at Daniel's request, xTiger-clean, NOT live-tested.** Amends the event texts and
effects in [Days of the Community](../spec/2026-12-18-days-of-the-community.md) and its two addenda. The
draw and the spacing rules are unchanged.

An audit of the 33 events found nine that contradict another system, and a crisis check that missed most
crises. The check and seven of the nine are fixed here.

## What changed

| Event | Before | Now |
|---|---|---|
| All | Held back only during an attack | Also held back during a trial, a decree, an expulsion, and a crisis about to open. Recovery after an attack still lets them through. |
| .0119, the wall pledge | Lost if the leader was travelling or in a crisis when it fell due | Always paid while he leads a community |
| .0002 Stranger | He could settle under a settlement ban | That option is hidden under a ban |
| .0021 A Full Chest | "Halve the due" cost 40 gold and left the dues alone | Lowers the real communal assessment one step, with its two-year cooldown. No event if it is already Light or on cooldown. The flat cost and the Prosperity gain are gone. |
| .0022 End of the Sabbath | The convert of .0024 could be the man keeping his father's custom | He is excluded, here and as the newcomer of Bet Din case 76 |
| .0024 Convert | The overlord never recorded the crime | If word gets out, he does, with grounds for arrest. Hidden under a settlement ban. |
| .0025 Nurse | Ignored the servants' decree | Does not come while that decree is in force or suspended |
| .0026 Sparks | "We have never kept a watch", even with a night watch or a wall | Its own text and option for a quarter with a gate watch |
| .0027 Book on Loan | The book never left | It leaves the library, and comes home Sound or Fragile. The borrowers gain a copy. |

## Assumptions

- **Conversion:** the crime is recorded only on the "word gets out" result, and only if the overlord shares
  the convert's old religion. If the county lord is also the overlord, he gets the crime's opinion loss
  instead of the event's own, not both.
- **Loan:** the book is a Sound one the borrowers lack, never the Tanakh or the book the leader is reading.
  The loan is stored on the title, so if the leader dies the next quarterly pulse after 210 days returns it.

## Known limits

- A spoiled book shows as Fragile at once, but its "years left" can read too high until the next yearly
  library pass. Lifespans are stored per work, and the event cannot name the work's variable.
- If the yearly pass falls while a book is away, it comes home with a full lifespan.

## Left for later

A Due at the Gate (.0004) and The Count of the Households (.0017) wait for
[What the lord asks](../spec/2026-12-23-what-the-lord-asks.md), which would replace them. The Physician Is
Sent For (.0030) could become a contract there.

## Checks in the game

1. **A Book on Loan:** lend it. The book is gone from the library and the option names it. After about half a
   year (or `event kehillah_days.0127`) it is back, and a message names it.
2. **A Full Chest:** lower the due. The communal share drops one step in the household economy.
3. **Sparks in the Lane:** with the night watch running, the text speaks of the men at the gates.
4. **A Stranger Asks to Join Us:** if word gets out, the overlord holds a crime and may imprison the leader.
5. During a trial or a decree, no everyday event arrives.
