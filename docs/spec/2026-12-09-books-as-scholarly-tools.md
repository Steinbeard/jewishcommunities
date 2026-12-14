# Books as scholarly tools

**Status:** First pass implemented in source on 2026-12-09 at Daniel's request. CK3 live verification is pending. Extends the study, commentary, and review mechanics described in the [sefer redesign](2026-11-08-sefer-system-redesign.md), [commentary expansion](2026-11-18-commentary-and-landmark-expansion.md), and [reviews and cherem](2026-11-11-reviews-and-cherem.md).

## Studying with a commentary

A copy on the reader's home shelf or at the selected study library adds 6 percentage points to mastery chance. Mastery of that commentary adds 12 points even if the copy has since left the shelf. The strongest applicable tier counts once. Within each tier, the first match in catalog order supplies the named tooltip line. The existing mastery cap still applies. The first pass covers the eight explicit commentaries in the fixed catalog and their documented volumes. Translations, midrashic expositions, the Gemara links to the Mishnah, and campaign-authored commentary relations can be evaluated separately.

## Using mastery

- A judge who cites a work they have mastered adds 12 raw reliability points if they have also mastered a direct commentary. The regular Bet Din argument converts reliability to final odds with its existing divisor and cap. The citation tooltip names the commentary.
- A sermon gains 4 delivery weight and 4 base reward per cited text with an applicable mastered commentary, using the actual preacher's mastery. The citation option names the commentary. In both public citation systems, a Banned or Anathema commentary in the speaker's own rite is ineligible for the bonus.
- Each of the original fourteen she'elot has one named specialty source. The Tur supports property or business replies, Bavli Nashim supports marital replies, Bavli Moed supports Shabbat replies, and Mishneh Torah supports the charity, education, ransom, and food-law replies. The posek gains 5 additional Greatness for a sourced answer when they have personally mastered that case's work. The Dayyan's mastery can still make the normal sourced answer available.
- In a public disputation, the community champion can draw on the Guide of the Perplexed, the Kuzari, or Emunot ve-Deot. Their favorable outcome gains 12, 10, or 8 duel weight respectively, with only the strongest available argument applying. Each modifier names its source.

## Reviews with a petitioner

A living, free AI author of the reader's faith can ask the player for a haskamah when the player masters their eligible book. Granting it invokes the normal review, including the hook and later Piety stakes. The existing general review offer still covers other authors.

The yearly review pulse can bring a Dayyan's request for cherem to the leader of a player-led Kehillah. A recent book must be on that community's shelf, the Dayyan must object to its teachings, and the ruler must be eligible to review it. The ban uses the existing read or unread weight. Declining costs 10 Stability while the leader can still issue the review. The requests have a four-year cooldown and a fifteen-year suppression for the most recently requested book.

## Live checks

1. In a disposable 1178 Kehillah save with a middling mastery chance and no Bavli commentaries, open the mastery breakdown for Bavli Nezikin. Run `event kehillah_library_use_debug.1` and `event kehillah_library_use_debug.2` in turn. Expect the named 6-point and 12-point terms respectively. Check that Yerushalmi Nezikin remains unchanged. Verify that the active study scheme displays the same result.
2. Prepare a Bet Din argument citing Bavli Nezikin with Rashi mastered. Confirm the option identifies Rashi and its odds match the reliability adjustment. Try a Torah sermon with Rashi's Torah commentary mastered. Select a Dayyan to preach and confirm it reads the Dayyan's mastery.
3. Answer a civil she'elah from the sources with the Tur mastered. Check the named source and the increase from 20 to 25 Greatness. Repeat on a case outside the Tur's assigned scope. Trigger a public disputation with a champion who has mastered two relevant books and check that only the stronger argument appears.
4. Master another living scholar's recent work, then accept the named request and check the review, hook and subsequent standing stakes. In a Kehillah with a Dayyan, a recent shelved work strongly opposed by the Dayyan can produce a cherem petition during the yearly review roll. Verify both outcomes, the cooldown, and the handling of a review already issued before the petition is answered.

Higher mastery tiers, curriculum and student recruitment, rarity and set rewards, ordinary writing legacy, and reviewer reputation remain proposed. This first pass creates incentives with the library and events already in play.
