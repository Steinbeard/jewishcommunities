# The ruler changes the Status of the Jews: an event to answer

**Status:** built 2026-12-29 at Daniel's request. No new xTiger reports. Not yet seen in the game.
Revised the same day: the charter window in place of rolls, and an event for player rulers.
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
  open our charter; give thanks (a little piety).
- **Tightened:** open our charter, or accept.

*Open our charter* opens the window of the Laws tab (*Petition to Revise*), greyed out in the five years after the last
petition. A first version, never played, had the event roll for a term, or sell one. Daniel, the same day: too much on
top of a better law, and the window already takes a favor.

## The laws weigh on a petition

Daniel: "maybe an AI ruler is more or less likely to change your contract based on the realm laws". In his reasons for
answering a petition over the charter: Favored +15, Restricted -15, Banned -30, and -5 for each decree in force (the
Mark, the Servants' Decree). Tolerated adds nothing. For comparison, his outlook gives between -20 and +20. Numbers:
`common/script_values/kehillah_charter_revision_values.txt`.

## A ruler somebody plays is asked

Petition the Host used to change a player ruler's law without asking him. Now his roll brings
`kehillah_policy_news.0020`: he agrees, at the piety price of the laws tab and with his chaplain's displeasure, or
refuses (the leader who asked, -5). Either way no community asks again for five years
(`kehillah_policy_petition_asked` on the realm title; the law's own review cooldown would have closed his laws tab).
The Shtadlan's task says so when the host is a player. A player who asked and was refused gets a notice.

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
- A lifted ban is told here to players, not in `kehillah_expulsion.0005`. A targeted edict and the Norman conquest
  still use that event.

## To play

Restart first. As a Kehillah leader, in the console (`events/kehillah_policy_news_debug_events.txt`), then let a day pass:

1. `event kehillah_policy_news_debug.2`: another community's Shtadlan. Are both faces and the charter lines right?
2. In that window, open the charter. Does the window come up with our terms, and does his answer show "The law favors
   the Jews"?
3. `event kehillah_policy_news_debug.3`: the chaplain has the law tightened.
4. `event kehillah_policy_news_debug.1`: our own Shtadlan, and the reward.
5. After each, let three months pass: "A Charter Revised" must not tell the same change again.
6. `event kehillah_policy_news_debug.5` writes the marks to `debug.log`; none may be left once the window is closed.
7. As a Christian or Muslim ruler with a community in his realm, `event kehillah_policy_news_debug.6`: a Shtadlan asks.
   Agree once and refuse once; does the law change only when he agrees?
