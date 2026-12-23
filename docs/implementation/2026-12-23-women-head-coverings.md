**Status: IN NORMAL PLAY, NOT LIVE-TESTED — 2026-12-23. Jewish women who are or were married wear one of vanilla's own head coverings for their region. xTiger reports nothing on the new script. Not yet seen in the live game.** Part of step 2, "Personal headwear", in [the dress spec](../spec/2026-10-23-jewish-dress-and-dress-laws.md). No new models.

# Women's head coverings

Vanilla picks headgear by region, rank, era and DLC, never by marriage, and most of its ordinary sets include a bare head. Our own `kehillah_plain_clothing` also bared the head of a woman leading a community.

Now an adult woman of the Jewish religion who is married, divorced or widowed always gets a covering. A woman who never married keeps vanilla's mix, or a bare head if she leads a community. Daniel asked for married and divorced women; widows were added because they too were married. To drop widows, remove `even_if_dead = yes` from the trigger.

| Clothing region | Sets used |
|---|---|
| Western | Draped or long veils by era; a tied kerchief in eras 1-2; a wrapped cloth later with its DLC |
| Northern | Kerchiefs |
| Byzantine | Draped veils |
| Middle Eastern | Hood, long veil or full wrap |
| Berber, Iberian | Vanilla's sets, with their DLC |
| Indian, African, steppe | Vanilla's one covering for each |

- Rule: `kehillah_women_head_coverings`, at the end of `gfx/portraits/portrait_modifiers/kehillah_clothing.txt`. It must stay below `kehillah_plain_clothing`: they share a priority, and file order decides.
- Who: `kehillah_portrait_covers_hair_trigger` in `common/scripted_triggers/kehillah_portrait_triggers.txt`.
- Landed rulers, and wives of landed kings and emperors, are left out so they keep crowns.
- Religious, armour, wedding and other situational headgear still replaces it.
- Vanilla's DLC checks are kept. Every region that worked without DLC still has a set without it.

## Known gaps

- Chinese dress has no women's commoner headgear in vanilla, so Kaifeng women get no covering from this rule.
- Some coverings let hair show at the front or below, by vanilla's design: the northern kerchief and the hooded veils.

## Live test checklist

1. In the console, run `event kehillah_debug.147`. `debug.log` lists each adult Jewish woman at court as married, widowed or divorced, or never married.
2. The first two groups all have a covering. Try a western, a Byzantine and a Middle Eastern community.
3. A married woman leading a community is covered.
4. A bride in a wedding scene wears the wedding veil, and only one piece of headgear.
5. When a woman marries, she is covered from then on.
6. A barbershop headgear choice still works.
