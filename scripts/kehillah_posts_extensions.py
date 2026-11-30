"""Generate household-post planning, personal practice and institutional benefits.

Called by the business generator; native appointment IDs remain save-compatible.
"""
# Player-facing goods names; the catalog keeps the trade-good keys.
GOOD_NAMES = {"books_paper": "books"}


def good_name(g):
    return GOOD_NAMES.get(g, g.replace("_", " "))


def parent_test(parameter):
    """GUI test for the premises a post sits in (Craft Row keeps its own parameter)."""
    from kehillah_building_roles import has_parameter_expr
    subject = "DomicileBuildingSlot.GetBuilding"
    role = parameter.removeprefix("kehillah_business_")
    if role in (parameter, "infrastructure"):
        return f"{subject}.HasParameter('{parameter}')"
    return has_parameter_expr(role, subject)


def planning_gui(posts):
    rows = ''
    for b in posts:
        k = b['key']
        rows += f'''vbox = {{
 visible = "[GetScriptedGui('kehillah_post_{k}_unbuilt').IsShown(GuiScope.SetRoot(DomicileWindow.GetCharacter.MakeScope).End)]"
 size = {{ 484 112 }}
 margin = {{ 8 6 }}
 spacing = 3
 background = {{ using = Background_Area_Dark }}
 # 2026-11-29 live sweep: cards were content-sized (~340, the Copyist's long
 # line made it wider); a 468-wide strut gives every card 484 (8 + 468 + 8).
 widget = {{ size = {{ 468 0 }} }}
 text_single = {{ layoutpolicy_horizontal = expanding align = left|nobaseline text = "kehillah_post_{k}_plan_title" using = Font_Size_Medium }}
 text_multi = {{ max_width = 468 autoresize = yes align = left|nobaseline text = "kehillah_post_{k}_where" using = Font_Size_Small }}
 text_multi = {{ max_width = 468 autoresize = yes align = left|nobaseline text = "kehillah_post_{k}_plan_benefit" using = Font_Size_Small }}
 expand = {{}}
 hbox = {{ spacing = 8
  button_standard = {{ size = {{ 140 28 }} text = "kehillah_posts_view_quarter"
   onclick = "[GetVariableSystem.Clear('kehillah_households_panel_open')]"
   onclick = "[GetVariableSystem.Clear('show_building_panel')]"
  }}
  hbox = {{ datamodel = "[DomicileWindow.GetBuildingSlots]"
   item = {{ button_standard = {{
    visible = "[{parent_test(b['parent_parameter'])}]"
    size = {{ 170 28 }} text = "kehillah_posts_review_parent"
    onclick = "[GetVariableSystem.Clear('kehillah_households_panel_open')]"
    onclick = "[GetVariableSystem.Set('show_building_panel','true')]"
    onclick = "[DomicileWindow.SelectBuildingSlot(DomicileBuildingSlot.Self)]"
   }} }}
  }}
 }}
}}
'''
    return '''type kehillah_posts_planning = vbox {
 spacing = 6
 ignoreinvisible = yes
 text_multi = { max_width = 496 autoresize = yes text = "kehillah_posts_planning_intro" using = Font_Size_Small }
 scrollbox = { size = { 504 450 }
  blockoverride "scrollbox_content" { vbox = { spacing = 8 ignoreinvisible = yes
''' + rows + ' widget = { size = { 10 120 } }\n } }\n }\n}\n'  # round 5: last card stayed cut at full scroll


