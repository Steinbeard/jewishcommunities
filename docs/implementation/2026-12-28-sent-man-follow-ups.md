# What became of a man we sent (2026-12-28)

**Status:** built by reading only: not linted, not run through the unit tests, not played. Daniel's request.

After "Whom Would I Send?" (`kehillah_work.0170`) or "They Want [our Dayyan]" (`.0171`) one of our people goes to another community, and nothing more was heard of him. Now, 180 to 420 days later, the player gets one letter.

Files: `events/kehillah_sent_events.txt`, `common/scripted_effects/kehillah_sent_man_effects.txt`, `common/scripted_triggers/kehillah_sent_man_triggers.txt`, `common/script_values/kehillah_sent_man_values.txt`, `localization/english/kehillah_sent_l_english.yml`. The hook is one line in `kehillah_ct_man_takes_post_effect`.

## How it works

- The memory (who sent him, the community's title, judge or teacher) is in variables **on the man**, and the delayed event is his too. If he dies, both go with him. A year's pause between two letters is a variable on the player.
- When the day comes, `kehillah_sent.0001` checks that he is still at that community's court, that a judge still sits as its Dayyan, that whoever leads it **now** is an adult AI, and that the player who sent him still leads a community. If not, the memory is cleared and nothing is shown. If the player is travelling, in an activity, in prison, or had such a letter within the year, it waits 30 to 60 days and asks again.
- Which letter comes is a weighted draw (`kehillah_sm_*_weight_value`). His Learning against what the post asks (14 for a judge, 11 for a teacher) counts most. Traits, his opinion of the player, the other leader's opinion of him, a divided town and a hostile host add to it.

## The letters

| | Comes more often when | Choices |
|---|---|---|
| `.0100` He writes home | he is learned, diligent, patient, just, gregarious, fond of us | his hardest cases (a chance of an inspiration for responsa, they follow our rulings, stress, their leader minds); a named student for our yeshiva, fed from the chest; nothing (he grows, both think well of us, the yeshiva's fame); a favor from their leader, which he dislikes asking for |
| `.0200` A complaint, or he wants to come home | he knows too little, is lazy, impatient, arrogant or shy, is disliked there, the town is divided, the host is hostile | he comes home; we write to both (our Learning, and his); someone at least 3 more learned goes instead, and is heard of in turn |
| `.0300` They want to keep him | their leader likes him, someone there could marry him, he is not fond of us | our blessing; ask him home, and he decides (opinion, kinship, traits, a marriage in view); they pay our chest for his years of study (Diplomacy) |

In `.0200` their leader writes if he can't or won't do the work; otherwise he writes himself.

## Choices made without Daniel

- The place is remembered as a title, so if its leader has died, the successor is in the letter.
- A judge who has lost the Dayyan's seat there gets no letter, though he may still live there.
- If the player dies, his successor gets no letter.
- The first option of `.0100` is only for a judge, and only if the player can hold an idea for responsa (rabbanite, with a tractate order of the Bavli mastered). It isn't certain to give one: his places for ideas may be full.
- A man is heard of once in his life, even if he is sent out again.
- "For good" is a word, not a lock: nothing stops the player from inviting him later.

## Left out

- No scene for a judge who was pushed out of his seat.
- No effect on the other community's Stability: only opinions move there.
- His family stays where it was, as before.

## To test

Console, as a leader of a community (1066 Worms is best: it has a yeshiva). Watch `error.log` while each window is open.

1. `event kehillah_sent_debug.1` sends our best possible judge. Let two days pass. `event kehillah_sent_debug.7` writes to `debug.log` whether he is at his post, and the three weights.
2. `event kehillah_sent_debug.4`: he does well. Hover all options. Is the student in the portrait on the left a real one of theirs? Take the student: is he on the yeshiva's roll?
3. `.1`, two days, `.5`: he does badly. Choose the letters: does the hover show both skills, and is there a toast? Repeat with "Come home": is he at our court the same day, and is their Dayyan's seat empty?
4. `.1`, two days, `.9` (he forgets what he knew), `.5`: their leader writes, and somebody better is offered. Choose that one: a day later the new man is their Dayyan, and `.7` lists him.
5. `.1`, two days, `.8` (their leader dislikes him), `.5`: he writes himself.
6. `.1`, two days, `.6`: they want to keep him. Try each option; after "Stay with them" with a marriage, are they married? After they pay, did our chest grow and theirs shrink?
7. `event kehillah_sent_debug.2` sends a teacher; repeat `.4`, `.5`, `.6`.
8. `.1`, then `.3`: the letter that chance brings.
9. Nothing should come: `.1`, two days, kill him or bring him home, then let a year and three months pass.
10. The real way: `event kehillah_work_debug.38`, name one of ours, finish the contract, wait 6 to 14 months.
