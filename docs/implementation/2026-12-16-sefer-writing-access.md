# Sefer writing for Jewish readers

**Status:** Source built 2026-12-16. Live verification pending. Extends [Writing Sparks v2](../spec/2026-11-24-writing-sparks-v2.md) by widening who can study and write.

Jewish characters can earn Sparks and use Write a Sefer if they can read from a library containing books, have mastered a work, or already hold a Spark. Kehillah leaders and Jewish landed rulers retain their existing eligibility. Library access uses the same rules as Learn Torah, including access where the reader stands or keeps their domicile, and in counties they directly hold. The selected Book Study button uses the selected library's own access check for every reader. Merchants can open Learn Torah even when they are away from a library to see its requirements.

A Spark still determines the writing project. Moving away from books after earning one does not prevent the character from starting or finishing it. Existing Spark tiers, upgrades, and writing costs apply. The author's completed work uses the existing library placement and Ledger rules. Personal rewards go to the author and communal Greatness goes to Kehillah leaders only.

For a live check, run `event kehillah_sefer_access_debug.1` as a Jewish adventurer, merchant, and landed ruler. Verify the library, Spark and eligibility lines in each case. Study a book from an accessible library, earn a Spark and start writing through the decision or Spark card. Repeat away from the library with the Spark in hand. Verify a successful Great Work, author credit and library placement, including a save and reload. Check an unrelated character with neither books nor a Spark and compare the game log with the boot baseline.

The Terra tester found no CK3 scripting tools in the session, so the live probe remains unrun. The book-visit suite passed. The writing suite's Ledger byline assertion also fails on the unchanged master sources, which use the newer author display.
