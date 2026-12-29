**Status:** built 2026-12-29, no new xTiger reports, not played. On Daniel's order of the same day: "We should just make sure that we don't show ones that don't make sense to non rabbinic Jews, but it's good to make ones specifically tailored for rabbinites."

# Whose court hears a case

Any Jewish community may hold a Bet Din. A Karaite judge needs learning, a Samaritan judge must be a kohen, a Rabbinic judge must be ordained. Until today the draw never asked about the community's tradition, so a Karaite court could be asked about a cracked shofar.

Now a case that rests on Rabbinic law, or on a custom that other Jews do not keep, is drawn only for a leader whose rite it suits. The rite counts, not the faith, so a rite that changes its Torah Tradition changes its cases too.

| Heard by | Cases |
|---|---|
| Rabbinic only (12) | 4 Recalcitrant Husband, 11 Notched Knife, 14 Needle in the Goose, 15 Leaking Mikvah, 16 Half-Sisters, 21 Changed Prayers, 44 Reader's Accent, 66 Festival Wine, 67 Cracked Shofar, 69 Cantor's Old Ban, 76 Two Customs for One Fast, 114 Convert's Betrothal |
| Rabbinic and Karaite (2) | 72 Paschal Oven, 75 Sukkah in the Courtyard |
| All but Samaritans (2) | 13 Marked Purse (Elijah), 32 Refugees (Purim) |
| All but the Beta Israel (5) | 61 Missing Torah Scroll, 74 Mistake in the Name, 115 Priest's Portion, 116 Funeral Under the Window, 117 Priest's Bride |
| Everybody (19) | the rest |

**What is left:** Rabbinic 40, Karaite 28, Samaritan 24, Beta Israel 21. At three cases a year, a Karaite court has heard them all after about nine years, and starts again.

## Where it is

- `TRADITIONS` in `scripts/kehillah_generate_ruling_cases.py`: each case with its reason. A new case that is Rabbinic only gets a line there.
- `common/scripted_triggers/kehillah_din_tradition_triggers.txt`: the four conditions.
- The draw and `kehillah_din_doc_case_left_trigger` were written by the generator's own `write_draw`; no text was regenerated.

## What the reasons rest on

Read on the page:

- Shofar: Karaites keep the first of Tishri as a day of contrition, "not of the blowing of the shofar" ([Jewish Encyclopedia, Karaites](https://www.jewishencyclopedia.com/articles/9211-karaites-and-karaism)).
- The fast: the tenth of Av in place of the ninth (same).
- Prayer from the Psalms in place of the usual liturgy (same, of early Karaism; it says that later Karaites took in poems after the Rabbinic pattern).
- Samaritans build the sukkah indoors, and lay that to Byzantine persecution ([Wikipedia, Samaritanism](https://en.wikipedia.org/wiki/Samaritanism)). That they do not keep Purim rests on a search summary only.
- Karaite women ([Jewish Women's Archive](https://jwa.org/encyclopedia/article/karaite-women)): courts could end a marriage by decree from the early eleventh century (4); daughters inherit equally with sons (16); Karaites immerse in running water and have no ritual bath (15).

From general knowledge, not looked up: 11, 14, 44, 66, 69, 72, 114, that Samaritans do not wait for Elijah, and that the Beta Israel have no Hebrew scrolls and no priests of Aaron's line. Karaites did write rules of slaughter, and may have asked about a notched knife too; 11 is held back because its argument is the Talmud's.

## Left

- No case is written for Karaites, Samaritans or the Beta Israel alone.
- The tradition of the convening leader decides. A guest judge from another tradition does not.
- The 77 older cases are never drawn, so they have no mark.
