# Notification audit and fixes (2026-12-28)

**Status:** built by reading only: not linted with xTiger, no unit tests run, not played. The alert bar's width, the Dayyan icon and the two new alerts are the parts to look at first in the game.

After a cold playthrough of Worms (three and a half years) and Daniel's requests: fitting icons, fewer lines about people and places the player has nothing to do with, and the rule for attacks, expulsions and persecutions elsewhere. The system of appeals was not touched, only one text and one icon.

**Counts.** Feed messages, by row of the table below: 200 kept, 13 narrowed, 2 merged, 1 removed, 6 widened and 3 new (the rule for other communities); 46 have another icon. Alerts: 43 kept, 2 new; 35 have another icon. 480 toasts: all kept.

## Addendum, 2026-12-31: why a teaching changed

"A Teaching on the Jews Changes" (`kehillah_teaching_news.0001`) now says who changed the teaching (the head of the rite, the regent who governs for him, or a council) and gives the heaviest reason in that person's outlook. An attack on a Jewish quarter in the ruler's lands is added when it counted too. `kehillah_teaching_note_decider_effect` saves the decider; when a new source is added to `kehillah_outlook_values.txt`, give the event a line for it. The background is the house of prayer of the host's faith. The odds did not change (Daniel: the calculation is fine as it is, the regent's outlook included). Checked with xTiger, not played. Console, on a Kehillah leader: `event kehillah_outlook_debug.2`. It really makes the teaching of the host's rite one step stricter, so use a test save.

## The rule for what befalls another community

`kehillah_grave_news_effect` (`common/scripted_effects/kehillah_grave_news_effects.txt`). For a player who leads a Kehillah, when the other community's leader is in his diplomatic range: a short event. Out of range: a line in the feed. The three kinds share one rest of sixty days; a second piece of news within it is a line. A player who leads no Kehillah hears nothing by this rule.

- Attacks: `kehillah_grave_news.0001` (a host), `.0002` (a rising). The line "An Attack on the Quarter", when it begins, stays a line for players in range; the event comes with the result. The letters about a preacher and about a host turning toward a town stay lines, in range only.
- Expulsions: `.0005`, new: an edict, the exiles on the road, a community scattered after an attack. Edicts against others were not told before. A ban on a whole realm is told once, by one of its communities. Leaders under the same ruler have the edict itself instead.
- Persecutions: `.0006`, new: a decree of the badge, the ghiyar or the servants (not told before), a leader converted by force, an accusation and a mob.
- The option names Send Aid if the community has asked for help and the player can answer.
- After a decree or edict the portrait on the right is the ruler. After an accusation it is the lord of the town.

Console, for a leader: `event kehillah_grave_news_debug.0001` (attack), `.0005` (edict), `.0006` (badge), `.0007` (exiles), `.0008` (accusation), `.0009` (an edict out of range: a line, no event). None of them changes anything for the community it names, except that `.0001` lends it the counts of the dead for five days.

## Item by item

| Item | Done | What, and how to see it |
|---|---|---|
| 1 Dayyan's mitre | yes | The base game's two message types are repeated in `common/messages/kehillah_realm_priest_messages.txt` with a flag; `gui/hud_notification_templates.gui` shows scales to a Kehillah leader and the mitre to anyone else. Appoint a Dayyan, look at the feed. |
| 2 to 8 Feed icons | yes | See the table. The horse is left for exiles, a scattered community and the Shtadlan setting out. No building news is sent today; the hammer and tongs wait for it. |
| 9 Alerts | yes | See the table. |
| 10 Ordained, and a class of one | yes | The class line is skipped when its one student was taught by the player. |
| 11 Messianic Anticipation | yes | One line, the day after, at the level it ended at (`kehillah_messiah.0036`). |
| 12 Far leaders | yes | `kehillah_has_dealings_trigger`: in range, and also of the same rite, realm or family, or bound by study, friendship or enmity, or nearby, or having given or taken aid or refugees. |
| 13 The quarterly day | read | A quarter's pulse and the yearly one fall on the same day. Likely on 8 December 1068: a new student, a study pair, a work and a subject mastered, an ordination with its class, an officer's season, a household joined, the Shtadlan's audience. This is read from the code, not from a log. Items 10 and the yeshiva lines remove the repeats; the others are different news and stay. |
| 14 Alerts pushed off | partly, unproven | No tutorial tip sets a priority, and a higher number is higher in the list. Screenshots show that this orders the Tips list only: the bar of icons ignores it, and shows ten at most. The bar is a box 720 wide that cuts off the rest; ours is now 936, room for thirteen. If the limit is in the engine and not in the box, this changes nothing. Crisis, expulsion, decree and seat-dispute alerts have priorities of 1480 to 1500, above all but one of the base game's (most of its own important ones have 1000). Priorities need a restart. |
| 15 Upgrade alert | yes | The base game has none for domiciles, and no trigger for "could be built". `scripts/kehillah_upgrade_alert.py` writes one from the buildings (39 upgrades); run it after changing buildings or costs. It uses listed prices, so a discount is not seen. Annexes and new buildings are not counted. |
| 16 Stopped waiting | yes | It costs nothing; the text says he holds nothing against us. |
| 17 News of an Appeal | yes, otherwise than asked | This line goes to players who were *not* asked, so it stands in no list. It names the Send Aid interaction instead. Those who are asked get "A Letter Asks for Help". |
| 18 Approbation | yes | The price is in the decision's tooltip. A refusal gives its ground: the book's argument, his opinion, renown or piety. If a player is the one asked and refuses, the author still hears nothing. |
| 19 Inspiration | yes | New alert while one waits and none is ready. An alert's click can only open the game's own windows, so it opens the character window and the text names the Learning button. |
| 20 Advice: Treasury | yes | `localization/english/replace/kehillah_treasury_advice_l_english.yml`. |
| Yeshiva | yes | No line for study pairs. A lone newcomer only from afar or of the leader's kin. A work or subject mastered only by his own disciple or kin. Ordinations of his students, students leaving and what he started are kept. |
| New books | yes | Famous works reach every rabbi and scholar. A book of our own time only from an author he has dealings with. |

