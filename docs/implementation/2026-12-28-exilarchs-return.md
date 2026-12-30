**Status: BUILT BY READING ONLY, 2026-12-28. Not linted, not played.** Approved by Daniel. Builds [the Exilarch's return](../spec/2026-12-26-the-exilarchs-return.md) in its smallest version, on top of [a disputed leadership](2026-12-27-disputed-leadership.md). Replaces Restore (sections 6 and 11.6) of [the Exilarchate and the Geonim](../spec/2026-12-06-exilarchate-and-geonim.md).

**2026-12-30:** how a claimant opens it has changed: see [Claim the Leadership](2026-12-30-claim-the-leadership.md).

# The Exilarch's return

## What was built

**1. Why the house fell.** *A House in Exile* (`kehillah_david_story.0001`) has five portraits: David, his host, his brother, the leader of Baghdad and the caliph. The account is Ibn Daud's: about 1040 men of their own community denounced the father to the ruler of the city, he was put in chains, and the two boys ended up in Granada. David does not know what was said or who gave the order. The caliph is named only if he already reigned then, with the remark that others governed the city (the Buyids, not named). The Seljuks are not mentioned.

**2. Three parties, each with a view of the claimant.**

- The view is the ordinary opinion. On top, those who were there keep a memory: *Regrets the Fall of the Exilarch* (+25), *Believed the Charges Against the Exilarch* (-30), or nothing. It fades over 40 years.
- Rolled once per game by their traits (`kehillah_return_memories_effect`): the leader of Baghdad, the two academy heads, and the ruler if he has reigned since the fall. At game start, or at the yearly look in an older save.
- David learns it from people: the leader of Baghdad on arrival (`kehillah_david_story.0002`), the two academies by letter twenty days later (`kehillah_return.0040`), the ruler when the seat is won (`.0003`).
- Sway, gifts, friendship and favors move them, because it is opinion.
- An academy head can be asked to speak for the claimant (`kehillah_return_ask_head_interaction`), with a gift if wanted. His word counts in the dispute, in the request for the seat and in the petition. A head who dislikes the claimant counts against him.
- A leader of the seat who dislikes the claimant and is of the kind to do it writes to the ruler (`kehillah_return.0032`), after refusing the seat or when a dispute opens. The claimant can answer, send a gift, or leave it.

**3. Taking the seat.** Two ways: ask the leader to step down (`kehillah_return_ask_keys_interaction`), or the existing dispute. If he agrees, the seat passes through the dispute's own ending (`kehillah_press_community_claim_effect`, `kehillah_dispute.0070` with one new text). He can be promised a post, and gets it five days later. The ruler's opinion plays no part here.

**4. The petition.** *Restore the Exilarchate* has no price now. It opens *The Empty Office* (`kehillah_return.0001`): what the ruler and the academy heads think, then petition, prepare a case, write to a head, or wait.

| Reason in the petition's window | How to change it |
|---|---|
| The ruler's opinion | Sway, gifts, friendship |
| His view of the Jews | The outlook system |
| Academy heads for, and against | Ask them; win them over |
| The case, good or poor | One test of Learning, Diplomacy or Intrigue. A poor case can be redone after two years |
| The customary gift, more for a greedy ruler | Promised in the petition; paid from the community chest, only on a yes |
| Greatness, fame, a former seat | |
| A disputed leadership, a community in crisis | Stability |
| What his liege thinks of the claimant | Sway the sultan |
| Zealous | |

A favor he owes makes it a certain yes. A refusal closes the petition for five years (`kehillah_exilarch_refused`). Both answers are events with his portrait (`.0020`, `.0021`).

**Where.** A former seat (`kehillah_exilarch_old_seat` on the title: Baghdad, and every seat an Exilarch has had), the capital of an empire, or the capital of a head of faith whose faith an independent emperor follows. Never while there is an Exilarch.

**5. The office and its lapse.** Powers and lapse rules are unchanged; they were rebuilt on 2026-12-27. New: a ruler who refuses to confirm an Exilarch keeps a grudge against him (*Quarreled over the Exilarchate*), and the lapsed seat stays a place where the office can return. The petition's window lists what the office gives.

**Nasi.** Already built (`kehillah_regional_nasi_*`, above Nagid). Not touched. **Two communities:** only an adventurer can ask for the seat or press the claim, so nobody ends up with two.

## Decisions made while building

- **David's term as Exilarch, 1058 to 1060, is gone** from `kehillah_historical_office_titles.txt`, and his father's ends in 1040, as his Baghdad seat already did. The 1066 lapse year is 1040, was 1058. The Encyclopaedia Judaica's account (the father alive to about 1058, David following him in Baghdad) cannot be true of a David who lives in Granada; it is kept as a comment.
- **At a former seat any top liege may give the office**, if there is no caliph or emperor above it. Before, an Exilarch in such a place had no ruler to confirm him. This also applies to an Exilarch's yearly check.
- **The computer** petitions only when the answer would be yes, without a gift. An academy head who thinks well of its prince counts as speaking for him.
- **No journey for the petition.** The spec had one. Confirming an elected Exilarch still uses the journey.
- Memories are rolled only for the 1066 fall. A later lapse leaves the grudge, not the memories.

## Left out

- The academies as agents in a scheme: the dispute is not a scheme. They are lines in the community's leaning instead.
- A second scheme to court the ruler; pledges to an academy in return for support; a friend at court.
- An elected Exilarch's confirmation keeps its old audience (`kehillah_exilarch.0001`), without a reasons window.
- A style for a Bat David. An alert when the five years are over.
- The brother Yitzhak has no part after the supper.

## How to test it

Lint first. Then play David ben Chizkiyahu, 1066, on a save you can throw away. Console: `event kehillah_return_debug.<n>`.

1. **The supper.** Start the game. Five portraits; the caliph's sentence is there; three options; the first opens the travel planner.
2. **Memories.** Wait four days. Run `.12` and read `KEHILLAH_RETURN` in `debug.log`. Hover the opinions of Ezra of Baghdad, Natan of Pumbedita, Netanel of Sura (Sherira until 2026-12-30) and the caliph towards David. Start again: they should differ between games.
3. **Arrival.** Run `.1` to `.5`, each from the same save. The leader's words must fit; the first option opens *Ask for the Community*, the second *press your claim*. Twenty days later the letters come and must fit too.
4. **The seat, asked for.** After `.1`, sway or give gifts until the window says he will accept. Offer a post. A day after his answer he steps down, and about five days later he has the post. He must still live in the community, and the chest and the residents must still be there.
5. **The seat, refused.** After `.2`, ask although he will refuse. A message; about twenty days later *A Letter Against Me*, if he is ambitious, arrogant, deceitful, vengeful or paranoid, or believed the charges.
6. **The dispute.** Ask an academy head for support, then press the claim. The community's leaning lists the academy heads.
7. **The petition.** `.6`: the seat is handed over, and six days later *The Empty Office* opens. Send the petition: check every reason, the gift option and the text of a yes and a no.
8. **A refusal.** `.7`. The text gives one reason. The decision is closed for five years; `.11` opens it.
9. **The office.** `.8`. *The Office Is Given Back*, a week later the installation, and the story's last event within a month. Try once with the gift, from the petition: the chest pays, not the purse.
10. **A lapse and a second return.** With an Exilarch at Baghdad, let the office lapse, and open the decision again there.
11. **Other places.** As a Ben David who leads the community in an emperor's capital, the decision is open; elsewhere its first line says why not.
12. Watch `error.log` with each window open: the reasons are read every frame.

**Not certain without the game:** that `every_claimant` finds David and Yitzhak for a title nobody holds; that `years_as_ruler` counts the caliph's years before 1066; that `run_interaction` works for a computer prince.
