**Status:** design and first build 2026-12-05, Daniel's request ("do a yeshiva mechanic rebuild as you see fit").
Source-built and xTiger-checked; **live check run 2026-12-05 (867 and 1066 bookmarks): PASS on checks 1-7, one loc bug fixed (a literal newline hid the reach line in the renown tooltip); round 2 the same evening (restore onto another community, claim, decision window, reach text, 3 quarters of play, a real scatter) also PASS; the 1 January pulse and an AI restorer were not reached. See [the log](../testing/2026-12-05-yeshiva-academies-live-check.md)**. **2026-12-06: Restore an Academy and the claim
replaced by Proclaim a Gaonate and Restore a Gaonate (section 3); xTiger clean, not yet live-checked.** Amends
[the 2026-11-22 yeshiva rework](2026-11-22-yeshiva-rework.md) and [V29](v29-yeshiva.md); changes the
academy rules of [V47](v47-gaon-and-the-seat-of-the-sanhedrin.md) ("Establish the Office of the Gaon" and the
Gaon style). Design discussion: the Bavel conversation of 2026-12-04/05, where Daniel asked to keep the general
community mechanics clean, to avoid any new mechanic that needs new UI (no tension variable), to prefer existing
struggles over situations, to work out the Exilarch-Gaon in held titles, and to avoid hard-scripted yeshiva moves.

# Yeshiva academies and reach

## 1. Why

The yeshiva could not carry Babylonia's 867 position:

1. **It was fused to its building.** A yeshiva was the third Beit Midrash tier plus variables on its community's
   title. Only a script could move one, and an Exilarch could head another community's academy only by holding two
   community titles or a post in another ruler's court.
2. **Renown had no reach.** Sura in 867 was "a Renowned yeshiva" (seed 90), a little above Kairouan (80).
   Nothing said the Jewish world looked to it.
3. **Geonic status was hard-coded by title.** `kehillah_leads_geonic_academy_trigger` named Sura and Baghdad, so an
   867 Exilarch at Baghdad could found the Gaon's office at an academy Baghdad did not yet have. The Gaon style
   keyed on holding `d_kehillah_sura`.

Bavel is made special by **data on general rules**, not by Bavel-only systems.

## 2. Reach by renown tier

| Tier | Reach |
|---|---|
| Modest | its own community |
| Respected | communities within vanilla's `squared_distance_medium` (250 map pixels) |
| Renowned | within `squared_distance_large` (650 map pixels) |
| Illustrious | every community of its faith |

