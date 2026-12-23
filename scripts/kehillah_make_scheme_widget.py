"""Generate gui/kehillah_scheme_widget.gui from vanilla's window_intrigue.gui.

usage: kehillah_make_scheme_widget.py <vanilla window_intrigue.gui> <out .gui>
"""
import sys

T = "\t"
STUDY = ("And( Scheme.MakeScope.Var( 'kehillah_is_study_scheme' ).IsSet, "
         "GetPlayer.MakeScope.Var( 'kehillah_study_current_work' ).IsSet )")
FLAG = "GetPlayer.MakeScope.Var( 'kehillah_study_current_work' ).GetFlagName"


def tabs(block, n):
    """Indent every non-empty line of block by n tabs."""
    return "\n".join((T * n + l) if l.strip() else l for l in block.split("\n"))



METHOD = "GetPlayer.MakeScope.ScriptValue( 'kehillah_study_scheme_display_method' )"
METHOD_TIP = "Localize( Concatenate( 'KEHILLAH_STUDY_SCHEME_METHOD_', IntToString( FixedPointToInt( %s ) ) ) )" % METHOD
GUARANTEED = "EqualTo_CFixedPoint( GetPlayer.MakeScope.ScriptValue( 'kehillah_study_course_guaranteed' ), '(CFixedPoint)1' )"


def add_method_hover(widget):
    title = next(line for line in widget.splitlines() if "GetPlayer.Custom( 'KehillahCurrentReadingSuffix' )" in line)
    indent = title[:len(title) - len(title.lstrip())]
    return widget.replace(title, title + f'\n{indent}tooltip = "[{METHOD_TIP}]"', 1)


CHAVRUTA = "Scheme.MakeScope.ScriptValue( 'kehillah_study_chavruta_contribution' )"
CHAVRUTA_NAMED = "EqualTo_CFixedPoint( Scheme.MakeScope.ScriptValue( 'kehillah_study_chavruta_named' ), '(CFixedPoint)1' )"


def chavruta_row():
    # 2026-12-23 (Daniel): his agent slot is his whole contribution, shown under Help. The name
    # comes from a variable synced monthly, so a partner just seated goes unnamed until then.
    cell = 'default_format = "#weak" max_width = 286 align = left|nobaseline'
    return f"""hbox = {{
\tvisible = "[Not( EqualTo_CFixedPoint( {CHAVRUTA}, '(CFixedPoint)0' ) )]"
\ttooltip = "SCHEME_WINDOW_SUCCESS_BASIC_TOOLTIP"
\tlayoutpolicy_horizontal = expanding
\tignoreinvisible = yes
\tmargin_left = 14
\tspacing = 12
\ttext_single = {{ visible = "[{CHAVRUTA_NAMED}]" text = "KEHILLAH_STUDY_TORAH_CHAVRUSA_FACTOR" {cell} }}
\ttext_single = {{ visible = "[Not( {CHAVRUTA_NAMED} )]" text = "KEHILLAH_DEPTH_CHANCE_CHAVRUTA" {cell} }}
\texpand = {{}}
\ttext_single = {{ text = "[{CHAVRUTA}|=+1]%" default_format = "#weak" align = right|nobaseline }}
}}"""


def study_chance_group(number, label):
    key = f"Concatenate( 'kehillah_lib_chance_g{number}_', {FLAG} )"
    value = f"GetPlayer.MakeScope.ScriptValue( {key} )"
    # 2026-12-22: "You" says on hover when what the reader brings has reached its limit.
    name = f"KEHILLAH_CHANCE_GROUP_{label}"
    if label == "YOU":
        name = (f"[Localize( Select_CString( EqualTo_CFixedPoint( GetPlayer.MakeScope.ScriptValue( Concatenate( 'kehillah_study_at_limit_', {FLAG} ) ), "
                f"'(CFixedPoint)1' ), Concatenate( 'KEHILLAH_CHANCE_YOU_LIMIT_', {FLAG} ), '{name}' ) )]")
    visible, total, extra = f"Not( EqualTo_CFixedPoint( {value}, '(CFixedPoint)0' ) )", value, ""
    if label == "HELP":
        visible = f"Or( {visible}, Not( EqualTo_CFixedPoint( {CHAVRUTA}, '(CFixedPoint)0' ) ) )"
        total = f"Add_CFixedPoint( {value}, {CHAVRUTA} )"
        extra = '\tblockoverride "group_extra" {\n' + tabs(chavruta_row(), 2) + "\n\t}\n"
    return f"""kehillah_chance_group = {{
\tvisible = "[{visible}]"
\tdatacontext = "[GuiScope.SetRoot( GetPlayer.MakeScope ).GetScriptValueBreakdown( {key} )]"
\tblockoverride "group_name" {{ text = "{name}" }}
\tblockoverride "group_value" {{ text = "[{total}|=+1]%" }}
{extra}}}"""


