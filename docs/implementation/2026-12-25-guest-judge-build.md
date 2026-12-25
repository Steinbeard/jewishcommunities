**Status:** built and tested in game, 2026-12-25. Builds
[the guest judge, and who is Av Beit Din](../spec/2026-12-24-guest-judge-and-av-beit-din.md). What is still untested is at
the end.

# The guest judge: what was built

- **The planner** has one optional special guest slot, Guest Judge, with up to 12 scholars from other communities to pick from. The
  honor adds 20 to the chance that they come.
- **The court:** the host argues the first seat, the Dayyan has the second, the guest judge the third. A seat still empty goes to the
  best person present, as before. The Dayyan presides if the host is not qualified.
- **The sitting is open.** Only the guest judge is asked. A player finds other sittings on the map and in the Activities list.
- **Follow the Docket** shows a player each case, its people and its rulings, and asks how they would rule. They learn more if the
  court agrees. The old roll to "be heard" is gone.
- **Bring a Complaint** can't be chosen. A complaint already laid in a saved game is still ruled on.
- **AI hosts** name one guest judge by script, and a second scholar if there is no Dayyan or the guest judge is a player.

## Departures from the spec

| What | Why |
|---|---|
| The case text for a follower is generated: run `python scripts/kehillah_generate_docket_followers.py` after adding or changing a case (`--check` tells whether it is current) | The case descriptions live in the judges' events, 117 of them |
| The first case opens the day after the court is seated | Its window opened on top of "The Court Is Seated" |
| A follower can still answer after the court has ruled, until the next case is called | An AI court may rule the same day, before a player can answer |
| A foreign guest who wasn't picked has -95 to come | At -90 six came to one sitting, at -100 one |
| A guest who is still on the road gets no seat | The game counts a guest as attending from the day they accept |
| A judge summoned from the household is seated only if they got in | The sitting holds 30, and one full house in 65 kept its Dayyan out while the script still gave him the seat |
| "Both guests on the benches…" | The verdict's line about the guests now reads well with two |

## Two traps in the engine

- **Don't ask `is_travelling` whether a guest has arrived.** It stays true for most guests who are already there (57 of 79 in one
  count), because the way home is the same journey. Ask `has_activity_state = travel`, and only of someone who is at an activity:
  otherwise it logs an error each time.
- **A `Custom()` text loses the saved names.** The options of the follower's event read the parties from the reader's own variables
  (`kehillah_court_cast_a` and `_b`), which the event sets. Without them the options read "The house is 's."

# Tests (section 9 of the spec)

| # | Result |
|---|---|
| 1-4, 6-9, 11, 13-15 | Passed |
| 5, a late guest judge | A guest on the road is not seated. The first try at this went wrong, and a guest who had arrived lost the seat; mended, and seen right after |
| 10, nobody can sit | Not tested. That code did not change |
| 12, AI hosts | From June 1067 to January 1073, 65 sittings opened and all had a full court. Before: 147 of 190 |
| 16, visitors | One sitting at -95: two leaders and two merchants came from elsewhere |

A full house was staged at Rome: 30 people inside and the Dayyan outside. The game refused him, and two people who were present took
the seats. In that last run, with the final code and the event text review merged, all 20 sittings that opened had a full court.

No new xTiger reports. The unit tests that touch this still pass.

## Not tested

- A follower's late answer was tested by making the court rule while the window was open. The AI's own rulings that night came
  after the answer.
- A landed Jewish leader who picks a guest judge as an AI.