def build_posts_extensions(catalog, write, loc):
    posts = catalog['businesses']
    values = '# Generated personal experience; character scope unless marked.\n'
    custom = ''
    gui = ''
    modifiers = ''
    refresh = 'kehillah_posts_refresh_effect = {\n'
    practice = '''# Called only inside the household quarterly settlement guard.
kehillah_posts_practice_effect = {
'''
    loc.update({
        'kehillah_posts_current': 'Current',
        'kehillah_posts_plan': 'Plan',
        'kehillah_posts_plan_tt': 'Posts you could open by building new premises, and where to build them.',
        'kehillah_posts_view_quarter': 'View Quarter',
        'kehillah_posts_review_parent': 'Review parent building',
        'kehillah_posts_planning_intro': 'Each of these posts opens once its premises are built.',
        'kehillah_posts_new': 'New',
        'kehillah_posts_practiced': 'Practiced',
        'kehillah_posts_seasoned': 'Seasoned',
        'kehillah_posts_unlocked_t': 'A post is ready',
    })
    for b in posts:
        k, skill = b['key'], b['skill']
        affinity = b['affinity']
        pos = f'kehillah_business_{k}_position'
        exp = f'kehillah_post_{k}_experience'
        operator = f'every_court_position_holder = {{ type = {pos}'
        values += f'''kehillah_post_{k}_experience_value = {{ value = 0 if = {{ limit = {{ has_variable = {exp} }} value = var:{exp} }} min = 0 max = 100 }}
kehillah_post_{k}_growth_value = {{
 value = 2
 add = {{ value = {skill} divide = 10 min = 0 max = 2 }}
 if = {{ limit = {{ has_trait = diligent }} add = 1 }}
 if = {{ limit = {{ has_trait = {affinity} }} add = 1 }}
 if = {{ limit = {{ has_trait = lazy }} subtract = 1 }}
 if = {{ limit = {{ has_trait = impatient }} subtract = 1 }}
 min = 1 max = 6
}}
kehillah_post_{k}_aptitude_value = {{
 value = 0
 add = {{ value = {skill} multiply = 3 min = 0 max = 60 desc = court_position_skill_{skill} }}
 add = {{ value = kehillah_post_{k}_experience_value multiply = 0.3 desc = kehillah_post_practice_aptitude }}
 if = {{ limit = {{ has_trait = diligent }} add = 5 }}
 if = {{ limit = {{ has_trait = {affinity} }} add = 5 }}
 if = {{ limit = {{ has_trait = lazy }} subtract = 10 }}
 min = 0 max = 100
}}
kehillah_post_{k}_personal_multiplier_value = {{
 value = 1
 if = {{ limit = {{ kehillah_post_{k}_experience_value >= 80 }} value = 1.2 }}
 else_if = {{ limit = {{ kehillah_post_{k}_experience_value >= 32 }} value = 1.1 }}
}}
# Community leader scope; never use the operator cache while rebuilding it.
kehillah_post_{k}_multiplier_value = {{
 value = 1
 if = {{ limit = {{ kehillah_business_{k}_staffed_trigger = yes }}
  {operator} value = kehillah_post_{k}_personal_multiplier_value }}
 }}
}}
'''
        practice += f''' if = {{ limit = {{ kehillah_business_{k}_staffed_trigger = yes }}
  every_court_position_holder = {{ type = {pos}
   if = {{ limit = {{ NOT = {{ has_variable = kehillah_post_practiced_recently }} }}
    set_variable = {{ name = kehillah_post_practiced_recently value = yes days = 80 }}
    set_variable = {{ name = {exp} value = {{ value = kehillah_post_{k}_experience_value add = kehillah_post_{k}_growth_value min = 0 max = 100 }} }}
   }}
  }}
 }}
'''
        custom += f'''KehillahPost{k.title()}Stage = {{
 type = character
 text = {{ trigger = {{ kehillah_post_{k}_experience_value >= 80 }} localization_key = kehillah_posts_seasoned }}
 text = {{ trigger = {{ kehillah_post_{k}_experience_value >= 32 }} localization_key = kehillah_posts_practiced }}
 text = {{ trigger = {{ always = yes }} localization_key = kehillah_posts_new fallback = yes }}
}}
'''
        gui += f'kehillah_post_{k}_unbuilt = {{ scope = character is_shown = {{ NOT = {{ kehillah_business_{k}_built_trigger = yes }} }} }}\n'
        loc[f'kehillah_post_{k}_plan_title'] = f"{b['title']} · {b['label']}"
        loc[f'kehillah_post_{k}_where'] = f"Build here: {b['where']}"
        # Use base tier one for plans, not an unavailable building's zero cache.
        first = b['track'][0]
        if 'pillar' in b:
            # Pillars show a size, never a number (pillar-change convention, 2026-11-01).
            benefit = f"When staffed: {b['pillar'].title()}: {pillar_size(first['institution'])} bonus"
            if first['piety']:
                benefit += f" · +{first['piety']:g} [piety_i]/month"
        else:
            products = ', '.join(f'{good_name(g).title()} +{v:g}' for g, v in first['goods'].items())
            gold = f"{first['income']:g} [gold_i]/month" if first['income'] else ''
            benefit = 'When staffed: ' + ' · '.join(x for x in [products, gold] if x)
        loc[f'kehillah_post_{k}_plan_benefit'] = benefit
        loc[f'kehillah_post_{k}_effects_desc'] = f"Runs the {b['label']} for the community, with a shared household livelihood or modest communal support. Draws on {skill.title()}, and grows more skilled with years in the post."
        loc[f'kehillah_post_{k}_unlocked_d'] = f"{b['label']} unlocks {b['title']}. Appoint someone in Community → Posts."
        loc[f'kehillah_business_{k}_appoint_tt'] += f"\\n\\nDraws on {skill.title()}. Diligent and {affinity.title()} holders learn faster, Lazy and Impatient ones slower. Practiced and Seasoned holders bring more."
        # A separate inspector line displays the exact personal progress, not only a stage.
        loc[f'kehillah_post_{k}_progress'] = f"Practice: [DomicileWindow.GetCharacter.GetPrimaryTitle.MakeScope.Var('kehillah_business_{k}_operator').Char.MakeScope.ScriptValue('kehillah_post_{k}_experience_value')|0]/100 · +[DomicileWindow.GetCharacter.GetPrimaryTitle.MakeScope.Var('kehillah_business_{k}_operator').Char.MakeScope.ScriptValue('kehillah_post_{k}_growth_value')|1]/season"
        refresh += f''' if = {{ limit = {{ kehillah_business_{k}_built_trigger = yes }}
  if = {{ limit = {{ primary_title = {{ has_variable = kehillah_posts_initialized NOT = {{ has_variable = kehillah_post_{k}_seen }} }} NOT = {{ kehillah_business_{k}_staffed_trigger = yes }} is_ai = no }}
   send_interface_toast = {{ type = event_toast_text_and_effect_good title = kehillah_posts_unlocked_t desc = kehillah_post_{k}_unlocked_d left_icon = scope:kh_business_owner }}
  }}
  primary_title = {{ set_variable = kehillah_post_{k}_seen }}
 }}
 else = {{ primary_title = {{ remove_variable = kehillah_post_{k}_seen }} }}
'''
        # Clear every tier first, then apply only one tier. Refresh never grows experience.
        if 'pillar' in b:
            for term in ['institution', 'piety']:
                values += f'kehillah_post_{k}_{term}_potential_value = {{ value = 0\n'
                for idx, row in enumerate(reversed(b['track'])):
                    values += f' {"if" if idx == 0 else "else_if"} = {{ limit = {{ domicile ?= {{ has_domicile_building_or_higher = {row["building"]} }} }} value = {row[term]:g} }}\n'
                values += '}\n'
                values += f'kehillah_post_{k}_{term}_value = {{ value = 0 if = {{ limit = {{ kehillah_business_{k}_staffed_trigger = yes }} value = kehillah_post_{k}_{term}_potential_value multiply = kehillah_post_{k}_multiplier_value }} }}\n'
            for n, row in enumerate(b['track']):
                for stage, mult in [('new', 1), ('practiced', 1.1), ('seasoned', 1.2)]:
                    mid = f'kehillah_post_{k}_piety_{n}_{stage}'
                    if row['piety']:
                        modifiers += f'{mid} = {{ domicile_monthly_piety_add = {row["piety"] * mult:g} }}\n'
                        loc[mid] = f"{b['title']} ({stage})"
                        refresh += f' if = {{ limit = {{ has_character_modifier = {mid} }} remove_character_modifier = {mid} }}\n'
            if b['key'] == 'tutor':
                refresh += f' if = {{ limit = {{ kehillah_business_{k}_staffed_trigger = yes }}\n'
                for n in reversed(range(len(b['track']))):
                    row = b['track'][n]
                    refresh += f' {"if" if n == len(b["track"])-1 else "else_if"} = {{ limit = {{ domicile ?= {{ has_domicile_building_or_higher = {row["building"]} }} }}\n'
                    for i, (stage, threshold) in enumerate([('seasoned', 1.2), ('practiced', 1.1)]):
                        refresh += f' {"if" if i == 0 else "else_if"} = {{ limit = {{ kehillah_post_{k}_multiplier_value >= {threshold} }} add_character_modifier = kehillah_post_{k}_piety_{n}_{stage} }}\n'
                    refresh += f' else = {{ add_character_modifier = kehillah_post_{k}_piety_{n}_new }}\n }}\n'
                refresh += ' }\n'
            for mode, suffix in [('forecast', '_potential'), ('actual', '')]:
                prefix = 'When staffed' if mode == 'forecast' else 'Bringing in'
                size_name = f"KehillahPost{k.title()}Size{mode.title()}"
                custom += size_custom_loc(size_name, f'kehillah_post_{k}_institution{suffix}_value', b['pillar'])
                loc[f'kehillah_business_{k}_{mode}'] = f"{prefix}: [ROOT.Char.Custom('{size_name}')]"
                if first['piety']:
                    loc[f'kehillah_business_{k}_{mode}'] += f" · [ROOT.Char.MakeScope.ScriptValue('kehillah_post_{k}_piety{suffix}_value')|2] [piety_i]/month"
            loc[f'kehillah_business_{k}_opportunity'] = f"Someone at court can fill the vacant post of #high {b['title']}#!."
        else:
            for n, row in enumerate(b['track'] + b['extra']):
                for stage, premium in [('practiced', .1), ('seasoned', .2)]:
                    mid = f'kehillah_post_{k}_premium_{n}_{stage}'
                    modifiers += f'{mid} = {{ domicile_monthly_gold_add = {row["income"] * premium:g} }}\n'
                    loc[mid] = f"{b['title']}: {stage}"
                    refresh += f' if = {{ limit = {{ has_character_modifier = {mid} }} remove_character_modifier = {mid} }}\n'
            refresh += f' if = {{ limit = {{ kehillah_business_{k}_staffed_trigger = yes }}\n'
            for n in reversed(range(len(b['track']))):
                row = b['track'][n]
                refresh += f' {"if" if n == len(b["track"])-1 else "else_if"} = {{ limit = {{ domicile ?= {{ has_domicile_building_or_higher = {row["building"]} }} }}\n'
                refresh += premium_effect(k, n)
                refresh += ' }\n'
            for n, row in enumerate(b['extra'], len(b['track'])):
                refresh += f' if = {{ limit = {{ domicile ?= {{ has_domicile_building_or_higher = {row["building"]} }} }}\n' + premium_effect(k, n) + ' }\n'
            refresh += ' }\n'
    refresh += ' primary_title = { set_variable = kehillah_posts_initialized }\n}\n'
    practice += '}\n'
    loc['kehillah_post_practice_aptitude'] = 'Experience in this post'
    write('common/script_values/kehillah_posts_values.txt', values)
    import re
    clear = 'kehillah_posts_clear_benefits_effect = {\n' + ''.join(f' if = {{ limit = {{ has_character_modifier = {mid} }} remove_character_modifier = {mid} }}\n' for mid in re.findall(r'^(kehillah_post_\w+) =', modifiers, re.M)) + '}\n'
    write('common/scripted_effects/kehillah_posts_effects.txt', clear + refresh + practice)
    write('common/modifiers/kehillah_posts_modifiers.txt', modifiers)
    write('common/customizable_localization/kehillah_posts_custom_loc.txt', custom)
    write('common/scripted_guis/kehillah_posts_gui.txt', gui)


