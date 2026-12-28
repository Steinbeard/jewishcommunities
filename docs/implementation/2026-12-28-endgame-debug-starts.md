**Status: BUILT BY READING ONLY, 2026-12-28. Not linted, not played.** Console events that put your own character, in a game you have started, at the doorstep of each end-game flow. Asked for by Daniel. Events: `events/kehillah_endgame_debug_events.txt`; messages: `localization/english/kehillah_endgame_debug_l_english.yml`.

# End-game debug starts

## How to use them

1. Use a game you can throw away. Most of these move land and titles.
2. In the console: `event kehillah_endgame_debug.<n>`. Close the console and **unpause**: most need one to five days.
3. A message then names what is ready and what to do next. A bad message says why it refused. `debug.log` has a line starting `KEHILLAH_ENDGAME` either way.
4. Each can be fired again. Don't fire two at the same time; and see "They get in each other's way" below.

"Worms 1066" stands for any community leader who holds no land.

| Command | Who to be | What it sets up | What to do next by hand | What a pass looks like |
|---|---|---|---|---|
| `.10` | Rabbinic leader, any bookmark (Worms 1066) | Studies, tenet, piety, prestige; Jerusalem and Tiberias yours; the rites' heads refreshed. Not the approvals | Ask for Support from each head of a rite, or `.11` | Restore the Sanhedrin is shown, and only the approvals are missing |
| `.11` | The same, after `.10` | Every head approves | Take Restore the Sanhedrin; choose the seat; play the gathering | The decision can be taken; the choice of a seat offers both towns; the court exists at the end |
| `.12` | Rabbinic leader, or the Nasi | All of `.10`, and the court restored without the gathering; its rest lifted; seats filled | Plan a sitting of the Great Sanhedrin | The activity can be planned, the sages come, a ruling is made |
| `.20` `.21` `.22` `.23` | Any Jewish leader or landed Jew | Anticipation in your region calm, stirring, high, feverish | Look at the window; try Proclaim the Messiah | Hidden at calm, shown and refused at stirring, open at high and feverish if the rest is met |
| `.24` | Community leader (Worms 1066) | A preacher arises in your region; an earlier movement there ends | Wait up to two weeks for his letter and answer it. If none comes: `kehillah_messiah_debug.11` | The letter shows him, and the movement goes on after your answer |
| `.25` | Grown man who leads or holds land | High anticipation, piety, no movement, no earlier marks on you. **Takes away the Ben David trait** | Take Proclaim the Messiah and name yourself | You may name yourself, with lower standing than in `.26` |
| `.26` | The same | As `.25`, and gives the Ben David trait | The same | You may name yourself, and descent counts for you |
| `.27` | The same | You are the acclaimed claimant, all trials passed, before Jerusalem | Answer the event, march, fight. To win at once: `kehillah_messiah_debug.42` | The war starts; victory gives you land with no Game Over |
| `.28` | Community leader | A preacher acclaimed, your community has given him everything, his last trial announced | Answer the letter, wait about a month | The trial ends, and he fails or stands before Jerusalem |
| `.30` | Jewish leader or landed Jew, 867 or 1066 | Jerusalem yours, gold and piety | Take Rebuild the Temple. To finish the building: `kehillah_temple_rebuilt_debug.8` | The decision is open, and the story starts when the building is done |
| `.31` | Jewish leader or landed Jew | The Temple just finished, a Kohen at court | Answer the first event. Next part at once: `kehillah_temple_rebuilt_debug.11` | Choice of a High Priest, offerings, first service, in that order |
| `.32` | The same | The Temple, a High Priest, and only the first service left. The offerings are passed over | Wait for the coming festival, or `kehillah_temple_rebuilt_debug.11` | The first service is held once, and the story ends |
| `.33` | The same | The Temple and a High Priest in office | Look at him and at the faith. To be chosen yourself, start from a game with no High Priest: `kehillah_kohen_gadol_debug.0004` (makes you a Kohen), then `.31` | He holds his title, wears the robes and heads the faith |
| `.40` | Rabbinic leader **in the Land**, no land held (Jerusalem 1066, or Tyre) | Studies, prestige, one head's support, an earlier refusal forgotten | Take Petition for Land in Eretz Yisrael. If refused, fire again | The county comes to you; you still lead the community; no Game Over |
| `.41` | Leader who holds no land, anywhere his lord holds the county himself and it is not his capital | The grant itself: you already hold the county | Look at realm, Quarter and laws; play some months | Landed, vassal of the old lord, Quarter and community kept |
| `.42` | Leader who holds no land, lord not Jewish | Jewish county, preparations, the tenet, prestige | Take Raise the Banner. To win at once: `kehillah_revolt_debug.11` | The war starts; victory gives land with no Game Over |
| `.43` | A wanderer; or a leader without land who has a Jewish heir | A leader steps down properly and gets a camp. Gold, piety, prestige | Hire men, move the camp out of the target's realm, declare the base game's Adventurer County Invasion | After victory you hold the county, with no Game Over |
| `.44` | Anyone | A man made for it founds a community | Nothing: read `KEHILLAH_FOUNDED` in debug.log | No line with FAIL. [The steps](2026-12-28-founded-community-title-type.md) |
| `.45` | After `.44` or `.48` | Nothing: that community's state now | Read the log | No line with FAIL |
| `.46` | After `.44` or `.48`, some days later | Its leader is granted its county | Unpause for five weeks and read the log | He keeps community, Quarter and county |
| `.47` | After `.44` | Its leader dies | Unpause for five weeks and read the log | His heir has the community and a Quarter |
| `.48` | A Jewish wanderer (`.43` makes one) | You found one; your camp is moved to a county that fits | Unpause, then `.45` and `.46`, then play on | The same, and no Game Over |
| `.50` | Jewish leader or landed Jew, 1066 is best | King of Jerusalem, and lord of every county of the Land where a community sits | Open the leaders, their towns, your laws and decisions | At least two communities under you, and a view on what is missing for a Jewish ruler |
| `.60` | Leader who holds no land (Worms 1066) | On your lord: a badge enforced on you, an expulsion to hear, and a disputed seat to rule on | Answer your own letters first. Pause, switch to your lord, unpause | He rules on the seat within the week and hears the communities within about a month |
| `.70` | Community leader | A challenger with a full claim, learned and devout, who leads in the community's eyes | Open the dispute and answer each round | The community would choose him unless you act |
| `.71` | Leader who holds no land | The same, and he goes to your lord | Wait a week | The lord's ruling arrives and is carried out |
| `.80` | Rabbinic man: a wanderer, or a leader without land who has a Jewish heir | A son of David with a camp at Baghdad, claims on its seat and on the Exilarchate | Open Baghdad's leader and use Dispute the Leadership | Claims show on you, and the interaction is open |

