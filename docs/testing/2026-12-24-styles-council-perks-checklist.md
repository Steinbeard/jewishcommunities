**Status:** checklist, 2026-12-24, partly run the same evening: [the test record](2026-12-24-styles-council-perks-live-test.md) says which
points passed. What was built: [the review, section 7](../spec/2026-12-24-perks-styles-and-council-review.md#7-as-built-2026-12-24). It is all on
master.

# Styles, council tasks and perks: test checklist

**Still to do:** 1.2, 1.4, 1.6, 2.4, 2.5, 3.1 to 3.4, 4.4, 4.5, 5.2, 5.3 and 5.4 on the screen, and all of 2.6 to 2.9 (new on 2026-12-25).

Use a save you can throw away. The least certain checks come first.

## 1. Two scholarly schemes at once
1. Lead Worms under the **Scholars**. Begin a course of study, then begin to write a book. Both must run, and neither may ask to end the other.
2. Choose the **Parnasim** in a second game. Begin to write while you study: study ends, as before.
3. With any style, study and also **Sway** somebody. Both run.
4. Try to study a second book while one is under way: refused, with a readable reason.
5. The Intrigue window shows a heading **Scholarly Schemes** (called Study and Writing in the first test) with the right number of places (1, or 2 for the Scholars). Look at the heading, the
   empty slot, and the Personal schemes above it. Then open the window as a feudal ruler and as an administrative one: it must look like vanilla's.
6. Load a save made before this branch with a study course and a book under way. Both should carry on.

## 2. The styles
1. Laws tab: the three tiles, the one-line summary and the tooltip. Every link in the tooltips opens.
2. The **Parnasim** can have two personal schemes.
3. The **Merchants** with Silk and Silver: one more Profit Route.
4. The **Merchants** without Silk and Silver (switch the DLC off): the text speaks of voyages, Invest in a Voyage shows with no Funduq, a
   second voyage can be sent while the first is at sea, a third can't, and each comes home with its own accounts.
5. Run ten years and look at the communities the computer leads: a mix of styles, not nearly all Scholars. `event kehillah_leadership_debug.1`.
6. With no style chosen, click a tile. A window asks first and says the choice costs nothing. **Cancel**, Escape and a click beside the window
   change nothing. Confirm: the style is set, and no prestige is taken.
7. Click another tile at once: it can't be chosen for five years, and the tooltip says so. After five years (or `remove_variable` on the title) the
   window names 300 prestige; confirm takes 300. With less than 300 the button is grey and says why.
8. Let the leader die or step down, and play on as the successor. The style is the same, and the successor can change it at once for 300.
9. Open the question, close the realm window, and open it again: the question is gone.

## 3. The yearly Bet Din and building times
1. After a sitting the activity is closed for a year, and the closing text says "within a year".
2. **Sit every year for ten years.** Is it still worth doing, and does it get dull? Does the court's standing climb too fast?
3. Build something small and something large. Most take four to six months, the largest a year. Is it too slow at the start?
4. **Oversee Construction** and the Quarter's Carpenters now shorten the time shown. Compare the days before and after giving the task.

## 4. Council tasks
Run these in the console and read `debug.log`. Each line says what it expects.

| Event | Shows |
|---|---|
| `event kehillah_council_debug.10` | The numbers behind each task |
| `event kehillah_council_debug.11` | Goodwill lowers Danger by 5 |
| `event kehillah_council_debug.12` | Holders of retired tasks move to the new ones |
| `event kehillah_council_debug.13` | Carry Out the Rulings, Keep Our Counsel and Foreign Affairs, before and after |
| `event kehillah_council_debug.14` | The six perks, before and after |

Then look in the council window:
1. Three or four tasks for each seat, each with its icon. No Farm the Lord's Revenues and no Support Schemes.
2. Hover over every task. One effect to a line, no blank numbers, and `error.log` must not grow.
3. Foreign Affairs has one extra line for a Kehillah, and none for a feudal ruler.
4. The Danger breakdown shows "Friends the Shtadlan has won", under Patrons in the safety view.
5. The Stability breakdown shows the Rosh ha-Shmirah carrying out the rulings.

## 5. Perks
1. The Stewardship, Learning, Diplomacy and Martial trees show our names for a communal leader and vanilla's for a feudal ruler.
2. **Purveyor to Lords:** fees are half as large again on the board, and work of one star still earns no favor.
3. **A Voice in the Synagogue:** the sermon's odds list it on a line of its own, only when you preach yourself.
4. **Open Hand:** the families' share of a collection is 20 points higher.

## 6. Last
Five years at speed with the log open: no new `kehillah` errors, and no window that freezes when you hover.