`kehillah_title_in_yeshiva_reach_trigger` (scope: a community title; `SEAT` = the yeshiva's community) is the one
test. Reach only filters what already exists:

- **Travelling students:** each season's arrival chance gains a catchment term, +1 point per same-faith community in
  reach that has no yeshiva of its own, at most 10 (`kehillah_yeshiva_catchment_arrival_value`).
- **Alumni going home** (`kehillah_place_alumnus_effect`) go only to communities in reach, and never less than the Respected band: a Modest yeshiva reaches only its own community, but its graduates still go home to its neighbours.
- **AI she'elot:** a posek whose yeshiva reaches the asker may be written to even out of diplomatic range, and his
  weight is the old flat yeshiva weight times (tier + 1).
- **Display:** the yeshiva panel's renown hover gains one line naming the reach. No new widget.

## 3. The academy: a name that can outlive its building

A yeshiva now carries a name, separate from its building:

- On its community's title: `kehillah_yeshiva_name_county` (the county the name comes from),
  `kehillah_yeshiva_name_key` (a flag for an authored name: `sura`, `pumbedita`, `eretz_yisrael`, `baghdad`),
  `kehillah_yeshiva_geonic` (yes for a geonic academy, a Gaonate). Renown and teaching focus stay where they were.
- **The county is the durable record**, as for community history (`kehillah_community_history_effects.txt`): a
  destroyed title loses its variables. Each quarter a living academy mirrors itself onto its seat's county
  (`kehillah_academy_*`), and the county joins `kehillah_academy_seat_counties`.

**When an academy ends.** The yearly check finds a seat county whose community is gone, or no longer has a
yeshiva. Since 2026-12-06 only a **Gaonate** (a geonic academy) keeps a record: it becomes a **fallen Gaonate**
(`kehillah_scattered_*` on the same county, the county on `kehillah_scattered_academies`), and every Kehillah
player of its faith hears of it. Its renown fades 3 a year, but it is never forgotten. An ordinary yeshiva ends
with its community.

**Revised 2026-12-06 (Daniel).** The first version had a cheap Restore an Academy for any academy, with a loose
"connection" (an ex-student at court was enough) and a claim on living academies headless for five years. Daniel
found it too cheap and too loose. Both are gone. In their place, two decisions
(`kehillah_academy_decisions.txt`):

**Proclaim a Gaonate** (very hard):
- a rabbinic community that recognises the Geonim, with a yeshiva not yet geonic, and no fallen Gaonate it could
  restore instead;
- the yeshiva **Illustrious for 10 unbroken years** (`kehillah_yeshiva_illustrious_since`, kept each quarter);
- its head (the Rosh Yeshiva, else the leader) learned in **two of the three tracks**;
- Greatness at least **Flourishing**;
- fewer than **three** living Gaonates of the faith;
- **1000 gold, 1000 prestige, 500 piety.**
- Effect: the yeshiva becomes "the Academy of *its county*", +20 renown, its head is styled Gaon, and the faith
  hears of it.

**Restore a Gaonate** (a little easier, for a community that had one):
- a fallen Gaonate of the leader's faith in his own county or within `squared_distance_medium` of it;
- the yeshiva at least **Renowned**, with a head; Greatness at least **Healthy**; the same three-Gaonate limit;
- **400 gold, 500 prestige, 250 piety.**
- Effect: the yeshiva takes the Gaonate's **name** (Sura, Pumbedita, ...) and geonic mark, and up to 60% of its
  remembered renown (never lowering its own). One in the leader's own county is preferred, then the most renowned.

**Historical seeds.** On day two of every bookmark, each historical Gaonate that no living academy carries is
seeded as fallen at its old site with 80 renown: Sura at Kufa, Pumbedita at Anbar, the Land of Israel at
Jerusalem. In 1178 that makes all three restorable; in 867 and 1066 they are alive.

**Moving to Baghdad.** There are still no dated moves, and a living community does not move its seat (the Jewish
Quarter district is placed once). Baghdad lies within the nearby band of Kufa and Anbar, so if Sura or Pumbedita
falls, Baghdad can restore its name: that is how the move happens in play.

## 4. Geonic status is a mark, not a title list

- The mark was **closed** at first: seeded, never earned. Since 2026-12-06 it can also be earned through
  **Proclaim a Gaonate** or taken up through **Restore a Gaonate** (section 3), with at most three living per faith.
  The seeds:
  - **867:** Sura, Pumbedita and the Palestinian academy (Jerusalem);
  - **1066:** Sura, Pumbedita and Jerusalem;
  - **1178:** the revived academy of Baghdad.
- Great academies that are not Gaonates keep the existing styles (Rav, Rabbenu as Ashkenazi head of rite).
- **`kehillah_leads_geonic_academy_trigger`** reads the mark on the leader's own yeshiva. This fixes the 867
  Baghdad case.
- **The Gaon style** (`kehillah_gaon_flag`) goes to a rabbi leader of a community whose yeshiva carries the mark.
  It no longer keys on Sura's title. Kairouan's rabbi leaders keep the style they already had. The head of rite
  outside Minhag Ashkenaz is still styled Gaon. Both academy heads are Geonim; only one holds `d_kehillah_gaonate`.

## 5. The Exilarch as Gaon, in held titles

No new title, and no second community:

- **Baghdad** stays his primary title, and **the Exilarchate** stays a lifetime dignity.
- **He is Gaon** when Baghdad's yeshiva is a Gaonate (Sura's or Pumbedita's name restored at Baghdad, or a Gaonate
  proclaimed there) and he, a rabbi, heads it himself. Superseded in part by the Exilarchate spec
  ([2026-12-06](2026-12-06-exilarchate-and-geonim.md)), which keeps the Exilarchate as its own title.