## They get in each other's way

- After `.10`, `.12`, `.30` to `.33` or `.50` you hold Jerusalem, so no Messiah can arise: `.24` to `.28` refuse. Play the messianic starts first, or in another game.
- `.40` to `.43`, `.60`, `.71` and `.80` want a leader who holds no land. Play them before the starts that give Jerusalem.
- `.43` and `.80` take your community from you. It goes to its heir.
- `.10` and `.12` end the office of a High Priest, because Restore the Sanhedrin asks that no one heads the faith.

## Not built, or only in part

| Asked | What there is instead | Why |
|---|---|---|
| A petition against the decree, beside the enforced decree and the expulsion | `.60` brings a disputed seat before the lord as the community's petition | A petition against a decree needs a decree still being argued. An open decree and a pending expulsion use the same place in the mod, so the two can't stand together. For that petition alone: `kehillah_decree_debug.1`, answer by petitioning, then switch to the lord before the next day |
| Land by petition for a community outside the Land | `.41`, the grant itself | The mod only offers the petition in the Land |
| A conquest already under way for the adventurer | `.43` stops at a wanderer with means | The war is the base game's. The target and the place of the camp are his to choose, and starting that war by script would skip its own requirements |
| A choice of an existing person as the claimant in `.24` and `.28` | Always the unknown preacher | A chosen member depends on who lives in the region, and may not exist |
| Stages of the Exilarch's petition | `.80` stops at the man, the place and the claims | The petition is being rewritten; its stage jumps live in that work's own debug file |

## How it is built

Each event calls the feature's existing probe events in order, a day or more apart, then checks the state and reports. Nothing is reported ready without that check. Events 110 and above are the later days of the same set-ups and are not for the console. Leaving office uses `kehillah_step_down_effect`, as the decision does, so the camp exists before the seat is gone. Counties given to a sitting leader go through the same conquest change and `kehillah_reconcile_landed_government_effect` as the Temple probes.

To check first in a game, because reading can't settle them: that `.12` fills enough seats for a quorum, that `.50` finds two communities at your date, and that the camp in `.80` stays at Baghdad.
