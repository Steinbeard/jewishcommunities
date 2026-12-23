# Sefarim portraits - 2026-12-23

**Status:** Built in the shared worktree; packed DDS and catalog mapping verified at source level. Live rendering pending: the Terra tester could not establish CK3 process ownership through CIM, so no instance was launched or controlled.

Daniel requested more visual variety than the vanilla chronicle icon shown for every sefer in the study-scheme panel, and approved handmade manuscript illustrations with subtle variations within each family, including the Orit and Samaritan Torah. This is presentation only; it does not change book ownership, standing, methods, mastery, or citations. The existing painted shelf and spine assets described in [the previous library visual pass](2026-11-08-library-visual-pass.md) remain unchanged.

## Assets and mapping

- Four approved transparent source atlases are preserved in `scripts/sefer_portrait_sources/`. `scripts/kehillah_generate_sefer_portraits.py` crops them, retains the main connected alpha component, normalizes the frame sizes, and packs 36 128x128 portraits into `gfx/interface/icons/kehillah_library/kehillah_sefer_portraits.dds`.
- The 219 current catalog entries receive a one-indexed frame through `common/script_values/kehillah_sefer_portrait_values.txt`. Scripture, Mishnah, Bavli and Yerushalmi orders have deliberate assignments; most other historical works use a stable hash of their identifier within the relevant manuscript family. Five Bavli variants cover six orders, so Zeraim and Tahorot share one. In-play authored slots choose the same stable variant within their stored literary form, with a commentary fallback for legacy slots without a form.
- The Torah scroll, Samaritan Torah scroll, and Ethiopian Orit codex have distinct frames. The manuscript lettering is illustrative rather than an accurate transcription, especially the Samaritan script.
- The catalog generator also refreshes the compact visual lookup when works are added; the art only needs repacking when the source images or frame order change.

## Interface

- `gui/kehillah_scheme_widget.gui` and its generator draw the current sefer in the 70px target slot without changing its linked library or tooltip.
- The shared work card (including the Ledger of Sefarim detail and hover cards), work/acquisition rows, and corpus-volume rows use the same portrait. The standing frames, mastery marks, and shelf spines remain as before. Generic library navigation icons still depict a library, not an individual work.

## Verification

- All 36 frames were opened back from the DDS, confirmed nonempty with transparent corners, and inspected at 70px against a dark background. Neighboring fragment artifacts in two frames were removed by the connected-component crop.
- The generated mapping covered all 219 catalog keys and reproduced the same output on repeat generation.
- xTiger before and after: 0 fatal, 1,357 errors, 3,478 warnings, 37 untidy, 97 tips (existing CK3/version diagnostics; no new findings). A generated-file encoding warning was fixed by writing the script values with a UTF-8 BOM.
- Live checklist: restart CK3; study Bavli Nezikin and another order, check that the target portraits differ; hover either and verify the work card shows the same manuscript; open the Ledger and inspect Torah, Samaritan Torah, and Orit where available. Check an authored work and verify the book's identity is unaffected by mastery or rite standing. Check long titles and condition/header buttons for clipping.

## Addendum 2026-12-23: the panel moved to CK3 1.21

- `gui/kehillah_scheme_widget.gui` was still a copy of 1.20's `widget_own_scheme_item`. It is now generated from 1.21.2's, which adds the Push for Advantages button on merchant trade schemes, tightens the spacing and drops a debug-only contract line. A line-by-line comparison against vanilla found the same set of our additions before and after.
- `scripts/kehillah_make_scheme_widget.py` now reproduces the file exactly. It used to garble the "Sefer" label under the book, and it did not know the 100 by 150 portrait slot of 2026-11-24, which had been edited by hand. After a CK3 update, rerun it: `python scripts/kehillah_make_scheme_widget.py "<game>/gui/window_intrigue.gui" gui/kehillah_scheme_widget.gui`. `kehillah_scheme_widget_sparks.py` is no longer needed; the generator covers it.
- xTiger adds two warnings, `HasGroup` and `TriggerPushForAdvantages`: 1.21 functions in vanilla's own button that the 1.20 linter does not know.
- Live checklist: a merchant's trade scheme shows Push for Advantages and it opens; the Studying Torah and writing schemes look as before.
