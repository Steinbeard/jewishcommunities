"""Generate gui/kehillah_schemes_tab.gui from vanilla's window_intrigue.gui.

usage: kehillah_make_schemes_tab.py <vanilla window_intrigue.gui> <out .gui>

Run it again after every CK3 patch. The file replaces one widget type of the
Intrigue window, the list of the character's own schemes.
"""
import sys

HEADER = """##########################################################################
# THE INTRIGUE WINDOW'S LIST OF SCHEMES (2026-12-24)
# Study and writing are "political" schemes, so that they stand beside the one
# personal scheme (common/schemes/scheme_types/kehillah_study_torah_scheme.txt).
# Vanilla shows that group only to republics, administrative realms and the
# like. It is also shown to Jewish characters and anyone with a scheme in it.
# Governments that use political schemes retain a combined heading for Jews.
# GENERATED from vanilla's type schemes_tab_vbox by
# scripts/kehillah_make_schemes_tab.py. The changes are tagged "Jewish
# Communities 2026-12-24"; do not edit by hand.
##########################################################################
"""
TAG = "# Jewish Communities 2026-12-24"
KEHILLAH = "Character.GetGovernment.IsType( 'kehillah_government' )"
JEWISH = "GetScriptedGui('kehillah_scholarly_schemes_visible').IsShown(GuiScope.SetRoot(Character.MakeScope).End)"
VANILLA_LABEL = '''\t\t\t\t\t\ttext_label_center = {
\t\t\t\t\t\t\tlayoutpolicy_horizontal = expanding
\t\t\t\t\t\t\ttext = "[political_schemes|E]"
\t\t\t\t\t\t}
'''


def type_block(text, name):
    start = text.index("\ttype " + name + " = ")
    depth, i = 0, text.index("{", start)
    while True:
        c = text[i]
        if c == "#":
            i = text.index("\n", i)
            continue
        if c == '"':
            i = text.index('"', i + 1)
        depth += (c == "{") - (c == "}")
        if depth == 0:
            return text[start:i + 1] + "\n"
        i += 1


def build(vanilla):
    block = type_block(vanilla, "schemes_tab_vbox")
    head, rest = block.split('name = "my_political_schemes"', 1)
    lines = rest.split("\n")
    n = next(i for i, l in enumerate(lines) if l.strip().startswith("visible = "))
    line = lines[n]
    indent = line[:len(line) - len(line.lstrip())]
    shown = line.strip()[len('visible = "['):-len(']"')]
    lines[n] = f'{indent}visible = "[Or3( SkillSchemeGroup.HasSchemes, {JEWISH}, {shown} )]" {TAG}'
    rest = "\n".join(lines)
    assert rest.count(VANILLA_LABEL) == 1, "the group's heading has changed"
    ours = f"Or( {KEHILLAH}, Not( {shown} ) )"
    combined = f"And( {JEWISH}, Not( {ours} ) )"

    def label(text, visible):
        return VANILLA_LABEL.replace('text = "[political_schemes|E]"\n',
                                     f'text = "{text}"\n\t\t\t\t\t\t\tvisible = "[{visible}]" {TAG}\n')

    rest = rest.replace(VANILLA_LABEL, label("[political_schemes|E]", f"And( Not( {ours} ), Not( {JEWISH} ) )") + "\n"
                        + label("KEHILLAH_LEARNING_SCHEMES", ours) + "\n"
                        + label("KEHILLAH_POLITICAL_AND_LEARNING_SCHEMES", combined))
    # Give the scholarly-only group directions suited to study and writing.
    start = rest.index('\t\t\t\t\t\ttext_multi = {\n\t\t\t\t\t\t\tname = "no_own_political_schemes"')
    end = rest.index('\n\t\t\t\t\t}', start)
    empty = rest[start:end]
    vanilla_empty = empty.replace('Not( SkillSchemeGroup.HasSchemes )', f'And( Not( SkillSchemeGroup.HasSchemes ), And( Not( {ours} ), Not( {JEWISH} ) ) )')
    learning_empty = empty.replace('no_own_political_schemes', 'no_own_scholarly_schemes').replace('Not( SkillSchemeGroup.HasSchemes )', f'And( Not( SkillSchemeGroup.HasSchemes ), {ours} )').replace('SCHEME_WINDOW_NOT_OWNED_SCHEMES', 'KEHILLAH_NO_SCHOLARLY_SCHEMES')
    combined_empty = empty.replace('no_own_political_schemes', 'no_own_combined_schemes').replace('Not( SkillSchemeGroup.HasSchemes )', f'And( Not( SkillSchemeGroup.HasSchemes ), {combined} )').replace('SCHEME_WINDOW_NOT_OWNED_SCHEMES', 'KEHILLAH_NO_POLITICAL_AND_SCHOLARLY_SCHEMES')
    rest = rest[:start] + vanilla_empty + "\n\n" + learning_empty + "\n\n" + combined_empty + rest[end:]
    return head + 'name = "my_political_schemes"' + rest


def main(source, out):
    vanilla = open(source, encoding="utf-8-sig", newline="").read().replace("\r\n", "\n")
    text = HEADER + "types IntrigueWindowTypes\n{\n" + build(vanilla) + "}\n"
    with open(out, "w", encoding="utf-8", newline="\r\n") as f:
        f.write(text)


if __name__ == "__main__":
    main(*sys.argv[1:3])