- **He holds `d_kehillah_gaonate`** only by the normal merit rule, or because that title's office passed to him.
- **On his death:**
  - Baghdad passes by appointment and the Exilarchate lapses;
  - the academy stays at Baghdad;
  - a lay successor appoints a Rosh Yeshiva courtier, who cannot head the rite. That is the 1066 situation,
    reached by play.
- **Display:** his style shows Exilarch (rank 306 outranks Gaon, 304). A combined style is left for later.

## 6. The Persian struggle

Vanilla's Iranian Intermezzo (FP3) starts in 865 and ends by 970, so it runs in 867. Its region is
`world_persian_empire` plus `ghw_region_kurdistan`. A vanilla comment on its uninvolved-county modifier
("caliphs that lose Baghdad") places Baghdad in it; the live check confirms this.

- A yeshiva whose quarter lies in that region gains 1 renown a quarter while the struggle is in **Stabilisation**,
  and loses 1 more while it is in **Unrest**.
- That is how Bavel's academies decline or hold in play. Without FP3, they follow the general rules.
- Catalysts (community events pushing the struggle, as `kehillah_iberia_struggle_push_effect` does for Iberia)
  would need an override of the vanilla struggle file. Deferred.

## 7. 867 data

- **Sura:** seeded Illustrious (150), with the geonic mark and the name Sura.
- **Pumbedita** is a live community at Anbar (`c_anbar`, the 1066 proxy) under **Mattithiah** (9000848).
  - It holds an Illustrious (145) geonic yeshiva, named Pumbedita.
  - His successors Abba, Zemah, Hai and Kimoi are his courtiers there, not courtiers of Baghdad's invented Yehuda.
  - The history-only `d_kehillah_pumbedita_academy` stays vacant at the bookmark, as before, so he holds one title.
- **Jerusalem's** yeshiva gains the geonic mark and the name of the Land of Israel.
- **Not done here:** the representative Exilarch at Baghdad, and a Pumbedita card on the 867 bookmark screen.

## 8. Not built (deliberately)

- Kallah months, the regional split of dues, the Exilarch confirming Geonim (it touches succession), and the court
  bankers.
- A tension variable or a situation.
- A combined Exilarch-Gaon style.
- Struggle catalysts.
- More than one academy record per county. When two communities share a county (a Rabbanite and a Karaite one, say),
  the county records the living one with more renown.
- Letting a player choose among several restorable Gaonates: the decision takes the one in his own county, else
  the most renowned.

## 9. Testing

Debug events in `events/kehillah_academy_debug_events.txt`:

- `.1`: report every academy, seated and scattered.
- `.2`: scatter the player's own academy.
- `.3`: make the player's yeshiva Illustrious (160) for ten years.
- `.4`: run the yearly check now.
- `.5`: report the reach of every yeshiva.
- `.6`: grant the Gaonate decisions' costs and log which decision the player sees and which gates pass.
- `.7`: seed the historical fallen Gaonates now.

Live checks:

1. **867 start:** Sura and Pumbedita report Illustrious and geonic, with Amram and Mattithiah styled Gaon, and
   Jerusalem is geonic. Baghdad is not, and `kehillah_leads_geonic_academy_trigger` is false for its leader.
2. **1066 start:** Sura, Pumbedita and Jerusalem are geonic, and Worms is not.
3. **Scattering:** dissolving a community with a yeshiva scatters it at the next yearly check.
4. **Gaonates (2026-12-06, not yet live-checked):** in 1178, Baghdad or a community at Kufa or Anbar sees
   **Restore a Gaonate** and takes Sura's or Pumbedita's name; a leader elsewhere with `.3` sees **Proclaim a
   Gaonate**; a fourth Gaonate of one faith is refused.
5. **Reach:** the debug report lists plausible counts per tier.
6. **error.log** is clean of `kehillah_academy` lines.
