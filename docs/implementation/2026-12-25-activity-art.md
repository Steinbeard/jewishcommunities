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
- **The activity list shows only the top 45% of a header.** What matters must sit high in the
  picture, or the row shows a bare wall.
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
| Bet Din | Three chairs, a green cloth, two stools | vanilla's council chamber, as before | Three judges' chairs (scales until 2026-12-30: they clashed with vanilla's powersharing button; `scripts/kehillah_bet_din_icon.py`) |
| Learn Torah | A loaded mule on a wet road | vanilla's, as before | Books and a staff |

- **In exile** the Assembly is the Assembly of the Academy and is not on the Mount, so it uses the
  Kallah's courtyard. The header asks about the player who looks, so a guest of an exiled Gaon still
  sees the Mount on his invitation.
- **Decisions:** Restore the Sanhedrin (one seat swept clean in a ruin) and Petition for Land (a map
  on a ruler's table) no longer share the Jerusalem picture, which Rebuild and Kohen Gadol keep.
- **Light on the characters:** the Synod keeps vanilla's temple light, the Kallah has its Middle
  Eastern courtyard, the Sanhedrin its plain courtyard, the Mount of Olives its plains. Vanilla's
  Jerusalem light left half of every face black, because it has almost no fill
  (`cubemap_intensity = 0.1`). Its hills light was too sunny for a cloudy day.
- **The events use the same rooms.** `kehillah_gathering_background`
  (`common/event_backgrounds/kehillah_event_backgrounds.txt`) picks the room by the activity the
  player is in, and shows the Synod's hall when he is in none of them. Before, the events of all
  four stood in vanilla's stone church, which comes with the `faith` theme.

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
- In the game (1.21.2, 2026-12-25, three starts):
  - **Seen:** all six icons and headers in the activity list; the pages of the Bet Din, Synod,
    Sanhedrin, Kallah and Mount of Olives; the icons as map pins; both decisions; the four
    backgrounds with three people standing in them; events of a real Synod, Sanhedrin session and
    Kallah in their own rooms. `error.log` had nothing about the pictures.
  - **Changed after seeing it:** four headers cropped so the subject shows in the list, two lights,
    and the rooms of the events.
  - **Not seen:** a real Assembly on the Mount of Olives with its new light and its events (the
    background was seen inside a Synod's window), the Assembly in exile, and the phase icons of the
    Kallah and the Assembly up close.
- **The Kallah's guests do come from afar.** At Sura in 867 the player called one on 1 January. It
  opened on 8 September with 45 present, among them the leaders of Oria, Constantinople,
  Alexandria, Jerusalem, Damascus, Sanaa, Isfahan, Balkh and Samarkand. In 1066 nobody can call one:
  there is no Gaon of Babylonia at that start.
