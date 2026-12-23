**Status: BUILT, NOT YET CONFIRMED IN NORMAL PLAY — 2026-12-23. Three hats, worn by some Ashkenazi and Canaani men from about 1100, and period clothes for western and northern Kehillah leaders. xTiger reports nothing on these files. Daniel has seen the knob and plain hats in the live game through the console test. The soft cap, the painted colours, the wearing rules and the period clothes are not yet confirmed there.** First step of the asset path in [the dress spec](../spec/2026-10-23-jewish-dress-and-dress-laws.md). Daniel moved the hat ahead of the roadmap order on 2026-12-23. Badges and dress laws are still a proposal.

# Pointed hats

| Hat | Form | Suggested period |
|---|---|---|
| `knob` | Rounded crown, even stalk, ball | 14th century (Süßkind von Trimberg, Codex Manesse) |
| `plain` | Stiff round brim curving up to a point, the "oil-can" form | The common earlier form, 12th-13th century |
| `soft` | Brimless Phrygian-style cap, point fallen forward | Mostly 13th century |

The forms and periods come from the [Wikipedia article on the Jewish hat](https://en.wikipedia.org/wiki/Jewish_hat), which cites Sara Lipton. Check them against the scholarship before the date rules are written. The article calls the material "unclear from art" and suggests metal, woven plant fibre, stiffened cloth or leather. The wool look here is our choice. The ring above the brim has support there; the stitching near the brim edge is our invention, and Daniel likes it.

Each hat has its own palette of undyed browns, greys and a few creams (`build_palettes.py`). Yellow is left for dress laws. The game picks a palette row from a random number fixed for each character. The three palettes hold the same shades in a different order, so one man should get a different shade in each hat. Before 2026-12-23 (evening) the hats shared one palette, and Daniel's test character showed white in all of them. The files and shader looked correct, so the likely cause was his row being off-white, but this is not confirmed. If he is still white after a restart, the palette is not being applied.

## How it is built

- `scripts/pointed_hat/build_hat.py knob|plain|soft` writes the mesh, textures and `.asset` file. Change the profile numbers there, not the output.
- `fit_check.py` measures the gap to 140 vanilla male head shapes. `render_hat.py` renders the exported mesh in Blender.
- Skeleton and skin weights come from the vanilla cap `m_headgear_sec_gdp_western_com_01`.
- Tools are outside the repo, in `D:\Documents_D\ck3-3d-tools`: Blender 5.3.1 and IO PDX Mesh 0.91. The add-on's Blender importer does not run on 5.3, so `pdxio.py` loads only its file reader and writer.
- The hats use their own gene, `kehillah_pointed_hats`, so vanilla's headgear gene is not copied. A portrait modifier that picks a hat must also set `headgear` to `no_headgear`.

## Measured

Smallest gap between skull and the outside of the hat over 140 head shapes: knob 1.37 cm, plain 1.69 cm, soft 2.07 cm, vanilla cap 1.46 cm. Triangles: 3,312 / 2,832 / 2,064.

**Tightened 2026-12-23** after Daniel saw too much space around the head. The opening is about 1.6 cm narrower on each side, and the band is 6% smaller, easing to 2% at the crown. Do not shrink the crown much further: every vanilla hairstyle has a squashed `_bs_hat` shape, chosen by the `hat` tag, and it needs this room. In an estimate on the knob hat, shrinking the whole hat 14% made more than half of the 76 hairstyles show.

**Smaller again 2026-12-23 (night)**, after Daniel saw the knob hat in the game and found it a little too big. Brims are about 40% narrower (whole hat about 30 cm across, was 35), the stalk or point is 20% shorter above 12 cm, and the crowns are 3% (knob), 5% (plain) and 6% (soft) narrower. Settings: `BRIM`, `STALK` and each design's `fit` in `build_hat.py`. Tightest skull gap is now 1.05 / 1.18 / 1.36 cm, and hair poking out averages 0.8% / 0.1% / 0.04%. The knob crown is at its limit: 5% narrower put 21 of 76 hairstyles over 5%. If it still looks big, cut the brim, not the crown. Not yet seen in the game.

Before that change, `hair_check.py` gave these figures. Mean share of hair points poking out: knob 0.5%, plain 0%, soft 0%. The knob hat's three hairstyles over 5% are two Chinese ones and one sub-Saharan one. Beards are not checked.

## Live test checklist

Play an adult man. In the console, run `event kehillah_debug.143`. Each run moves him to the next hat: knob, plain, soft, none. `event kehillah_debug.145` gives every adult man at court a random hat, and `event kehillah_debug.146` takes them all off.

1. The hat appears, sits level and has colour. Pink, black or missing means a texture or mesh problem.
2. Hair does not poke through, with long hair and with a big beard.
3. The knob is not cropped in the character window, event windows and small portraits.
4. The hat follows the head in animations and on a fat, a gaunt and an old character.
5. After the fourth run his usual headgear is back.
6. Other characters look as before.
7. `error.log` has no new lines naming `pointed_hat`.

## Colour (2026-12-23, replaces any palette or pattern described above)

In the live game the hats stayed white with a slight shine, even after new palettes and a restart. The game was skipping the whole cloth pattern step, not only the colour. The mesh, masks, palette and pattern files all matched working vanilla hats. The likely cause is our own accessory gene: no patterned accessory in vanilla or the Community Flavor Pack uses a custom gene. This is not proven.

So the colour is now painted into the textures and the hats use the plain `portrait_attachment` shader. Each hat has six shades (weight): brown 3, dark 3, grey 3, russet 2, tan 2, cream 1. Change them in `SHADES` in `build_hat.py` and in `kehillah_genes_headgear.txt`. Daniel has seen the brown knob hat keep its colour in the live game.

The [tallis](2026-12-23-tallis.md) uses a pattern and its own gene too, so expect it to lose its stripes the same way.

## Who wears one

Rules: `kehillah_pointed_hats.txt` (portrait modifiers) and `kehillah_portrait_triggers.txt`. Daniel approved the plan on 2026-12-23.

- Adult Jewish men of Ashkenazi or Canaani culture, or a culture descended from them, who dress in the western style. Not Provencal, Italian or Sephardi men.
- About one in three. The three hats' weights add up to 30 in each period, against 60 for no hat.

| Vanilla era | Hats (weight) |
|---|---|
| 1 (about 850-1000) | none |
| 2 (about 1000-1150), from 1100 | plain 30 |
| 3 (about 1150-1300) | plain 15, soft 15 |
| 4 (about 1300-1450) | knob 20, plain 5, soft 5 |

- Eras go by birth year as well as date, so the young change first. Men who died before 1100 have none.
- Landed rulers keep their crowns. Helmets, wedding clothes, disguises, sickbeds, jesters, spectacles and Kohen Gadol dress also win over the hat.
- Do not use `portrait_religious_jewish_trigger` to mean "Jewish": `kehillah_portrait_overrides.txt` keeps it for the Kohen Gadol.

## Period clothes for Kehillah leaders

`kehillah_period_clothing`, at the end of `kehillah_clothing.txt`, replaces only the clothes chosen by the group above it.

- Western leaders follow vanilla's own commoner rules by era and DLC, with free outfits for players without the DLC. One departure: the undated western outfits are rarer in era 3 and gone in era 4, so late dress looks late.
- Northern leaders get early outfits in eras 1 and 2 only, as in vanilla.
- Other regions are unchanged. Vanilla's commoner clothes there have no period versions. Byzantine nobles do, but plain Byzantine dress does not.

Without the DLC there is only one free outfit in each late period, so western leaders after 1300 may all match.

To check in the game: before 1100 no man has a hat unless a test event gave him one; after 1150 some Ashkenazi men do; the same man keeps his hat when his portrait is reopened; a leader's clothes suit his standing and carry no cross.

## Caps for Kehillah leaders

Men who lead a Kehillah now wear the commoner headgear of their region and period (`kehillah_leader_caps` in `kehillah_clothing.txt`). Before this, `kehillah_plain_clothing` left them bareheaded. Its `no_headgear` lines must stay: without them vanilla puts noble hats on any duchy-tier leader, because the commoner override changes only the clothes. Regions with no set here, such as China, stay bareheaded. Daniel asked for this on 2026-12-23. Not yet seen in the live game.

## Barbershop

The hats are in the normal Headwear row, one entry per shade, for adult men of any faith or period. The row is a single vanilla file, so the mod replaces `00_custom_headgear.txt` with a copy. `build_barbershop.py` makes the copy: rerun it after every CK3 patch. Another mod that replaces the same file, such as the Community Flavor Pack, will conflict: whichever loads last wins.

- "No Headwear" also takes off a pointed hat.
- Any other headwear hides a pointed hat, because the hat model shows only while the `no_headgear` tag is set. Vanilla sets that tag but no vanilla model requires it, so this is not yet proven in the game. If the hats vanish everywhere, look here first.
- The row's colour picker does nothing to these hats: their colour is painted on.
- The tallis has its own row (`kehillah_custom_dress.txt`).

## Not done

Women and children, badges, the yellow versions, and any link to dress laws.
