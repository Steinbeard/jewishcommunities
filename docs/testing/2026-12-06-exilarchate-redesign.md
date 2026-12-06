# Exilarchate redesign (spec section 11): live test, 2026-12-06

- **Setup:** bookmark 867 (`bm_867_kehillah`), playing the Kehillah of Baghdad.
- **Run:** a fresh instance, driven with console run files and the debug events `kehillah_exilarch_debug.4` / `.5` / `.6`.
- **Lint:** ck3-tiger matches the baseline (`keys_final.txt`).

## Passed

| Step | What happened |
|---|---|
| Game start | Yehuda is installed and confirmed. His host is Caliph al-Mu'tazz (e_arabia). |
| Geonim of the Exile | The list holds Amram (Sura) and Mattithiah (Pumbedita). They are electors from the next election rebuild, about a month in, alongside the Exilarch. |
| Exilarch dies (debug.6) | `on_death` finds a Davidic primary heir, so the office does not lapse. The death screen shows both titles passing to Zakkai, "elected by the House of David". |
| Seat check (.0100, day 3) | Zakkai holds both titles and is awaiting confirmation, in succession mode. The pending global is set and "The House Has Chosen" is announced. |
| Road to Court (.0040) | The player sees three options. The gift tooltips show the amounts (60 gold lavish). |
| Journey | "In person" opens the travel planner to Samarra (21 days). On arrival `.0041` opens the audience. The AI caliph confirms him, takes the lavish gift (66 → 6 gold) and names him Nagid. The installation (.0030) follows. |
| Minor heir | Zakkai dies. The only prince, Natronai (15), takes both titles. |
| Letter + defer | Natronai chooses a letter, then the host defers (forced from the console). He keeps the title and stays awaiting. `deferred` is set, pending is cleared, and "Put Off" is shown. The scheduled letter audience does not fire. |
| Yearly pulse | While deferred it does nothing. With the deferral removed, he seeks again (.0040). |
| Refuse | Forced from the console. The office lapses ("refused"), the title is destroyed and the seat law is removed. "The Exilarchate Lapses" is shown. |
| Restore, refused | Restored mode shows the two-option `.0040`. He travels in person, and the AI caliph refuses: the gold is refunded and "The Petition Refused" is shown. |
| Restore, confirmed | The second petition goes by letter. After about 45 days the caliph names him. He takes the office (primary title → Baghdad, law on both titles) and is confirmed. "The Exilarchate Restored" is shown and the installation fires. The electors are the Exilarch, Sura and Pumbedita. |

## Fixed during the test

- **Blank gift amounts in the `.0040` option tooltips.** `ROOT.Char.MakeScope.Var` is empty in option tooltips, so they now read the script value through `kehillah_exilarch_seeker`.
- **Debug strings mangled `($MODE$)`.** Reworded.
- **Tiger: `kehillah_exilarch_geonim_accept_trigger` saved a temporary `kehillah_exilarch_seeker`.** That could wipe the permanent scope of the same name inside `.0001`. It is now renamed `kehillah_exilarch_accept_subject`.

## Not exercised live

- **New host.** The Exilarch's community passing to another realm, or a new ruler of the same realm.
- **No-heir lapse at death.** Killing the player with no heir ends the game.
- **The 3-year unconfirmed lapse.**
- **The no-host message.** No empire or caliph above the seat.
- **A player host's `.0001` / `.0002`.**
- **The cancelled-journey on_action.**

The `remove_title_law` effect-localization error in the log comes from vanilla's own `00_additional_effects.txt`. It is harmless.
