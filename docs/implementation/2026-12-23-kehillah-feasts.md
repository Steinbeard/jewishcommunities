# Kehillah feasts: hosting, festivals, Shabbat and the siyum

**Status:** built 2026-12-23 at Daniel's request; played 2026-12-27. The middle of the feast, the festival dates and
the guest list were changed the same day ([below](#2026-12-27-the-middle-of-the-feast)); those changes have not been
checked with xTiger or played. Supersedes two points of
[the presentation pass](jewish-festival-feast-presentation.md): that a Kehillah leader cannot host a feast, and
that the theme comes from a holiday event of the last few days.

Daniel's scope: "basically a reskin", with events that make clear the feast is for a holiday, Shabbat, or a siyum.

**Correction, same day.** Daniel hosted a feast as Rashi and saw only vanilla's. The scenes hung on vanilla's
`feast_start_events` on_action, which nothing in the game fires: its one caller, `feast.0001`, is marked deprecated.
So the opening scene had never run since the 2026-10-13 pilot, and with it neither had the tenet rewards or the
themed closing text. The feast fires its opening, `feast.2001`, at the host directly. We now replace that event with
a vanilla copy that steps aside for a Jewish host and calls our scene
(`events/activities/feast_activity/kehillah_feast_opening_events.txt`, rebuilt by
`scripts/kehillah_build_kosher_overrides.py`). The fix is not live-tested yet.

## What it does

- **A Kehillah leader can host vanilla's Feast** at the quarter. `can_host_feasts_trigger` is overridden in
  `common/scripted_triggers/kehillah_feast_host_override.txt` with one added line.
- **Every Jewish host's ordinary feast opens with one scene**, landed rulers included, in place of vanilla's
  "A Cheery Gathering". The first that fits is used:

| Theme | When the guests sit down |
|---|---|
| Siyum | he finished a Foundational book of Talmudics in the last two years |
| Purim | 13 February to 14 March |
| Pesach | 15 March to 22 April |
| Shavuot | 4 May to 5 June |
| Sukkot | 8 September to 17 October |
| Hanukkah | 16 November to 24 December |
| Shabbat | any other time, or a festival he does not keep |

- **The host's closing text** matches the opening scene.
- **Karaites and Samaritans** get their own text for Pesach, Shavuot, Sukkot and Shabbat. Who keeps which festival
  is unchanged, so a Karaite's December feast is a Shabbat table.
- **A siyum is held once for each finish.** A reread that succeeds counts. A new finish replaces an older one.

## What it does not change

- **Rewards.** The scene gives only what the tenets already gave: Mo'adim le-Simchah (minor Piety, +5 opinion from
  close family at the table) and Minhag Avoteinu (minor Stability, once a year, Kehillah leaders only).
- **Cost and cooldown** are vanilla's. The feast is paid from the leader's own gold, not the treasury, and has
  vanilla's five-year cooldown.
- **AI leaders** do not host: CK3 never plans activities for a landless AI.

## Limits

- The events between the opening and the closing are vanilla's, some with our words (below). "Making Time" can come
  before the guests sit down. If nobody comes, there is no opening scene.
- The planner does not say what the feast will be for. Guests can take up to five months to arrive, and the theme is
  set when they sit down.
- The invitation text is the same for every theme.

## Checks in the game

`event jewish_holiday_feast_debug.3` logs whether the character may host, and today's theme.
`event jewish_holiday_feast_debug.2` marks the Mishnah as just finished.

1. As the leader of Worms, the Feast is in the activities list and can be placed at the quarter.
2. The guest list has the court, family and friends, and people come.
3. The cost is taken from the leader's gold.
4. A feast opens with the scene for its month, with a Jewish guest in the right portrait, and "A Cheery Gathering"
   does not appear as well.
5. After `debug.2`, the scene is A Siyum and names the Mishnah. The next feast is not a siyum.
6. The closing text matches the opening scene.
7. `error.log` has no new lines naming `jewish_feast` or `jewish_holiday_feast`.

## 2026-12-27: the middle of the feast

A tester played a Sukkot feast at Worms and a siyum at Mainz to the end, both hosted by a community leader. The
opening and closing worked. Everything between them was a nobleman's banquet.

| Found | Cause | Now |
|---|---|---|
| The planner invites "vassals and neighbors into your halls" | vanilla text | a community leader reads of families, kin and scholars at his table; the food and courses options lose their nobles and courtly vassals |
| "Making Time": a great hall | vanilla text | benches, dishes from the kitchen, a knock on the door |
| "A Pleasing Atmosphere": ranks quietly enforced | vanilla text, one paragraph for each trait | our own, with six traits and a general line |
| "Disaster Strikes": "Reverend father", and hams on the beam | vanilla calls every clerical ruler that; the picture is its wine cellar | he is "Rabbi", or "my master" if he is no rabbi; a tavern with barrels; the new wine is bought from Jews |
| Two endings, one after the other | vanilla's paragraphs followed ours | a Jewish host has ours only |
| Sukkot opened on 29 October and ended on 6 December | the festival windows were whole months; the meal alone lasts a month, and the end comes some weeks after the opening | windows are the days the festival could fall on; every closing is written as looking back |
| The sukkah in a great hall | the feast's own background | a courtyard, or a garden in the Muslim lands |
| Merchants, some Christian, and the Kaiser; two people of Worms | vanilla asks every merchant in the region before the courtiers, and stops at forty; a community leader has no fellow vassals | of the merchants only Jewish ones; leaders of communities near his, and up to three of their rabbis |

**The dates** are the earliest first day and the latest last day of each festival from the 9th to the 13th century, in
the Julian calendar the game uses, reckoned with the fixed Hebrew calendar. A feast that begins outside them is a
Shabbat table. The player cannot fix the day the guests sit down, so a feast planned for a festival can still miss it.
The other holiday content keeps its whole months.

**Where it is.**
- `scripts/kehillah_build_kosher_overrides.py` (`FEAST_TABLE`) builds
  `events/activities/feast_activity/kehillah_feast_table_events.txt`, seventeen vanilla events with our words added, and
  `common/customizable_localization/kehillah_form_of_address_custom_loc.txt`.
- `kehillah_feast_house_trigger`: at a feast in a community leader's house, as host or guest. A landed Jewish ruler keeps
  vanilla's hall and vassals.
- `common/event_themes/kehillah_room_themes.txt` replaces the theme `feast_activity`, so that every feast event in a
  community leader's house is shown in a room with a table and a hearth.
- `common/activities/guest_invite_rules/kehillah_feast_invite_rules.txt` replaces two of vanilla's rules by name. Other
  activities use them too, so a community leader's wedding or hunt is changed in the same way.
- The form of address is used by vanilla in many events, not only at the feast.

**Vanilla texts replaced outright** (`localization/english/replace/`). The planner and the guest list have no event to
put a condition in, so `activity_feast_desc`, `activity_feast_courtly_opinion_desc`, `activity_invite_rule_fellow_vassals`,
and the descriptions of two food and three courses options now ask for the player's government, and give vanilla's words
to everyone else. `feast_default.1007.a` says "an entire ox" in place of "an entire horse" for everyone.

**Also changed in the sweep.** The empty feast, the guests who come to blows (no guards), the table that breaks (no
dais), the live bird, the spilled stew, the two lifestyle moments, the raw roast (no blood), the Ritual Celebrations
toast (no god of wealth), the speech about one's right to rule (not "the wit of Ayin Ha'ra"), and forgiving an old
rival ("turn the other cheek" was called truly Jewish). Matzah is now served for eight days from the seder, not thirty.

**Read, and left for a decision.** They would need a change of what happens, not of words:
- the rival who draws a blade at the table (`feast_default.3005`), and the murders (1011 to 1014, 2012);
- lovers and seductions at the table (2007, 3002, 3006, 3007), and the innuendo of 6501;
- the ritual cannibal (6261, 7201), which needs a rare trait or secret;
- the picture behind the activity's own window, which is a hall. Changing it means copying the whole of `feast.txt`.

**Checks in the game**

1. The planner, as the leader of Worms, speaks of families and scholars, and the food options name no nobles.
2. The guest list has the people of Worms, then leaders and rabbis of nearby communities, and no Christian merchants.
   The group is called Neighboring Communities. As a landed Christian ruler it is still Fellow Vassals.
3. A feast that begins on 29 October opens as a Shabbat table; one that begins in late September opens in the sukkah, in
   a courtyard.
4. "Disaster Strikes" shows a tavern, and the speaker says "Rabbi" or "my master".
5. The feast's events are shown in a room, not a hall, also at the closing.
6. The closing is one paragraph. A Christian host still has vanilla's three or four.
7. `error.log` has no new lines naming `kehillah_feast`, `time_of_year` or `FormOfAddressForLiege`.
