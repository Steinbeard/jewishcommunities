# Canon as a rite doctrine, and a standing hover about this book

**Status:** BUILT 2026-12-13, xTiger-clean, not live-tested. Daniel's request of 2026-12-13.
Supersedes, in content, one assumption of
[2026-11-11-standing-one-scale.md](2026-11-11-standing-one-scale.md): "Canon is still by
tradition, not yet by rite". Canon is now set by a rite doctrine.

## Why

Daniel: the standing tooltip should be "more particular to the current work and why it's at
that level. E.g. 'Minhag Ashkenaz's Rabbinic Canon doctrine sets Torah as Divine' — I think it
would make sense to have an actual doctrine setting this." The neighbouring tiers should work
like vanilla's devotion levels: hover one to see it.

## The doctrine

The new doctrine group **Canon** (`kehillah_canon`) is a clergy group. It is locked to the
religion and available when a Jewish faith is created. It has six doctrines:

| Doctrine | Canon | Rites | Divergence |
|---|---|---|---|
| Hekhalot Canon | the Babylonian canon, plus Sefer Yetzirah and Hekhalot Rabbati as Foundational | merkabah | 0 |
| Babylonian Canon | Scripture, the Mishnah, the Babylonian Talmud | rabbinism, minhag_ashkenaz, minhag_sepharad, kabarism | 5 |
| Canon of the Land of Israel | Scripture, the Mishnah, the Talmud of the Land of Israel | minhag_yerushalmi | 10 |
| Orit Canon | the Orit and the Ge'ez scriptures; no Oral Torah | haymanot | 27 |
| Scripture Alone | Scripture only | karaism, malabarism | 35 |
| Samaritan Canon | the Samaritan Torah only | samaritan | 50 |

Karaism and malabarism hold the vanilla Toraic Halakha Authority, which is why they get Scripture
Alone. The Israelite rite has no Canon doctrine; its scriptures show the old "Fixed by doctrine".

**Renamed and added 2026-12-13 (Daniel).** "Canon of the Bavli" became **Babylonian Canon**. The
Samaritan and Orit canons were added.

**Divergence.** The group is a `sequence`: two rites diverge by the difference of their values,
running from the widest canon to the narrowest.
- Babylonian and Land of Israel: 5.
- Babylonian and Orit: 22.
- Babylonian and Scripture Alone: 30, the Karaite schism.
- Orit and Scripture Alone: 8.
- Scripture Alone and Samaritan: 15.
- Babylonian and Samaritan: 45.

Hekhalot sits at 0: 5 from Babylonian, 10 from Land of Israel. A rite is heretical within its faith
above 65, counting all its doctrines. The rites that share a faith today differ by at most 5 here.

**Changing it.** The group is available when a Jewish faith is created or reformed. A Rabbinic
rite that chooses another Canon follows that doctrine: `kehillah_rite_bavli_trigger` and the
Yerushalmi trigger read the doctrine first. They use the old rite checks only when a rite has
no Canon doctrine at all.

**What reads it.** The doctrine is read through the existing rite triggers in
`common/scripted_triggers/kehillah_rite_tradition_triggers.txt`. The Karaite and Samaritan sides
still read vanilla's Halakha Authority doctrine for anything other than the hover.

So the numbers are unchanged; what has changed is which doctrine sets them.

## The Hekhalot Canon (built 2026-12-13)

Daniel asked whether Merkabah should hold Sefer Yetzirah as canon, and approved this ("Yes,
build it").
- **What it holds:** the Babylonian canon, plus **Sefer Yetzirah** and **Hekhalot Rabbati** as
  Foundational. The Merkavah circles were rabbinic, and they treated the ascent and creation
  texts as revealed esoteric tradition.
- **Left out:**
  - **Shiur Qomah**: revered in those circles but already controversial. It stays an earned book
    that can climb.
  - **Sefer HaRazim**: magic, not ascent literature.
  - **The Zohar**: too late.

**How it works.** Both books stay ordinary, earned works in the catalog. There is no `canon`
field, so every system that treats canon as canon everywhere leaves them alone.
- Only the standing a Hekhalot rite sees is fixed at 9 (`kehillah_lib_standing_*` and
  `kehillah_lib_rite_standing_*`). This is the same path a Synod's `kehillah_canon_<work>` takes.
- The list is `HEKHALOT_CANON` in `scripts/kehillah_library_catalog.py`.
- For a Merkabah reader they are therefore core texts, which bring depth, pips and teachers,
  and they count among the library's missing foundations and its canon Greatness.
- The rite's yearly reckoning still runs underneath, but it is not shown while the doctrine holds.
- `kehillah_rite_bavli_trigger` holds for the Hekhalot Canon too, so Merkabah keeps the Bavli as
  canon.

## The standing hover

- **The canon line.** For a canon work, the hover names your rite and its doctrine. A Yerushalmi
  tractate in a Bavli rite, or the Talmud for a Karaite, gets a line saying the doctrine leaves it
  out of the canon.
  - The values are `kehillah_lib_canon_doctrine` (0–3) and `kehillah_lib_canon_view_<work>`
    (0, 1 or 2).
  - The loc keys are `KEHILLAH_CANON_BY_<view>_<doctrine>`.
- **"Next up" and "Next down"** each show only the tier's name. Hovering one shows that tier's
  name, its meaning and how a book reaches it (`KEHILLAH_CANON_HOW_UP_*` / `_DOWN_*`).
- **The "Hover here for the whole scale" line is gone.** The full ladder is still in the Ledger's
  standing column.

## Not done

- **No new canon contents.** Anan's works are not Foundational for Karaites. That needs canon
  values per work per doctrine, and Daniel hasn't asked for it yet.
- **No way to change the doctrine in play.** A synod or reform that changes a rite's Canon
  doctrine is still only a proposal.
- **Old saves.** Rite doctrines are given when the game starts, so a save begun before this has
  no Canon doctrine in the faith window. The hover still names one, because it reads the
  fallback triggers.
