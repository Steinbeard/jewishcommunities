"""Build a clean, player-facing copy of the mod for Steam Workshop upload.

Usage (from anywhere):
    python scripts/kehillah_build_release.py --out E:/agent-scratch/release/package [--version 0.9.0] [--ref master]

What it does
------------
Uploads send the *whole* mod folder. The dev checkout holds `.git`, docs, art sources, build scripts and agent notes that
players should never download. This script writes a folder with only what the game reads, a release descriptor and a
thumbnail.

* It builds from a **commit** (--ref, default HEAD), never from the working tree, so another session's unfinished edits
  cannot ship.
* It copies the English text into every other language the game has. Without that, a player whose game is not in English
  sees raw keys instead of text.
* `--launcher` also writes a `.mod` entry beside the dev mod, so that the launcher can list and upload the folder.
* Rebuilding keeps `remote_file_id`, so later uploads update the same Workshop item.

Do not enable the dev mod and a release copy in the same playset: they define the same things.

docs/release/publishing.md has the whole procedure.
"""

from __future__ import annotations

import argparse
import io
import os
import re
import shutil
import subprocess
import sys
import tarfile
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
MOD_DIR = REPO.parent
RELEASE_SLUG = "jewishcommunities_release"
GAME = Path(os.environ.get("CK3_GAME", "E:/Program Files (x86)/Steam/steamapps/common/Crusader Kings III/game"))

# Folders the game actually reads. Anything else stays out of the upload.
GAME_DIRS = ["common", "events", "gfx", "gui", "history", "localization"]
TAGS = ["Gameplay", "Religion", "Historical", "Events", "Character Focused", "Culture"]
THUMBNAIL_SRC = REPO / "docs" / "release" / "thumbnail.png"
SKIP = re.compile(r"(\.svg|\.py|\.pyc|\.md|Thumbs\.db|\.DS_Store)$")
# Pictures that nothing shows any more, or that only a generator script reads. They stay in the repository. 32 MB.
# The build stops if one of them is used again, so that this list cannot take a picture away from a player.
UNUSED = re.compile(
    r"gfx/interface/window_domiciles/kehillah_("
    r"(beit_midrash|synagogue|wall|wall_site)_(mena|western)_s\d"
    r"|quarter_v4_wall_mena_s\d"
    r"|quarter_gate_(asian|construction|plot|western_s\d(_winter)?)"
    r")(_mask)?\.(dds|png)$"
    r"|gfx/interface/icons/kehillah_library/kehillah_(spine_art|centrepiece_art|centrepiece_empty)_atlas\.png$"
)
SCRIPT = {".txt", ".gui", ".asset", ".settings", ".modifierpack"}
# Every language of the game but English. The game shows a raw key, not the English text, where a language has no file.
OTHER_LANGUAGES = ["french", "german", "japanese", "korean", "polish", "russian", "simp_chinese", "spanish"]


def read_remote_id(path: Path) -> str | None:
    if not path.exists():
        return None
    m = re.search(r'remote_file_id\s*=\s*"?(\d+)"?', path.read_text(encoding="utf-8", errors="replace"))
    return m.group(1) if m else None


def git(*args: str) -> bytes:
    return subprocess.check_output(["git", "-C", str(REPO), *args])


def export(ref: str, target: Path) -> list[str]:
    """Write the game folders of a commit to target. Returns the unused pictures that were left out."""
    left_out = []
    data = git("archive", "--format=tar", ref, "--", *GAME_DIRS)
    with tarfile.open(fileobj=io.BytesIO(data)) as tar:
        for member in tar:
            if not member.isfile() or SKIP.search(member.name):
                continue
            if UNUSED.match(member.name):
                left_out.append(member.name)
                continue
            tar.extract(member, target, filter="data")
    names = {Path(x).stem for x in left_out}
    for path in target.rglob("*"):
        if path.suffix in SCRIPT:
            words = set(re.findall(r"\w+", path.read_text(encoding="utf-8-sig", errors="replace")))
            if used := names & words:
                raise SystemExit(f"{path} uses {sorted(used)}, which UNUSED leaves out")
    return left_out


LOC_KEY = re.compile(r"^\s*([\w.\-]+):\d*\s*\"")


def vanilla_keys() -> set[str]:
    """Every text key the game itself has. The other languages have translations of these."""
    keys = set()
    for path in (GAME / "localization" / "english").rglob("*_l_english.yml"):
        for line in path.read_text(encoding="utf-8-sig").splitlines():
            if m := LOC_KEY.match(line):
                keys.add(m.group(1))
    if len(keys) < 100_000:
        raise SystemExit(f"Only {len(keys)} texts found under {GAME}. Set CK3_GAME to the game folder.")
    return keys


