# Decision art: prompts for eight images

**Status:** **rounds 1 to 3 built 2026-12-23 and seen in game by Daniel (European set; see [Built](#built-2026-12-23)). Round 4's two book pictures and [Round 5](#round-5-2026-12-23-the-yeshiva-door)'s two yeshiva pictures are built too, not yet seen in game.** No round is open. Follows the decision list split of the same date (see ROADMAP).

## Instructions for Codex

Generate the eight images below, one at a time. **Make `kehillah_decision_sermon` first and stop for Daniel's review**: it sets the style for the rest. Once it is approved, use it as a style reference for the other seven.

For each image:

1. Send the shared style block, then the image's own prompt.
2. If the generator accepts reference images, attach two or three vanilla pictures from `<CK3 game folder>/gfx/interface/illustrations/decisions/`, for style only: `decision_spend_money.dds`, `gdp_republic_assembly.dds` and `pam_decision_mentor_sp.dds` (convert them to PNG first). Do not copy their figures or layout.
3. Generate at the widest landscape size available. Crop to 5:2 and resize to **1100x440**. Never stretch.
4. Save the untouched output as `scripts/decision_art_sources/<name>_raw.png` and the cropped version as `scripts/decision_art_sources/<name>.png`.
5. Check it against the list at the end of this file.

Do not convert to DDS, change any decision file, or commit. That is a separate step after review.

## How the game shows the picture

**Only true in this mod's two groups.** Vanilla's list shows the middle of the picture. Since 2026-12-23 the Kehillah and Torah Study groups show the top, through `gui/window_decisions.gui`; see Built.

- The decision list shows only about the **top half** of the picture, small, **flipped left to right**, with the picture's **right side faded out**.
- So the subject has to read from the upper left and center alone. Faces and key objects belong 10% to 45% of the way down, and in the left two thirds.
- The lower half should still be finished painting: opening the decision shows a larger picture.

## Shared style block

Paste this before every prompt.

> Wide cinematic digital painting in a 5:2 landscape format, in the style of a grand strategy game's event illustration set in the 11th century. Painterly, visible brushwork, realistic proportions, soft edges in the background. Muted earth colors with one warm light source and deep, readable shadows. Serious and natural mood.
>
> Composition: place the main faces and key objects in the upper half of the frame and in the left two thirds. Leave the right third quieter and darker. Keep a little space above the heads. Simple, bold shapes that still read when the picture is very small.
>
> The people are medieval Jews, painted as individuals with varied ages, builds, faces, hair and coloring, and with ordinary dignity. No caricature and no exaggerated features. Clothing is 11th-century: long wool or linen tunics, cloaks, simple caps, hoods or wrapped head cloths for the men, veils or head scarves for married women.
>
> Avoid: any readable writing or lettering, Stars of David, crosses, black fedoras or fur hats, black-striped prayer shawls, modern skullcaps, pointed yellow hats or badges, printed books, eyeglasses, clocks, glass-chimney lamps, crowns, armor, borders, captions, watermarks.

## The prompts

### 1. `kehillah_decision_sermon`

> A sermon in a medieval synagogue. In the upper left, a bearded preacher in his fifties stands on a raised stone platform with a low railing in the middle of the hall, one hand open toward the people, the other resting on a closed handwritten book on a reading desk. Around the platform a packed congregation listens, seen from behind and in profile: some lean forward, one old man has his eyes closed, a boy sits on a man's shoulders. Plain Romanesque stone hall with thick columns and round arches. Hanging bronze oil lamps give a warm golden light that falls on the preacher's face; the arches on the right fall into shadow.

**For:** Deliver a Sermon (`kehillah_deliver_sermon_decision`), the wandering preacher's sermon (`kehillah_maggid_sermon_decision`).

### 2. `kehillah_decision_study_hall`

> A medieval Jewish house of study at night. Left of center, two men argue across a long wooden table covered with large open handwritten books: a young man half out of his seat, pointing down at a page, and an older man leaning back with a raised eyebrow and one lifted finger. Other students on both sides listen, read in pairs or reach for a volume. Shelves with a few heavy leather-bound books stand behind them. Clay oil lamps on the table light the faces from below. The pages show only soft, unreadable rows of ink. The mood is lively, not solemn. The right side dims into a dark room with one sleeping student.

**For:** Learn Torah, Endow a Beit Midrash, Found a Yeshiva, Invite a Great Teacher (`kehillah_learn_torah_decision`, `kehillah_endow_beit_midrash_decision`, `kehillah_found_landed_yeshiva_decision`, `kehillah_invite_great_teacher_decision`).

### 3. `kehillah_decision_bet_din`

> A medieval Jewish court of three judges in session. In the upper left and center, three judges sit side by side behind a plain wooden table, facing the viewer at a slight angle: the oldest in the middle listens with his chin on his hand, one judge turns to whisper to him, the third watches the litigants closely. Before the table stand the two litigants, seen from behind and in profile: a man in a merchant's cloak with an open palm, and a woman in a head scarf holding a folded document. Plain stone room, daylight from a high window on the left falling across the judges' faces. A few onlookers stand in the shadow on the right. No gavel, no scales, no robes of office.

**For:** Convene the Bet Din, Seek a Rabbi (`kehillah_convene_bet_din_decision`, `kehillah_seek_rabbi_decision`).

### 4. `kehillah_decision_scribe`

> A medieval Jewish author at his writing desk. In the upper left, a man of about forty with a short dark beard and ink-stained fingers pauses with a quill raised over a large parchment sheet, looking up in thought. On the sloped desk are an ink horn, a small knife and a ruled sheet with soft, unreadable marks. Behind him, finished parchment sheets hang from a cord to dry, and a few bound volumes lie stacked on a shelf. Late afternoon light from a small window on the left catches his face and the edge of the parchment. The right side of the room is dim and plain.

**For:** Write a Sefer, Gather the Responsa, Seek an Approbation (`kehillah_write_book_decision`, `kehillah_compile_responsa_decision`, `kehillah_seek_approbation_decision`).

### 5. `kehillah_decision_tzedakah`

> Charity given quietly at a doorway in a medieval town at dusk. In the upper left, a woman in a head scarf stands in a lit doorway and presses coins into the hand of a thin older man, closing his fingers over them so that no one sees. The two hands meet near the center of the frame, high enough to be easily seen. Behind her a community officer holds a small wooden box and looks away out of tact. A child beside the older man holds a loaf of bread. Warm light spills from the doorway onto the faces and hands; the narrow street on the right is blue and dark.

**For:** Distribute Tzedakah, Send Alms to a Sacred Site (`kehillah_distribute_tzedakah_decision`, `kehillah_send_zion_alms_decision`).

### 6. `kehillah_decision_quarter_dusk`

> The Jewish quarter of a medieval town at dusk, in a tense hour. On the left and center, a narrow street of timber and stone houses leads to a heavy wooden gate under a stone arch. Two men push the gate closed while a third holds up a torch and looks back over his shoulder. Above them a woman pulls a shutter closed, with lamplight behind her. The rooflines and the arch stand out against a deep orange and grey sky. A far-off smear of smoke is visible beyond the wall. No attackers, no violence and no bodies: the threat is only felt. The right side falls into the shadow of a wall.

**For:** crisis, expulsion and royal decree decisions (`kehillah_crisis_prepare_decision`, `kehillah_crisis_protect_decision`, `kehillah_crisis_armed_protect_decision`, `kehillah_crisis_armed_defend_decision`, `kehillah_answer_edict_decision`, `kehillah_decree_answer_decision`).

### 7. `kehillah_decision_jerusalem`

> Jerusalem in the 11th century, seen at sunrise from the Mount of Olives. In the left foreground a small group of Jewish pilgrims stands among old olive trees, seen from behind and in profile; the nearest, an old man, has raised a hand to his face, and a younger woman steadies his arm. Beyond and slightly below them, across a dry valley, the walled city fills the upper middle of the frame: pale limestone walls, flat roofs and small domes, with the broad open platform of the Temple Mount and its large octagonal domed shrine in soft, dull gold. Long low light, dust in the air, a wide pale sky. The hills on the right fade into haze. No modern buildings, no flags, no rebuilt Temple.

**For:** Restore the Sanhedrin, Petition for Land in Eretz Yisrael, Restore the Kohen Gadol, Restore Jerusalem's Temple Service (`kehillah_restore_sanhedrin_decision`, `kehillah_petition_for_land_decision`, `kehillah_restore_kohen_gadol_decision`, `kehillah_restore_temple_service_decision`).

### 8. `kehillah_decision_settlers`

> Jewish families leaving a medieval town at dawn to start again elsewhere. In the upper left, a man leads an ox harnessed to a loaded cart; on the cart a mother in a head scarf sits with a small child asleep against her, among bundles, a cooking pot and a wooden chest. Beside the cart an older man carries a cloth-wrapped scroll in his arms like an infant. Several more families follow behind. The road bends toward open country on the right, where the light is soft and grey-green. The faces are tired but steady: neither a celebration nor a tragedy. The town wall is small in the distance.

**For:** Send Out Settlers, Ask Families to Leave, leaving after an edict (`kehillah_send_out_settlers_decision`, `kehillah_ask_families_to_leave_decision`, `kehillah_leave_in_good_order_decision`).

## Check each image

- Cover the bottom half and view the top half about 240 pixels wide. Is the subject still obvious?
- Flip it left to right. Does it still look natural?
- Is there any lettering, even in the books? Repaint it as soft texture.
- Are hands, eyes and book shapes right?
- Does anything on the avoid list appear, especially in the synagogue and Jerusalem scenes?
- Is anyone drawn as a type instead of a person?
- Would it look at home beside a vanilla decision picture?

## After approval

Convert each approved PNG to DDS in the same format as vanilla's decision pictures, place it in `gfx/interface/illustrations/decisions/`, point the listed decisions at it, run xTiger, and check the list and the opened decision in game.

## Round 2, 2026-12-23: more variety

Daniel's review: the first set is good but too alike, with the same dark red cloaks, brown rooms and amber light. **This section replaces the shared style block and prompts 2, 3, 4 and 8 above.** Keep the sermon, tzedakah, quarter and Jerusalem images as they are.

Instructions for Codex:

- Redo only the four images below. Generate each from scratch: do not edit the first version, and do not use it or the sermon image as a reference.
- Vanilla pictures may be used as a reference for brushwork only, not for color.
- Save as `scripts/decision_art_sources/<name>_v2_raw.png` and `<name>_v2.png` (1100x440). Keep the first versions for comparison.
- Then make `scripts/decision_art_sources/contact_sheet.png` with the four kept images and the four new ones side by side. If two could be mistaken for each other at a glance, redo the newer one.
- The framing rules and the checklist in this file still apply. Do not convert, wire or commit anything.

| Image | Place | Light | Main colors |
|---|---|---|---|
| Sermon (kept) | Rhineland | Lamplight | Dark red, gold |
| Tzedakah (kept) | Mediterranean town | Nightfall | Red, blue-grey |
| Quarter (kept) | Rhineland | Red dusk, torch | Orange, black |
| Jerusalem (kept) | Land of Israel | Sunset | Pink, pale gold |
| **Study hall** | Baghdad | Bright morning | Turquoise, white, brick |
| **Bet Din** | Fustat, Egypt | Midday, open shade | White, indigo, sand |
| **Scribe** | Al-Andalus | Cool light after rain | Green, silver, cream |
| **Settlers** | Central Europe | Overcast winter morning | Snow white, slate blue, mustard |

### Round 2 style block

> Wide cinematic digital painting in a 5:2 landscape format, in the style of a grand strategy game's event illustration set in the 11th century. Painterly, visible brushwork, realistic proportions, soft edges in the background. Follow the light and colors given for this scene exactly; do not add amber lamplight or a brown wash.
>
> Composition: place the main faces and key objects in the upper half of the frame and in the left two thirds. Leave the right third quieter. Keep a little space above the heads. Simple, bold shapes that still read when the picture is very small.
>
> The people are medieval Jews dressed like others of their town and time, painted as individuals with varied ages, builds, faces, skin tones, hair and beards; some men are clean-shaven or have only short beards. No caricature. Every garment in the scene has a different color, and no one wears a dark red cloak.
>
> Avoid: any readable writing or lettering, Stars of David, crosses, black fedoras or fur hats, black-striped prayer shawls, modern skullcaps, pointed yellow hats, badges, printed books, eyeglasses, clothespins, glass-chimney lamps, crowns, armor, borders, captions, watermarks.

### `kehillah_decision_study_hall_v2`

> A Jewish academy in 11th-century Baghdad on a bright morning. Students sit on rugs and cushions in a tall open hall of pale brick arches with bands of turquoise tile. In the upper left, an elderly teacher in a white turban and pale blue robe leans forward from a low cushioned bench, smiling as he is challenged; facing him, a young man in a saffron robe has risen to his knees with one hand flung out in argument. Around them men and boys in white, green, rose and indigo follow in open handwritten books on low folding stands, and two whisper together. Clear white sunlight pours in from a courtyard with a pool and a palm on the right. The pages show only soft, unreadable rows of ink.

### `kehillah_decision_bet_din_v2`

> A Jewish court of three judges sitting in 11th-century Fustat, Egypt, at midday. In the upper left and center, three judges sit side by side on a raised, carpeted bench under a striped linen awning in a sandy stone courtyard: an old man in a white turban and white robe listens with his chin on his hand, a stout judge in indigo leans over to whisper to him, and a lean younger judge in pale green watches the litigants. Before them stand a merchant in a sand-colored robe with an open palm, seen from behind, and a woman in a sky-blue veil holding a folded paper. Strong sun bleaches the courtyard wall behind them, and the figures sit in cool, luminous shade. On the right, a carved wooden lattice and a few onlookers. No gavel, no scales, no robes of office.

### `kehillah_decision_scribe_v2`

> A Jewish poet and author at work in 11th-century al-Andalus, just after rain. In the upper left, a slim, clean-shaven man of about thirty in a deep green robe and a loosely wound cream turban sits cross-legged beside a horseshoe-arched window, a sheet of paper on a board across his knee and a reed pen lifted in his hand, looking out in thought. Cool silver daylight from the garden falls on his face. Outside are wet orange trees, dark green leaves and a grey sky. Beside him, on a low table, are a glazed white and green inkwell, a few loose sheets and two closed leather books lying flat. White plaster walls with a little carved ornament. The sheets carry only soft, unreadable rows of ink.

### `kehillah_decision_settlers_v2`

> Jewish families setting out from a walled town in 11th-century Central Europe on an overcast winter morning. Fresh snow covers the road and fields, and the light is pale and blue-white. In the upper left, a young woman in a mustard-yellow shawl walks in front, leading a shaggy grey pack horse and looking ahead with determination, her breath visible. Behind her a sledge loaded with bundles, a chest and two bright-cheeked children under a striped blanket is pushed by a broad, red-bearded man in a slate-blue coat. An older man beside it carries a cloth-wrapped scroll held close against his chest. A few more families follow, and one man turns to wave goodbye. Bare birches and dark pines, with small snowy roofs in the distance. The right side opens onto empty white fields.

## Round 3, 2026-12-23: two regional sets

Daniel's decision: a **European** and a **MENA** version, chosen by where the community lives. Spain counts as MENA for now. No separate Sephardi set. Three European scenes are redone so that set is not all brown and gold, and three MENA scenes are added where the only picture looked European.

| Scene | European set | MENA set |
|---|---|---|
| Sermon | `sermon` | **`sermon_mena`, new** |
| Bet Din | `bet_din` | `bet_din_v2` |
| Tzedakah | **`tzedakah_europe`, new** | `tzedakah` |
| Study hall | **`study_hall_europe`, new** | `study_hall_v2` |
| Scribe | **`scribe_europe`, new** | `scribe_v2` |
| Settlers | `settlers_v2` | **`settlers_mena`, new** |
| Quarter in danger | `quarter_dusk` | **`quarter_mena`, new** |
| Jerusalem | `jerusalem` | `jerusalem` |

Names are short for `kehillah_decision_<name>.png`.

Instructions for Codex: generate only the six images below (three European, three MENA), from scratch. If the European ones already exist from an earlier run, keep them and make only the MENA ones. Work with the **Round 2 style block** and the Round 2 rules. Save each as `scripts/decision_art_sources/kehillah_decision_<name>_raw.png` and the 1100x440 `kehillah_decision_<name>.png`. Then replace `contact_sheet.png` with two columns, the European set and the MENA set, in the table's order. Do not convert, wire or commit anything.

Add to the avoid list for the three European images: diamond-paned glass windows, clotheslines, rows of matching book spines. Windows are small openings with wooden shutters.

### `kehillah_decision_tzedakah_europe`

> A spring morning on market day in an 11th-century Rhineland town. In the upper left, a sturdy, cheerful woman of about fifty in a leaf-green dress and white veil leans out over the lower half of a split door and presses a small pouch into the hands of a young widow in faded violet, who carries a baby on her hip. The two hands meet near the center of the frame, high enough to be easily seen. Beside them a lanky, beardless youth in cornflower blue holds a basket of round loaves and eggs and looks away out of tact. Whitewashed timber houses with thatched roofs, a blossoming apple tree and a clear pale blue sky. Fresh, bright daylight with soft shadows. On the right the street opens toward distant market stalls.

### `kehillah_decision_study_hall_europe`

> A Jewish house of study in the 11th-century Rhineland on a rainy afternoon. The room is whitewashed, and cool blue-grey daylight comes through an open shuttered window on the left, with rain falling outside. In the upper left, a broad, red-haired teacher in moss green stands with both hands on a long pale wooden table, laughing at an argument he is losing; across from him a thin, fair-haired student in sky blue has climbed halfway onto the bench to point at a large open handwritten book. Around them sit a grey-bearded man in ochre with his arms folded, a dark-haired boy in rust orange chewing his thumb, and two young men in undyed wool sharing one book. Wet cloaks in different colors hang from pegs. The pages show only soft, unreadable rows of ink. No lamps or candles are lit.

### `kehillah_decision_scribe_europe`

> A Jewish author and winegrower at work in 11th-century Champagne on a clear autumn morning. In the upper left, a stocky man of about forty-five with a short chestnut beard, a plain grey cap and a deep blue tunic sits at a sloped writing desk in front of a wide open window, a quill in one hand and the other hand holding a parchment sheet flat. He looks up from the page, half smiling, as if the right word has just come. Outside, rows of yellow and copper vines run down to a small town under a crisp blue sky. On the sill are an ink horn, a bunch of dark grapes and a small knife. Beside him, a wooden rack holds two rolled parchments. The sheet has faint horizontal ruled lines and soft, unreadable rows of ink. Clean, cool sunlight; pale plaster walls.

### `kehillah_decision_sermon_mena`

> A sermon in an 11th-century synagogue in Fustat, Egypt, on a bright morning. In the upper left, a tall, dark-skinned preacher of about sixty with a trimmed white beard, in a cream robe and a pale green turban, stands on a raised platform of carved, honey-colored wood and leans on its rail with both hands, speaking quietly as if telling a secret. Below him the congregation sits on patterned reed mats, seen from behind and in profile, in white, turquoise, lemon yellow, plum and indigo; one man laughs, another wipes his eyes, a small girl looks back at the viewer. Slim white marble columns, striped stone arches and a wooden upper gallery where women in colored veils lean over to listen. Clear shafts of white sunlight fall from high windows. No lamps are lit.

### `kehillah_decision_quarter_mena`

> The Jewish quarter of an 11th-century North African city, in a tense hour at midday. A dust storm is coming, and the sky above the flat roofs is a strange, heavy yellow. On the left and center, a narrow lane of tall, pale plaster houses with small blue-green shutters leads to a thick, iron-studded wooden gate under a pointed arch. Two men, one in white and one in faded green, lean on the gate to close it, while a woman in a deep blue veil hurries two children inside and looks back over her shoulder. On a flat roof above, a man in rust orange shades his eyes and watches the road. No attackers, no violence and no bodies: the threat is only felt. The right side is a blank wall in cool shadow.

### `kehillah_decision_settlers_mena`

> Jewish families joining a caravan at the edge of the desert in the 11th century, just before sunrise. In the upper left, a broad-shouldered man in a sea-green robe and white turban leads a tall pale camel; on its back, in a simple wooden saddle seat hung with striped cloth in raspberry and white, a grandmother holds a laughing toddler. Behind them a young woman in a saffron veil walks beside a donkey loaded with rolled rugs and copper pots, and a grey-bearded man carries a cloth-wrapped scroll held close against his chest. More camels and families follow in a line. The sky runs from lavender to pale apricot, and the sand is cool blue-violet. A walled mud-brick town with palm trees is small in the distance. The right side opens onto low empty dunes. No carts or wheels.

## Built, 2026-12-23

Nineteen pictures are in the game and 28 decisions use them (Seek New Books was added from Round 4, Plan a Yeshiva Visit from Round 5). The table in Round 3 holds, with one change by Daniel: the MENA sermon is `sermon_mena_v2`, which Daniel finds less modern and less animated than the first.

- **Files:** `scripts/kehillah_decision_art.py` writes `gfx/interface/illustrations/decisions/kehillah_decision_<scene>_europe.dds` and `_mena.dds` (one file for Jerusalem) in vanilla's DXT1 format.
- **Writing:** the study hall and scribe pictures of both sets use Codex's `_hebrew_v2` versions, whose pages carry small, dense, unreadable Hebrew-like script. The first attempt (`_hebrew`) is rejected: its letters are large enough to read, and they are nonsense.
- **Region:** `kehillah_decision_art_mena_trigger` (`common/scripted_triggers/kehillah_decision_art_triggers.txt`) reads the community's quarter or camp, then the capital, then the character's location. MENA is Spain and everywhere outside Europe, Anatolia with the Caucasus, the steppe and Siberia.
- **Also changed:** the two disputation-trial decisions that showed Chinese officials use vanilla's `gdp_republic_assembly`.
- **Sources:** the 1100x440 PNGs in use are committed. The raw outputs and the rejected versions (`study_hall`, `scribe`, `settlers`, `sermon_mena` and the four `_hebrew`) are only on Daniel's machine, to keep the repository small.
- **List framing:** the list drew the middle of each picture and cut off the preacher's and the scribe's heads. Groups with the gui tag `kehillah_top_art` now show the top. This is a small, marked change in a copy of vanilla's `gui/window_decisions.gui`, to be redone after game updates; it conflicts with any other mod that replaces that file. Decisions in other groups (Jerusalem, alms, the wandering preacher's sermon) still show the middle.
- **Seen live 2026-12-23 (Daniel's screenshots):** the European rows. The opened decision does not flip the picture.
- **To check live:** the new list framing, and the MENA set in a Cairo or Baghdad game.

## Round 4, 2026-12-23: book search and yeshiva visit

Daniel saw the art in the game and likes it. Seek New Books and Plan a Yeshiva Visit still use vanilla pictures and get their own. (An earlier draft of this round also reframed seven existing pictures. That is no longer needed: the list was changed instead.)

### Framing rules, replacing the earlier ones

- The list shows a strip from the **top edge down to about 47% of the picture's height**, flipped left to right, with the picture's right side faded. The opened decision shows the whole picture, not flipped.
- **The main faces, hands and key objects must fit between 8% and 45% of the height**, in the left two thirds. Use a wide enough shot that a whole head, both hands and the key object fit there.
- The lower half shows bodies, ground and setting, and is still finished painting.

Instructions for Codex: use the **Round 2 style block**, but replace its "Composition" paragraph with these framing rules. Where a prompt below says "about half the picture's height", place those figures so their heads and hands are in the upper half. Save each picture as `scripts/decision_art_sources/kehillah_decision_<name>_raw.png` and the 1100x440 `kehillah_decision_<name>.png`. For each one, also crop the 1100x440 version to rows 0 to 208 and look at it: if a main face is cut or the subject is unclear, redo it. Put the four cropped strips in `strips_sheet.png`. Do not convert, wire or commit anything.

### The four scenes

#### `kehillah_decision_book_search_europe`

> A travelling book dealer at a fair in 11th-century Champagne, on a breezy summer morning. Left of center, a wiry, sun-browned dealer of about fifty in a raspberry-colored tunic kneels beside an open travelling chest and holds up a thick leather-bound book, opened toward his customer. Facing him, a round-faced community elder with a brown beard, in a moss-green cloak, bends close with narrowed, hopeful eyes and one finger on the page; his young assistant in pale yellow already clutches two more books to his chest. More books wrapped in cloth lie in the chest. Behind them are striped cloth stalls, a mule and strolling fairgoers. Fresh white daylight, a pale sky with quick clouds above, trampled grass below. The pages show only small, dense, unreadable Hebrew-like script.

#### `kehillah_decision_book_search_mena`

> The booksellers' market in 11th-century Cairo. Under a high vaulted roof, thin shafts of daylight fall through small openings onto a narrow lane of shops. Left of center, an elderly bookseller in a violet robe and white turban sits cross-legged on the raised floor of his shop, among low, uneven stacks of books lying flat, and offers an open volume with both hands. A tall, bearded buyer in a coral-orange robe leans on the edge of the shop and reads with raised eyebrows, one hand already on his purse. A boy in sky blue climbs down a short ladder with another book. Hanging cloths in violet, cream and rust, and cool blue shadow farther down the lane. Stone paving below. The pages show only small, dense, unreadable Hebrew-like script.

#### `kehillah_decision_yeshiva_visit_europe`

> Two Jewish travellers come within sight of a town with a famous house of study, in the 11th-century Rhineland, early on a misty spring morning. Left of center, a grey-bearded man in a rust-colored cloak has stopped on the road and points ahead with his walking stick; beside him a young student in light blue, with a satchel of books on his back, holds the halter of a small brown donkey and stares with open excitement. Both stand in the middle distance at about half the picture's height. Beyond them, in the center, the road curves down through wet green meadows to a river, a wooden bridge and a small walled town rising out of white mist. Soft pearl and fresh green light, pale sky above, dewy grass and wildflowers below. No swords, no armor.

#### `kehillah_decision_yeshiva_visit_mena`

> A Jewish traveller arrives by river at 11th-century Baghdad to study, in the blue hour just after sunset. Left of center, a long wooden riverboat glides toward stone steps: a young woman in a rose-colored veil and a small boy sit among bundles and a book chest, and beside them a broad-shouldered, black-bearded student in a pale gold robe half rises to greet the shore. On the steps, a smiling old scholar in a white turban and plum robe holds up a lantern and stretches out his other hand to him. Everyone is shown in the middle distance, at about half the picture's height. Behind them, palms, brick domes and lit windows are reflected in the water. Deep blue and teal dusk with a band of rose on the horizon; clear evening sky above, dark rippling water below.

### Result

Both book pictures are in use. The yeshiva pictures are not: they show a journey, and nothing in them says study. The Europe one shows a town, its `_wide` version a town with a large church, and the MENA one a family arriving by boat. Keep the riverboat picture for another use, such as welcoming settlers. Round 5 replaces them.

## Round 5, 2026-12-23: the yeshiva door

**Built:** Daniel approved both pictures. In the game they are `kehillah_decision_yeshiva_visit_europe.dds` and `_mena.dds`.

For Plan a Yeshiva Visit: a traveller arrives at the study hall door. **At a glance it must say two things: this person has come from far away, and this is a place where people study books.**

Instructions for Codex: use the **Round 2 style block**, but replace its "Composition" paragraph with Round 4's **framing rules**. Save each picture as `scripts/decision_art_sources/kehillah_decision_<name>_raw.png` and the 1100x440 `kehillah_decision_<name>.png`. Crop each 1100x440 version to rows 0 to 208 and look only at that strip: the traveller's face and pack, the teacher's face and at least one open book must all be visible in it. If not, redo it. Put both strips in `strips_sheet.png`. Do not convert, wire or commit anything.

Both scenes: the floor inside is at the same level as the traveller, and the students sit at raised desks or on a raised platform, so that their books are as high in the picture as the traveller's chest. No church, no towers, no crosses, no boats. Any writing is small, dense, unreadable Hebrew-like script.

#### `kehillah_decision_yeshiva_door_europe`

> A traveller arrives at a yeshiva in the 11th-century Rhineland, on a cold, wet evening. The view is from just inside the study hall, looking across it to its open door. At the far left, in the doorway, stands a tired, hopeful young man with a short dark beard, in a rain-darkened slate-blue cloak and a plain felt cap, with a heavy travelling pack on his back and one leather-bound book held against his chest; behind him are blue dusk, slanting rain and a wet timber-framed lane. Left of center, facing him, an old teacher with a long grey beard, in a wine-red robe, has risen from his desk with an open book still in one hand, and beckons him in with the other. In the center, two students argue cheerfully over a large open book on a high sloping desk, and one of them has turned to look at the newcomer. More pairs of students bend over books at desks farther back on the right, by the light of hanging oil lamps, beneath shelves of books lying flat. Warm amber light inside against cold blue outside. Plain plastered walls, heavy beams and a plank floor below. European clothing of the 11th century: tunics, cloaks and simple caps, not turbans or headcloths.

#### `kehillah_decision_yeshiva_door_mena`

> A traveller arrives at the great yeshiva of 11th-century Baghdad, on a bright, clear morning. The view is into a brick courtyard. At the far left, under the arch of the gate, stands a sun-browned, dusty man of about thirty with a black beard, in a sand-colored travelling cloak and a loosely wound white turban, with a rolled blanket and a bag of books slung over his shoulder and one book in his hand; his face is full of wonder. Left of center, a smiling, white-bearded scholar in an emerald-green robe and white turban comes to meet him with one arm open in welcome and an open book in the other hand. In the center and to the right, on a raised, carpeted platform beneath a shaded arcade, a half circle of students sits around a teacher who reads from a large book on a wooden stand; several hold open books of their own, and one boy looks round at the newcomer. Fresh white sunlight, turquoise and cream tilework, patches of cool violet shade, a pomegranate tree in fruit. Swept brick paving below. No minarets and no domes.
## Round 6, 2026-12-27: Seek a Seat

Daniel: "Let's commission a different art from ChatGPT for seek a seat, this is the defend the quarter art, for both
Ashkenazi and Sephardi separate ones like our other decision arts." Until now Seek a Seat borrowed the picture of
defending the Quarter.

Two pictures, painted through the Codex CLI on Daniel's ChatGPT plan, and wired to the decision by region as the other sets are:

- `kehillah_decision_seek_seat_europe` (Ashkenazi and the rest of Europe)
- `kehillah_decision_seek_seat_mena` (Sephardi, North African and eastern)

Sources (1100x440) are in `scripts/decision_art_sources/`; the raw paintings are not kept in the repository. Not seen in the game yet.

**The European prompt**

> Paint one picture with your image generation tool. Make one image only, at the widest landscape size available.
>
> STYLE. The attached pictures show the style to match: a grand strategy game event illustration, wide cinematic digital painting, painterly with visible brushwork, realistic proportions, soft edges in the background. Match their brushwork and finish. Do not copy their figures, layout or colors. Follow the light and colors given for this scene exactly; do not add amber lamplight or a brown wash. No candles, lamps, sunsets or open books.
>
> FRAMING. The picture will be cropped to 5:2 (very wide). It is often shown as only a strip from the top edge down to 47% of its height, flipped left to right, with its right side faded. So the empty chair, the main faces and their hands must fit between 8% and 45% of the height, in the left two thirds. Use a wide enough shot that whole heads, hands and the back of the chair fit there. The lower half shows bodies, furniture and ground and is still finished painting. Leave the right third quieter. Simple, bold shapes that still read when the picture is very small.
>
> PEOPLE. Medieval Jews dressed like others of their town and time, painted as individuals with varied ages, builds, faces, skin tones, hair and beards; some men are clean-shaven or have only short beards. No caricature, no exaggerated features, no theatrical acting. Every garment has a different color, and no one wears dark red.
>
> AVOID: any readable writing or lettering, Stars of David, crosses, church towers, black fedoras or fur hats, black-striped prayer shawls, modern skullcaps, pointed yellow hats, badges, printed books, eyeglasses, crowns, armor, borders, captions, watermarks.
>
> THE IDEA, at a glance: a community has no leader. Its seat stands empty, and the elders are looking over a man who has come to ask for it.
>
> THE SCENE. The courtyard of a small synagogue in the 11th-century Rhineland, at noon in high summer, under a great linden tree. In the center left, at the head of a long plain wooden table, stands one tall, high-backed oak chair, empty, with a folded pale blue cloth on its seat; a patch of clear sunlight falls on it through the leaves, and nobody sits near it. To the left of the chair, in the upper left, four community elders sit along the table and look at the newcomer: a heavy, clean-shaven man in mustard with folded arms, a thin white-bearded man in sage green cupping his ear, a sharp-eyed woman of sixty in a white veil and cornflower-blue dress, and a freckled younger man in undyed linen who is already smiling. To the right of the chair a man of about thirty-five with a short brown beard, in a dusty teal travelling tunic, stands with his cap in one hand and holds out a sealed letter with the other; he looks at the elders, not at the chair. Dappled green-gold shade on whitewashed walls, a low stone building with small round-arched windows and wooden shutters behind, a well and a sleeping dog in the quieter right third. Fresh greens, white, teal and mustard.
>
> OUTPUT. Copy the generated image file unchanged into the current folder as seat_europe_raw.png. Copy the file itself; never rebuild it from base64 text. Do nothing else.

**The correction to it**

> Edit the attached picture with your image generation tool. Keep everything exactly as it is: the same people, faces, poses, clothes, chair, table, tree, light, colors, framing and brushwork. Change only this:
> 1. The two arched windows in the white building have leaded glass with diamond panes. Make both plain dark openings with no glass and no lattice, with the wooden shutters as they are.
> 2. The two older men on the left and the young man in white linen wear small round skullcaps. Give the man in mustard a soft brown wool cap that covers the top of his head to the hairline, and the man in sage green a loose grey hood pushed back to his neck; leave the young man bareheaded.
> Same wide size as the original. No lettering.
> Then copy the generated image file unchanged into the current folder as seat_europe_v2_raw.png. Copy the file itself; never rebuild it from base64 text. Do nothing else.

**The Sephardi and eastern prompt**

> Paint one picture with your image generation tool. Make one image only, at the widest landscape size available.
>
> STYLE. The attached pictures show the style to match: a grand strategy game event illustration, wide cinematic digital painting, painterly with visible brushwork, realistic proportions, soft edges in the background. Match their brushwork and finish. Do not copy their figures, layout or colors. Follow the light and colors given for this scene exactly; do not add amber lamplight or a brown wash. No candles, lamps, sunsets or open books.
>
> FRAMING. The picture will be cropped to 5:2 (very wide). It is often shown as only a strip from the top edge down to 47% of its height, flipped left to right, with its right side faded. So the empty chair, the main faces and their hands must fit between 8% and 45% of the height, in the left two thirds. Use a wide enough shot that whole heads, hands and the back of the chair fit there. The lower half shows bodies, furniture and ground and is still finished painting. Leave the right third quieter. Simple, bold shapes that still read when the picture is very small.
>
> PEOPLE. Medieval Jews dressed like others of their town and time, painted as individuals with varied ages, builds, faces, skin tones, hair and beards; some men are clean-shaven or have only short beards. No caricature, no exaggerated features, no theatrical acting. Every garment has a different color, and no one wears dark red.
>
> AVOID: any readable writing or lettering, Stars of David, crosses, church towers, black fedoras or fur hats, black-striped prayer shawls, modern skullcaps, pointed yellow hats, badges, printed books, eyeglasses, crowns, armor, borders, captions, watermarks.
>
> THE IDEA, at a glance: a community has no leader. Its seat stands empty, and the elders are looking over a man who has come to ask for it.
>
> THE SCENE. The council room of a wealthy Sephardi community in 11th-century al-Andalus, in the clear, cold light of a winter morning. The room has slim marble columns, horseshoe arches with alternating brick-red and white stones, carved white plaster and a wooden ceiling painted deep blue-green. In the center left, on a low step under the middle arch, stands one carved wooden armchair inlaid with bone, empty, with a coral cushion; clear white daylight from a high window falls on it, and nobody sits near it. To the left of the chair, in the upper left, four notables sit on a cushioned bench along the wall and look at the newcomer: a stout, clean-shaven courtier in a jade robe with one eyebrow raised, an old man with a trimmed grey beard in ivory leaning on a stick, a dark-skinned physician of about fifty in slate blue whispering to him, and a slim young merchant in pale pink with his chin on his fist. To the right of the chair a tall, tired man of about forty with a close black beard, in a sand-colored travelling cloak over charcoal grey and a loosely wound white turban, stands with one hand on his heart and holds out a sealed letter; he looks at the notables, not at the chair. In the quieter right third an open arch shows a small paved court with a bare pomegranate tree and frost on a tiled fountain. Coral, jade, ivory and deep blue-green; cool shadows.
>
> OUTPUT. Copy the generated image file unchanged into the current folder as seat_mena_raw.png. Copy the file itself; never rebuild it from base64 text. Do nothing else.

**The correction to it**

> Edit the attached picture with your image generation tool. Keep everything exactly as it is: the same people, faces, poses, clothes, chair, room, arches, light, colors, framing and brushwork. Change only the small courtyard seen through the arch at the far right: remove all snow and every icicle. The fountain runs with a little clear water, the paving is wet and pale grey, the pomegranate tree keeps its bare branches and few red fruits without snow, and the roof behind it is plain clay tile. A cold, clear winter morning in southern Spain, without snow.
> Same wide size as the original. No lettering.
> Then copy the generated image file unchanged into the current folder as seat_mena_v2_raw.png. Copy the file itself; never rebuild it from base64 text. Do nothing else.
