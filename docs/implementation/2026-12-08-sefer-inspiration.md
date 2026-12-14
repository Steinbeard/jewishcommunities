# Sefer Inspiration

**Status: SOURCE BUILT 2026-12-08. Live checks unrun.** Adds patron-funded composition alongside [writing sparks](../spec/2026-11-24-writing-sparks-v2.md).

Jewish AI guests and courtiers can propose a sefer in a Kehillah or at a Jewish landed court. The yearly check chooses at most one candidate, and an arrival from the pool or into employment can also roll. Learning, Rabbi, Religious Scholar and Poet raise the odds. A court with a Sefer Inspiration already present skips generation. A candidate has a six-month check cooldown so one arrival does not roll twice. The project is stored on the author and travels with them. There is no background study or mastery grant.

The project forms come from the writing spark generator. Languages, rites, dates, and prior deeds help determine the proposal. Chronicle is available to a learned author writing in the vernacular. The ordinary proposal can represent established expertise without any individual books mastered. The historical landmark selector still checks the existing qualifications for writing the named work.

With Royal Court enabled, a player uses the normal Inspired tooltip and Fund Inspiration interaction. Funding uses the vanilla book price and progress curve. During sponsorship the base game's general challenges can alter the quality, alongside a manuscript review affecting both workmanship and content. The completion uses the native Learning book calculation, with one artifact for the patron. It checks for famed or illustrious rarity and at least 80 content quality before using the shared ledger. A Great Work may fill a qualifying unwritten landmark, or take an original work slot. The patron's open library takes priority for the work's first library copy, with the normal library selection as fallback. The scholar remains the author. If the ledger has no eligible landmark or free slot, the result is still an artifact.

## Live checklist

1. Start Worms in 1066 with Royal Court. Fire `event kehillah_sefer_inspiration_debug.1` and inspect the highest-Learning eligible courtier's Inspired tooltip, including project title and competence. Fund through the vanilla interaction and verify the gold charge and progress.
2. Let a commission advance normally across a save and reload. Check the ordinary native quality events and the manuscript review. Test an ordinary finish with `event kehillah_sefer_inspiration_debug.2` if desired. Verify the artifact belongs to the patron, with the courtier as author.
3. Start another commission, then use `event kehillah_sefer_inspiration_debug.3`. Verify one quality book artifact, one matching work identity in the ledger, and a copy in the sponsor's library. Repeat once with a qualifying historical author and once without a free authored slot. Inspect any linked manuscript and ledger title after reload.
4. Verify an author who dies, leaves, converts or becomes a ruler during production does not produce a second or orphaned artifact. Check the other vanilla inspiration tooltip paths and confirm the self-directed writing decision continues to work.

Luna found no xTiger MCP tools available, and CIM denied CK3 process inspection. No CK3 process was launched or controlled.

The 11 writing-flow and five library checks pass. The generator reproduces all 20 existing forms, and the source audit verifies 15 reused vanilla quality hooks and one artifact creation on completion. xTiger reports no fatal or error in the inspiration, authorship, or writing files. It flags scope inference in the reused merchant sponsorship gate and the vanilla follow-up to the patron's existing-artifact advice. These are pending runtime verification with the rest of sponsorship.

The change is in the shared main worktree. The local Git metadata denies branch writes, and GitHub refused branch creation with HTTP 403. The changes remain local.

## 2026-12-09 Clerical Gender and skill labels

If the author’s rite bars their gender from the clergy, multiply their normal Sefer Inspiration roll by 0.05. This applies after candidate selection to every natural roll, including guest and courtier arrivals. Either-gender rites use the normal chance for both genders. The rule preserves rare lay authors of any form and allows existing commissions to finish. At 12 Learning with no relevant trait, the roll is 14% for a clerically eligible candidate and 0.7% otherwise.

For the Sefer Inspiration tooltip, competence begins at 14, mastery at 22 and legendary skill at 30 on the book skill scale. Vanilla artifact quality uses its original formula.

For a live check, inspect proposals for 12 and 22 Learning and compare them with vanilla Book Inspiration. The forced proposal event bypasses the natural chance. To check rarity, inspect the roll value for similar candidates in male-only and either-gender rites.
