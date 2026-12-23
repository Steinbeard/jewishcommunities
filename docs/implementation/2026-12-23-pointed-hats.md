**Status: MODELS IN THE MOD, TEST-ONLY — 2026-12-23. Three hats load behind a console event. xTiger reports nothing on the new files. Daniel saw the knob hat in the live game on 2026-12-23: it loads, has colour and follows the head. He then saw the tighter fit on the knob and plain hats and liked it. The soft cap and the new colours are not yet confirmed there. No character wears one in normal play.** First step of the asset path in [the dress spec](../spec/2026-10-23-jewish-dress-and-dress-laws.md). Daniel moved the hat ahead of the roadmap order on 2026-12-23. Badges and dress laws are still a proposal.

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

`hair_check.py` measures this. Mean share of hair points poking out: knob 0.5%, plain 0%, soft 0%. The knob hat's three hairstyles over 5% are two Chinese ones and one sub-Saharan one. Beards are not checked.

## Live test checklist

Play an adult man. In the console, run `event kehillah_debug.143`. Each run moves him to the next hat: knob, plain, soft, none. `event kehillah_debug.145` gives every adult man at court a random hat, and `event kehillah_debug.146` takes them all off.

1. The hat appears, sits level and has colour. Pink, black or missing means a texture or mesh problem.
2. Hair does not poke through, with long hair and with a big beard.
3. The knob is not cropped in the character window, event windows and small portraits.
4. The hat follows the head in animations and on a fat, a gaunt and an old character.
5. After the fourth run his usual headgear is back.
6. Other characters look as before.
7. `error.log` has no new lines naming `pointed_hat`.

## Periods

Vanilla has four clothing eras, `portrait_era1_trigger` to `portrait_era4_trigger`: about 850-1000, 1000-1150, 1150-1300 and 1300-1450. They go by birth year as well as date, and people aged 16 to 25 change first. Proposed, not built: no pointed hat in eras 1 and 2 before about 1100, `plain` from then, `soft` added in era 3, `knob` in era 4.

`kehillah_clothing.txt` always uses `western_commoner_clothes`, so a western Kehillah leader wears the same outfits in every era.

## Not done

Date and region rules, who wears a hat and how often, women and children, badges, and the yellow versions.
