# GUI overrides moved to CK3 1.21.2 (2026-12-25)

**Status:** built, no real new xTiger reports (see Checks), not yet looked at in the game. Follows
[the 1.21.1 port](2026-12-03-ck3-1.21.1-port.md). Covers only the ten vanilla `.gui` files this mod
replaces whole; script overrides were not checked against 1.21.2 here.

## Why

`error.log` reported "Could not find data system function 'HasImmediatelyUpgradableBuilding'" and two
missing texts (`HOLDING_RECOMMENDED_CONSTRUCTION_HERE`, `VIEW_MAA_ORIGIN_TT`), all from our copy of
`gui/window_county_view.gui`, which was still 1.21.1's. 1.21.2 dropped that function and those texts.

## How it was merged

There is no saved copy of the 1.21.1 game. Its version of each file was rebuilt from three things we do
have: our file just before the 1.21.1 port (`0d22c97c^`), our file just after it, and
`D:\ck3-base-1.21.0.3`. Taking our edits back out of the ported file leaves vanilla 1.21.1. That was the
base for `git merge-file` with the installed 1.21.2 file.

## What changed

**`window_county_view.gui`: merged, no conflicts.** The set of lines we add to or change in vanilla is
exactly the same before and after. What vanilla brings:

- One hammer icon for "something can be built here", in two colours: affordable now, or allowed but not
  affordable yet. It replaces the separate build and upgrade icons (`widget_icon_can_construct_in_district`,
  `widget_icon_can_upgrade_building`).
- A recommended building says why in its tooltip.
- Market needs come from the holding, with a list of the hidden ones.
- The "create new holding" window has a new frame and wider rows.
- Three vanilla types are gone (`widget_icon_can_build`, `widget_icon_can_upgrade`,
  `widget_in_queue_district_item`). Nothing else in the mod used them.

**`window_domicile.gui`: four small layout changes were missing.** Long building names wrap in the
build list; that row has wider spacing; its effect text is 450 wide instead of 500; and the
construction status line is centred and wraps. A garbled dash in a comment was put right.

**The other eight need nothing.**

| File | Against 1.21.2 |
|---|---|
| `window_military.gui`, `window_my_realm.gui` | Changed since 1.21.0.3; our copies already have it all |
| `window_character.gui`, `window_faith.gui`, `window_decisions.gui`, `window_title_appointment.gui`, `hud_notification_templates.gui`, `shared/mapmodes.gui` | Vanilla has not changed since 1.21.0.3 |

In all ten, every vanilla line our copy lacks is one we replaced on purpose.

## Checks

- **xTiger:** 6,963 reports before, 6,995 after. 57 are new and 25 are gone, all warnings of the kind
  "unknown datafunction" in `window_county_view.gui`. Each new one is on a line copied word for word from
  vanilla 1.21.2; xTiger is built for 1.20 and does not know the newer functions. Nothing new on our lines.
- **Open game:** a debug game that was running reloaded its interface after the change (16:14:14). The
  county view errors that every earlier reload had logged were gone, and no new ones came. The windows
  themselves were not looked at.

## To look at in the game

1. A county of your own: hammer icons on the holding and its districts, gold when affordable and another
   colour when not, and the reason in a recommended building's tooltip.
2. The round Jewish community button by the holding tabs, with its community and library cards.
3. An empty holding slot: the "create new holding" window.
4. The market needs hover at the top of the county.
5. The Quarter: the list of buildings to construct (long names wrap), and the status line while one is
   being built.
6. `error.log`: no `HasImmediatelyUpgradableBuilding`, and no missing text at `window_county_view.gui`.
