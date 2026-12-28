**Status:** APPROVED AND BUILT in its smallest version, 2026-12-28; not linted, not played. The [implementation note](../implementation/2026-12-28-exilarchs-return.md) says what was built and where it departs from this text; where they differ, the note holds. Proposal of 2026-12-26.

**Depends on:** [a contest for a seat](2026-12-26-contest-for-a-seat.md). **Supersedes:** Restore (sections 6, 11.6) and the lapse rules (11.2) of [the Exilarchate and the Geonim](2026-12-06-exilarchate-and-geonim.md).

# The Exilarch's return

## What play showed

Faults: [the run record](../implementation/2026-12-26-lets-play-run.md).

- **The start.** David ben Hezekiah camps at Granada with claims on Baghdad and the Exilarchate; his friend Yosef ha-Nagid houses his brother Yitzhak (`kehillah_v51_bookmark_characters.txt`, `kehillah_historical_families_1066.txt`). Parnas Ezra, invented and ambitious, leads Baghdad (`baghdad_1066.txt`). Sherira leads Sura and Natan Pumbedita, invented rabbis, neither yet Gaon; the only Gaon is Elijah of Jerusalem. Baghdad is Caliph al-Qa'im's (since 1031), under Sultan Alp Arslan (since 1063) (base game, `k_mesopotamia.txt`, `k_persia.txt`).
- **Nobody remembers.** The opening says only that the brothers "took refuge in Granada" (`kehillah_david_story.0001`). Nothing ties Ezra, the academies or either ruler to the house.
- **Restore is a price list.** `kehillah_restore_exilarchate_decision`: 300 gold, 500 prestige (250 at the old seat), Greatness Well Known, the host's opinion and one Gaon's at 0. The hearing is the host's event (`kehillah_exilarch.0002`); the player read two sentences.
- **The office lapses by accident (chapter 2; 75).** `kehillah_step_down_effect` hands on only the community. `kehillah_exilarch_seat_succession_effect` and `kehillah_exilarch_yearly_effect` want the seat as the man's *primary* title; Yitzhak's stayed Granada, so the office ended as "deposed". A death would do the same.

