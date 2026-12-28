**Status: BUILT BY READING ONLY, 2026-12-28. Not linted, not played.** Approved by Daniel. While a badge decree or the ghiyar is enforced on a community, its men wear it on their heads: a coloured pointed hat under a Latin lord, a yellow turban under a Muslim one. No chest badge, no star, no armband. Builds on [the pointed hats](2026-12-23-pointed-hats.md) and [the decree](../spec/2026-11-01-decree-situation.md).

# Headgear under an enforced decree

## Who wears what

| Decree | What the men wear |
|---|---|
| Badge, Latin lord | The oil-can hat; from about 1300 (by birth year, as for the ordinary hats) the knobbed one. In the decree's colour: yellow, red or saffron |
| Ghiyar, yellow sash | The base game's plain, compact turban, in yellow |
| Ghiyar, a sign over the door | Nothing. The text orders nothing to be worn, and the verdict event already treated it so |
| Badge, any other lord (Byzantine, pagan) | Nothing. The pointed hat belongs to Latin Europe |

- Adult Jewish men only: the leader and everyone at his court. Women and children never, as with the ordinary hats.
- The leader who bought an exemption, his wife and his close family (parents, children, siblings, grandparents, grandchildren) are left out.
- What wins over it is what wins over the ordinary pointed hat: helmets, sickbeds, prison, wedding clothes, disguises, jesters, spectacles, Kohen Gadol dress. Tefillin replace it at morning prayer.
- The form the decree names (ring, tablets, patch, hat) is text and changes nothing here. No text promises that the portrait shows it, so none was changed. The tablets are white in the text, yet the hat takes the colour the decree rolled.

## How it works

- **The mark of an enforced decree** was, and is, `kehillah_badge` on the community title, set by the verdict for 20, 30 or 40 years. The situation itself closes soon after the verdict.
- The verdict now also sets, on the title and for the same years: `kehillah_badge_dress` (what is worn), `kehillah_badge_realm` (the sovereign's primary title) and, if bought, `kehillah_badge_exempt` (the leader who bought it). See `kehillah_badge_choose_dress_effect`.
- `kehillah_prescribed_headgear.txt` (portrait modifiers, priority 7, after the ordinary hats) asks `kehillah_portrait_decree_dress_trigger`. Its first real line reads one variable through `court_owner.primary_title`, so nearly every character stops there. No lists are walked, and no character is flagged.
- **Colours need no new art.** Seven new entities reuse the hats' and the turban's meshes and masks. Their palettes are base-game files whose column for the hat holds one colour: `color_palette_tgp_minister_06` (yellow 229,198,0, with a cream band), `color_palette_tgp_korean_nob_01_hi` (madder red 142,48,49) and `color_palette_buddhist` (saffron, three close shades). If a patch changes one, the colour changes with it.
- The seven templates sit at the end of our copy of the headgear gene, and `kehillah_build_barbershop.py` writes them. They are not in the barbershop.

## How it ends

| Way | Portrait |
|---|---|
| The years run out | Ends; the variables expire together |
| The lord dies | Stays, under whoever holds the same realm title: the decree is set for years, not for a life |
| The realm title is destroyed, or the county passes under another sovereign | Ends |
| The Quarter moves to another realm | Ends |
| Expulsion, or the community breaks up | Ends: the title is gone, or no longer his |
| A member moves court, becomes an adventurer, converts, takes land or dies | Ends for him |
| The decree is laid aside or withdrawn | Never began |
| Repeal | Nothing in play repeals an enforced decree today. `kehillah_badge_lift_effect` is ready for one |

## Known gaps

- **Rules and portrait can part.** After a move or a change of sovereign the hats go, but `kehillah_badge` (more danger) and the leader's modifier "The Badge" run to the end of their years, as before. Not changed here: it is a rule, not a picture.
- Decrees already enforced in an old save show no headgear.
- The old one-event badge (`kehillah_incident.0010`, now reached only from the console) sets no headgear.
- Not known from reading: whether a hat a player chose in the barbershop, or its colour, wins over this one.
- A badge under a Byzantine lord, women's veils in a decreed colour, and a chest badge would need decisions or new art.

## Test steps

The console events act on the player; to act on another leader, add his character id. Reopen the window after each one. They work under any lord and in any year.

1. As an adult male leader in the Worms bookmark, run `event kehillah_decree_debug.4`. He wears a yellow oil-can hat with a cream band. Pink, white or black means the palette or the mesh failed.
2. Look at a Jewish man at his court (same hat), a woman (unchanged), a child (unchanged), and a man at another court (unchanged).
3. `event kehillah_decree_debug.7`: dark red. `event kehillah_decree_debug.8`: saffron.
4. `event kehillah_decree_debug.5`: yellow turbans, in the shape of the plain one Middle Eastern leaders wear. Check hair and beard.
5. `event kehillah_decree_debug.4`, then `.9`: the leader and his sons lose the hat; an unrelated courtier keeps it.
6. `event kehillah_decree_debug.4`, then send a courtier to another court, and convert another: both go bareheaded or back to their own headgear.
7. `event kehillah_decree_debug.6`: everyone looks as before step 1.
8. Repeat step 1 with a leader who chose a hat in the barbershop. Note which one shows.
9. As the lord of a community, run `event kehillah_decree_debug.4 <leader's id>` and look at the leader and his court.
10. Repeat steps 1 and 7 in the 867 and 1178 bookmarks, and with a man born after 1310 for the knobbed hat.
11. The real path: `event kehillah_decree_debug.1`, let the decree be enforced, and compare the colour with the text. Under a Muslim lord, a sash gives turbans and a sign gives nothing.
12. `error.log` has no new lines naming `kehillah_decree`, `kehillah_badge` or `kehillah_prescribed`.
