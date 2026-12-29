# People at Their Work: an everyday event for each post

**Status: BUILT 2026-12-29 (Daniel's request), first eight of 99 posts, xTiger-clean, NOT played.** Adds to
[Days of the Community](../spec/2026-12-18-days-of-the-community.md); the draw and the spacing rules
([growing gap](../spec/2026-12-19-everyday-events-growing-gap.md)) are unchanged.

## What it is

One event for each post, about an ordinary hour that needs that trade. The model is Nine Men
(`kehillah_days.0034`): a custom or a craft runs into a neighbor's errand, nobody is in the wrong, and the
stakes are small. Daniel did not like the first samples, which were staff problems put to a manager.

| Event | Post | Comes when |
|---|---|---|
| `.0001` A Knock from Inside | Shammash | Rabbanites |
| `.0002` Lentils Again | Gabbai of the Tamchui | any time |
| `.0003` A Fire on the Wall | Captain of the Watch | November to February; Rabbanites |
| `.0004` What He Left Out | Dragoman | any time; a householder and a merchant who is not a Jew |
| `.0005` A Cubit Left Bare | Stonemason | Rabbanites |
| `.0006` Boiling Day | Soap Maker | any time |
| `.0007` The Cloak | Communal Banker | November to February; a householder with little gold |
| `.0008` A Poem in the Sack | Genizah Keeper | any time |

## How the text is put together

The scene, then one of three lines for ability, then one line for character.

- **Ability** is the holder's own (`kehillah_employment_<post>_personal_aptitude_value`: skill, traits, years in
  the work), not his pay or supplies. Poor is below 25, good is 50 or more (`kehillah_post_values.txt`).
- **Character** is the first of two or three traits that he has, or a line for everyone else.
- **Every ability line must fit every character line and every choice.** Most faults of the first draft were pairs
  that clashed.

## Choices made here

- Each event has the same weight as the other everyday events. Giving the posts half of the draws waits until
  there are many more of them.
- Opinions are new: +10 for five years and -8 for three, not stacking, because thanks from the everyday events piled
  up ([audit](../iteration/2026-12-28-audit-opinions-costs-decisions.md)).
- Three triggers moved from `events/kehillah_days_events.txt` to `common/scripted_triggers/kehillah_days_triggers.txt`,
  because an inline trigger works only in its own file.

- **After Daniel's first look, 2026-12-29:** Two Knocks was replaced. Options are at most 58 characters, a name counted
  as eight, because longer ones shrink or are cut. The neighbor may now be a council member or a newcomer; at Troyes
  the old rule found nobody, so six of the eight could not have been drawn. A settled householder is still preferred.
- **Rewritten for clarity the same day (Daniel):** authentic, but clear to someone who knows no Jewish or medieval
  customs. The text says what each person's job is, spells out cause and effect (which way the wind blows, and at
  whose house), and customs have a hover note: a concept where one exists, else `KEHILLAH_GLOSS_*` in
  `kehillah_post_l_english.yml`. The debtor in The Cloak is always a man, because a widow's garment may not be
  taken as security (Deuteronomy 24:17).
- **The Judge, the Donkey and the Pot was replaced** the same day: Jews have Hebrew in common, so a Jewish merchant needs no
  Dragoman. The new merchant takes his people and faith from an independent court within diplomatic range.
- **Knocking on the synagogue door** before opening it, to warn the dead who pray there, is reported by Trachtenberg,
  *Jewish Magic and Superstition*. Read only as a search excerpt; its date and place are not checked.

## Checks in the game

1. `event kehillah_post.0001` to `.0008`, with the post filled: portraits, names, he and she, and the length of the
   text. The console ignores an event's trigger; with the post empty, another courtier stands in.
2. Boiling Day with a good and a poor holder: the choices differ.
3. The merchant of `.0004` is not a Jew, and is of a people whose language you do not speak.
4. `event kehillah_days_debug.4` can draw one of them.

## Pace, and the nurse (Daniel, 2026-12-29)

- **About one everyday event every six months**, was one a quarter. `kehillah_days_pulse` starts a draw every second
  quarter (`kehillah_days_paced` on the title, 140 days), and the draw lands 5 to 120 days later. The bookkeeping still
  runs every quarter.
- **The Nurse from the Town (`kehillah_days.0025`) needs the Servants' Decree.** The county holder's top liege must have
  the law `kehillah_jewish_servants_on`, and the community must have it enforced on it (`kehillah_servants_decree`), with
  no exemption (`kehillah_decree_suspended_servants`). Before this it was blocked while the decree stood and could come
  anywhere else. Its text now names the decree. xTiger-clean, not played.

## The older everyday events, rewritten (Daniel approved all 36, 2026-12-29)

Clear to a reader who knows no Jewish or medieval customs, as above. New hover notes: `KEHILLAH_GLOSS_*` at the end of
`kehillah_days_l_english.yml`. From his comments on the review page:

- **A Toll at Our Gate (.0004):** not under a lord whose outlook is Well-disposed or better (15 and up).
- **A Damaged Letter (.0005):** mending only the one letter costs a little Greatness.
- **A Boy at His Books (.0006):** taken into my house, the boy becomes my ward (not offered with two wards already). Studying
  on sets his education to Learning, his father's work to Stewardship.
- **A Letter for Silver (.0014):** settled at once. Paid unread, it is real three times in four and repaid with something
  added (`kehillah_days_letter_repaid`), else forged and lost. Read well by the Gabbai, it is real and repaid.
- **A Stranger Asks to Join Us (.0024):** he converts and joins us only if the secret is kept.
- **The Physician Is Sent For (.0030):** the keeper of the hospice is sent for when there is no Rofe.
- `.0004`, `.0017` and `.0030` are back in the pool (Daniel, 2026-12-29), beside the contracts that replaced them on 2026-12-24.
- Hover notes no longer say "in this game" or "in this mod"; the mikvah's says that a pool filled with buckets does not count.

xTiger-clean, not played.

## Once a year, and fewer trading events (Daniel, 2026-12-29)

- **One everyday event a year,** to avoid too many. This replaces the six months above: `kehillah_days_paced` now lasts
  320 days, so three pulses in four are skipped. Gaps run from about eight to sixteen months.
- **The base game's trade-goods events come half as often to a Kehillah.** They reach it because the government has the rule
  `profit_trade_routes`: all 101 in `gdp_trade_good_flavor` ask only for that rule and a trade route of one's own. (The
  comment in `kehillah_government.txt` that no merchant event fires for a Kehillah is wrong about these.)
  `kehillah_trade_goods_events_override.txt` lets them through every second year (`kehillah_trade_events_year_value`).

xTiger: two reports on the override, both 1.21 words of the base game's own text. Not played.