def study_chance_line(value, label, tooltip=None):
    hover = f'\ttooltip = "{tooltip}"\n' if tooltip else ""
    vis = f'\tvisible = "[Not( EqualTo_CFixedPoint( {value}, \'(CFixedPoint)0\' ) )]"\n'
    return f"""hbox = {{
{vis}{hover}\tlayoutpolicy_horizontal = expanding
\tspacing = 12
\ttext_single = {{ text = "{label}" max_width = 330 }}
\texpand = {{}}
\ttext_single = {{ text = "[{value}|=+1]%" align = right }}
}}"""


def study_success_tip():
    groups = [study_chance_group(i, label)
              for i, label in enumerate(("YOU", "BOOK", "STAND", "HELP"), start=1)]
    reader_lines = [
        ("kehillah_study_book_chance_limit_adjustment", "KEHILLAH_STUDY_BOOK_CHANCE_LIMIT"),
        ("kehillah_study_yeshiva_applied_value", "KEHILLAH_STUDY_TORAH_YESHIVA_FACTOR"),
    ]
    adjustments = [study_chance_line(f"GetPlayer.MakeScope.ScriptValue( '{name}' )", label)
                   for name, label in reader_lines]
    adjustments.append(study_chance_line(
        "Scheme.MakeScope.ScriptValue( 'kehillah_study_other_chance_adjustment' )",
        "KEHILLAH_STUDY_NATIVE_CHANCE_ADJUSTMENT", "SCHEME_WINDOW_SUCCESS_BASIC_TOOLTIP",
    ))
    rows = tabs("\n".join(groups + adjustments), 4)
    return f"""tooltipwidget = {{
\tkehillah_mastery_chance_breakdown_tooltip = {{
\t\tblockoverride "total" {{
\t\t\ttext_single = {{
\t\t\t\tlayoutpolicy_horizontal = expanding
\t\t\t\ttext = "[Select_CString( {GUARANTEED}, '100%', Localize( 'SCHEME_WIDGET_SUCCESS_CHANCE' ) )]"
\t\t\t\tdefault_format = "#T"
\t\t\t}}
\t\t}}
\t\tblockoverride "chance_terms" {{
\t\t\ttext_single = {{
\t\t\t\tvisible = "[{GUARANTEED}]"
\t\t\t\ttext = "KEHILLAH_STUDY_GUIDED_CHANCE"
\t\t\t}}
\t\t\tvbox = {{
\t\t\t\tvisible = "[Not( {GUARANTEED} )]"
\t\t\t\tlayoutpolicy_horizontal = expanding
\t\t\t\tignoreinvisible = yes
\t\t\t\tspacing = 3
\t\t\t\tmargin_top = 4
{rows}
\t\t\t}}
\t\t}}
\t}}
}}"""


def study_success_label():
    return f'text = "[Select_CString( {GUARANTEED}, Localize( \'KEHILLAH_STUDY_GUIDED_SUCCESS_CHANCE\' ), Localize( \'SCHEME_WINDOW_SUCCESS_CHANCE\' ) )]"'


