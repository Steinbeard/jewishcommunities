"""Put a release of the mod on the Steam Workshop, through the Steam client that is already signed in.

    python scripts/kehillah_steam_upload.py create
    python scripts/kehillah_steam_upload.py update --item ID [--package DIR] [--note FILE]
                                                   [--page] [--gallery DIR [--replace]]
    python scripts/kehillah_steam_upload.py status --item ID

create   makes a new, empty item and sets it to hidden. It prints the item's id.
update   sends what you name: --package the mod's files, --page the title, description, tags and
         picture, --gallery the pictures of a folder in the order of their names. They are added to those
         the item already has; with --replace those are taken away first. It never changes who can see the item.
status   prints what Steam has.

There is no command that makes an item public. Do that by hand, on the item's page, under
Change Visibility. See docs/release/publishing.md.

It calls the same Steam library the game and the launcher use, so it needs no password. While it runs,
Steam shows Crusader Kings III as running.
"""
from __future__ import annotations

import argparse
import ctypes as C
import os
import sys
import time
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
GAME_ROOT = Path(os.environ.get("CK3_ROOT", "E:/Program Files (x86)/Steam/steamapps/common/Crusader Kings III"))
APP_ID = 1158310
TITLE = "Jewish Communities"
TAGS = ["Gameplay", "Religion", "Historical", "Events", "Character Focused", "Culture"]
DESCRIPTION = REPO / "docs" / "release" / "steam-workshop-description.bbcode.txt"
PREVIEW = REPO / "docs" / "release" / "thumbnail.png"
MAX_PICTURE = 1_000_000  # Steam refuses larger previews.
VISIBILITY = {0: "PUBLIC", 1: "friends only", 2: "hidden", 3: "unlisted"}
HIDDEN = 2
RESULT = {1: "OK", 2: "failed", 8: "invalid parameter", 9: "file not found", 10: "busy", 15: "access denied",
          16: "timed out", 21: "not signed in", 24: "insufficient privilege", 25: "limit exceeded", 33: "locked"}
STAGE = {0: "waiting", 1: "preparing settings", 2: "preparing files", 3: "uploading files", 4: "uploading picture",
         5: "finishing"}


class CreateItemResult(C.Structure):
    _fields_ = [("result", C.c_int32), ("item", C.c_uint64), ("needs_agreement", C.c_bool)]


class SubmitResult(C.Structure):
    _fields_ = [("result", C.c_int32), ("needs_agreement", C.c_bool), ("item", C.c_uint64)]


class QueryCompleted(C.Structure):
    _fields_ = [("handle", C.c_uint64), ("result", C.c_int32), ("returned", C.c_uint32), ("total", C.c_uint32),
                ("cached", C.c_bool), ("cursor", C.c_char * 256)]


class Details(C.Structure):
    _fields_ = [("item", C.c_uint64), ("result", C.c_int32), ("file_type", C.c_int32), ("creator_app", C.c_uint32),
                ("consumer_app", C.c_uint32), ("title", C.c_char * 129), ("description", C.c_char * 8000),
                ("owner", C.c_uint64), ("created", C.c_uint32), ("updated", C.c_uint32), ("added", C.c_uint32),
                ("visibility", C.c_int32), ("banned", C.c_bool), ("accepted", C.c_bool), ("tags_cut", C.c_bool),
                ("tags", C.c_char * 1025), ("file", C.c_uint64), ("preview", C.c_uint64), ("filename", C.c_char * 260),
                ("file_size", C.c_int32), ("preview_size", C.c_int32), ("url", C.c_char * 256), ("up", C.c_uint32),
                ("down", C.c_uint32), ("score", C.c_float), ("children", C.c_uint32), ("spare", C.c_char * 256)]


class StringArray(C.Structure):
    _fields_ = [("strings", C.POINTER(C.c_char_p)), ("count", C.c_int32)]


