**Status: BUILT BY READING ONLY, 2026-12-28. Not linted, not played.** Approved by Daniel ("Build decree repeal!"). An enforced badge, ghiyar or servants' decree can now end before its years are out: a new lord may lift it, the leader may petition against it, and it lapses under a lord who has thought well of him for years. Builds on [the decree](../spec/2026-11-01-decree-situation.md) and [the headgear](2026-12-28-decree-headgear.md).

**Superseded in part, 2026-12-28:** a repeal, a new lord's review and a refused petition now reach every community of the realm at once ([realm-wide crises](2026-12-28-realm-wide-crises.md)).

# How an enforced decree ends

## The four ways

| Way | How it works |
|---|---|
| **A new lord reviews it** | When the realm title of the lord who enforced it passes to someone else, each community under a decree looks again two weeks later. An AI lord lifts it by a chance made of his opinion of the leader, his record with the Jews (`kehillah_deeds_standing`, half of which he has from the ruler before him) and his traits. A player lord is asked: keep it, strike it out, or strike it out for silver. A player leader is told by event either way |
| **A petition** | "Petition to Lift the Decree", an interaction on the lord. Every factor shows in the acceptance window. Silver from the community's chest helps; a favor he owes makes it certain. A refusal means a wait of five years, kept on the community title, so a new leader or a new lord does not shorten it. An alert shows while a petition may be sent. AI leaders petition too, so a player lord receives petitions |
| **Goodwill** | At each yearly check the lord's opinion of the leader must be 40 or more. After five such years in a row the decree lapses. One lower year, or a new lord, starts the count again. AI lords only |
| **Its years run out** | 10, 15 or 20 years instead of 20, 30 or 40. The feed now says so |

It also ends, without credit to anyone, when the Quarter moves to another realm, when the county passes under another sovereign, or when the community breaks up.

## One lift

- `kehillah_dr_lift_effect` is the only way out. It removes the mark (more danger), the dress, the exemption, the servants' decree (lower Prosperity), the fines, and the leader's modifiers, also from a former leader who still carried them.
- **Fixed:** after a move or a change of sovereign the headgear went, but the danger and "The Badge" ran on. Now all of it goes together: three days after a move, otherwise at the next quarterly check.
- The realm followed is the lord's primary title. A duke who wins a crown keeps his decree, and the portraits follow.
- A repeal by a lord (review, petition, goodwill) also gives a minor Stability gain, warms his outlook a little, counts as "Eased the Law on the Jews" in his record, and keeps the same kind of decree away for ten years. Player leaders of other communities in diplomatic range get a line in the feed.

## The servants' decree

It leaves a lasting state (`kehillah_servants_decree`, which holds Prosperity lower), so it follows the same rules. If a badge and a servants' decree stand together, they are kept, lifted and petitioned as one.

## Choices that are not Daniel's

- All numbers, in `kehillah_decree_repeal_values.txt` and `kehillah_decree_values.txt`. The proclamation's texts name ten, fifteen and twenty years: change them with the values.
- A petition may be sent as soon as the decree is enforced. The lord who issued it is harder to persuade.
- A player lord is not offered silver from a leader another player leads, who would pay without having agreed.
- A petition can be sent when it is likely to fail.
- Badges before 1215 stay as they were. No date was added or changed.

## Known gaps

- A leader who takes office under a decree already enforced does not get the modifier "The Badge" or the fines, as before. The danger and the dress go on.
- A decree already enforced in an older save is taken over at the next quarterly check, with the lord of that day as the one who keeps it. It runs its old length.
- A player lord cannot lift his own decree unless a petition comes. No one asked for that.
- After a conquest the new holder of the same realm title counts as its new lord and reviews the decree.

## Test steps

Events .10, .12 and .13 act on a community leader, .11 on a lord. Each first enforces the badge if nothing is in force.

1. As the leader of Worms, run `event kehillah_decree_debug.12`. The alert "Petition to Lift the Decree" appears; a click opens the interaction on the lord. Read the acceptance window: opinion, outlook, "Issued the decree", and the Shtadlan if there is one. Tick the silver: the number rises, and the effects name the sum from the treasury.
2. Send it when it will fail. Within a week: "Our Petition Is Refused", with the lord in the portrait. The alert goes, and the interaction says why it is closed.
3. Run `.12` again (it clears the wait). Raise the lord's opinion or use a hook, and send. "The Decree Is Lifted": the hats go, "The Badge" goes from the leader, the danger falls, and Stability shows a minor gain. The chest paid if silver was ticked and no hook was used.
4. `event kehillah_decree_debug.10`. The lord dies. Two weeks later the event says that his heir kept the decree or lifted it. Repeat a few times to see both.
5. `event kehillah_decree_debug.13`. The decree lapses at once, with the text about goodwill. If the lord dislikes the leader strongly, raise his opinion first.
6. `event kehillah_decree_debug.5`, then `.10`: the texts speak of the ghiyar, not the badge.
7. Play a ruler with a community in his realm and run `event kehillah_decree_debug.11`. "An Old Decree Against the Jews": try each answer on a fresh run. The silver goes to you from their chest; the line is grey if they cannot pay.
8. Still as that ruler, wait for an AI leader's petition (up to three years), or switch to the leader, run `.12`, and switch back. The petition arrives as a letter to accept or decline.
9. The servants' decree: `event kehillah_decree_debug.2`, let it be enforced, then `.10` or `.12`.
10. Enforce with `.4`, then move the Quarter to another realm, or give the county to another sovereign. Within three days of the move, or by the next quarter, the feed says "The Decree No Longer Holds", and hats, danger and modifier are all gone.
11. `event kehillah_decree_debug.1` and read the proclamation: ten, fifteen or twenty years.
12. As the leader of a second community in range of a repeal (two players, or switch before it), look for "A Decree Lifted" in the feed.
13. `error.log` has no new lines naming `kehillah_dr_`, `kehillah_decree_repeal` or `kehillah_petition_decree`.
