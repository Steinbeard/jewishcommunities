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
- **Baghdad in 1178 (14.13).** Should Samuel ben Eli's academy carry Pumbedita's name instead of
  Anbar's representative Gaon?
- **Slices 4-6:** the Yeshiva Visit term, book visits, and disciples and students. Each replaces
  a live system (Study at a Yeshiva, Learn Torah journeys, background enrolment). I stopped
  before them rather than leave one half-converted overnight.