class Steam:
    def __init__(self) -> None:
        os.environ["SteamAppId"] = os.environ["SteamGameId"] = str(APP_ID)
        self.dll = C.CDLL(str(GAME_ROOT / "binaries" / "steam_api64.dll"))
        self.dll.SteamAPI_Init.restype = C.c_bool
        if not self.dll.SteamAPI_Init():
            raise SystemExit("Steam did not answer. Is the Steam client running and signed in?")
        self.user = self._interface("SteamAPI_SteamUser_v021")
        self.utils = self._interface("SteamAPI_SteamUtils_v010")
        self.ugc = self._interface("SteamAPI_SteamUGC_v016")
        if not self.call("SteamAPI_ISteamUser_BLoggedOn", C.c_bool, self.user):
            raise SystemExit("The Steam client is not signed in.")

    def _interface(self, name: str) -> int:
        fn = getattr(self.dll, name)
        fn.restype = C.c_void_p
        pointer = fn()
        if not pointer:
            raise SystemExit(f"Steam does not offer {name}")
        return pointer

    def call(self, name: str, restype, obj: int, *args):
        fn = getattr(self.dll, name)
        fn.restype = restype
        fn.argtypes = [C.c_void_p] + [type(a) if isinstance(a, C._SimpleCData) else C.c_void_p for a in args]
        return fn(obj, *args)

    def wait(self, api_call: int, struct, callback_id: int, tick=None, timeout: float = 120):
        """Wait for the answer of an asynchronous call."""
        if not api_call:
            raise SystemExit("Steam refused the request")
        failed, started = C.c_bool(), time.time()
        while not self.call("SteamAPI_ISteamUtils_IsAPICallCompleted", C.c_bool, self.utils,
                            C.c_uint64(api_call), C.byref(failed)):
            if time.time() - started > timeout:
                raise SystemExit("Steam did not finish in time")
            self.dll.SteamAPI_RunCallbacks()
            if tick:
                tick()
            time.sleep(0.2)
        answer = struct()
        ok = self.call("SteamAPI_ISteamUtils_GetAPICallResult", C.c_bool, self.utils, C.c_uint64(api_call),
                       C.byref(answer), C.c_int(C.sizeof(struct)), C.c_int(callback_id), C.byref(failed))
        if not ok or failed.value:
            raise SystemExit("Steam lost the request")
        if answer.result != 1:
            raise SystemExit(f"Steam answered: {RESULT.get(answer.result, answer.result)}")
        return answer

    # --- items ---------------------------------------------------------------------------------

    def start(self, item: int) -> C.c_uint64:
        return C.c_uint64(self.call("SteamAPI_ISteamUGC_StartItemUpdate", C.c_uint64, self.ugc,
                                    C.c_uint32(APP_ID), C.c_uint64(item)))

    def set(self, name: str, handle: C.c_uint64, *args) -> None:
        if not self.call(f"SteamAPI_ISteamUGC_{name}", C.c_bool, self.ugc, handle, *args):
            raise SystemExit(f"Steam refused {name}")

    def submit(self, handle: C.c_uint64, note: str, timeout: float) -> SubmitResult:
        api_call = self.call("SteamAPI_ISteamUGC_SubmitItemUpdate", C.c_uint64, self.ugc, handle,
                             C.c_char_p(note.encode("utf-8")))
        last = [None]

        def tick() -> None:
            done, total = C.c_uint64(), C.c_uint64()
            stage = self.call("SteamAPI_ISteamUGC_GetItemUpdateProgress", C.c_int, self.ugc, handle,
                              C.byref(done), C.byref(total))
            share = int(10 * done.value / total.value) * 10 if total.value else 0
            if (stage, share) != last[0]:
                last[0] = (stage, share)
                print(f"  {STAGE.get(stage, stage)} {share}%", flush=True)

        return self.wait(api_call, SubmitResult, 3404, tick, timeout)

    def details(self, item: int) -> tuple[Details, int]:
        ids = (C.c_uint64 * 1)(item)
        handle = C.c_uint64(self.call("SteamAPI_ISteamUGC_CreateQueryUGCDetailsRequest", C.c_uint64, self.ugc,
                                      C.byref(ids), C.c_uint32(1)))
        self.call("SteamAPI_ISteamUGC_SetReturnLongDescription", C.c_bool, self.ugc, handle, C.c_bool(True))
        self.call("SteamAPI_ISteamUGC_SetReturnAdditionalPreviews", C.c_bool, self.ugc, handle, C.c_bool(True))
        answer = self.wait(self.call("SteamAPI_ISteamUGC_SendQueryUGCRequest", C.c_uint64, self.ugc, handle),
                           QueryCompleted, 3401)
        found = Details()
        if answer.returned < 1 or not self.call("SteamAPI_ISteamUGC_GetQueryUGCResult", C.c_bool, self.ugc, handle,
                                                C.c_uint32(0), C.byref(found)):
            raise SystemExit(f"Steam has no item {item}")
        pictures = self.call("SteamAPI_ISteamUGC_GetQueryUGCNumAdditionalPreviews", C.c_uint32, self.ugc, handle,
                             C.c_uint32(0))
        self.call("SteamAPI_ISteamUGC_ReleaseQueryUGCRequest", C.c_bool, self.ugc, handle)
        if found.result != 1:
            raise SystemExit(f"Item {item}: {RESULT.get(found.result, found.result)}")
        return found, pictures


def text(path: Path) -> str:
    return path.read_text(encoding="utf-8-sig").replace("\r\n", "\n").strip()


def picture(path: Path) -> C.c_char_p:
    if path.stat().st_size > MAX_PICTURE:
        raise SystemExit(f"{path} is {path.stat().st_size // 1024} KB; Steam takes pictures up to 1 MB")
    return C.c_char_p(str(path.resolve()).encode("utf-8"))


