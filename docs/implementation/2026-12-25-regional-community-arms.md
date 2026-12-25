# Regional community arms

**Status: Source built 2026-12-25; checked in offline renders, not yet seen in the game.** Replaces the look of the arms in [Community heraldry](2026-12-24-community-heraldry.md). Founding still picks a shield once and never rerolls it.

Daniel found the menorahs awkward and the shields nearly the same in every region. 88 of the 97 named communities carried a lamp of one size in the middle, 51 shared one fallback palette, and lamp and field came from a hash of the title. Now a region has its own frame, palette, lamp and lesser charges, because frames and layout survive at shield size where the shape of a lamp does not.

| Region in the script | Covers | Look | Lamp file `ce_` |
|---|---|---|---|
| `ashkenaz` | Germany, Bohemia, Hungary, northern and eastern Europe | One large charge, red and black, no frame | `kehillah_menorah_curved` |
| `france` | France and Provence | Blue or purple, strewn with gold lozenges | `menorah` |
| `england` | Britain and Ireland | Silver charge, scalloped silver edge | `menorah` |
| `sepharad` | Iberia | Chequered border | `kehillah_menorah_angular_tiered` |
| `romania` | Italy, the Balkans, Anatolia | Gold frame | `kehillah_menorah_temple` |
| `maghreb` | North Africa from Tripoli west, the Sahara, West Africa | Eight-pointed star | `kehillah_menorah_angular_tiered` |
| `levant` | Egypt, the Levant, Arabia, Yemen, East Africa | Pointed doorway | `kehillah_menorah_angular` |
| `babylonia` | Iraq, the Jazira, Persia, and everything further east | Ring of pearls | `menorah` |

These are artistic choices, not attested arms.

## Where things are

- `scripts/kehillah_community_arms.py` holds the regions and the table of named communities, and writes the named arms, the founding templates, their pools and charge lists. Change it there, not in the generated files. A new authored title must be added to `COMMUNITIES`; the script stops if it is missing.
- `common/scripted_effects/kehillah_coa_effects.txt` chooses the pool from the holder's location. The first match wins, so narrow regions come before wide ones. All 97 named communities have the style that founding would give at their capital.
- `scripts/kehillah_build_menorah_emblems.py` draws the four lamps and `scripts/kehillah_build_community_emblems.py` the doorway and the Crown of Torah.
- `scripts/test_kehillah_community_arms.py` checks that the shipped files match the generator and that no two named shields are alike.

## The lamps

All four are new drawings under their old file names, so arms stored in old saves use them too. The old ones were bars of one thickness with a raised middle light, no stem and no inner detail. Their files had no mip chain, so the game shrank 256 pixels straight to 30 to 60 and the edges broke up.

- `curved`: round arms with knops on three legs, as in medieval Hebrew Bibles.
- `angular`: straight arms to one height, after Maimonides' sketch.
- `angular_tiered`: ringed arms on a two-step pedestal, after the Arch of Titus.
- `temple`: squared arms under a bar with seven flames, after synagogue mosaics.

The game lays the blue channel over the tint (128 is neutral), so blue carries engraved lines and a light relief.

## Charges with a reason

- **Fustat** has Maimonides' straight-armed lamp, the lamp of its region.
- **Troyes** has grapes, for the tradition of Rashi's vineyards. **Narbonne** has a lion, for its Nesi'im.
- **Lunel** has a moon (Daniel): its scholars took the surname ha-Yarhi, "of the moon". [Jewish Encyclopedia](https://www.jewishencyclopedia.com/articles/10187-lunel.html)
- **Regensburg** has a star and crescent, reported on a signet of its Jewish community. The date of the signet is unconfirmed. [City of Regensburg](https://www.regensburg.de/sixcms/media.php/464/FK_Rediscover_engl_2020.pdf)
- **The Exilarchate** has the lion of the House of David. **Hamadan** has a star, for Esther. **Thebes** has a tree, for silk.
- **The Gaonate** has the Crown of Torah over an open scroll. The game copies this title's arms at the start for the badge of the Hakhamim, because it is Rabbinic Judaism's `head_of_rite`, so this is also how that badge is set.

Lilies were tried for France, strewn and as two or three large ones, and dropped: at 24 to 44 pixels a lily of any size turns into a small cross.

## Old saves

A save keeps the arms it stored. `event kehillah_coa_debug.2` refreshes every community and the Hakhamim badge. It has not been run in the game yet.
