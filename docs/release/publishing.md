# Publishing a release

**Status:** written 2026-12-31 for 0.9.0, the first public Beta. For uploads after the 0.2.0 test
version this replaces [Uploading the pre-alpha privately](steam-private-upload.md), which stays as the
record of the first uploads and of the launcher's traps.

## The two Workshop items

| Item | What it is | Who can see it |
|---|---|---|
| [3841299043](https://steamcommunity.com/sharedfiles/filedetails/?id=3841299043) | Jewish Communities, **0.9.0 since 31 December 2026** (before that 0.2.0, “Pre-Alpha”) | **Everyone.** On 31 December it had 151 subscribers |
| [3867072903](https://steamcommunity.com/sharedfiles/filedetails/?id=3867072903) | The draft of the Beta, now the place to try later versions | Only Daniel: it is hidden |

The older documents call the first item unlisted. It is public, so **an update to it goes out to every
subscriber at once**. Steam has no draft of an update; that is why the Beta was drafted as an item of
its own.

There were two ways to go public. Daniel chose the first on 31 December 2026:

1. **Update the old item with the Beta** (recommended). It keeps the subscribers, the favorites and the
   comments, and a search finds one mod, not two. Subscribers get the Beta by themselves, and their
   0.2.0 campaigns will not carry over, so say that at the top of the change note. The hidden item then
   serves as the place to try each later version before it goes out.
2. **Make the new item public.** It starts clean, but everyone has to subscribe again, and the old item
   needs a note that points to it.

## 1. Build

```
python scripts/kehillah_build_release.py --out E:/agent-scratch/<task>/package --version 0.9.0 --remote-id <id>
```

- It builds from a **commit** (`--ref`, by default the current one), so uncommitted work never ships.
- Only `common events gfx gui history localization` go in, with a descriptor, the thumbnail and
  `RELEASE_INFO.txt`, which names the commit. About 385 MB installed, near 110 MB to download.
- Pictures that nothing shows any more stay out too (`UNUSED` in the script). The build stops if one of
  them is used again.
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
python scripts/kehillah_steam_upload.py create
python scripts/kehillah_steam_upload.py update --item <id> --package <package> --note <change note> --page --gallery docs/release/gallery --replace
python scripts/kehillah_steam_upload.py status --item <id>
```

- `create` makes a new, empty item and hides it at once. It is needed only for a new item.
- `update` sends what you name and never touches who can see the item. The package must be built with
  `--remote-id <id>`, or the script stops: that keeps a package from landing on the wrong item.
- `--gallery` adds pictures to those the item already has. With `--replace` the old ones are taken away
  first.
- The script cannot make an item public. That is done by hand on the item's page, under
  *Change Visibility*.
- The page's text is `steam-workshop-description.bbcode.txt`, its picture `thumbnail.png`, and its
  gallery the files in `docs/release/gallery/`, in the order of their names. `kehillah_make_title_card.py`
  draws the title card and the square picture; `kehillah_gallery_picture.py` cuts a screenshot to the same
  style with a one-line caption.
- The first time, Steam may ask for its Workshop agreement to be accepted. Until then others cannot
  see the item. Daniel does that on the item's page.

The launcher's *Upload mod* button does the same by hand; see the older guide.

## 4. After it is public

1. Put the item's address and version in the wiki (*Getting started*, *About this wiki*), in the README
   and in the table above.
2. Tag the commit: `git tag v0.9.0 <commit>`.

## Each update

Raise `--version`, write `steam-change-note-<version>.bbcode.txt`, and say at the top whether old saves
still work.
