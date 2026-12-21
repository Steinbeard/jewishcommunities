"""The grid of ways in the interface (docs/spec/2026-12-20-ways-of-reading-addendum.md, section 2).

Rewrites two marked regions, in place (the markers are comments in the .gui files):
  gui/kehillah_learning_window.gui   the Readings tab: one heading per way, its readings under it
  gui/kehillah_library_menu.gui      the rite readings tooltip: the six ways by kind of text
The layout follows FAMILY, FAMILY_INDEX and WAY_CELLS (scripts/kehillah_reading_traditions.py).

Run from the mod root: python scripts/kehillah_reading_ways_gui.py
"""
import re
from pathlib import Path

from kehillah_mastery_methods import METHODS
from kehillah_reading_traditions import FAMILY, FAMILY_INDEX, WAY_CELLS

ROOT = Path(__file__).resolve().parent.parent


def empty(m):
    return f"IsDataModelEmpty( GetPlayer.MakeScope.GetList( 'kehillah_learning_by_{m}' ) )"


def learning():
    out = []
    ways = {w: [m for m in FAMILY if FAMILY[m] == w] for w in FAMILY_INDEX}
    for way, i in FAMILY_INDEX.items():
        ms = ways[way]
        shown = f"Not( {empty(ms[0])} )" if len(ms) == 1 else f"Or( Not( {empty(ms[0])} ), Not( {empty(ms[1])} ) )"
        out += ["text_single = {", f'\tvisible = "[{shown}]"', "\talign = left|nobaseline",
                '\tdefault_format = "#light_background;bold"', "\tusing = Text_Light_Background_Overrides",
                f'\ttext = "kehillah_learn_family_{i}"', "}"]
        for m in ms:
            n = METHODS[m][0]
            out += ["kehillah_learning_reading_block = {",
                    f'\tblockoverride "rb_visible" {{ visible = "[Not( {empty(m)} )]" }}',
                    f'\tblockoverride "rb_mark" {{ frame = {(i - 1) * 4 + 2} }}',
                    f'\tblockoverride "rb_name" {{ text = "kehillah_learn_name_{n}" }}',
                    f'\tblockoverride "rb_about" {{ text = "kehillah_learn_about_{n}" }}',
                    f"\tblockoverride \"rb_best\" {{ text = \"[Localize( Concatenate( 'kehillah_learn_best_', IntToString( FixedPointToInt( GetPlayer.MakeScope.Var( 'kehillah_learning_best_{m}' ).GetValue ) ) ) )]\" }}",
                    f"\tblockoverride \"rb_list\" {{ datamodel = \"[GetPlayer.MakeScope.GetList( 'kehillah_learning_by_{m}' )]\" }}", "}"]
    out += ["text_single = {", "\tvisible = \"[LessThan_CFixedPoint( GetPlayer.MakeScope.Var( 'kehillah_learning_readings_held' ).GetValue, '(CFixedPoint)1' )]\"",
            "\talign = left|nobaseline", '\tdefault_format = "#light_background"', "\tusing = Text_Light_Background_Overrides",
            '\ttext = "KEHILLAH_LEARNING_NO_READINGS"', "}",
            "flowcontainer = {", "\tmaximumsize = { 584 -1 }", "\tspacing = 8", "\tignoreinvisible = yes",
            '\ttext_single = { align = left|nobaseline default_format = "#light_background" using = Text_Light_Background_Overrides text = "KEHILLAH_LEARNING_NOT_BEGUN" }']
    for way in FAMILY_INDEX:
        for m in ways[way]:
            out += [f'\ttext_single = {{ visible = "[{empty(m)}]" align = left|nobaseline default_format = "#light_background" using = Text_Light_Background_Overrides text = "kehillah_learn_name_{METHODS[m][0]}" }}']
    return out + ["}"]


def grid():
    """One column of text per kind of text; every column has the same rows, so they line up."""
    rows = []
    for way, cells in WAY_CELLS.items():
        for r in range(max(map(len, cells))):
            rows.append((way if r == 0 else None, [ms[r] if r < len(ms) else None for ms in cells]))
    line = lambda text: f'\ttext_single = {{ align = left|nobaseline layoutpolicy_horizontal = expanding text = "{text}" }}'
    cell = lambda m: ("KEHILLAH_LIB_WAY_NONE" if m is None else
                      f"[Localize( Concatenate( 'kehillah_rite_cell_{m}_', IntToString( FixedPointToInt( GetPlayer.MakeScope.ScriptValue( 'kehillah_rite_cell_{m}' ) ) ) ) )]")
    columns = [["KEHILLAH_LIB_WAY_HEAD"] + [f"KEHILLAH_LIB_WAY_{w.upper()}" if w else "KEHILLAH_LIB_SPACE" for w, _ in rows]]
    for k, head in enumerate(("SCRIPTURE", "TALMUD", "THOUGHT")):
        columns.append([f"KEHILLAH_LIB_WAY_{head}"] + [cell(ms[k]) for _, ms in rows])
    out = ["hbox = {", "\tspacing = 18"]
    for column in columns:
        out += ["\tvbox = {", "\t\tlayoutpolicy_vertical = expanding", "\t\tspacing = 3", *["\t" + line(t) for t in column], "\t}"]
    return out + ["}"]


def region(path, name, lines):
    p = ROOT / path
    text = p.read_bytes().decode("utf-8")
    nl = "\r\n" if "\r\n" in text else "\n"
    pat = re.compile(rf"(?P<ind>[ \t]*)### WAYS {name} BEGIN[^\n]*\n.*?### WAYS {name} END[^\n]*\n", re.S)
    m = pat.search(text)
    assert m, (path, name)
    ind = m["ind"]
    body = nl.join([f"{ind}### WAYS {name} BEGIN (scripts/kehillah_reading_ways_gui.py; do not edit by hand)",
                    *[ind + line for line in lines], f"{ind}### WAYS {name} END", ""])
    new = text[:m.start()] + body + text[m.end():]
    if new != text:
        p.write_bytes(new.encode("utf-8"))


if __name__ == "__main__":
    region("gui/kehillah_learning_window.gui", "READINGS", learning())
    region("gui/kehillah_library_menu.gui", "GRID", grid())
    print("ways gui written")
