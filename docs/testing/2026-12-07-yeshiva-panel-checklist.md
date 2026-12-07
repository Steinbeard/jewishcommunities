**Status:** checklist for a live test, not yet run (2026-12-07). Source-checked and xTiger-clean on
the touched files; not booted.

# Yeshiva domicile panel: live-test checklist

## What changed

The yeshiva used to be a "Yeshiva" page behind a Books/Yeshiva tab bar inside the Library panel.
It is now its own side panel of the domicile window (Daniel, 2026-12-07: "Yeshivas should have
their own domicile pane separate from the library, and should only show if the kehillah has a
yeshiva").

- `gui/kehillah_domicile_yeshiva.gui`: `kehillah_yeshiva_body`, the old yeshiva page moved
  unchanged, minus its title line (the panel header now shows the yeshiva's name).
- `gui/window_domicile.gui`: a Yeshiva tab under the Library tab, shown only when
  `kehillah_has_yeshiva_value > 0`, and a `kehillah_domicile_attached_yeshiva` panel in the same
  600 x 690 slot as the Library.
- `gui/kehillah_domicile_library.gui`: the tab bar and the yeshiva page are gone, and so is the
  `kehillah_lib_show_yeshiva` GUI variable. The standalone Library window (another community's
  library) has no yeshiva page now. It still has its one-line "its yeshiva" note.

How it's built: the two panels share `kehillah_lib_panel_open`, which now means "the Library or
the Yeshiva is open". A second variable, `kehillah_yeshiva_view`, says which of the two. Every
vanilla tab, building opener and the Households openers already clear `kehillah_lib_panel_open`,
so they close the Yeshiva too, with no new clear lines. **Behaviour change:** the Library tab
used to Toggle, so clicking it again closed the panel. Now it Sets, like Households does: close
it with the header's X. With a Toggle, clicking Library while the Yeshiva was showing would have
closed the panel instead of switching to the Library.

## Checks

1. Worms 1066, no yeshiva: the domicile window shows the Library tab and **no** Yeshiva tab. The
   Library opens straight to the books, with no Books/Yeshiva bar above them.
2. Give the community a yeshiva (`kehillah_yeshiva_debug` events): the Yeshiva tab appears under
   the Library tab, with the Rosh Yeshiva icon, and its tooltip reads correctly.
3. Yeshiva tab: the panel opens with the yeshiva's name in the header, then renown (the Greatness
   note on hover), the head, the three focus buttons and the student portraits. The tab is
   highlighted and the Library tab is not.
4. Switching: Yeshiva → Library shows the books (the shelf lays itself out) and moves the
   highlight. Library → Yeshiva works the same way. Households → Yeshiva and Yeshiva →
   Households replace each other.
5. Any vanilla tab (Overview, Patrons...) or a building slot while the Yeshiva is open: the
   Yeshiva closes.
6. The X closes the Yeshiva. Closing and reopening the domicile window opens it with no side
   panel.
7. Focus buttons still change focus from the new panel. Their text and tooltip state lines are
   unchanged.
8. Another community's Quarter that has a yeshiva: the tab shows, the focus is one line of text,
   and there are no buttons.
9. After each step, check `error.log` for new `kehillah_domicile_yeshiva` or `window_domicile`
   lines (tooltip floods).

To tune if it looks thin: the student grid is still 4 across (`datamodel_wrap = 4`), sized for
the old layout. The 600-wide panel has room for about 8.
