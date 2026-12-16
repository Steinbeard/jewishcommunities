**Status:** BUILT, 2026-12-15 overnight run (interactive session, at Daniel's "Start overnight run").
Slices 1, 2, 3a and 3b of [Learning journeys](../spec/2026-12-15-learning-journeys.md) section 14.14
are built and live-checked; slices 4-6 are not started. This records what the code does and where
it departs from the spec.

# Learning journeys: the overnight build

## What was built

| Slice | Commit | Spec | What it does |
|---|---|---|---|
| 1. The building is the yeshiva | 9609270b | 14.1-14.4 | Found a Yeshiva retired; its gates moved into the Yeshiva tier's can_construct. Rank read from the building (`kehillah_yeshiva_rank_value`: 1 Yeshiva, 2 Academy, 3 Metivta). Fame gates the Academy (80) and the Metivta (140) and no longer feeds Greatness. The quarter district mirrors the Beit Midrash line (`kehillah_qd_beit_midrash_01-05`). Start ranks: Jerusalem 1066 and Sura/Pumbedita 867 Metivtot; Lucena 1066 and Baghdad 1178 Academies. |
| 2. The regency | 435f163e | 13.6, 14.8 | Vanilla `temporary_regency` for a Kehillah leader who sets out or is imprisoned, ended on return and on release (`kehillah_regency_on_actions.txt`). |
| 3a. Gaonates by name | 5f7ed421 | 14.10-14.13 | A Gaonate is Sura, Pumbedita or the Land of Israel. A named seat is filled yearly when its community has a Metivta and a rabbi of a Rabbanite rite leads it, vacant otherwise. A fallen name is taken up by a qualifying community at or near the site. Proclaim and Restore a Gaonate retired. The Kallah is Babylonian only. 1178 compromise: representative Gaonim at Kufa and Anbar. |
| 3b. The Mount of Olives | the commit after 5f7ed421 | 14.13 | `activity_kehillah_mount_of_olives`: the Land of Israel's Gaon, at Sukkot (August-October). It has three phases: the Procession, the Proclamation of the Year, and Titles and Bans, which includes the optional ban on the Karaites. The close reuses the Kallah's host rewards and adds the gifts. |

## Departures from the spec

1. **The 1066 vacant seats are held names, not scattered records (14.10).** The spec put a
   fallen-Gaonate record (`kehillah_scattered_*`) on Kufa's and Anbar's counties. Instead, the
   living communities of Sura and Pumbedita keep the name with no geonic mark. That is a vacant
   seat, which the yearly check fills once the community has a Metivta and a rabbi leads it. The
   outcome is the one the spec wanted: each is first in line for its own name, and the name is
   never lost. A seat that falls while vacant is still remembered (the scatter now keeps any
   named academy).
2. **The Land of Israel in 1178 is a vacant name at Jerusalem, not a fallen record (14.12, 14.13).**
   The mod has a Jerusalem community in 1178 (holder 9001054), so the seed of fallen names
   skips it. Jerusalem now starts in 1178 as a Yeshiva (fame 20) holding the name with the seat
   vacant. The first live check found it starting as a living Metivta; that was fixed before the
   3a commit.
3. **Taking up a fallen name needs the full seat conditions.** The spec asks only for a Metivta in
   range (14.11). The build also asks for a rabbi leader, so taking up a name always fills the
   seat. Otherwise the news of a restored Gaonate would go out with nobody in the seat.
4. **The Mount of Olives is player-only for now.** An AI Gaon of the Land of Israel does not
   convene it. The Kallah's landed stand-in pattern would be the way to add that.
5. **The Assembly's season and timing.** Players plan it in July to September, and guests have
   one month to arrive, so it meets in August to October. The live check found that the Kallah's
   two-month arrival put it in December.
6. **Placeholder art.** The Mount of Olives uses copies of the Kallah's activity, header and
   phase icons (`gfx/interface/.../*mount_of_olives*`, `phase_kehillah_olives_*`).
7. **The retired map buildings stay defined.** `kehillah_quarter_yeshiva_01/_02` are kept but
   inert (`can_construct_potential = { always = no }`), and the mirror sync removes them from old
   saves.
8. **The Exilarch's electors** rank yeshivot by `kehillah_exilarch_geonim_order_value`, which adds
   1000 for a geonic mark. Sura and Pumbedita in 1066 lose that bonus, so they now rank by fame.
   This was not live-checked.

## Not built, held for Daniel

- **Candidacy weighting for geonic seats (14.11).** It changes succession, which is the area with
  crash history, and needs Daniel's playtest.
- **The rosh yeshiva invitations (section 8).**
- **Syphon Treasury (13.6 item 3).** It is left as vanilla's: an AI regent can use it at swing 0.
- **Baghdad in 1178 (14.13).** RESOLVED 2026-12-16: see the addendum below.
- **Slices 4-6:** the Yeshiva Visit term, book visits, and disciples and students. Each replaces
  a live system (Study at a Yeshiva, Learn Torah journeys, background enrolment). I stopped
  before them rather than leave one half-converted overnight.

## Addendum 2026-12-16: the 1178 start reworked (Daniel)

This supersedes the 1178 placements in spec 14.13 and in slice 3a above. Daniel's direction: put
the historical people where the mechanics need them, and use a nearby county "like a suburb" when
two playable leaders share one city.

| Seat in 1178 | Before | Now |
|---|---|---|
| Baghdad | Samuel ben Eli, an Academy | Samuel of Mosul (9000618), made Exilarch by the game start |
| Pumbedita (Anbar) | Nahum, an invented Gaon | Samuel ben Eli (9001122), Gaon; his academy claimed Pumbedita's succession |
| Sura (Kufa) | Yosef, an invented Gaon | Yosef, leader of a small community; the seat stands vacant |
| Jerusalem | Shlomo, the name held with the seat vacant | No community; destroyed in 1099, with no refounding |
| Damascus | Shmuel, a representative leader | Ezra ben Abraham (9001462), Gaon of Eretz HaTzvi |
| Giza, new title `d_kehillah_fustat_shamiyyin` | none | Sar Shalom ben Moses ha-Levi (9000978), the Fustat claimant |

**How it works:**
- **Exilarch.** The game start already installs a Davidic Baghdad leader as Exilarch when the
  office is empty (the 867 path). Samuel was given diplomacy 11 and an education trait. The
  office record now places him at 1178.10.2 instead of 1179.1.1.
- **Mosul.** Zakkai ha-Nasi (9001221), Davidic, already leads Mosul in 1178 with the regional
  nasi style. The rival claimant of 1174, David ben Hodaya, is not modelled.
- **Two Gaonim of Eretz HaTzvi.** Both seats hold the name `eretz_yisrael` and are seeded as
  Metivtot. The yearly check treats each seat on its own, so no new mechanism was needed. The
  academy's display name changed from "the Land of Israel" to "Eretz HaTzvi" in every bookmark.
- **Ezra's family.** His brother Sar Shalom ben Abraham (9001463) is his av bet din. Their father
  Abraham ben Mazhir (9001464) is dead. Their dates are estimates.
- **The archive title.** The Palestinian Gaonate archive title used to give Sar Shalom ben Moses
  its seat at the 1178 start, because its vacancy fell before 1178.10.1. That is fixed.
- **The Mount of Olives.** It now needs the host's quarter to be in Jerusalem, so neither Gaon in
  exile can hold it in 1178.
- **Destruction records.** I checked all 71 communities living in 1178. The Almohad losses
  already have records; Jerusalem was the only one still counted as living.
- **Bookmark.** Samuel ben Eli's bookmark entry now shows Pumbedita.
- **Generated list.** `kehillah_history_character_triggers.txt` was regenerated with the new
  characters. Another session has uncommitted work in that file, so it is not in this commit.

**Fustat's own name (2026-12-16, Daniel).** The Shamiyyin seat holds a fourth geonic name,
`land_of_israel`, shown as "the Gaonate of the Land of Israel". Damascus keeps "Eretz HaTzvi".
Historically both men claimed the same academy, so the two labels are a readability liberty. The
geonic-name triggers, the name custom loc and the Mount of Olives accept both. A fallen
`land_of_israel` seat leaves a record that a community nearby can take up, as with the others.
Another session's uncommitted rite-head election gives +20 to `eretz_yisrael` for the Yerushalmi
rite; it does not count `land_of_israel`, which favours Damascus. That may be what we want.

**Ideas for later (not built):**
- An anti-Exilarch, like an anti-pope: a rival Davidic claimant recognised by part of the world.
- The Fustat feud: Sar Shalom against Maimonides (the *Megillat Zuta* quarrel) as gameplay.
- Rival claims to one geonic name as a mechanic. Today two holders simply coexist.
- Maimonides leads Fustat in 1178, but the Geniza evidence makes Sar Shalom head of Egypt's Jews
  from 1171. Not changed.


**Live-test checklist (new 1178 game, `bm_1178_kehillah`):**
1. The bookmark screen shows Shmuel ben Eli under "Gaon, Kehillah of Pumbedita". His pin sits
   near Baghdad.
2. Samuel of Mosul leads the Kehillah of Baghdad and holds the Exilarchate.
3. Shmuel ben Eli is Gaon of Pumbedita, has a Metivta, and can host the Kallah.
4. Sura has a small yeshiva, holds the name, and its seat is vacant.
5. Ezra leads Damascus as Gaon of Eretz HaTzvi. Sar Shalom ben Moses leads the Kehillah of the
   Shamiyyin at Giza as Gaon of the Land of Israel.
6. Ezra's brother Sar Shalom is in his court.
7. Sar Shalom ben Moses does not also hold the archive title "Palestinian Gaonate".
8. Jerusalem has no community, and the ledger lists it as destroyed in 1099.
9. Neither Gaon can plan the Assembly on the Mount of Olives.
10. In 1066, Jerusalem's Gaon can still plan it.
11. error.log has no new `kehillah` lines after a month of play.