def agreement(answer) -> None:
    if answer.needs_agreement:
        print("  Steam wants its Workshop agreement accepted before anyone else can see the item. "
              "Daniel does that on the item's page.")


def show(steam: Steam, item: int) -> Details:
    d, pictures = steam.details(item)
    day = lambda t: time.strftime("%Y-%m-%d %H:%M", time.localtime(t)) if t else "-"
    print(f"{d.title.decode('utf-8', 'replace') or '(no title)'}  https://steamcommunity.com/sharedfiles/filedetails/?id={item}")
    print(f"  visibility: {VISIBILITY.get(d.visibility, d.visibility)}")
    print(f"  created {day(d.created)}, updated {day(d.updated)}")
    print(f"  size {d.file_size / 1e6:.0f} MB, picture {d.preview_size // 1024} KB, gallery {pictures}")
    print(f"  tags: {d.tags.decode('utf-8', 'replace')}")
    print(f"  description: {len(d.description.decode('utf-8', 'replace'))} characters")
    return d


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("command", choices=["create", "update", "status"])
    ap.add_argument("--item", type=int)
    ap.add_argument("--package", type=Path)
    ap.add_argument("--note", type=Path)
    ap.add_argument("--page", action="store_true")
    ap.add_argument("--gallery", type=Path)
    ap.add_argument("--replace", action="store_true")
    args = ap.parse_args()
    if args.command != "create" and not args.item:
        ap.error("--item is needed")

    if args.command == "status":
        show(Steam(), args.item)
        return 0

    if args.command == "create":
        steam = Steam()
        made = steam.wait(steam.call("SteamAPI_ISteamUGC_CreateItem", C.c_uint64, steam.ugc, C.c_uint32(APP_ID),
                                     C.c_int(0)), CreateItemResult, 3403)
        print(f"Created item {made.item}")
        handle = steam.start(made.item)
        steam.set("SetItemVisibility", handle, C.c_int(HIDDEN))
        steam.set("SetItemTitle", handle, C.c_char_p(TITLE.encode()))
        agreement(steam.submit(handle, "", 120))
        if show(steam, made.item).visibility != HIDDEN:
            raise SystemExit("WARNING: the item is not hidden. Hide it on its page now.")
        return 0

    # Check everything before anything is sent.
    if not (args.package or args.page or args.gallery):
        ap.error("nothing to send: name --package, --page or --gallery")
    if args.package:
        for needed in ("descriptor.mod", "thumbnail.png", "common", "localization", "RELEASE_INFO.txt"):
            if not (args.package / needed).exists():
                raise SystemExit(f"{args.package} has no {needed}: build it with kehillah_build_release.py")
        for never in (".git", "docs", "scripts", "CLAUDE.md", "ROADMAP.md"):
            if (args.package / never).exists():
                raise SystemExit(f"{args.package} holds {never}: that is the working folder, not a release")
        if f'remote_file_id="{args.item}"' not in text(args.package / "descriptor.mod"):
            raise SystemExit(f"The package's descriptor does not name item {args.item}: build it with --remote-id")
    description = text(DESCRIPTION)
    if len(description.encode("utf-8")) >= 8000:
        raise SystemExit("The description is too long for Steam (8000 bytes)")
    gallery = sorted(p for p in args.gallery.iterdir() if p.suffix.lower() in (".jpg", ".png")) if args.gallery else []
    pictures = [picture(p) for p in gallery]
    if args.replace and not pictures:
        raise SystemExit("--replace needs --gallery with a folder that holds pictures")

    steam = Steam()
    before, old = steam.details(args.item)
    handle = steam.start(args.item)
    if args.package:
        steam.set("SetItemContent", handle, C.c_char_p(str(args.package.resolve()).encode("utf-8")))
    if args.page:
        steam.set("SetItemTitle", handle, C.c_char_p(TITLE.encode()))
        steam.set("SetItemDescription", handle, C.c_char_p(description.encode("utf-8")))
        steam.set("SetItemPreview", handle, picture(PREVIEW))
        tags = (C.c_char_p * len(TAGS))(*[t.encode() for t in TAGS])
        steam.set("SetItemTags", handle, C.byref(StringArray(tags, len(TAGS))))
    if args.replace:
        for index in reversed(range(old)):  # from the end, so the numbers of the others stay right
            steam.set("RemoveItemPreview", handle, C.c_uint32(index))
    for p in pictures:
        steam.set("AddItemPreviewFile", handle, p, C.c_int(0))
    agreement(steam.submit(handle, text(args.note) if args.note else "", 3600))
    after = show(steam, args.item)
    if args.gallery and steam.details(args.item)[1] != len(pictures) + (0 if args.replace else old):
        print("  The gallery does not have the number of pictures expected yet; look again with status.")
    if after.visibility != before.visibility:
        raise SystemExit("WARNING: who can see the item has changed. Check its page now.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
