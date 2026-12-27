"""Rebuild the bookmark description contrast override from installed CK3 GUI.

Usage: python scripts/kehillah_bookmark_contrast.py [game_directory] [--check]
Re-run after a CK3 update; fail if the two overview layouts change structure.
"""
import argparse
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_GAME = Path("E:/Program Files (x86)/Steam/steamapps/common/Crusader Kings III/game")
FILE = Path("gui/frontend_bookmarks.gui")


def build(source):
    # Keep the header and character artwork intact. Change only the two
    # overview backplates, their decorative map layer, and description text.
    panel = re.compile(r'(using = )Background_Area_ExtraDark(?=\n[^\S\n]*}\n\n[^\S\n]*vbox = \{ # bookmark info\n)')
    source, count = panel.subn(r'\g<1>Background_Area_Solid', source)
    if count != 2:
        raise ValueError(f"Expected 2 overview panel backgrounds, got {count}")
    art = re.compile(r'(visible = "\[Not\(GameSetup.HasSelectedCharacter\)\]"\n[^\S\n]*texture = "\[GameSetup.GetSelectedBookmark.GetButtonIconBig\]"\n[^\S\n]*alpha = )0\.8')
    source, count = art.subn(r'\g<1>0.18', source)
    if count != 2:
        raise ValueError(f"Expected 2 overview art layers, got {count}")
    text = re.compile(r'(?m)^(\t+)text = "\[GameSetup.GetBookmarkDescription\]"$')
    source, count = text.subn(lambda m: m.group(0) + '\n' + m.group(1) + 'default_format = "#high;glow_color:{0,0,0,1}"', source)
    if count != 2:
        raise ValueError(f"Expected 2 overview description widgets, got {count}")
    return source


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("game", nargs="?", type=Path, default=DEFAULT_GAME)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    raw = (args.game / FILE).read_bytes()
    newline = "\r\n" if b"\r\n" in raw else "\n"
    bom = b"\xef\xbb\xbf" if raw.startswith(b"\xef\xbb\xbf") else b""
    text = raw.decode("utf-8-sig").replace("\r\n", "\n")
    result = bom + build(text).replace("\n", newline).encode("utf-8")
    dest = ROOT / FILE
    if args.check:
        if dest.read_bytes() != result:
            raise SystemExit("Bookmark contrast override differs from current vanilla plus the six intended edits")
        print("Bookmark contrast override matches current vanilla plus the six intended edits")
    else:
        dest.write_bytes(result)
        print("Updated", FILE)


if __name__ == "__main__":
    main()
