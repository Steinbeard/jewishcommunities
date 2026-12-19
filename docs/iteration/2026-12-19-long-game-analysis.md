**Status:** ANALYSIS AND PROPOSALS, 2026-12-19. Nothing here is approved for building. Written
after the fifteen-year soak (pass 10 in
[the Shabbat playtest log](../testing/2026-12-18-shabbat-opus-playtest-log.md)). The causes were
traced through the script by a read-only agent; the Worms sizes are estimates from the formulas,
not read from a save. Three plain fixes that came out of it are built and are listed at the end.

# Why a long campaign runs flat

The soak (Worms, 1066 to 1081) found no crisis, no Nagid, no synod, a Stability baseline that
fell 254 points unannounced, Affluence stuck at Healthy, and piety and prestige piling up. Each
has a cause in the script.

## 1. The Stability baseline fell because the community grew

- The Bet Din backlog costs 2 Stability per point (`common/script_values/kehillah_court_values.txt:41,77-84,197`).
- It grows each quarter by 0.67 x (1 + 0.5 per household + 0.5 per hard-natured head + rivalries
  + 1 if crowded) (`kehillah_court_values.txt:20-38,113-173`).
- A sitting hears 3 cases and relieves at most 70, less under a weaker jurisdiction.
- At 4 households the backlog grows about 10 a year. At 11 to 13 it grows 22 to 28 a year, or 65
  to 85 between sittings. **Past about seven households a perfect court cannot keep up.**
- Second cause: council "moments" (15 or 25 each, up to three) last ten years and lapse without
  notice (`kehillah_council_task_values.txt:57-60,106-114`).
- Nothing announces a falling baseline. The fall goes into a cushion that releases 15% a quarter,
  so the shown value lags; the only sign is the tooltip's "Losses still to be felt" line.

## 2. Greatness sits above its limit by design

The limit is a knee, not a cap: above it, a quarter counts
(`kehillah_pillar_model_values.txt:70,313-323`). 950 is Beit Midrash IV. "Settles at 708 over
700" is the formula working. Above Legendary there is nothing further to aim for except Beit
Midrash V (50 gold, 15 piety, yeshiva fame 140).

## 3. Affluence is posts, and Worms ran out of posts

- Baseline = 250 + staffed posts + security - hardship + charter context
  (`kehillah_employment_values.txt:16244-16246`). Each post gives 100 x its monthly gold, capped
  at 60.
- The county's economy, households and host policy are only in the old branch, which never runs.
- It fell after 1076 because courtiers went 19 to 30 while posts stayed at 22 or 23: every idle
  adult costs about 6.5 points.
- To reach Flourishing, Worms needs three or four trade buildings with able workers (about 50 to
  110 gold) or charter petitions.
- **The build tree is not a gold goal.** Prices were cut to a fifth for trial play
  (`kehillah_script_values.txt:20-22`): the dearest item is 130 gold against 55 to 65 a year.

## 4. No crisis reached the player because safety is pinned at the floor

- Each quarter every community rolls danger / 10 percent, minimum 0.251
  (`kehillah_danger_values.txt:354-360`).
- Danger adds Affluence / 25 and Greatness / 50, and subtracts Stability / 20, host outlook / 3
  and walls. For Worms that is about 22 + 17 - 44 - 8, floored to 0.
- So Worms sits at the minimum: about 1% a year for any incident, about 14% over fifteen years.
- There is no player shield. Other communities' attacks are real, at the same odds; with about
  56 communities in range the toasts add up.

## 5. Nagid and synod cannot happen at Worms

- **Nagid:** every route needs the community to sit in the capital county of the host's top
  liege (`common/scripted_triggers/kehillah_seat_triggers.txt:14-22`). Henry IV's 1066 capital is
  Goslar, so the petition at Worms is permanently invalid.
- **Synod:** it is an intent on the Bet Din Sitting, open only to the recognized head of the
  rite (rabbi, Learning 15, best merit in the faith), with two other leaders, an open motion and
  150 prestige. Nothing tells the player it exists.

## 6. Piety and prestige have nowhere to go

Income in the soak was about 258 piety and 170 prestige a year. Realistic spending is 60 to 130
piety and at most 110 prestige a year. Every large price (Sanhedrin, Kohen Gadol, Temple
service, the Exilarchate, petition for land) is gated away from a Rhineland community, and the
Gaon office is switched off (`common/decisions/kehillah_gaonate_decisions.txt:22-41`).

## 7. Overcrowding arrives without warning

Crowded = unemployed adults above max(2, a quarter of able adults)
(`kehillah_idle_values.txt:11-29`). The alert and the "Ask Families to Leave" decision appear at
the same moment; nothing warns earlier. "0 posts vacant" and "crowded" are compatible.

# Proposals (for Daniel; none built)

1. **Let danger scale with success.** Raise the quarterly minimum from 0.251 to about 1.0 (4% a
   year), or cap the Stability shield at -30 so wealth and fame can outweigh it
   (`kehillah_danger_values.txt:349,359`). More crises for AI communities too; needs a soak.
2. **Let the court scale with the community.** Either 3 cases + 1 per 4 households (cap 6), or
   per-household growth 0.5 to 0.3 with relief of 25 / 15 / 5 per great / good / poor ruling (the
   Bet Din agent's numbers: an adequate docket then holds eight households level).
3. **Announce a falling baseline.** A toast when the Stability cushion gains 30 or more in a
   quarter, naming the largest falling term; a notice when a council moment lapses; an "idle
   adults" advisory at half the crowding tolerance.
4. **Open the realm office to the lord's own community** when the realm has no seat community,
   at a prestige price of 500 to 1000, with the fee charged to the chest (it is charged to the
   purse today, `common/scripted_effects/kehillah_nagid_effects.txt:86-95`, against its own
   comment).
5. **Reprice late tiers in piety and prestige** (Synagogue IV/V at 300/600 piety, Kahal House III
   at 400 prestige, Beit Midrash V at 500 piety). Check the AI can afford them first.
6. **Surface the synod** (an alert when the intent is valid; a line naming the rite head) and
   **give the Affluence baseline the county's economy** at half weight, with the per-post cap
   lifted from 60 to 100.

# Built from this analysis (plain fixes, 2026-12-19)

- The Stability breakdown printed "Gabbai Tzedakah in post: +40" while the baseline term is 0.
  The line is off (this was the 826 against 786 in pass 9).
- The Domain bars' limit tooltips printed an open limit as "100000". They now say "none".
- The crisis "contribute" decision checked the purse but spent the chest. It checks the chest.
