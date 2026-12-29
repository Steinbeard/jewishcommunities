# The ruler changes the Status of the Jews: an event to answer

**Status:** built 2026-12-29 at Daniel's request. No new xTiger reports. Not yet seen in the game.
It replaces the banners "Status of the Jews Raised" and "Lowered" (v17, 2026-09-29).

Daniel, on the banner: "What actually drives this? My Shtadlan? Any Shtadlan? I feel like a change in policy
should have an actual event to respond to that gives some more info". In his game it was the Shtadlan of Paris.

## What the player sees

`kehillah_policy_news.0001` (eased) and `.0002` (tightened), a day after the change, to every player who leads a
community in the realm. A ban is still announced by its edict.

- **Who and why.** The ruler, and whoever moved him, by name and portrait: a Shtadlan and his leader, the community
  he profits from, the leader he likes or dislikes, his chaplain, the crowd that struck a quarter.
- **What changed.** The old and new status, what it means, and the terms of our own charter that moved.
- **Eased:** a gift (his opinion, a deed); a reward for our Shtadlan, or thanks to the leader whose Shtadlan did it;
  ask for one more charter term (a roll; he cools by a word if it fails); give thanks (a little piety).
- **Tightened:** plead for one lost term (the same roll); pay twice the price of a gift for it; accept.

Under a player ruler nobody can ask or pay for a term: he sets his own charters.

## Faults of the banner, mended

- It said that the community "keeps the charter it holds". The change rewrites every charter at once.
- `kehillah_policy_reason` was rarely cleared, so a later change could carry an old reason. Now every scripted change
  sets its own. New reasons: `teaching` (the yearly check on Favored), `hardened` (after an enforced decree), `mob`.
  A player ruler's own law reads as his own decision.

## How it works

- Whatever moves the ruler sets `kehillah_policy_cause_leader` and `kehillah_policy_cause_agent` on the realm title
  beside the reason; `kehillah_policy_news_save_effect` turns them into scopes and removes them. A law's
  `on_after_pass` starts with no saved scopes, so variables are the only way through.
- `kehillah_policy_news_open` on the community title keeps "A Charter Revised" quiet. The first charter read under it
  leaves `kehillah_policy_news_terms_read`; until the window closes, later reads keep the terms from before the change.
- The term asked for is written by a hidden event (`.0010`, `.0011`), because an option's tooltip is worked out every
  frame. `KehillahCharterNextTerm` and `KehillahCharterLostTerm` name it, and must keep the order of
  `kehillah_charter_improve_one_term_effect` and `kehillah_policy_restore_term_effect`.
- A lifted ban is told here to players, not in `kehillah_expulsion.0005`. A targeted edict and the Norman conquest
  still use that event.

## To play

Restart first. As a Kehillah leader, in the console (`events/kehillah_policy_news_debug_events.txt`), then let a day pass:

1. `event kehillah_policy_news_debug.2`: another community's Shtadlan. Are both faces and the charter lines right?
2. `event kehillah_policy_news_debug.3`: the chaplain. Plead, then look at the Laws tab a day later: did the term
   named in the tooltip come back?
3. `event kehillah_policy_news_debug.1`: our own Shtadlan. Ask for one more right.
4. After each, let three months pass: "A Charter Revised" must not tell the same change again.
5. `event kehillah_policy_news_debug.5` writes the marks to `debug.log`; none may be left once the window is closed.

## Left alone

Petition the Host can still raise the law of a **player** ruler without asking him. Daniel's rule of 2026-12-28 is
that nothing is done in a player ruler's name without his choosing; this is older than the rule.