**Alerts that still need art of their own.** Rulings and trials (`bet_din_overdue`, `matter_waits`, `ruling_refused`, `crisis_case`, `trial_defence`, `crisis_recovery_justice`, `crisis_recovery_reckoning`) borrow the throne: the base game has no scales among its alerts. Appeals and relief borrow the tax collector's purse; `order_waits` a hammer; `unemployed_families` and `crisis_recovery_returnees` boots.

## Feed messages

"The player it concerns" means that only the leader, author or student in question gets it. Where a name or word is filled in by the game, it stands as (name) or (...). Copies of base-game files (25 messages and toasts) are left out.

| Message | Sent by | Before: icon; audience | After: icon; audience | Verdict | Why |
|---|---|---|---|---|---|
| A Successor Is Named | `kehillah_endorse_successor_interaction` | heir; the player it concerns | same; same | kept | his succession |
| The Gaon Will Not Relent | `kehillah_exilarch_ask_recognition_interaction` | titles; the player it concerns | same; same | kept | the office, or his own request |
| Petition Declined | `kehillah_gaon_petition_interaction` | titles; the player it concerns | same; same | kept | the office, or his own request |
| The Reshut Refused | `kehillah_exilarch_grant_reshut_interaction` | titles; the player it concerns | same; same | kept | the office, or his own request |
| No Reshut | `kehillah_seek_reshut_interaction` | titles; the player it concerns | same; same | kept | the office, or his own request |
| A Defender | `kehillah_defend_community_interaction` | war; the player it concerns | same; same | kept | danger to his community |
| The Petition Overtaken | `kehillah_ask_nagid_interaction` | titles; the player it concerns | same; same | kept | the answer to his own request, or his office |
| Nothing Comes of It | `kehillah_ruler_ask_interaction` | opportunity; the player it concerns | contract; same | kept | the answer to his own request |
| The Petition Refused | `kehillah_ask_nagid_office_decision` | titles; the player it concerns | same; same | kept | the answer to his own request, or his office |
| Your Lord Has Died | `kehillah_on_death_host_news` | death_natural; the player it concerns | same; same | kept | his host's stance |
| jhs_quiet_(...)_t | `jewish_holiday_quiet_effect` | domicile_upgrade; the player it concerns | activity; same | kept | the result of a holiday he kept |
| A Gaonate Has Fallen | `kehillah_academy_scatter_geonic_effect` | learning; every player of the faith or rite | same; same | kept | rare: a Gaonate rises or falls |
| (...) | `kehillah_gaonate_tell_faith_effect` | learning; every player of the faith or rite | same; same | kept | rare: a Gaonate rises or falls |
| The Returned Are Discovered | `kehillah_anusim_discovered_effect` | religious; the player it concerns | same; same | kept | a danger to his community |
| (name) Seeks Books | `kehillah_bc_create_offer_effect` | learning; the player it concerns | same; same | kept | work offered to him |
| The Books Were Not Delivered | `kehillah_bc_fail_effect` | varies; the player it concerns | same; same | kept | work offered to him |
| The Chest Fell Short | `kehillah_budget_record_effect` | money; the player it concerns | same; same | kept | money leaving the chest |
| Kehillah Crisis: Catalyst Triggered | `kehillah_crisis_catalyst_send_notice_effect` | varies; the player it concerns | same; same | kept | danger to his community |
| Kehillah Crisis: Catalyst Triggered | `kehillah_crisis_flavor_catalyst_send_effect` | hostility; the player it concerns | same; same | kept | danger to his community |
| A Study Partnership Ends | `kehillah_chavruta_check_effect` | learning; the player it concerns | same; same | kept | his own partner |
| A Loan Repaid | `kehillah_loan_proceeds_to_seat_effect` | money; the player it concerns | same; same | kept | money in or out of the chest |
| A Bond Repudiated | `kehillah_community_loan_repudiated_effect` | money; the player it concerns | same; same | kept | money in or out of the chest |
| (...) | `kehillah_notify_rite_players_effect` | varies; the player it concerns | same; same | kept | the result of something he did |
| kehillah_ct_(...)_message_title | `kehillah_ct_post_effect` | opportunity; the player it concerns | contract; same | kept | work offered to him |
| (name) Has Stopped Waiting | `kehillah_ct_ended_effect` | opportunity; the player it concerns | contract; same | kept | says now that it costs nothing |
| The Court Takes Back Its Word | `kehillah_ct_lose_office_effect` | titles; the player it concerns | same; same | kept | work offered to him |
| [kehillah_ct_heir.GetTitledFirstName | `kehillah_ct_heir_remembers_effect` | opportunity; the player it concerns | contract; same | kept | work offered to him |
| A Favor Goes Unpaid | `kehillah_ct_heir_remembers_effect` | opportunity; the player it concerns | contract; same | kept | work offered to him |
| kehillah_moment_(...)_(...)_t | `kehillah_council_moment_set_effect` | domicile_upgrade; the player it concerns | council; same | kept | his own officers |
| kehillah_moment_greatness_(...)_t | `kehillah_council_moment_name_effect` | domicile_upgrade; the player it concerns | council; same | kept | his own officers |
| A Call for Restraint | `kehillah_seek_religious_support_monthly_effect` | religious; the player it concerns | same; same | kept | his own officers |
| kehillah_farm_grievance_(...)_t | `kehillah_farm_grievance_set_effect` | money; the player it concerns | same; same | kept | his own officers |
| kehillah_crisis_offcamera_(...).t | `kehillah_crisis_offcamera_development_effect` | hostility; the player it concerns | same; same | kept | danger to his community |
| A Crisis Begins in (name) | `kehillah_crisis_send_opening_toast_effect` | hostile; the player it concerns | same; same | kept | danger to his community |
| The Jews of (name) Are Gone | `kehillah_crisis_tell_sovereign_gone_effect` | royal_court; the player it concerns | same; same | kept | danger to his community |
| An Answer from (name) | `kehillah_crisis_ruler_tell_leader_effect` | royal_court; the player it concerns | same; same | kept | danger to his community |
| kehillah_crisis_driver_(...)_t | `kehillah_crisis_driver_notice_effect` | tension; the player it concerns | hostile; same | kept | danger to his community |
| kehillah_crisis_phase_(...)_t | `kehillah_crisis_phase_toast_effect` | varies; the player it concerns | same; same | kept | danger to his community |
| kehillah_crisis_ruler_(...)_t | `kehillah_crisis_tell_sovereign_end_effect` | royal_court; the player it concerns | same; same | kept | danger to his community |
| The Cross Is Preached | `kehillah_popular_crusade_check_effect` | war; the player it concerns | same; same | kept | danger to his community |
| The Host Marches East | `kehillah_mob_marches_east_effect` | migration; the player it concerns | war; same | kept | danger to his community |
| kehillah_decree_ruler_(...)_t | `kehillah_decree_tell_lord_effect` | royal_court; the player it concerns | same; same | kept | danger to his community |
| (...) | `kehillah_disciple_milestone_news_effect` | learning; the player it concerns | same; same | kept | his own student or teacher |
| A New Teacher | `kehillah_disciple_carry_school_effect` | learning; the player it concerns | same; same | kept | his own student or teacher |
| The Dispute Is Over | `kehillah_dispute_lapse_effect` | titles; the player it concerns | same; same | kept | his own seat |
| The Exilarchate Lapses | `kehillah_exilarch_lapse_effect` | titles; the player it concerns | same; same | kept | the office, or his own request |
| (...) | `kehillah_exilarch_announce_effect` | titles; the player it concerns | same; same | kept | the office, or his own request |
| No Sovereign to Confirm | `kehillah_exilarch_seek_confirmation_effect` | titles; the player it concerns | same; same | kept | the office, or his own request |
| Put Off | `kehillah_exilarch_host_defers_effect` | titles; the player it concerns | same; same | kept | the office, or his own request |
| The Exilarch's Dues | `kehillah_exilarch_reshut_effect` | money; the player it concerns | same; same | kept | the office, or his own request |
| Confirmed as Gaon | `kehillah_exilarch_confirm_gaon_effect` | titles; the player it concerns | same; same | kept | the office, or his own request |
| The Exilarch Refuses | `kehillah_exilarch_refuse_gaon_effect` | titles; the player it concerns | same; same | kept | the office, or his own request |
| A Gaon Defies the Exilarch | `kehillah_gaon_set_withholding_effect` | titles; every Rabbanite | same; Rabbanites with dealings with the Gaon, and the Exilarch | narrowed | a quarrel far away |
| A Gaon Reconciled | `kehillah_gaon_set_withholding_effect` | titles; every Rabbanite | same; Rabbanites with dealings with the Gaon, and the Exilarch | narrowed | a quarrel far away |
| The Books Are Unpacked | `kehillah_exiles_unpack_books_effect` | domicile_upgrade; the player it concerns | learning; same | kept | his own people |
| Gold Taken from Our Chest | `kehillah_expulsion_depart_effect` | money; the player it concerns | same; same | kept | danger to his community |
| The Jews Have Left | `kehillah_expulsion_depart_effect` | migration; the player it concerns | guest; same | kept | danger to his community |
| (...)_t(...) | `kehillah_flavor_toast_send_effect` | varies; the player it concerns | same; same | kept | the result of his own act |
| A Head of the Rite | `kehillah_gaonate_grant_effect` | religious; every player of the faith or rite | same; same | kept | rare: the office changes hands |
| The Office of the Gaon | `kehillah_gaonate_establish_office_effect` | titles; every player of the faith or rite | same; same | kept | rare: the office changes hands |
| A Preacher at Court | `kehillah_grave_news_preacher_effect` | religious; the player it concerns | same; same | kept | his host's stance |
| A Notable Joins the Community | `kehillah_historical_settle_effect` | migration; the player it concerns | guest; same | kept | his own community |
| A Home Community | `kehillah_home_join_effect` | migration; the player it concerns | guest; same | kept | his own community, or money leaving his purse |
| Our Tithe | `kehillah_home_yearly_effect` | money; the player it concerns | same; same | kept | his own community, or money leaving his purse |
| A Charter Revised | `kehillah_refresh_charter_state_cache_effect` | law; the player it concerns | same; same | kept | his host's stance |
| A Charter Revised | `kehillah_refresh_charter_state_cache_effect` | law; the player it concerns | same; same | kept | his host's stance |
| A Charter Revised | `kehillah_refresh_charter_state_cache_effect` | law; the player it concerns | same; same | kept | his host's stance |
| A New Household | `kehillah_household_refresh_effect` | migration; the player it concerns | guest; same | kept | his own community |
| A Family Leaves | `kehillah_household_recruit_effect` | migration; the player it concerns | guest; same | kept | his own community |
| (...) | `kehillah_household_announce_effect` | migration; the player it concerns | guest; same | kept | his own community |
| New Arrivals in the Quarter | `kehillah_household_leave_effect` | migration; the player it concerns | guest; same | kept | his own community |
| kehillah_iberia_push_(...)_t | `kehillah_iberia_struggle_notice_effect` | varies; the player it concerns | same; same | kept | the struggle he is in |
| An Invitation to Settle | `kehillah_invitation_issue_effect` | migration; the player it concerns | diplomacy; same | kept | he sent the envoy |
| The Invitation Answered | `kehillah_invitation_answered_effect` | migration; the player it concerns | diplomacy; same | kept | he sent the envoy |
| The Shtadlan Sets Out | `kehillah_seek_invitation_monthly_effect` | migration; the player it concerns | same; same | kept | he sent the envoy |
| An Audience Granted | `kehillah_seek_invitation_audience_effect` | migration; the player it concerns | diplomacy; same | kept | he sent the envoy |
| An Audience Refused | `kehillah_seek_invitation_audience_effect` | migration; the player it concerns | diplomacy; same | kept | he sent the envoy |
| A High Priest in Jerusalem | `kehillah_kohen_gadol_restore_effect` | religious; every player of the faith or rite | same; same | kept | rare, and all Israel hears it |
| kehillah_news_kohen_gadol_(...)_t | `kehillah_kohen_gadol_tell_effect` | varies; every player of the faith or rite | same; same | kept | rare, and all Israel hears it |
| No High Priest in Jerusalem | `kehillah_kohen_gadol_lapse_effect` | religious; every player of the faith or rite | same; same | kept | rare, and all Israel hears it |
| A New Kohen Gadol | `kehillah_kohen_gadol_tell_passed_effect` | religious; every player of the faith or rite | same; same | kept | rare, and all Israel hears it |
| Families Leave the Quarter | `kehillah_leave_go_effect` | migration; the player it concerns | guest; same | kept | his own community |
| (name) Finishes a Book | `kehillah_ledger_news_announce_effect` | learning; every rabbi and scholar of the faith | same; famous works, and authors he has dealings with | narrowed | AI authors far away |
| A Book Laid to Rest | `kehillah_lib_genizah_effect` | learning; the player it concerns | same; same | kept | his own library or books |
| (...) Interrupted | `kehillah_study_torah_monthly_effect` | learning; the player it concerns | same; same | kept | his own library or books |
| kehillah_ledger_msg_watch_(...)_t | `kehillah_ledger_tell_watchers_effect` | learning; the player it concerns | same; same | kept | his own library or books |
| A Book Burned | `kehillah_machloket_denunciation_effect` | learning; the player it concerns | same; same | kept | his own books |
| kehillah_reading_notice_(...)_(...) | `kehillah_reading_send_notice_effect` | varies; the player it concerns | same; same | kept | his own study |
| Messianic Anticipation: (...) | `kehillah_antic_raise_effect` | religious; the player it concerns | same; one line, the day after, at the level it ended at | merged | three lines came on one day |
| (name) Is Now (...) | `kehillah_ms_tell_level_effect` | religious; the player it concerns | same; same | kept | his own region |
| (name) Fights for Jerusalem | `kehillah_ms_marches_effect` | religious; the player it concerns | same; same | kept | his own region |
| A Man Says That He Is the Messiah | `kehillah_ms_call_effect` | religious; the player it concerns | same; same | kept | his own region |
| A Household Leaves to Follow (name) | `kehillah_ms_household_goes_effect` | migration; the player it concerns | guest; same | kept | his own region |
| Followers of (name) Settle Here | `kehillah_ms_settlers_effect` | migration; the player it concerns | guest; same | kept | his own region |
| kehillah_ms_lord_(...)_t | `kehillah_ms_lord_told_effect` | religious; the player it concerns | same; same | kept | his own region |
| (name) Is Banned | `kehillah_ms_banned_effect` | religious; the player it concerns | same; same | kept | his own region |
| (name) Is Known in Many Lands | `kehillah_ms_far_known_effect` | religious; the player it concerns | same; same | kept | his own region |
| The Whole World Speaks of (name) | `kehillah_ms_world_known_effect` | religious; the player it concerns | same; same | kept | his own region |
| kehillah_ms_head_(...)_t | `kehillah_ms_head_speaks_effect` | religious; the player it concerns | same; same | kept | his own region |
| What Became of (name) | `kehillah_ms_end_line_effect` | religious; the player it concerns | same; same | kept | his own region |
| The Host Draws Nearer | `kehillah_mob_report_position_effect` | tension; the player it concerns | hostile; same | kept | danger to his community |
| News of an Appeal | `kehillah_aid_open_need_effect` | money; the player it concerns | same; same | kept | says now where to answer |
| (name) Has Answered Us | `kehillah_aid_deliver_effect` | money; the player it concerns | same; same | kept | an appeal he is part of, or near |
| A Captive Redeemed | `kehillah_aid_complete_effect` | money; the player it concerns | same; same | kept | an appeal he is part of, or near |
| Named Patron | `kehillah_aid_complete_effect` | money; the player it concerns | same; same | kept | an appeal he is part of, or near |
| (...) | `kehillah_aid_tell_givers_effect` | money; the player it concerns | same; same | kept | an appeal he is part of, or near |
| kehillah_aid_(...)_t | `kehillah_aid_tell_pins_effect` | money; the player it concerns | same; same | kept | an appeal he is part of, or near |
| kehillah_aid_(...)_t | `kehillah_aid_lapse_effect` | money; the player it concerns | same; same | kept | an appeal he is part of, or near |
| Our Appeal Is Closed | `kehillah_aid_lapse_effect` | money; the player it concerns | same; same | kept | an appeal he is part of, or near |
| Our Poor Go Hungry | `kehillah_aid_quarterly_effect` | money; the player it concerns | same; same | kept | an appeal he is part of, or near |
| An Appeal Goes Out in Our Name | `kehillah_aid_crisis_need_effect` | money; the player it concerns | same; same | kept | an appeal he is part of, or near |
| A Letter Asks for Help | `kehillah_ap_post_effect` | money; the player it concerns | same; same | kept | an appeal he is part of, or near |
| (name) Had No Answer | `kehillah_ap_ended_effect` | opportunity; the player it concerns | contract; same | kept | an appeal he is part of, or near |
| The Gold Comes Home | `kehillah_ap_ended_effect` | money; the player it concerns | same; same | kept | an appeal he is part of, or near |
| Named (...) | `kehillah_nagid_appoint_effect` | titles; the player it concerns | same; same | kept | the answer to his own request, or his office |
| Dismissed | `kehillah_nagid_dismiss_effect` | titles; the player it concerns | same; same | kept | the answer to his own request, or his office |
| The Office Abolished | `kehillah_nagid_abolish_effect` | titles; the player it concerns | same; same | kept | the answer to his own request, or his office |
| No Longer Head of the Jews | `kehillah_nagid_lost_notice_effect` | titles; the player it concerns | same; same | kept | the answer to his own request, or his office |
| Named (...) | `kehillah_nagid_set_service_effect` | titles; the player it concerns | same; same | kept | the answer to his own request, or his office |
| kehillah_ledger_msg_watch_(...)_t | `kehillah_ledger_tell_watchers_book_effect` | learning; the player it concerns | same; same | kept | his own library or books |
| A Book Laid to Rest | `kehillah_lib_genizah_book_effect` | learning; the player it concerns | same; same | kept | his own library or books |
| A Book Burned | `kehillah_machloket_denunciation_book_effect` | learning; the player it concerns | same; same | kept | his own library or books |
| kehillah_sefer_msg_standing_(...)_t | `kehillah_standing_announce_book_effect` | learning; the player it concerns | same; same | kept | his own library or books |
| The Ruler Grows Warmer | `kehillah_host_outlook_watch_effect` | diplomacy; the player it concerns | same; same | kept | his host's stance |
| The Ruler Grows Colder | `kehillah_host_outlook_watch_effect` | diplomacy; the player it concerns | same; same | kept | his host's stance |
| Another Envoy Before Him | `kehillah_shtadlan_audience_yearly_effect` | diplomacy; the player it concerns | same; same | kept | his host's stance |
| The Lord Is Moved | `kehillah_shtadlan_audience_yearly_effect` | diplomacy; the player it concerns | same; same | kept | his host's stance |
| The Lord Is Unmoved | `kehillah_shtadlan_audience_yearly_effect` | diplomacy; the player it concerns | same; same | kept | his host's stance |
| A Learned Exchange | `kehillah_learned_exchange_yearly_effect` | diplomacy; the player it concerns | same; same | kept | his host's stance |
| The Clergy Unmoved | `kehillah_learned_exchange_yearly_effect` | diplomacy; the player it concerns | same; same | kept | his host's stance |
| kehillah_band_change_(...)_title | `kehillah_update_pillar_band_effect` | tier_up; the player it concerns | same; same | kept | the state of his community |
| kehillah_band_change_(...)_title | `kehillah_update_pillar_band_effect` | tier_down; the player it concerns | same; same | kept | the state of his community |
| kehillah_study_opened_(...)_t | `kehillah_rite_tenet_opens_effect` | learning; the player it concerns | same; same | kept | his own study |
| kehillah_resent_(...)_t | `kehillah_resentment_raise_effect` | religious; the player it concerns | same; same | kept | danger to his community |
| (...) | `kehillah_revolt_notify_effect` | war; the player it concerns | same; same | kept | war in range |
| Arms in the Jewish Quarter | `kehillah_revolt_prepare_effect` | war; the player it concerns | same; same | kept | war in range |
| A Jewish Town | `kehillah_majority_convert_county_effect` | religious; the player it concerns | same; same | kept | war in range |
| Nothing Comes of It | `kehillah_ask_broken_effect` | opportunity; the player it concerns | contract; same | kept | the answer to his own request |
| The Sanhedrin Restored | `kehillah_sanhedrin_restore_effect` | religious; every player of the faith or rite | same; same | kept | rare, and all Israel hears it |
| The Sanhedrin Lapses | `kehillah_sanhedrin_lapse_effect` | religious; every player of the faith or rite | same; same | kept | rare, and all Israel hears it |
| kehillah_hc_news_(...)_t | `kehillah_hc_tell_rite_effect` | varies; every player of the faith or rite | same; same | kept | rare, and all Israel hears it |
| All Israel Keeps One Ruling | `kehillah_hc_check_undivided_effect` | religious; every player of the faith or rite | same; same | kept | rare, and all Israel hears it |
| A Rite Divides Over the Sanhedrin | `kehillah_hc_split_effect` | religious; every player of the faith or rite | same; same | kept | rare, and all Israel hears it |
| My Seat Is Claimed | `kehillah_press_community_claim_effect` | titles; the player it concerns | same; same | kept | his own seat |
| A Claim on My Seat | `kehillah_seat_claims_tell_holder_effect` | titles; the player it concerns | same; same | kept | his own seat |
| kehillah_sefer_msg_standing_(...)_t | `kehillah_standing_announce_effect` | learning; the player it concerns | same; same | kept | his own books |
| (...) | `kehillah_notify_communities_of_policy_change_effect` | varies; the player it concerns | same; same | kept | his host's stance |
| Your Teacher Has Left You | `kehillah_study_teacher_left_message_effect` | learning; the player it concerns | same; same | kept | his own study |
| (...) Canceled | `kehillah_visit_leave_effect` | learning; the player it concerns | same; same | kept | his own study |
| A School of Scholarship | `kehillah_school_record_teaching_effect` | learning; the player it concerns | same; same | kept | his own study |
| A Teaching on the Jews Changes | `kehillah_rite_teaching_changed_effect` | religious; the player it concerns | same; same | kept | his host's stance |
| The Temple Is Finished | `kehillah_tr_begin_effect` | religious; every player of the faith or rite | same; same | kept | rare, and all Israel hears it |
| A High Priest Is Called | `kehillah_tr_tell_next_effect` | religious; every player of the faith or rite | same; same | kept | rare, and all Israel hears it |
| The Altar Is Next | `kehillah_tr_tell_next_effect` | religious; every player of the faith or rite | same; same | kept | rare, and all Israel hears it |
| The First Service Is Planned | `kehillah_tr_tell_next_effect` | religious; every player of the faith or rite | same; same | kept | rare, and all Israel hears it |
| Letters Go Out from Jerusalem | `kehillah_tr_tell_pilgrims_effect` | religious; every player of the faith or rite | same; same | kept | rare, and all Israel hears it |
| The Temple Is No Longer Mine | `kehillah_tr_tell_stopped_effect` | religious; every player of the faith or rite | same; same | kept | rare, and all Israel hears it |
| No High Priest Is Seated | `kehillah_tr_tell_not_seated_effect` | religious; every player of the faith or rite | same; same | kept | rare, and all Israel hears it |
| kehillah_trial_ruler_(...)_t | `kehillah_trial_verdict_start_effect` | royal_court; the player it concerns | same; same | kept | danger to his community |
| Families from the Road | `kehillah_wanderer_join_effect` | migration; the player it concerns | guest; same | kept | his own community |
| (name) Was Asking about Us | `kehillah_ct_elsewhere_caught_effect` | opportunity; the player it concerns | contract; same | kept | work offered to him |
| The Yeshiva Grows | `kehillah_yeshiva_check_tier_effect` | tier_up; the player it concerns | same; same | kept | his own yeshiva |
| Home from the Yeshiva | `kehillah_yeshiva_graduation_effect` | learning; the player it concerns | same; same | kept | his own yeshiva |
| The Graduating Class | `kehillah_yeshiva_graduation_effect` | learning; the player it concerns | same; not for a class of the one student he taught | merged | he has just read of that ordination |
| Home with Semicha | `kehillah_yeshiva_graduate_effect` | learning; the player it concerns | same; same | kept | his own yeshiva |
| New Students | `kehillah_yeshiva_newcomer_news_effect` | guest; the player it concerns | same; same | kept | his own yeshiva |
| A New Student | `kehillah_yeshiva_newcomer_news_effect` | guest; the player it concerns | same; only a student from afar or the leader's kin | narrowed | a local boy joining is routine |
| New Chavrutot | `kehillah_yeshiva_newcomer_news_effect` | friend; the player it concerns | learning; nobody | removed | pairs are routine; a player gets his own partner by event |
| A Work Mastered | `kehillah_yeshiva_record_work_effect` | learning; the player it concerns | same; only the leader's own disciple or kin | narrowed | other students' progress is routine |
| A Subject Mastered | `kehillah_yeshiva_track_mastery_news_effect` | learning; the player it concerns | same; only the leader's own disciple or kin | narrowed | other students' progress is routine |
| The petition is refused | `kehillah_anusim.0010` | religious; the player it concerns | same; same | kept | a danger to his community |
| Plans Called Off | `kehillah_crisis_hosting.0001` | activity; the player it concerns | same; same | kept | danger to his community |
| The Agitator's Fate | `kehillah_crisis_justice.0100` | diplomacy; the player it concerns | same; same | kept | danger to his community |
| His past catches up with him | `kehillah_crisis_race.0110` | tension; the player it concerns | hostile; same | kept | danger to his community |
| We are caught asking | `kehillah_crisis_race.0110` | tension; the player it concerns | hostile; same | kept | danger to his community |
| The Lord Sends His Men | `kehillah_crisis_race.0210` | royal_court; the player it concerns | same; same | kept | danger to his community |
| The Lord Refuses | `kehillah_crisis_race.0210` | royal_court; the player it concerns | same; same | kept | danger to his community |
| The Lord Will Not Seal It | `kehillah_decree.0100` | royal_court; the player it concerns | same; same | kept | danger to his community |
| The Lord Relents | `kehillah_decree.0110` | royal_court; the player it concerns | same; same | kept | danger to his community |
| The Lord Refuses | `kehillah_decree.0110` | royal_court; the player it concerns | same; same | kept | danger to his community |
| My Offer Is Refused | `kehillah_dispute.0030` | titles; the player it concerns | same; same | kept | his own seat |
| My Appeal Is Turned Away | `kehillah_dispute.0040` | titles; the player it concerns | same; same | kept | his own seat |
| I Have Lost the Dispute | `kehillah_dispute.0072` | titles; the player it concerns | same; same | kept | his own seat |
| I Keep the Seat | `kehillah_dispute.0073` | titles; the player it concerns | same; same | kept | his own seat |
| The Petition Refused | `kehillah_exilarch.0002` | titles; the player it concerns | same; same | kept | the office, or his own request |
| No Gate Opened | `kehillah_expulsion.0023` | domicile_upgrade; the player it concerns | diplomacy; same | kept | danger to his community |
| The Gate Is Shut | `kehillah_expulsion.0023` | domicile_upgrade; the player it concerns | diplomacy; same | kept | danger to his community |
| A Teacher for the Visit | `kehillah_learn_torah_journey.0032` | guest; the player it concerns | same; same | kept | his own study |
| { | `kehillah_messiah.0079` | religious; the player it concerns | same; same | kept | his own region |
| Too Late | `kehillah_mob.0020` | tension; the player it concerns | hostile; same | kept | danger to his community |
| Confirmation Withheld | `kehillah_nagid.0001` | titles; the player it concerns | same; same | kept | the answer to his own request, or his office |
| The Petition Refused | `kehillah_nagid.0002` | titles; the player it concerns | same; same | kept | the answer to his own request, or his office |
| We Remember (name) | `kehillah_record.0005` | religious; the player it concerns | same; same | kept | his own teacher |
| Nothing Comes of It | `kehillah_ask.0104` | opportunity; the player it concerns | contract; same | kept | the answer to his own request |
| A Former Leader Takes to the Road | `kehillah_seat_claims.0010` | titles; the player it concerns | same; same | kept | his own seat |
| A She'elah Answered | `kehillah_sheelah.0003` | religious; the player it concerns | same; same | kept | an answer he gave |
| A New Leader Takes Office | `kehillah_succession_notice.0001` | titles; the player it concerns | same; same | kept | his own seat |
| The Petition Refused | `kehillah_synod.0006` | law; the player it concerns | same; same | kept | the answer to his own request |
| Work on the Temple Begins | `kehillah_temple_rebuilt.0041` | religious; every player of the faith or rite | same; same | kept | rare, and all Israel hears it |
| Work on the Temple Did Not Begin | `kehillah_temple_rebuilt.0041` | religious; every player of the faith or rite | same; same | kept | rare, and all Israel hears it |
| (name)'s Own Gold | `kehillah_treasury.2` | money; the player it concerns | same; same | kept | money in or out of the chest |
| A new leader of a community | `kehillah_on_title_gain` | titles; players in range | same; players in range with dealings | narrowed | al-Gharbiya is nothing to Worms |
| A new yeshiva | `kehillah_found_yeshiva_effect` | learning; players in range | same; players in range with dealings | narrowed | the same |
| A yeshiva grows | `kehillah_yeshiva_check_tier_effect` | learning; players in range | same; players in range with dealings | narrowed | the same |
| A ruling worth copying | `kehillah_bet_din events` | law; players in range | same; players in range with dealings | narrowed | the same |
| The Exiles Settle | `kehillah_found_community path` | migration; players in range | guest; players in range with dealings | narrowed | the same |
| A community in crisis | `kehillah_update_pillar_band_effect` | tension; players in range | hostile; players in range with dealings | narrowed | the same |
| A Fallen House Gathers Its People | `kehillah_fallen_realm_found_effect` | migration; players in range | guest; players in range with dealings | narrowed | the same |
| A New Community | `kehillah_notify_founding_players_effect` | migration; neighbours and the mother community | guest; same | kept | already narrow |
| A Preacher of the Cross / An Accusation Spreads | `kehillah_crisis_activate_attack_effect` | war; players in range | same; same | kept | danger near |
| The Host Moves On | `kehillah_mob_retarget_effect` | war; players in range | same; same | kept | danger near |
| An Attack on the Quarter (it begins) | `kehillah_mob_tick_effect` | war; players in range | same; same | kept | the event comes when it is over |
| After the Attack on the Quarter | `kehillah_pogrom_effect` | war; event in range, nothing outside | same; event in range, line outside | widened | the rule of 28 December |
| The Rising Turns on the Jews | `kehillah_popular_rising_strike_effect` | war; event in range, nothing outside | same; event in range, line outside | widened | the rule of 28 December |
| An Edict of Expulsion | `kehillah_expulsion_start_effect` | none; nobody | law; event in range, line outside | new | the rule of 28 December |
| The Jews Are Banned (a whole realm) | `kehillah_expulsion_proclaim_effect` | none; nobody | law; once: event in range, line outside | new | the rule of 28 December |
| Exiles on the Road | `kehillah_departure_to_the_road_effect` | migration; players in range, a line | same; event in range, line outside | widened | the rule of 28 December |
| A Community Scattered | `kehillah_dissolve_community_effect` | migration; players in range, a line | same; event in range, line outside | widened | the rule of 28 December |
| Badge, ghiyar or servants' decree on another community | `kehillah_decree_activate_effect` | none; nobody | law; event in range, line outside | new | the rule of 28 December |
| A Leader Forced to Convert | `kehillah_conversion.0001` | religious; players in range, a line | same; event in range, line outside | widened | the rule of 28 December |
| An Accusation and a Mob | `kehillah_accusation_riot_effect` | prison; players in range, a line | same; event in range, line outside | widened | the rule of 28 December |
| Arms and risings of Jews | `kehillah_revolt_notify_effect` | war; players in range | same; same | kept | war near |
| A charter revised (another community) | `kehillah_notify_realm_players_effect` | law; players in the same realm | same; same | kept | his own sovereign |
| A new Dayyan | base game, on appointment | bishop; the leader | law; same | kept | his own officer; the base game's mitre stays for other realms |
| An inspiration (toast) | `kehillah_spark_toast_effect` | generic_good_effect; the writer | inspiration; same | kept | a click opens the Learning window |

## Alerts

Tutorial tips are included. The mod's copies of the base game's inheritance alerts are left out.

| Alert (`action_kehillah_...`) | Before: icon, priority | After: icon, priority | Verdict |
|---|---|---|---|
| `bet_din_invitation` | invited_to_activity, - | same, - | kept |
| `bet_din_overdue` | can_host_activity, 350 | has_unopened_court_event, 350 | kept |
| `staff_business` | take_decision, 170 | empty_council_position, 170 | kept |
| `expand_crafts` | take_decision, 90 | trade_post_green, 90 | kept |
| `upgrade_affordable` | none | plan_great_project, 40 | new |
| `harsh_charter` | take_decision, 200 | lifestyle_diplo, 200 | kept |
| `contract_offers` | take_decision, 60 | contract, 60 | kept |
| `appeal_waits` | take_decision, 70 | tax_collector, 70 | kept |
| `crisis_prepare` | take_decision, 105 | being_raided, 1490 | kept |
| `crisis_protect` | take_decision, 105 | being_raided, 1490 | kept |
| `crisis_case` | take_decision, 105 | has_open_court_event, 1490 | kept |
| `crisis_armed_protect` | take_decision, 105 | being_raided, 1490 | kept |
| `crisis_armed_defend` | take_decision, 105 | lifestyle_martial, 1490 | kept |
| `crisis_armed_parley` | take_decision, 105 | lifestyle_diplo, 1490 | kept |
| `crisis_recovery_relief` | take_decision, 105 | tax_collector, 1490 | kept |
| `crisis_recovery_reckoning` | take_decision, 105 | has_open_court_event, 1490 | kept |
| `crisis_recovery_books` | take_decision, 105 | lifestyle_learning, 1490 | kept |
| `crisis_recovery_justice` | take_decision, 105 | has_open_court_event, 1490 | kept |
| `crisis_recovery_captives` | take_decision, 105 | tax_collector, 1490 | kept |
| `crisis_recovery_returnees` | take_decision, 105 | lifestyle_wanderer, 1490 | kept |
| `trial_defence` | take_decision, 105 | has_open_court_event, 1490 | kept |
| `trial_protect` | take_decision, 105 | being_raided, 1490 | kept |
| `trial_books` | take_decision, 105 | lifestyle_learning, 1490 | kept |
| `decree_answer` | take_decision, 105 | lifestyle_diplo, 1490 | kept |
| `active_crisis` | dangerous_ftargeting_me, 100 | same, 1500 | kept |
| `active_expulsion` | dangerous_ftargeting_me, 100 | migration, 1500 | kept |
| `dispute_head` | take_decision, 110 | nominate_successor, 1480 | kept |
| `dispute_claimant` | take_decision, 110 | nominate_successor, 1480 | kept |
| `choose_leadership_style` | lifestyle_stewarship, 250 | same, 250 | kept |
| `unemployed_families` | take_decision, 180 | lifestyle_wanderer, 180 | kept |
| `library_missing_foundations` | kehillah_missing_books, 120 | same, 120 | kept |
| `map_mode_advice` | generic_reactive_advice, - | same, - | kept |
| `matter_waits` | can_host_activity, 300 | has_open_court_event, 300 | kept |
| `ruling_refused` | take_decision, 250 | has_unopened_court_event, 250 | kept |
| `appeal_for_aid` | take_decision, 120 | tax_collector, 120 | kept |
| `ask_nagid` | take_decision, 200 | lifestyle_diplo, 200 | kept |
| `order_waits` | take_decision, 170 | contribute_to_great_project, 170 | kept |
| `review_community_safety` | being_raided, 250 | same, 250 | kept |
| `seat_in_the_land` | take_decision, 240 | nominate_successor, 240 | kept |
| `seat_soon_open` | take_decision, 230 | nominate_successor, 230 | kept |
| `seek_semicha` | can_host_activity, 105 | lifestyle_learning, 105 | kept |
| `spark_ready` | take_decision, 120 | inspiration, 120 | kept |
| `spark_waits` | none | inspiration, 30 | new; since 2026-12-31 a click opens the Inspirations tab, through a button laid over the alert in `gui/hud_notification_templates.gui` (matched by its label) |
| `welcome_advice` | generic_reactive_advice, - | same, - | kept |
| `road_advice` | generic_reactive_advice, - | same, - | kept |

## Toasts

All kept: nearly every one is the result of a roll, a choice or something the player started. They were looked over by file, not judged one by one.

| File | Toasts |
|---|---|
| `ep3_laamp_decision_events` | 42 |
| `jewish_holiday_scene_effects` | 4 |
| `jewish_holiday_scene_events` | 12 |
| `kehillah_accusation_events` | 7 |
| `kehillah_ancestral_tombs` | 2 |
| `kehillah_anusim_events` | 1 |
| `kehillah_appeal_effects` | 3 |
| `kehillah_bet_din_benches_effects` | 3 |
| `kehillah_bet_din_benches_events` | 3 |
| `kehillah_book_merchant_events` | 3 |
| `kehillah_cherem_effects` | 2 |
| `kehillah_cherem_on_actions` | 1 |
| `kehillah_commenda_effects` | 3 |
| `kehillah_community_loan_effects` | 1 |
| `kehillah_contract_more_effects` | 2 |
| `kehillah_contract_story_effects` | 2 |
| `kehillah_court_events` | 4 |
| `kehillah_court_response_effects` | 1 |
| `kehillah_crisis_act_events` | 1 |
| `kehillah_crisis_events` | 41 |
| `kehillah_crisis_phase_measure_effects` | 32 |
| `kehillah_crisis_race_events` | 10 |
| `kehillah_crisis_recommendation_effects` | 2 |
| `kehillah_crisis_recovery_events` | 2 |
| `kehillah_crusade_effects` | 2 |
| `kehillah_days_effects` | 2 |
| `kehillah_days_events` | 37 |
| `kehillah_demand_repayment_interactions` | 2 |
| `kehillah_din_ruling_cases_extra_a_effects` | 9 |
| `kehillah_din_ruling_cases_extra_e_effects` | 15 |
| `kehillah_dispute_events` | 12 |
| `kehillah_earnings_effects` | 1 |
| `kehillah_eldad_events` | 6 |
| `kehillah_enforce_bond_interactions` | 2 |
| `kehillah_faith_practice_effects` | 2 |
| `kehillah_faith_practice_events` | 2 |
| `kehillah_favour_contract_events` | 10 |
| `kehillah_feast_table_events` | 13 |
| `kehillah_granada_events` | 7 |
| `kehillah_host_arrest_effects` | 1 |
| `kehillah_jewish_culture_dynamics_effects` | 1 |
| `kehillah_job_coin_effects` | 2 |
| `kehillah_job_effects` | 10 |
| `kehillah_kosher_bp3_journey_events` | 1 |
| `kehillah_kosher_ep3_laamp_events` | 4 |
| `kehillah_kosher_feast_default_events` | 4 |
| `kehillah_kosher_hunt_events` | 1 |
| `kehillah_kosher_tour_events` | 6 |
| `kehillah_language_effects` | 1 |
| `kehillah_learned_work_effects` | 5 |
| `kehillah_loan_repay_override` | 2 |
| `kehillah_loan_repudiate_override` | 1 |
| `kehillah_messiah_events` | 4 |
| `kehillah_messiah_legitimacy_effects` | 1 |
| `kehillah_messiah_movement_effects` | 2 |
| `kehillah_messiah_ruler_events` | 4 |
| `kehillah_mob_events` | 6 |
| `kehillah_motion_effects` | 1 |
| `kehillah_open_book_generated_effects` | 3 |
| `kehillah_physician_interactions` | 2 |
| `kehillah_pogrom_scene_effects` | 1 |
| `kehillah_posts_effects` | 45 |
| `kehillah_rambam_story_events` | 4 |
| `kehillah_reading_depth_effects` | 1 |
| `kehillah_reading_depth_events` | 2 |
| `kehillah_reception_effects` | 1 |
| `kehillah_record_effects` | 2 |
| `kehillah_review_effects` | 2 |
| `kehillah_revival_effects` | 1 |
| `kehillah_ruler_ask_effects` | 2 |
| `kehillah_sanhedrin_decisions` | 2 |
| `kehillah_sanhedrin_effects` | 1 |
| `kehillah_sanhedrin_rites_effects` | 1 |
| `kehillah_sanhedrin_road_effects` | 1 |
| `kehillah_sefer_effects` | 1 |
| `kehillah_sefer_events` | 1 |
| `kehillah_sefer_yeshiva_effects` | 1 |
| `kehillah_sent_man_effects` | 1 |
| `kehillah_sheelah_effects` | 1 |
| `kehillah_study_course_events` | 18 |
| `kehillah_vanilla_council_overrides` | 3 |
| `kehillah_visit_effects` | 2 |
| `kehillah_work_elsewhere_effects` | 1 |
| `kehillah_work_events` | 2 |
| `kehillah_work_more_events` | 4 |
| `kehillah_writing_effects` | 1 |
| `kehillah_writing_events` | 2 |
| `kehillah_writing_spark_generated_effects` | 1 |
| `kehillah_yeshiva_events` | 2 |
| `kehillah_yeshiva_poi` | 1 |
| `kehillah_yeshiva_term_effects` | 2 |
| `tgp_china_ministry_events` | 2 |