**The sources.** Ibn Daud: about 1040 informers denounced Hezekiah to "the king", who put him in irons; two unnamed sons fled to Yosef ha-Nagid; the office ended. The Encyclopaedia Judaica: Exilarch by 1021, alive until about 1058, when his son David followed him in Baghdad. Uncertain: who the king was (older writers say the Buyids, Baghdad's masters until 1055), whether Hezekiah died in prison, whether David fled. No source I found blames the Seljuks, who came in December 1055. The mod dates the fall 1060 in the office's history (`kehillah_historical_office_titles.txt`), 1058 at game start, 1040 in Baghdad's (`kehillah_titles.txt`).

*Nasi* is a style for three seats (`kehillah_regional_nasi_male`, `kehillah_title_holders.txt`). By the eleventh century many who claimed descent from David bore it (Franklin, *AJS Review*, 2005): Daniel ben Azariah, nasi and Gaon in Jerusalem; Zakkai at Mosul (Benjamin of Tudela); Josiah ben Jesse at Damascus (al-Harizi, about 1216); the Kalonymos house at Narbonne. David ben Daniel, head of Egypt's Jews from 1082, stayed "the Nasi". I found no combined style for a Nasi who is also Nagid.

## The idea

The return is the contest for a seat, with a past. The fall leaves a real opinion on the ruler who was there, the head's character decides whether he fights or hands over the keys, and the two academy heads take sides. The sultan, as top liege, gives the seat; the caliph, as host, gives the office, in one petition that shows its reasons first. Once restored, the office stays in the House. Every Ben David who leads a community is styled Nasi.

## How it plays

September 1066. *A House in Exile* tells in David's words how his father fell. The caliph's opinion of him carries "His house fell at my court"; the sultan's does not.

January 1069. David presses the claim on Ezra: the contest, with a fourth party, the academies. Ezra, ambitious, keeps the keys. Rav Sherira writes to the board for David; Rav Natan likes Ezra better and writes for him. Ezra writes to the caliph about David's father. In autumn the sultan rules for David against a divided community: he is set over them.

David opens the petition to al-Qa'im. The window lists the reasons. Against: the caliph's opinion, lowered by the old matter and Ezra's letter; Rav Natan; "his own community resents him". For: Rav Sherira, the gift, the old seat, the sultan's regard. He would refuse. David spends a year winning the community, asks again, and is granted. *Before the Caliph* shows al-Qa'im, Sherira beside me.

1072. David steps down. The window says that Nasi Yitzhak gets Baghdad and the Exilarchate. Yitzhak leaves Granada to its next in line and rides to be confirmed.

## Rules

1. **The fall leaves an opinion.** A new, slowly fading opinion modifier. A host who refuses an Exilarch (`kehillah_exilarch_host_refuses_effect`) holds it toward him and his close kin in the House. In 1066 `kehillah_exilarch_game_start_effect` gives it, toward the office's claimants (`every_claimant`: David and Yitzhak), to a host who reigned in the year of the lapse (`title_held_years`): al-Qa'im.
2. **The academies are a fourth party.** A third agent slot in the contest's scheme, drawn from `nearby_domicile_owners`: the heads are nobody's courtiers. `kehillah_exilarch_geonim` is kept while the office is lapsed (`kehillah_exilarch_geonim_refresh_effect` empties it today). When a prince contends for the remembered seat (`kehillah_is_exilarch_seat_trigger`), each head counts for the man he likes better and can be asked to join, for the reasons of `kehillah_exilarch_ask_recognition_interaction`.
3. **The head's character answers.** The contest's rule 4 gains two answers. *Hand over the keys:* never for an ambitious, arrogant or greedy man; the contest ends as Called, and he stays my officer. *Write to the caliph:* gives or renews rule 1's modifier. Both are letters with his portrait.
4. **One petition that shows its reasons.** A character interaction with `ai_accept`. The Restore decision opens it (`open_interaction_window`, as vanilla's Petition the Head of Faith); a computer prince sends it (`run_interaction`). It replaces the decision's gates and the hidden `ai_chance` of `kehillah_exilarch.0002`. Reasons: his opinion, his Outlook (`kehillah_outlook_band_value`), each academy head, how I sit now, Greatness, the old seat, his liege's regard. Gift, favor and going in person are its options (`send_option`). After a yes: today's journey or letter, `kehillah_exilarch_host_confirms_effect`, an event for me with his portrait.
5. **The office stays in the House.** `kehillah_step_down_effect` hands the Exilarchate on with the seat when the heir passes `kehillah_davidic_heir_trigger`, as at a death; the window names who gets the office, or says it will lapse. The House's choice moves to the seat by the contest's rule 6 (`kehillah_cand_take_seat_effect`), the Exilarch's seat ranking first. Both checks ask whether he holds the seat, not whether it is primary. The other lapse rules stay.
6. **Nasi.** `kehillah_update_leader_flavor_effect` sets the existing `kehillah_regional_nasi_flag` on every male leader with `ben_david`; `kehillah_regional_nasi_male` drops its three seats. Order: the Sanhedrin's Nasi, Exilarch, Nasi, Nagid, Gaon, Rav. Nasi (priority 304) is below Nagid (305) today: Exilarch goes from 306 to 307, Nasi to 306, and a dead Nasi gets his own entry.

## Smallest playable version

**This release:** all six rules.

1. Rules 5 and 6, no new window; 5 needs the contest's rule 6.
2. Rules 1 and 4; the opening text.
3. Rules 2 and 3, with the contest's scheme.

**After the release:** pledges to an academy; an elected Exilarch's confirmation; a Bat David's style.

## Considered and not chosen

- **A second scheme to court the caliph.** The contest already takes a year.
- **A house relation** (the engine's feud). Every Ben David is one house, so Fustat's princes would inherit Baghdad's quarrel.

## Files it would touch

- **Office rules:** `kehillah_exilarch_effects.txt`, `kehillah_departure_effects.txt`, `kehillah_departure_decisions.txt`.
- **Nasi:** `kehillah_scripted_effects.txt`, `kehillah_title_holders.txt`, `kehillah_dead_leader_style_effects.txt`.
- **The past and the petition:** `kehillah_exilarch_interactions.txt`, `kehillah_exilarch_decisions.txt`, `kehillah_exilarch_events.txt`, a new opinion file, `kehillah_david_story` texts.

## How to test it

- **First probes:** `title_held_years` counts al-Qa'im's years before 1066 (else `years_as_ruler`); the agent group finds Sura's and Pumbedita's heads.
- **Debug events** (`kehillah_exilarch_debug`): set the quarrel and each head's side, force each answer, step down, kill the Exilarch.
- **Script cases:** in 1066 al-Qa'im has the modifier toward David and Yitzhak, Alp Arslan not. An Exilarch steps down, or dies, with Yitzhak of Granada as heir: a week later Yitzhak holds Baghdad and the office, Granada has another leader, nothing lapses. With an heir outside the House it lapses.
- **Seen in the game:** the petition's reasons before sending; *Before the Caliph*; the Step Down window; "Nasi Yitzhak"; a clean `error.log` that still records. Save: `exilarch-1069-baghdad`.

## Questions for Daniel

1. **Which account?** Recommended: Ibn Daud's, in David's words; his own two years end, by invention, because the caliph never confirmed him. The Seljuks are not blamed.
2. **Whose quarrel?** Recommended: the caliph's own. It fades, and dies with him.
3. **Nasi above Nagid?** Recommended: yes, as with David ben Daniel. No "Great Nasi": no source. "Nasi and Nagid" would copy Daniel ben Azariah's "nasi and Gaon".
4. **Restore's price.** Recommended: the gold becomes the gift; prestige and Greatness become reasons.
5. **Ezra.** His history file makes him ambitious, so he always fights. A steward needs other traits. Recommended: unchanged.