def generate(src, dst):
    lines = open(src, encoding="utf-8-sig").read().splitlines()
    start = next(i for i, line in enumerate(lines) if line.startswith("\ttype widget_own_scheme_item"))
    end = lines.index("\t}", start)
    body = "\n".join(lines[start:end + 1]) + "\n}\n"

    # a) header: the study scheme names its book
    old = (T * 5 + 'text_single = {\n' +
           T * 6 + 'text = "SCHEME_WINDOW_ITEM_NAME"\n' +
           T * 6 + 'using = Font_Size_Medium\n' +
           T * 6 + 'align = nobaseline\n' +
           T * 6 + 'max_width = 430\n' +
           T * 6 + 'margin_left = 15\n' +
           T * 5 + '}\n')
    assert body.count(old) == 1
    new = old.replace(T * 6 + 'text = "SCHEME_WINDOW_ITEM_NAME"',
                      T * 6 + 'visible = "[Not( %s )]"\n' % STUDY + T * 6 + 'text = "SCHEME_WINDOW_ITEM_NAME"')
    new += "\n" + T * 5 + "# Jewish Communities 2026-11-15: the study scheme names its book.\n"
    new += (T * 5 + 'text_single = {\n' +
            T * 6 + 'visible = "[%s]"\n' % STUDY +
            T * 6 + 'text = "[Concatenate( Concatenate( Localize( \'kehillah_study_torah\' ), \': \' ), Concatenate( GetPlayer.Custom( \'KehillahStudySchemeWorkName\' ), GetPlayer.Custom( \'KehillahCurrentReadingSuffix\' ) ) )]"\n' +
            T * 6 + 'using = Font_Size_Medium\n' +
            T * 6 + 'align = nobaseline\n' +
            T * 6 + 'max_width = 430\n' +
            T * 6 + 'margin_left = 15\n' +
            T * 5 + '}\n')
    writing = ("And( Scheme.MakeScope.Var( 'kehillah_is_writing_scheme' ).IsSet, "
               "GetPlayer.MakeScope.Var( 'kehillah_writing_form' ).IsSet )")
    new = add_method_hover(new).replace(f"[Not( {STUDY} )]", f"[Not( Or( {STUDY}, {writing} ) )]")
    sparks = """# Jewish Communities 2026-11-24: writing sparks.
# The writing scheme names its form, as the study scheme names its book.
text_single = {
	visible = "[And( Scheme.MakeScope.Var( 'kehillah_is_writing_scheme' ).IsSet, GetPlayer.MakeScope.Var( 'kehillah_writing_form' ).IsSet )]"
	text = "[Concatenate( Concatenate( Localize( 'kehillah_writing' ), ': ' ), Localize( Concatenate( 'kehillah_spark_card_', GetPlayer.MakeScope.Var( 'kehillah_writing_niche' ).GetFlagName ) ) )]"
	using = Font_Size_Medium
	align = nobaseline
	max_width = 400
	margin_left = 15
}
# An inspiration icon: what this reading can give, or the book being written.
icon = {
	visible = "[And( And( Scheme.MakeScope.Var( 'kehillah_is_study_scheme' ).IsSet, GetPlayer.MakeScope.Var( 'kehillah_study_current_work' ).IsSet ), EqualTo_CFixedPoint( GetPlayer.MakeScope.ScriptValue( 'kehillah_spark_study_new_value' ), '(CFixedPoint)1' ) )]"
	size = { 28 28 }
	texture = "gfx/interface/icons/inspirations/book_inspiration.dds"
	tooltip = "kehillah_spark_scheme_study_tt"
}
icon = {
	visible = "[And( Scheme.MakeScope.Var( 'kehillah_is_writing_scheme' ).IsSet, GetPlayer.MakeScope.Var( 'kehillah_writing_form' ).IsSet )]"
	size = { 28 28 }
	texture = "gfx/interface/icons/inspirations/book_inspiration.dds"
	tooltip = "kehillah_spark_scheme_writing_tt"
}

"""
    body = body.replace(old, new + "\n" + tabs(sparks, 5))

    # 2026-11-24: the portrait slot matches the book slot beside it (vanilla: 110 120).
    slot = (T * 5 + 'name = "scheme_target_portrait_and_countermeasure"\n' + T * 5 + "size = { %s }\n")
    assert body.count(slot % "110 120") == 1
    body = body.replace(slot % "110 120", slot % "100 150")

    # b) the book, as a second portrait-style slot beside the owner's portrait
    marker = (T * 4 + "vbox  = {\n" + T * 5 + "layoutpolicy_horizontal = expanding\n" +
              T * 5 + "layoutpolicy_vertical = expanding\n\n" + T * 5 + "widget = {\n" +
              T * 6 + 'visible = "[Not(SchemeItem')
    assert body.count(marker) == 1, body.count(marker)
    book = """# Jewish Communities 2026-11-15: the book being studied, shown like a
# character target. Hover for the Beit Midrash's own book card; click to open
# the library the course is read in (var:kehillah_study_library, kept current
# monthly by kehillah_study_torah_resolve_library_effect) -- not the player's
# own, since an adventurer has none.
widget = {
	visible = "[STUDY]"
	name = "kehillah_study_book_slot"
	size = { 100 150 }

	vbox = {
		parentanchor = top|hcenter
		margin_top = 20
		spacing = 2

		button = {
				name = "kehillah_study_book_button"
				size = { 85 90 }
				enabled = "[GetScriptedGui( 'kehillah_lib_window_open_title' ).IsValid( GuiScope.SetRoot( GetPlayer.MakeScope ).AddScope( 'library', GetPlayer.MakeScope.Var( 'kehillah_study_library' ).Title.MakeScope ).End )]"
				onclick = "[GetScriptedGui( 'kehillah_lib_window_open_title' ).Execute( GuiScope.SetRoot( GetPlayer.MakeScope ).AddScope( 'library', GetPlayer.MakeScope.Var( 'kehillah_study_library' ).Title.MakeScope ).End )]"
				onclick = "[GetVariableSystem.Set( 'kehillah_lib_window_open', 'yes' )]"
				using = tooltip_es
				state = { name = _mouse_hierarchy_enter on_start = "[GetVariableSystem.Set( 'kehillah_lib_hover_work', FLAG )]" }
				tooltipwidget = { kehillah_library_work_tooltip_hovered = {} }

				background = { using = Background_Area }
				background = { using = Background_Frame }

				icon = {
						parentanchor = center
						size = { 70 70 }
						texture = "gfx/interface/icons/kehillah_library/kehillah_sefer_portraits.dds"
						framesize = { 128 128 }
						frame = "[FixedPointToInt( GetPlayer.MakeScope.ScriptValue( Concatenate( 'kehillah_sefer_portrait_', FLAG ) ) )]"
					alwaystransparent = yes
				}
			}

		text_single = {
			text = "KEHILLAH_STUDY_SEFER_LABEL"
			align = nobaseline
			max_width = 90
		}
	}
}

""".replace("[STUDY]", f"[{STUDY}]").replace("FLAG", FLAG)
    body = body.replace(marker, tabs(book, 4) + marker)

    # c) the success-chance row: for the study scheme, the Beit Midrash's own
    # breakdown of the book's mastery chance (every term) in place of vanilla's
    # tooltip, which cannot expand the nested script value.
    start = (T * 7 + "hbox = {\n" + T * 8 + 'datacontext = "[SchemeItem.GetScheme]"\n' +
             T * 8 + 'visible = "[Scheme.GetSchemeType.IsBasic]"\n')
    assert body.count(start) == 1
    i = body.index(start)
    end_token = T * 8 + "expand = {}\n" + T * 7 + "}\n"
    j = body.index(end_token, i) + len(end_token)
    row = body[i:j]
    old_tt = 'tooltip = "SCHEME_WINDOW_SUCCESS_BASIC_TOOLTIP"'
    assert old_tt in row
    vis = 'visible = "[Scheme.GetSchemeType.IsBasic]"'
    plain = row.replace(vis, 'visible = "[And( Scheme.GetSchemeType.IsBasic, Not( %s ) )]"' % STUDY)
    study = row.replace(vis, 'visible = "[And( Scheme.GetSchemeType.IsBasic, %s )]"' % STUDY)
    tip = tabs(study_success_tip(), 8).lstrip()
    study = study.replace(old_tt, tip)
    study = study.replace('text = "SCHEME_WINDOW_SUCCESS_CHANCE"', study_success_label())
    body = body[:i] + plain + "\n" + study + body[j:]

    # The study scheme is basic but still has teacher and chavruta slots.
    member_toggle = body.index('name = "my_own_scheme_buttons"')
    member_section_start = body.rindex(T * 3 + "vbox = {", 0, member_toggle)
    agents = "Not(SchemeItem.GetScheme.GetSchemeType.IsBasic)"
    with_study_agents = (
        "Or( " + agents + ", SchemeItem.GetScheme.MakeScope.Var( 'kehillah_is_study_scheme' ).IsSet )"
    )
    members = body[member_section_start:]
    assert members.count(agents) >= 1
    note = "# 2026-12-16: the study scheme is basic but has agent slots.\n"
    first = members.index(T * 4 + "visible = ")
    members = members[:first] + T * 4 + note + members[first:]
    body = body[:member_section_start] + members.replace(agents, with_study_agents)

    header = """##########################################################################
# THE SCHEME PANEL'S ENTRY FOR "STUDYING TORAH" (2026-11-15, Daniel: "include
# more info about the book being studied ... hoverable as if it were a
# portrait ... clicking could open your library"; second pass: keep the
# owner's portrait and show the book beside it like a character target;
# third: open the library being studied, and list the factors).
# GENERATED from the vanilla 1.21.2 widget by scripts/kehillah_make_scheme_widget.py:
# a copy of vanilla's widget_own_scheme_item with three changes tagged "Jewish
# Communities 2026-11-15": the header names the book, a book portrait sits
# beside the owner's, and the success row's hover lists the mastery factors.
# All are gated on Scheme.MakeScope.Var( 'kehillah_is_study_scheme' ) (set by
# the scheme) and var:kehillah_study_current_work (a flag kept in step with the
# numeric kehillah_study_current_work_id by kehillah_study_sync_current_work_
# effect), so every other scheme draws exactly as in vanilla. The book hover is
# the Beit Midrash's own card (kehillah_library_work_tooltip_hovered); the
# success hover is kehillah_mastery_chance_breakdown_tooltip.
##########################################################################
types IntrigueWindow
{
"""
    open(dst, "w", encoding="utf-8", newline="\n").write(header + body.rstrip("\n") + "\n")


if __name__ == "__main__":
    generate(*sys.argv[1:])
