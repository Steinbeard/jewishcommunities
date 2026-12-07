# Sefarim ledger redesign, commentary links and the Bavli tractates

**Status:** Built 2026-12-06 at Daniel's request ("I like your suggestions! Please build them in the main worktree"). Source checked, xTiger clean for every touched file, and library/writing tests pass. The live check has not been run; see the checklist below. This replaces the window described in [the shelf and ledger record](2026-11-08-library-shelf-and-ledger.md) and [the assessment record](2026-11-15-sefarim-ledger-assessment.md). Both records' rules still apply.

The design follows the 2026-12-06 prototype, a claude.ai artifact titled "Ledger of Sefarim -- prototype". Daniel asked for the prototype, then for commentary and corpus relationships, and then for the factors behind each work's standing.

## Model changes

- **New, distant and neglected.** Daniel said "a newly written book by a rabbi needs to be different than a commentary on the Orit." An Obscure work (tier 4) now has a kind in the rite that sees it. The rite-scope value `kehillah_ledger_obscure_kind_<work>` returns:
  - **2 Distant** when the work belongs to another tradition. A work's tradition is read through `kehillah_rite_<tradition>_trigger`. Shared works and books written in play are never distant.
  - **1 New** when the work is younger than `kehillah_gate_authoritative_years` (30).
  - **3 Neglected** otherwise.

  Only the ledger reads this value; standing rules are unchanged. The Unknown band is split three ways, and the card says which kind applies.
- **Corpus commentaries.** In `commentary_on`, the value `corpus:<corpus>` (with optional `sedarim` coverage) makes a commentary gloss each volume it covers. Rashi on the Talmud, Tosafot and Rabbenu Hananel are now Bavli commentaries. This replaces one arbitrary volume each. The writing-sparks reception bump and the authority effect behave as before: the Bavli volumes are canon, so they receive no reception.
- **The Talmuds comment on the Mishnah.** Each Bavli and Yerushalmi volume has `gemara_on: work_mishnah`. The link is display-only: it appears in the commentary index, in "commentary on" lines and in the ledger's Connections tab. Writing sparks do not treat a Talmud volume as a written commentary.
- **Berakhot and Niddah.** Feedback from readers who know Talmud: a "Talmud Bavli: Zeraim" or "Tahorot" volume felt wrong. The two flags (`work_bavli_zeraim`, `work_bavli_tahorot`) are kept so saves stay valid, but their names and text are now "Talmud Bavli: Berakhot" and "Talmud Bavli: Niddah". Both carry `unit: masechet`. The changed text covers the panel, mastery, study-start, commission, opening-scene and journey lines.

## The ledger window

`gui/kehillah_sefarim_ledger.gui` was rewritten. The window is 1180 wide.

- **Header row:** what the list shows, and the rite dropdown. The rite menu is unchanged.
- **One filter line:** genre toggles, then a Copies button that cycles All, Held, Missing and Sought. Then Watched, Disputed and Sets, and an Order button that cycles date, name and rank.
- **Overview strip:** the work count of each band; clicking a band folds or unfolds it. A "Moved lately" chip counts the works whose standing rose or fell in this rite within ten years; clicking it filters the list to those works.
- **List, by band:** Holy (9-11), Important (5-8), Unknown: newly written / from afar / neglected (4), Contested (3) and Rejected (0-2). Each row shows:
  - the binding;
  - the title, with a check when mastered;
  - a watch star;
  - the date;
  - the standing, with + or - when it moved recently;
  - your copy, or a Seek button.

  With Sets on, the Bavli, the Yerushalmi and the Tanakh each appear as one row of spines. The row sits in the band of its first member in the current order, and it opens to list its volumes.
- **Card beside the list,** with three tabs:
  - **Standing:**
    - the tier in this rite, and for an Obscure work its kind;
    - the year of the last rise or fall;
    - the floor and ceiling;
    - reception as a 0-100 bar;
    - the next-tier checklist, with the same rules as the 2026-11-11 checklist, now one line each;
    - the falling warning;
    - "How you can raise it", which lists the reception values read live from script values, with Seek a copy and Open in the Beit Midrash;
    - every other living rite's tier, where a click switches the ledger to that rite.
  - **Why this standing:**
    - the existing generated assessment: baseline, each argued tenet's status, and the limit and reception rules;
    - the work's record: each global counter times its reception value, plus copies;
    - a note on drift.
  - **Connections:**
    - its set and its place in it, for example "Volume 1 of 6, a single tractate of the Talmud Bavli; the Babylonian Talmud's only Gemara in Seder Zeraim";
    - what it comments on, with coverage;
    - commentaries on it;
    - other works by its author, including books written in play.

    Each linked work is a chip that opens that work's card.

Watching a work is a per-player variable (`kehillah_ledger_watch_<work>`). When a watched work rises or falls in the watcher's own rite, the watcher gets a message (`kehillah_ledger_tell_watchers_effect`). The work's author already receives the existing message, so the author is skipped.

## Files

Generated by `scripts/kehillah_generate_ledger_view.py`, which runs from `scripts/` after `kehillah_library_catalog.py`:

