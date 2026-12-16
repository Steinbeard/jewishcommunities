# Egalitarian succession, restricted by the faith's gender doctrine

**Status:** built 2026-12-16, xTiger-clean, source-tested; **not live-tested**. It touches
Kehillah leadership succession, the highest-risk subsystem in this mod
(`v1-kehillah-implementation.md` sections 6 and 8). A live succession test is required before
this counts as done; the checklist is at the end.

Supersedes, for leadership only: the 2026-09-11 rule in `kehillah_scripted_triggers.txt`
(`kehillah_leadership_gender_eligible_trigger`, "locked to males at game start, barring some
change to laws and maybe religion"). That trigger said the unlock would hang off one global
variable. Nothing ever set it, and it stays as it was for the egalitarian game rule.

## Daniel's request

> "We should build the switch that enables females to be candidates of leadership! Maybe an
> egalitarian succession law that's restricted by your faith doctrine?"

## What was built

- **Two decisions** (`common/decisions/kehillah_egalitarian_leadership_decisions.txt`), for a
  community's own leader:
  - **Open the Leadership to Women:** needs the leader's rite to hold the gender doctrine *equal*
    or *female-dominated*. It sets `kehillah_egalitarian_leadership` on the community's title.
  - **Close the Leadership to Women:** removes it.

  Each costs medium prestige, and the community can't change again for ten years. AI leaders
  adopt it when their rite allows, and repeal it when it doesn't.
- **The check:** `kehillah_leadership_gender_eligible_for_trigger = { SEAT = ... }` makes a woman
  eligible when both of these hold:
  - her community has adopted egalitarian succession;
  - her *own* rite holds one of those two doctrines.

  Otherwise the old rule applies. It is read by:
  - the succession score (`common/succession_appointment/kehillah_leadership.txt`, the same
    -100000 term);
  - the candidacy score;
  - the Endorse Successor interaction.
- **Unchanged:**
  - Judaism's default doctrine (male-dominated) cannot open it, so every existing game behaves as
    before.
  - The egalitarian game-rule hook still opens it to everyone.
  - Female-dominated rites get equal eligibility, not a female-only leadership. A men-only penalty
    would be one more term, if wanted.

## Why a decision and not a CK3 law

- **A mod-defined law is the crash path.** Every succession law this mod defined crashed the game
  at bookmark start (section 8). The fix kept the Kehillah on one fixed appointment law.
- **Vanilla's gender laws are no surer.** They are doctrine-gated already, but a Kehillah title
  has never been checked live to hold one. Reading them would have meant a second law group on a
  landless realm, which is the same kind of risk.
- **What the decision changes instead:** a title variable that the existing score reads. The
  succession law, the government and the pool are untouched.

## Live-test checklist

1. Boot Worms 1066 and confirm a clean start and an unchanged succession. Under default Judaism the
   decision shows greyed, with the doctrine requirement.
2. In the console, give the player's rite `doctrine_gender_equal` (or reform the faith). Take the
   decision: the prestige goes, and the variable is on `d_kehillah_worms`.
3. Kill the leader with an adult daughter of Learning higher than every man in the pool. She is
   chosen, the game continues as her, and error.log gains no `kehillah` lines.
4. Repeal, and repeat step 3: a man is chosen again.
5. Check that Endorse Successor now accepts a woman of an equal rite after adoption.