def add_languages(target: Path) -> int:
    """English text under every other language's name. Returns how many files were written.

    Texts of ours that replace a vanilla one are left out: a French player keeps the French line.
    """
    n = 0
    vanilla = vanilla_keys()
    for base in (target / "localization", target / "localization" / "replace"):
        for src in sorted((base / "english").rglob("*_l_english.yml")):
            text = src.read_text(encoding="utf-8-sig")
            if "replace" in src.relative_to(target).parts:
                lines = [x for x in text.splitlines() if not ((m := LOC_KEY.match(x)) and m.group(1) in vanilla)]
                if not any(LOC_KEY.match(x) for x in lines):
                    continue
                text = "\n".join(lines) + "\n"
            for lang in OTHER_LANGUAGES:
                body, hits = re.subn(r"^l_english:", f"l_{lang}:", text, count=1, flags=re.M)
                if hits != 1:
                    raise SystemExit(f"{src}: no l_english: line")
                rel = src.relative_to(base / "english")
                out = base / lang / rel.with_name(rel.name.replace("_l_english.yml", f"_l_{lang}.yml"))
                out.parent.mkdir(parents=True, exist_ok=True)
                out.write_text(body, encoding="utf-8-sig", newline="\n")
                n += 1
    return n


def supported_version() -> str:
    # Follow the dev descriptor, so a game-version bump there reaches the release.
    m = re.search(r'supported_version\s*=\s*"([^"]+)"', (REPO / "descriptor.mod").read_text(encoding="utf-8-sig"))
    if not m:
        raise SystemExit("descriptor.mod has no supported_version")
    return m.group(1)


def descriptor(name: str, version: str, remote_id: str | None, path: Path | None) -> str:
    lines = [
        f'version="{version}"',
        "tags={",
        *(f'\t"{t}"' for t in TAGS),
        "}",
        f'name="{name}"',
        'picture="thumbnail.png"',
        f'supported_version="{supported_version()}"',
    ]
    if path is not None:
        lines.append(f'path="{path.as_posix()}"')
    if remote_id:
        lines.append(f'remote_file_id="{remote_id}"')
    return "\n".join(lines) + "\n"


def write_no_bom(path: Path, text: str) -> None:
    # The launcher chokes on a BOM in .mod files; always write plain UTF-8.
    path.write_bytes(text.encode("utf-8"))


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--version", default="0.9.0")
    ap.add_argument("--name", default="Jewish Communities")
    ap.add_argument("--ref", default="HEAD", help="the commit to build")
    ap.add_argument("--out", type=Path, default=MOD_DIR / RELEASE_SLUG, help="the folder to write")
    ap.add_argument("--remote-id", help="the Workshop item, when the folder does not say")
    ap.add_argument("--launcher", action="store_true", help="also write the launcher's .mod entry")
    args = ap.parse_args()

    out = args.out.resolve()
    mod_file = MOD_DIR / f"{RELEASE_SLUG}.mod"
    if out == REPO or REPO in out.parents:
        raise SystemExit("--out must lie outside the checkout")
    if out.exists() and any(out.iterdir()) and not (out / "RELEASE_INFO.txt").exists():
        raise SystemExit(f"{out} is not empty and was not made by this script")
    remote_id = args.remote_id or read_remote_id(out / "descriptor.mod") or read_remote_id(mod_file)
    sha = git("rev-parse", "--short", args.ref).decode().strip()

    out.mkdir(parents=True, exist_ok=True)
    for d in GAME_DIRS:
        if (out / d).exists():
            shutil.rmtree(out / d)
    left_out = export(args.ref, out)
    copies = add_languages(out)
    shutil.copy2(THUMBNAIL_SRC, out / "thumbnail.png")

    write_no_bom(out / "descriptor.mod", descriptor(args.name, args.version, remote_id, None))
    if args.launcher:
        write_no_bom(mod_file, descriptor(args.name, args.version, remote_id, out))
    write_no_bom(out / "RELEASE_INFO.txt", f"{args.name} {args.version}\nBuilt from {sha}\n")

    size = sum(f.stat().st_size for f in out.rglob("*") if f.is_file())
    print(f"Built {args.name} {args.version} from {sha}: {size / 1_048_576:.0f} MB in {out}")
    print(f"  English text copied into {len(OTHER_LANGUAGES)} languages: {copies} files")
    print(f"  Unused pictures left out: {len(left_out)}")
    print(f"  Workshop item: {remote_id or '(none yet)'}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
