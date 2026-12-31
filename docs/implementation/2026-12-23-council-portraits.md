**Status: BUILT, NOT YET SEEN IN THE GAME — 2026-12-23. The Rosh ha-Shmirah no longer wears a knight's armour, and Jewish chancellors hold a Hebrew letter.** Asked for by Daniel after seeing Rashi's council.

# Council portraits

## The guard captain's clothes

The Rosh ha-Shmirah is vanilla's marshal, and vanilla puts every marshal below a king in armour at all times. `common/scripted_triggers/kehillah_portrait_overrides.txt` replaces `portrait_wear_armor_trigger` with a copy that skips that rule when the marshal's liege leads a Kehillah. He still wears armour in an army, at a tournament or in a duel. He still holds a sword in the council window, because that comes with the pose.

## The chancellor's letter

Vanilla has two documents. Western, northern and Norse cultures get a sheet with an English sonnet (Norse ones a rune tablet, with that DLC); all others get one in Arabic script.

- Ours keep both sheets and replace the writing with Jeremiah's letter to the exiles (29:1, 5-7), "seek the peace of the city". The text was checked against Sefaria. The divine name is written as he with a geresh. The lettering is a modern typeface, not a medieval hand.
- Every Jewish chancellor holds one, at any court. The East Asian pose keeps vanilla's scroll.
- `scripts/hebrew_letter/build_letters.py` writes the textures and `.asset` files. The models are vanilla's, so our files sit in vanilla's folders.
- The choice is in `gfx/portraits/portrait_animations/animations.modifierpack`, a full copy of vanilla's file with our letters added to its `council_chancellor` pack. Until 31 December 2026 it was a small file of our own with only that pack. That broke every other prop in the game: when the program meets a pack name it already has, it stops reading the file, so all the packs after `council_chancellor` in vanilla's file were lost (croziers, books, goblets, shields, bows). Compare the copy with vanilla's after each patch.
- The props are templates in vanilla's `props_left` and `props_right` genes, written by `scripts/kehillah_build_barbershop.py`.

## Live test checklist

Restart the game first: genes load only at the start.

1. The Rosh ha-Shmirah wears town clothes in the council window, and armour in an army.
2. The chancellor of Worms holds a Hebrew letter, right way up and not mirrored.
3. A Jewish chancellor of a Middle Eastern culture holds the other Hebrew sheet.
4. A Christian or Muslim chancellor still holds vanilla's document.
