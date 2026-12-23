**Status: MODELS IN THE MOD, TEST-ONLY — 2026-12-23. Three hats load behind a console event. xTiger reports nothing on the new files. Not yet seen in the live game. No character wears one in normal play.** First step of the asset path in [the dress spec](../spec/2026-10-23-jewish-dress-and-dress-laws.md). Daniel moved the hat ahead of the roadmap order on 2026-12-23. Badges and dress laws are still a proposal.

# Pointed hats

| Hat | Form | Suggested period |
|---|---|---|
| `knob` | Rounded crown, even stalk, ball | 14th century (Süßkind von Trimberg, Codex Manesse) |
| `plain` | Stiff round brim curving up to a point, the "oil-can" form | The common earlier form, 12th-13th century |
| `soft` | Brimless Phrygian-style cap, point fallen forward | Mostly 13th century |

The forms and periods come from the [Wikipedia article on the Jewish hat](https://en.wikipedia.org/wiki/Jewish_hat), which cites Sara Lipton. Check them against the scholarship before the date rules are written. The article calls the material "unclear from art" and suggests metal, woven plant fibre, stiffened cloth or leather. The wool look here is our choice. The ring above the brim has support there; the stitching near the brim edge is our invention, and Daniel likes it.

The palette is off-white, greys and browns. Yellow is left for dress laws.

## How it is built

- `scripts/pointed_hat/build_hat.py knob|plain|soft` writes the mesh, textures and `.asset` file. Change the profile numbers there, not the output.
- `fit_check.py` measures the gap to 140 vanilla male head shapes. `render_hat.py` renders the exported mesh in Blender.
- Skeleton and skin weights come from the vanilla cap `m_headgear_sec_gdp_western_com_01`.
- Tools are outside the repo, in `D:\Documents_D\ck3-3d-tools`: Blender 5.3.1 and IO PDX Mesh 0.91. The add-on's Blender importer does not run on 5.3, so `pdxio.py` loads only its file reader and writer.
- The hats use their own gene, `kehillah_pointed_hats`, so vanilla's headgear gene is not copied. A portrait modifier that picks a hat must also set `headgear` to `no_headgear`.

## Measured

Smallest gap between skull and hat over 140 head shapes: knob 1.64 cm, plain 1.99 cm, soft 2.56 cm, vanilla cap 1.46 cm. Hair and beards are not covered by this check. Triangles: 3,312 / 2,832 / 2,064.

## Live test checklist

Play an adult man. In the console, run `event kehillah_debug.143`. Each run moves him to the next hat: knob, plain, soft, none.

1. The hat appears, sits level and has colour. Pink, black or missing means a texture or mesh problem.
2. Hair does not poke through, with long hair and with a big beard.
3. The knob is not cropped in the character window, event windows and small portraits.
4. The hat follows the head in animations and on a fat, a gaunt and an old character.
5. After the fourth run his usual headgear is back.
6. Other characters look as before.
7. `error.log` has no new lines naming `pointed_hat`.

## Not done

Date and region rules, who wears a hat and how often, women and children, badges, and the yellow versions.
