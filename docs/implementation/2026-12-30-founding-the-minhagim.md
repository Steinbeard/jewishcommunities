# Founding Minhag Ashkenaz and Minhag Sepharad in play

**Status: built 2026-12-30 at Daniel's request; xTiger-checked, not played. Needs a restart.** It
covers starts before 1000 (the 867 bookmark). In 1066 and 1178 both rites exist from the first day,
as before.

## What happens

| | Minhag Sepharad | Minhag Ashkenaz |
|---|---|---|
| A player may found it | leading a Rabbinic community in Iberia or the Maghreb | the same in Ashkenaz or England |
| Otherwise it forms | 940-960 (8% a year, certain in 960) | 990-1000 (15% a year once Ashkenazi culture exists, certain in 1000) |
| Who comes with it | Hasdai ibn Shaprut, to Cordoba if it has a community | Rabbenu Gershom, to Mainz if it has a community |
| Who takes it | Sephardi and Ma'aravi Jews, and communities in the region | Ashkenazi Jews, and communities in the region |

- **The decisions** (`kehillah_minhag_founding_decisions.txt`) are major ones. They cost 500 piety and
  300 prestige, and ask for a rabbi with 16 Learning whose community has a yeshiva. They give
  Greatness and renown. The computer never takes them.
- **Ashkenazi culture comes first.** It still emerges by chance in 950-1000. The rite follows it, and
  a player who founds the rite early brings the culture about at the same moment.
- **If a player was first**, Hasdai and Gershom still come in their own time and keep that rite.
- **No community in Ashkenaz.** None stands there in 867. If none has been founded by then, Gershom
  founds one, at Mainz if the county allows it.
- **Only Jews on the main rite (Minhag Bavel) are changed.** Yerushalmi and Minhag Dan are left alone.
- **Players are asked.** A player who leads a community in the region gets an event and may refuse.
  Other Rabbinic players get a message.
- **Provence** joins Minhag Sepharad in 1000, which keeps Daniel's rule of 2026-12-28.
- **The ban on second wives** binds Ashkenaz only. Founding the rite also stops the base game's event
  that would lay it on every Rabbinic Jew.
- **If the founder's years have passed** (970, 1028) and there is still no rite, the leading computer
  leader in the region founds it. This is also how an old 867 save catches up.

## Choices that are not Daniel's

The years and odds, the costs and requirements, that a player may refuse, and that each man comes as a
member of a community and not as its leader (Gershom leads only if he has to found one).

## To check in the game

Start in 867. `event kehillah_minhag_debug.N`: `.1` Sepharad now, `.2` Ashkenaz now, `.3` report in
`debug.log`, `.4` piety, prestige, Learning and the rabbi trait.

1. As Kairouan, the decision Found Minhag Sepharad shows. After `.4`, and with a yeshiva, it can be
   taken: the event opens, the rite exists and the Iberian and Maghrebi leaders keep it.
2. In a fresh game as Kairouan, `.1`: Hasdai is at Cordoba and event 0004 asks whether to follow.
   Try both answers.
3. In a fresh game, `.2`: Gershom founds a community at Mainz, the county map shows Ashkenazi culture,
   and the main rite still permits a second wife.
4. `error.log` is clean after each.
