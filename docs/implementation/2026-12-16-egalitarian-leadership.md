# Who may lead the community: a law locked by the faith's gender doctrine

**Status:** built 2026-12-16, xTiger-clean, source-tested; **not live-tested**. It touches
Kehillah leadership succession, the highest-risk subsystem in this mod
(`v1-kehillah-implementation.md` sections 6 and 8). A live succession test is required before
this counts as done; the checklist is at the end. A new law group loads only on a fresh start of
the game.

Supersedes, for leadership only: the 2026-09-11 rule in `kehillah_scripted_triggers.txt`
(`kehillah_leadership_gender_eligible_trigger`, "locked to males at game start, barring some
change to laws and maybe religion"). That trigger said the unlock would hang off one global
variable. Nothing ever set it, and it stays as it was for the egalitarian game rule.

## Daniel's direction

> "We should build the switch that enables females to be candidates of leadership! Maybe an
> egalitarian succession law that's restricted by your faith doctrine?"

and, after a first version built it as a decision:

> "Noo women leadership shouldn't be a decision! It should be a law that's changeable in the laws
> menu, but locked based on faith doctrine"

## What was built

- **A law group on the Kehillah leader's laws tab:** "Leadership of the Community"
  (`common/law_groups/kehillah_leadership_gender_law_groups.txt`,
  `common/laws/kehillah_leadership_gender_laws.txt`). It shows the same way the settlement-policy
  laws already do.
  - **Men Lead** is the default.
  - **Men and Women Lead** can be passed and kept only while the leader's rite has the gender
    doctrine *equal* or *female-dominated*. If the rite changes, the engine drops it back to Men
    Lead.
  - Either change costs medium prestige, and the community can't change again for ten years. AI
    leaders pass the law their doctrine favours.
- **The check:** `kehillah_leadership_gender_eligible_for_trigger = { SEAT = ... }` makes a woman
  eligible only when all three hold:
  - the community holds the egalitarian law (a title variable its `on_after_pass` sets, so it can
    still be read at the moment of succession);
  - the holder does not now have Men Lead;
  - her own rite allows it.

  Otherwise the old rule applies. It is read by:
  - the succession score (`common/succession_appointment/kehillah_leadership.txt`, the same
    -100000 term);
  - the candidacy score;
  - the Endorse Successor interaction.
- **Unchanged:**
  - Judaism's default doctrine (male-dominated) cannot pass the egalitarian law, so every existing
    game behaves as before.
  - The egalitarian game-rule hook still opens it to everyone.
  - Female-dominated rites get equal eligibility, not a female-only leadership. That would be a
    third law, if wanted.

## Correction to the first version

The first version (53fe19eb) used a decision because its note said every succession law this mod
defined had crashed the game (section 8). That misread section 8. The crash was the closed
`is_playable_character` list, fixed by the override, and the mod's own
`kehillah_appointment_succession_law` has run cleanly in every live test since. This law is in a
separate group from succession *order*, so the appointment law is untouched.

## Live-test checklist

1. Boot Worms 1066 to a clean start. The laws tab shows "Leadership of the Community: Men Lead",
   and "Men and Women Lead" is locked with the doctrine requirement.
2. In the console, give the player's rite `doctrine_gender_equal`, or reform the faith. Pass the
   egalitarian law: the prestige goes, and `d_kehillah_worms` has the variable.
3. Kill the leader with an adult daughter of Learning higher than every man in the pool. She is
   chosen, the game continues as her, and error.log gains no `kehillah` lines.
4. Set the rite back to male-dominated. The law falls back to Men Lead, and a man is chosen at the
   next succession.
5. After passing, Endorse Successor accepts a woman of an equal rite.
