# Publishing a release

**Status:** written 2026-12-31 for 0.9.0, the first public Beta. For uploads after the 0.2.0 test
version this replaces [Uploading the pre-alpha privately](steam-private-upload.md), which stays as the
record of the first uploads and of the launcher's traps.

## The two Workshop items

| Item | What it is | Who has it |
|---|---|---|
| [3841299043](https://steamcommunity.com/sharedfiles/filedetails/?id=3841299043) | Jewish Communities (Pre-Alpha), 0.2.0-prealpha, unlisted | The invited testers |
| ITEM_ID_LINE | Jewish Communities, 0.9.0 | Hidden until Daniel makes it public |

The Beta has an item of its own so that the testers' game does not change under them, and so that the
public page starts without the old comments. When the Beta is public, put a line at the top of the old
item that points to the new one.

## 1. Build

```
python scripts/kehillah_build_release.py --out E:/agent-scratch/<task>/package --version 0.9.0
```

- It builds from a **commit** (`--ref`, by default the current one), so uncommitted work never ships.
- Only `common events gfx gui history localization` go in, with a descriptor, the thumbnail and
  `RELEASE_INFO.txt`, which names the commit. About 410 MB.
- Our English text is copied into the eight other languages. Without that the game shows raw keys
  there. Texts of ours that replace a vanilla one are left out, so those players keep the translation.

## 2. Check

1. xTiger on the package: no `fatal`. Most `error` lines are its false reports on 1.21; compare with
   the last run and look at what is new.
2. Boot the package **without debug mode, in a user folder of its own**, and read `error.log`. This
   finds what xTiger cannot. On 31 December it found that a small portrait file of ours was making the
   game lose vanilla's croziers, books, shields and bows, and that the Temple story could never start.
3. Start a game and play: the opening lesson, a building, a course of study, a sitting of the Bet Din.

## 3. Upload

The Steam client must be running and signed in on this machine. Nobody types a password.

```
python scripts/kehillah_steam_upload.py create  --package <package> --version 0.9.0
python scripts/kehillah_steam_upload.py update  --item <id> --package <package> --note docs/release/<note>.txt
python scripts/kehillah_steam_upload.py status  --item <id>
```

- `create` makes a new item, sets it to **hidden** before anything else, and only then sends the
  content. `update` never touches who can see the item.
- The script does not make an item public. That is done by hand on the item's page, under
  *Change Visibility*.
- The page's text is `steam-workshop-description.bbcode.txt`, its picture `thumbnail.png`, and its
  gallery the files in `docs/release/gallery/`, in the order of their names.
- The first time, Steam may ask for its Workshop agreement to be accepted. Until then others cannot
  see the item. Daniel does that on the item's page.

The launcher's *Upload mod* button does the same by hand; see the older guide.

## 4. After it is public

1. Put the item's address in the wiki (*Getting started*), in the README and in the table above.
2. Point the old item to the new one.
3. Tag the commit: `git tag v0.9.0 <commit>`.

## Each update

Raise `--version`, write `steam-change-note-<version>.bbcode.txt`, and say at the top whether old saves
still work.
