**Status:** checklist, 2026-12-22. Nothing here has been run in the game. What was built:
[implementation note](../implementation/2026-12-22-sermon-delivery.md).

# Sermons in two events: test checklist

Use a save you can throw away, as a Kehillah leader. The least certain checks come first.

1. **Who preaches.** Take Deliver a Sermon. If you and your Dayyan may both preach, "Who Will Preach?" opens with both
   portraits, and each option shows Diplomacy and levels of study. Choose the Dayyan, and the subject event must show the
   Dayyan. If only one of you may preach, the subject opens at once.
2. **The chances.** Run `event kehillah_sermon_debug.3`. In `debug.log`, each "SERMON 3" line must match the figures it expects.
3. **Starting learning.** Run `event kehillah_sermon_debug.1` on a few leaders and note the levels. This decides the tuning.
4. **The subject tooltips.** Hover over each option. Three outcomes, with chances that add up to 100, the groups of readings, the
   traits and the rewards. No blank names. `error.log` must not grow while hovering.
5. **The result.** The books quoted stand under the text, each with the library's card and your depth on hover, and the title
   matches the outcome. Before the subject is chosen, each subject has its own line, and no option shows a stress icon
   (comfort in a time of trouble may show stress lost).
6. **They are moved.** Start with `event kehillah_sermon_debug.2`, and with the subject event open run
   `event kehillah_sermon_debug.4`. Then choose:
   - Comfort: two courtiers who quarreled; in a time of trouble, a widow
   - Tzedakah: a courtier with a pledge
   - The peace of the city: the lord's steward
   - The portion, or hidden things: the plain result, one button
7. **It falls flat.** The same, with `event kehillah_sermon_debug.5`: 15 stress to whoever preached, and no Piety.
8. **The lord's respect** lasts 5 years, or 10 when they are moved. It used to say 126.
9. **A Karaite leader.** No Derash in the tooltips, and no Sages in the text.
10. **A maggid.** Preach as a Maggid offers a guest sermon and an appeal, with one button after.
11. **The AI.** Run a year. No sermon error in `error.log`.