# Bands match kehillah_pillar_change_*_band (10 / 30 / 60) on the 0-1000 pillar scale.
def pillar_size(v):
    return 'Minor' if v <= 10 else 'Moderate' if v <= 30 else 'Major' if v <= 60 else 'Great'


def size_custom_loc(name, value, pillar):
    return f"""{name} = {{
 type = character
 text = {{ trigger = {{ {value} > kehillah_pillar_change_major_band }} localization_key = kehillah_{pillar}_bonus_great_tt }}
 text = {{ trigger = {{ {value} > kehillah_pillar_change_moderate_band }} localization_key = kehillah_{pillar}_bonus_major_tt }}
 text = {{ trigger = {{ {value} > kehillah_pillar_change_minor_band }} localization_key = kehillah_{pillar}_bonus_moderate_tt }}
 text = {{ trigger = {{ always = yes }} localization_key = kehillah_{pillar}_bonus_minor_tt fallback = yes }}
}}
"""


def premium_effect(k, n):
    return f''' if = {{ limit = {{ kehillah_post_{k}_multiplier_value >= 1.2 }} add_character_modifier = kehillah_post_{k}_premium_{n}_seasoned }}
 else_if = {{ limit = {{ kehillah_post_{k}_multiplier_value >= 1.1 }} add_character_modifier = kehillah_post_{k}_premium_{n}_practiced }}
'''
