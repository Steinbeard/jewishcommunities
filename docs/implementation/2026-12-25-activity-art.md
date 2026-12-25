# Activity art: headers, backgrounds and icons

**Status:** built 2026-12-25; see "Checked" for what has been seen in the game.

Until now all six of our activities shared one header picture, the four big gatherings met in
vanilla's temple, and most of the icons were the same picture. A first set of paintings
(2026-12-25, morning) was dropped by Daniel: one orange light, one bearded man in every picture,
and too much acting ("AI smell"). This set follows what vanilla does.

## The rules we took from vanilla

- **A header is a place, not a scene.** Nobody in the foreground, one clear thing to look at, the
  rest simple or in shadow. No candles, open books or sunsets as stock props.
- **Each place has its own light and color.** Snow light, white midday, haze, rain.
- **An activity icon is one matte object** in its own colors, readable at 40 pixels, with vanilla's
  faint dark shadow. No gold shine.
- **A phase icon is a flat black silhouette** with thin gaps. Color does not belong there.
- **A background needs an empty floor.** Characters stand on the lower half of the picture. A header
  never has anyone standing in it (only the host's portrait beside it), so it may have a table or a
  rock in front.

## What each one shows

| Activity | Header | Background | Icon |
|---|---|---|---|
| Synod | A Rhineland community hall in winter, cloaks on the benches | The same hall, floor cleared | Two crossed letters |
| Session of the Sanhedrin | Old stone benches in a half circle, swept and in use | The same, from the open floor | Menorah |
| Kallah | An academy courtyard, mats and book stands, before the scholars come | The same courtyard | Book on a stand |
| Assembly on the Mount of Olives | Willow branches on a rock, Jerusalem in the mist | A clearing facing the city | Willow |
| Bet Din | Three chairs, a green cloth, two stools | vanilla's council chamber, as before | Scales |
| Learn Torah | A loaded mule on a wet road | vanilla's, as before | Books and a staff |

- **In exile** the Assembly is the Assembly of the Academy and is not on the Mount, so it uses the
  Kallah's courtyard. The header asks about the player who looks, so a guest of an exiled Gaon still
  sees the Mount on his invitation.
- **Decisions:** Restore the Sanhedrin (one seat swept clean in a ruin) and Petition for Land (a map
  on a ruler's table) no longer share the Jerusalem picture, which Rebuild and Kohen Gadol keep.
- **Light on the characters:** the Synod keeps vanilla's temple light, the Kallah has its Middle
  Eastern courtyard, the Sanhedrin its Jerusalem, the Mount of Olives its hills.

## How to change one

The cropped pictures are in `scripts/activity_art_sources/kehillah_<kind>_<name>.png` on Daniel's
machine. They are not in Git (12 MB). Replace one at the same size, then run
`python scripts/kehillah_activity_art.py` from the repository root. The Synod and Sanhedrin activity
files are generated: change their picture, light or sound in `scripts/kehillah_synod_build.py`.

The pictures were painted with Codex's image tool, with vanilla's own headers, backgrounds and icons
attached as style references. A picture that must match another (each background and its header) was
given that one as a reference as well.

## Checked

- Every file has vanilla's size and format. Icons were compared side by side with vanilla's.
- In the game: not yet.
