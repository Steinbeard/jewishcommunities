# Kehillah feasts: hosting, festivals, Shabbat and the siyum

**Status:** built 2026-12-23 at Daniel's request, xTiger-clean, NOT live-tested. Supersedes two points of
[the presentation pass](jewish-festival-feast-presentation.md): that a Kehillah leader cannot host a feast, and
that the theme comes from a holiday event of the last few days.

Daniel's scope: "basically a reskin", with events that make clear the feast is for a holiday, Shabbat, or a siyum.

## What it does

- **A Kehillah leader can host vanilla's Feast** at the quarter. `can_host_feasts_trigger` is overridden in
  `common/scripted_triggers/kehillah_feast_host_override.txt` with one added line.
- **Every Jewish host's ordinary feast opens with one scene**, landed rulers included. The first that fits is used:

| Theme | When the guests sit down |
|---|---|
| Siyum | he finished a Foundational book of Talmudics in the last two years |
| Purim | February, and March before the 20th |
| Pesach | March from the 20th, and April |
| Shavuot | May and June |
| Sukkot | September and October |
| Hanukkah | December |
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

- The planner does not say what the feast will be for. Guests can take up to five months to arrive, and the theme is
  set when they sit down.
- The invitation text is the same for every theme.

## Checks in the game

`event jewish_holiday_feast_debug.3` logs whether the character may host, and today's theme.
`event jewish_holiday_feast_debug.2` marks the Mishnah as just finished.

1. As the leader of Worms, the Feast is in the activities list and can be placed at the quarter.
2. The guest list has the court, family and friends, and people come.
3. The cost is taken from the leader's gold.
4. A feast opens with the scene for its month, with a Jewish guest in the right portrait.
5. After `debug.2`, the scene is A Siyum and names the Mishnah. The next feast is not a siyum.
6. The closing text matches the opening scene.
7. `error.log` has no new lines naming `jewish_feast` or `jewish_holiday_feast`.
