# Canon as a rite doctrine, and a standing hover about this book

**Status:** BUILT 2026-12-13, xTiger-clean, not live-tested. Daniel's request of 2026-12-13.
**Revised 2026-12-14:** the doctrine is now Rabbinic only, with three choices; see "Rabbinic only"
below, which supersedes the six-doctrine table in "The doctrine" and the Hekhalot section's name.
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

## Rabbinic only (2026-12-14)

Daniel: "it's confusing that we have this in addition to the Rabbinic/Samaritan/Karaite things...
Maybe some of the canon should be controlled by those? And this could control whether the
Yerushalmi or Bavli and/or Hekhalot literature is considered foundational, as a rabbinic rite".
Also: "rabbinic should know Scripture alone but not Orit Canon or Samaritan canon", and Scripture
Alone should diverge enough to leave the faith.

- **Two layers.** Vanilla's **Halakha Authority** (Rabbinic / Toraic / Samaritan / Kohenimic)
  decides whether there is an Oral Torah at all. It already gives Karaites, Samaritans and the
  Beta Israel their canons, so the Scripture Alone, Samaritan and Orit Canon doctrines are
  **removed**. The Karaite, Malabar, Samaritan and Haymanot rites no longer carry a Canon doctrine.
- **The group is renamed "Rabbinic Canon".** It is offered only when the faith has Rabbinic
  Halakha Authority (`is_available_on_create`), and each doctrine `can_pick`s only with it
  selected. It holds three doctrines:

  | Doctrine | Foundational beside the Mishnah | Divergence |
  |---|---|---|
  | **Canon of the Chariot** (was "Hekhalot Canon") | Babylonian Talmud, Sefer Yetzirah, Hekhalot Rabbati | 0 |
  | **Babylonian Canon** | Babylonian Talmud | 5 |
  | **Canon of the Land of Israel** | Talmud of the Land of Israel | 10 |

- **Leaving the Oral Torah** is changing Halakha Authority. That is vanilla's doctrine, a
  `category` group whose doctrines carry divergence 50 each. A category group sums the two
  compared doctrines, so Rabbinic against Toraic, Samaritan or Kohenimic is **100**. That is over
  the heretical threshold (65) on its own, so no override is needed. (Corrected 2026-12-14: an
  earlier note here read it as 50.)
- **Who knows what.** A Rabbinic reformer sees only the three Rabbinic canons. Toraic and the
  others stay in vanilla's own group.
- **The standing hover** still names what sets a book's place. A Karaite now reads "Karaism's
  Toraic Halakha Authority rejects the Oral Torah" (`KEHILLAH_CANON_BY_*_3..5`). Values 3–5 of
  `kehillah_lib_canon_doctrine` now come only from the rite triggers.

## Icon and descriptions (2026-12-14)

Daniel: "change the icon for canon doctrines to a book", and "link the actual canon books and
standing levels in the description".
- **Icon:** the group and all six doctrines use an open-book silhouette, the same black
  silhouette style as vanilla's. It was made from the outline of vanilla's books trade icon.
  - `gfx/interface/icons/faith_doctrine_groups/kehillah_canon.dds`
  - `gfx/interface/icons/faith_doctrines/kehillah_canon_doctrine.dds`
- **Descriptions:** each says which books stand at which tier. For example: "The Torah is held
  Divine. Nevi'im and Ketuvim are held Prophetic. The Mishnah and the Babylonian Talmud are
  Foundational."
  - Each book name is underlined (`#L`) and opens that book's own hover (`kehillah_lib_tt_<work>`).
  - Each tier keeps its colour and opens its tier hover (`KEHILLAH_STANDING_TT_<n>`).
  - "Babylonian Talmud" and "Talmud of the Land of Israel" open a hover that lists their orders,
    each linked in turn.
  - Each description ends with a link to the Standing glossary entry.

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

## Addendum, 2026-12-21: one slot for every branch

Supersedes the removal of 2026-12-14. Scripture Alone, the Samaritan Canon and the Orit Canon are
doctrines again, in the same slot as the three Rabbinic canons, and each branch is shown only its own.
The standing hover names the canon for every branch. Old saves gain theirs each January. Design:
[ways of reading addendum](2026-12-20-ways-of-reading-addendum.md), section 8. Build:
[implementation note](../implementation/2026-12-21-ways-of-reading.md).
