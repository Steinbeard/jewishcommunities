**Status: BUILT, NOT YET CONFIRMED IN NORMAL PLAY — 2026-12-23. Three hats, worn by some Ashkenazi and Canaani men from about 1100, and period clothes for western and northern Kehillah leaders. xTiger reports nothing on these files. Daniel has seen the knob and plain hats in the live game through the console test. The soft cap, the tinted colours, the wearing rules and the period clothes are not yet confirmed there.** First step of the asset path in [the dress spec](../spec/2026-10-23-jewish-dress-and-dress-laws.md). Daniel moved the hat ahead of the roadmap order on 2026-12-23. Badges and dress laws are still a proposal.

# Pointed hats

| Hat | Form | Suggested period |
|---|---|---|
| `knob` | Rounded crown, even stalk, ball | 14th century (Süßkind von Trimberg, Codex Manesse) |
| `plain` | Stiff round brim curving up to a point, the "oil-can" form | The common earlier form, 12th-13th century |
| `soft` | Brimless Phrygian-style cap, point fallen forward | Mostly 13th century |

The forms and periods come from the [Wikipedia article on the Jewish hat](https://en.wikipedia.org/wiki/Jewish_hat), which cites Sara Lipton. Check them against the scholarship before the date rules are written. The article calls the material "unclear from art" and suggests metal, woven plant fibre, stiffened cloth or leather. The wool look here is our choice. The ring above the brim has support there; the stitching near the brim edge is our invention, and Daniel likes it.

## How it is built

- `scripts/pointed_hat/build_hat.py knob|plain|soft` writes the mesh, textures and `.asset` file. Change the profile numbers there, not the output.
- `fit_check.py` measures the gap to 140 vanilla male head shapes. `render_hat.py` renders the exported mesh in Blender.
- Skeleton and skin weights come from the vanilla cap `m_headgear_sec_gdp_western_com_01`.
- Tools are outside the repo, in `D:\Documents_D\ck3-3d-tools`: Blender 5.3.1 and IO PDX Mesh 0.91. The add-on's Blender importer does not run on 5.3, so `pdxio.py` loads only its file reader and writer.
- The hats are three templates in vanilla's `headgear` gene, so any other headwear replaces them. `scripts/kehillah_build_barbershop.py` writes the vanilla copies this needs.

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

## Colour: tinted by the game (2026-12-23, late)

**Seen working in the game 2026-12-24** ([picture](../testing/screenshots/2026-12-24-accessory-tint/01-tallis-and-knob-hat.png), [picker](../testing/screenshots/2026-12-24-accessory-tint/02-barbershop-picker-red.png)). Until then the second try was white too, and the gene was not the cause. The build scripts made the smaller levels of the mask texture by shrinking an RGBA image, which weights colour by alpha; a mask's alpha is 0, so every level below full size was black. The game draws portraits from those levels, found no mask, and applied no colour. The scripts now shrink each channel on its own (`shrink`), and masks stop at 256 px (3 levels), as vanilla's do since 1.20. A mask that fails this way logs nothing; check a new one by decoding its second level.

Daniel asked for the barbershop's colour picker to work on the hats, as it does on vanilla clothes.

- **How vanilla does it:** the texture is nearly white, a mask marks each part, and the game colours the parts from a palette or the picker. The picker has four slots only: clothes, headwear, cloaks and legwear (`00_portrait_customization.txt`).
- **First try:** the hats had a gene of their own, `kehillah_pointed_hats`. The game showed them white and shiny, with no pattern, so the colours were painted on: six textures for each hat.
- **Now:** one texture for each hat, back on patterns, and the hats sit in vanilla's own `headgear` gene. In vanilla nearly every tinted item is in one of the four slots' genes. That the gene was the problem is a strong guess, not proven.
- **Hat and band** are separate parts: the hat takes the primary colours, the band the secondary ones.
- **Characters the player has not dressed** get one of 16 undyed browns, greys and creams from `build_palettes.py`. Yellow is left for dress laws.

All three hats take their palette colours in the game (2026-12-24).

A gene cannot be extended from a second file: the program's own message says "Overriding entry". So the mod ships a copy of the whole vanilla file. `kehillah_genes_headgear.txt` stays as an empty gene because saves and the tefillin modifiers name it.

The [tallis](2026-12-23-tallis.md) and the tefillin cap took the same step later the same day, before this was seen working.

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

**Changed later the same day, after Daniel saw Yosef ibn Naghrela in Granada.** The Middle Eastern set also held a desert wrap with a neck shawl (`dde_abbasid_common_02`), which looked wrong on a court figure. Now:

- Counties with Andalusian dress: two leaders in three wear the Fate of Iberia commoner wrap, one in three is bareheaded. Without that DLC the plain turban replaces the wrap.
- Other counties with Middle Eastern dress: always the plain, compact turban.
- Berber dress keeps its own set, not yet reviewed.

Why: under the Umayyads turbans in al-Andalus were mainly for jurists, and bare heads or wool caps were common; turbans spread under the Party Kings (Stillman, *Arab Dress*, pp. 90-92, read in summary only). xTiger reports nothing on the file. Not yet seen in the live game.

## Barbershop

The three hats are in the normal Headwear row, for adult men of any faith or period, and the row's colour picker should tint them. This needs copies of two vanilla files, `06_genes_special_accessories_headgear.txt` and `00_custom_headgear.txt`. Rerun `scripts/kehillah_build_barbershop.py` after every CK3 patch. Another mod that replaces either file, such as the Community Flavor Pack, will conflict: whichever loads last wins.

The same script puts the tefillin in the Headwear row and the [tallis](2026-12-23-tallis.md) in the Cloak row, which adds a copy of `00_custom_cloaks.txt`. Daniel asked for this on 2026-12-23; before it they had rows of their own. Because a row holds one choice, a hat now replaces tefillin and a cloak replaces a tallis. The picker should tint the tallis and the tefillin cap. The tallis also needs a copy of `07_genes_special_accessories_misc.txt`, for the `cloaks` gene.

## Not done

Women and children, badges, the yellow versions, and any link to dress laws.

**2026-12-28:** yellow, red and saffron versions, worn while a badge decree is enforced, are built: [headgear under a decree](2026-12-28-decree-headgear.md).