- `common/script_values/kehillah_ledger_view_values.txt`: the obscure kinds.
- `common/scripted_effects/kehillah_ledger_view_effects.txt`: bands and sets, the card's connection lists, the author's other works, and the Disputed marks.
  - The Disputed marks are computed only while that filter is on. A work counts as disputed when one living rite holds it at 5 or above and another at 3 or below.
- `common/scripted_guis/kehillah_ledger_view_guis.txt`: `kehillah_ledger_pick_<work>` and `kehillah_ledger_watch_<work>`.
- `localization/english/kehillah_ledger_view_generated_l_english.yml`: "commentary on" text, set position, and the record lines.

Hand-written:

- `localization/english/kehillah_ledger_view_l_english.yml`
- `common/scripted_effects/kehillah_library_ledger_effects.txt`:
  - the rebuild now also runs bands, Disputed and the card;
  - the recent-change marks;
  - the watcher messages;
  - the order cycle.
- `common/scripted_effects/kehillah_sefer_effects.txt`: the announce effect calls `kehillah_ledger_recent_<rise|fall>_effect`. The rite variables `kehillah_recent_<work>` and `kehillah_recent_year_<work>` last ten years.
- `common/scripted_guis/kehillah_library_catalog_page_gui.txt`: `kehillah_ledger_cycle_order`, `kehillah_ledger_toggle_sets` and `kehillah_ledger_toggle_disputed`.
- `scripts/kehillah_library_catalog.py` and `.json`:
  - corpus commentary targets;
  - `gemara_on`;
  - `unit`;
  - `kehillah_lib_corpus_name_<corpus>`;
  - a commentary index that defines each item once.

## Not done

- **Slim Shas-case cells for Berakhot and Niddah.** The Beit Midrash Shas case draws six hand-placed 40 px volumes from one texture. Narrowing two of them needs new art, not a width change. The names update on their own.
- **A visual tier ladder.** The card shows floor, ceiling and reception as text and a bar.
- **An Approbation action.** "How you can raise it" names approbation, but no ledger button gives one, because the mod has no player-facing approbation interaction to call.

## Live checklist (unrun)

1. Open the ledger from the Beit Midrash. Check the bands, the counts on the overview chips, and that clicking a chip or band header folds the band.
2. Switch rites in the dropdown and from the card's other-rite chips. Check that the bands and the open card follow the switch.
3. Turn Sets on. The Bavli should appear as one row of six spines; open it, then click a spine to open that volume's card.
4. Check the card tabs on three works:
   - Rashi on the Torah;
   - Rashi on the Talmud: Commentary on the Talmud Bavli, with six volume chips;
   - Talmud Bavli: Moed: Gemara on the Mishnah, with commentaries listing Rashi, Tosafot and Rabbenu Hananel.
5. Watch a work. Then raise its reception with a debug event until it rises: the message should arrive, the row should show +, and Moved lately should count it.
6. Turn Disputed on and off.
7. Cycle Copies and Order.
8. Check the Unknown band split at 867 and at 1066 in a Rabbanite rite. Karaite works should be from afar, and recent works new.
9. Check the text on the renamed Berakhot and Niddah volumes in the Beit Midrash, at study, and at mastery.


## Addendum 2026-12-07: the polish pass

Daniel: "I checked out the UI. It looks good but not as great as your prototype! Can you iterate
and improve to make it look cleaner?" The screenshot showed centered, oversized card text, rows as
boxed buttons, band headers reading "- Unknown: newly written ... 1 works", "Banned" run into "and
rise", the card's first line clipped under the tabs, cramped filters, and a long "How you can raise
it" list. Changes (builder: a scratch script; the .gui is the maintained file):

- **Rows** are one flat list button the full width of the list, with the spine, title, star,
  mastered check, date, standing and copy drawn on it. Clicking anywhere on the row opens the card.
  There are no dividers between rows. The date is weak text.
- **Band headers** are flat: a fold arrow (`button_expand`), the band name in the medium font, and a
  bare count on the right, ruled underneath. "works" is gone (`KEHILLAH_LEDGER_WORKS` removed).
- **Set rows** follow the same pattern: a flat full-width button with a fold arrow.
- **Overview chips** share the window's width, with the label on the left and the count on the
  right. The filter buttons are narrower.
- **The card** text is left-aligned (`kehillah_ledger_card_line` and `kehillah_ledger_card_text`).
  Section headings are small, weak and ruled (`kehillah_ledger_card_heading`, now a vbox with a
  `heading_text` block). The scrollbox has a top margin, so the first line clears the tabs.
- **How you can raise it** is now one line ("Master +2 · Teach +5 · ..."). The full list, with the
  shelf rule, is its tooltip (`KEHILLAH_LEDGER_RAISE_TT`). The Seek button moved to the new **Your
  copy** section.
- `KEHILLAH_LEDGER_RANGE_B` begins with a space before `#weak`, so the floor's name and "and rise"
  no longer run together.
- **Your copy** (sefer wear): see the 2026-12-07 addendum to
  [sefer condition and genizah](2026-11-24-sefer-condition-and-genizah.md).

Live check (unrun): compare the window to the prototype; check that clicking a row anywhere opens
its card, that the star and Seek still take their own clicks, that the band arrows fold, and that
the card's first line is not clipped.
