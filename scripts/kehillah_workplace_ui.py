"""Community workplace manager; native appointments remain authoritative.

Called by kehillah_employment.py. GUI selections/folds live in VariableSystem,
never in save-game economy variables. No treasury, practice or hiring effects.
"""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OWNER = 'DomicileWindow.GetCharacter'
GROUPS = {
    'market': ('Market', 'kehillah_market_stalls_01'),
    'craft': ('Craft Row', 'kehillah_workshops_01'),
    'study': ('Beit Midrash', 'kehillah_beit_midrash_01'),
    'care': ('Hekdesh', 'kehillah_hekdesh_01'),
    'synagogue': ('Synagogue', 'kehillah_synagogue_01'),
    'kahal': ('Kahal House', 'kehillah_countinghouse_01'),
    'bankers': ('Bankers’ Row', 'kehillah_bankers_row_01'),
    'funduq': ('Funduq', 'kehillah_funduq_01'),
    'wall': ('Quarter defences', 'kehillah_wall_01'),
}


def block(key, body):
    return key + ' = {\n' + body + '\n}\n'


def shown(key):
    return f"GetScriptedGui('{key}').IsShown(GuiScope.SetRoot({OWNER}.MakeScope).End)"


def sv(key):
    return f"[{OWNER}.MakeScope.ScriptValue('{key}')|0]"


def group_roles(roles):
    from kehillah_building_roles import building_blocks
    parents = {}
    for path in (ROOT / 'common/domiciles/buildings').glob('kehillah*.txt'):
        text = path.read_text(encoding='utf-8-sig')
        for key, start, end in building_blocks(text):
            match = re.search(r'\bprevious_building\s*=\s*(\w+)', text[start:end])
            parents[key] = match[1] if match else None
    anchors = {b: key for key, (_, b) in GROUPS.items()}
    result = {key: [] for key in GROUPS}
    for role in roles:
        if role['id'] in ['sofer', 'copyists']:
            group = 'study'
        elif role['id'] == 'shochet':
            group = 'market'  # One occupation even when two premises can unlock it.
        else:
            current, seen = role['buildings'][0], set()
            while current not in anchors and current and current not in seen:
                seen.add(current)
                current = parents.get(current)
            assert current in anchors, (role['id'], current)
            group = anchors[current]
        result[group].append(role)
    assert sum(map(len, result.values())) == len(roles)
    return result


def role_return(role):
    goods = GOODS
    key = role['id']
    if key in goods:
        return goods[key] + ' +' + sv(f'kehillah_business_{key}_output_potential_value')
    if role['family'] == 'scholarship' or role['greatness'] > role['affluence']:
        return 'Learning & Greatness'
    if role['family'] == 'care':
        return 'Care & Stability'
    if role['family'] == 'defense':
        return 'Protection & Stability'
    if role.get('income_potential') or role['gold']:
        return 'Communal income'
    return 'Communal service'


PILLARS = [('affluence', 'Affluence'), ('greatness', 'Greatness'), ('stability', 'Stability')]
ICONS = {'market': 'kosher_market', 'craft': 'craft_row', 'study': 'beit_midrash',
         'care': 'hekdesh', 'synagogue': 'synagogue', 'kahal': 'kahal_house',
         'bankers': 'bankers_row', 'funduq': 'funduq', 'wall': 'wall_and_gates'}
# 2026-12-01: the dyer finishes cloth; the new trades add their own goods.
from kehillah_trades import output_labels
GOODS = {'dyers': 'Dyed cloth', 'silk_weavers': 'Silk', 'goldsmiths': 'Jewelry',
         'tanners': 'Leather', 'glassmakers': 'Glass', 'clothiers': 'Cloth',
         'apothecaries': 'Medicaments', 'winery': 'Wine', 'copyists': 'Books', **output_labels()}


def earns(role):
    return bool(role.get('income_potential') or role['gold'])


def contribution(role):
    """What a staffed job adds now: money, goods and only the pillars it can move."""
    k = role['id']
    parts = []
    if earns(role):
        parts.append(f"+[{OWNER}.MakeScope.ScriptValue('kehillah_employment_{k}_gold_value')|2] [gold_i]")
    if k in GOODS:
        parts.append(GOODS[k] + ' +' + sv(f'kehillah_business_{k}_output_potential_value'))
    for term, name in PILLARS:
        if role[term]:
            parts.append(name + ' ' + f"[{OWNER}.MakeScope.ScriptValue('kehillah_employment_{k}_{term}_value')|0]")
    return ' · '.join(parts)


def vacancy(role):
    """What an empty job would do; base income is a forecast before aptitude."""
    k = role['id']
    head = (f"About [{OWNER}.MakeScope.ScriptValue('kehillah_wp_{k}_base_income_value')|2] [gold_i]"
            if earns(role) and k not in GOODS else role_return(role))
    pillars = ', '.join(name for term, name in PILLARS if role[term])
    return head + (' · ' + pillars if pillars else '')


def row(role):
    """One fixed row per job. Filling or emptying it never moves the row."""
    k, pos = role['id'], role['position']
    employee = f"{OWNER}.GetCharacterEmployedAs('{pos}')"
    working = f'{employee}.IsValid'
    return f'''widget = {{
 size = {{ 512 64 }} visible = "[{shown('kehillah_employment_'+k+'_visible')}]"
 background = {{ using = Background_Area }}
 widget = {{ position = {{ 0 0 }} size = {{ 284 64 }} tooltip = "kehillah_employment_{k}_tt"
  icon = {{ position = {{ 10 18 }} size = {{ 28 28 }} texture = "gfx/interface/icons/court_position_types/{pos}.dds" }}
  text_single = {{ position = {{ 46 8 }} size = {{ 236 24 }} autoresize = no align = left|nobaseline text = "{pos}" using = Font_Size_Medium }}
  text_single = {{ position = {{ 46 36 }} size = {{ 236 20 }} autoresize = no align = left|nobaseline text = "kehillah_wp_{k}_now" using = Font_Size_Small visible = "[{working}]"
   tooltipwidget = {{ widget_value_breakdown_tooltip = {{ datacontext = "[GuiScope.SetRoot({OWNER}.MakeScope).GetScriptValueBreakdown('kehillah_employment_{k}_gold_value')]" }} }}
  }}
  text_single = {{ position = {{ 46 36 }} size = {{ 236 20 }} autoresize = no align = left|nobaseline text = "kehillah_wp_{k}_open" using = Font_Size_Small visible = "[Not({working})]" }}
 }}
 widget = {{ position = {{ 288 0 }} size = {{ 150 64 }} visible = "[{working}]"
  datacontext = "[{employee}]"
  portrait_head_small = {{ position = {{ 0 4 }} scale = 0.62 }}
  text_single = {{ position = {{ 58 10 }} size = {{ 92 22 }} autoresize = no align = left|nobaseline text = "[Character.GetShortUIName]" using = Font_Size_Small }}
  text_single = {{ position = {{ 58 34 }} size = {{ 92 20 }} autoresize = no align = left|nobaseline text = "[Character.Custom('KehillahWorkplace{k.title()}Grade')]" using = Font_Size_Small
   tooltipwidget = {{ widget_value_breakdown_tooltip = {{ datacontext = "[GuiScope.SetRoot({OWNER}.MakeScope).GetScriptValueBreakdown('kehillah_employment_{k}_aptitude_value')]" }} }}
  }}
 }}
 text_single = {{ position = {{ 296 21 }} size = {{ 96 22 }} autoresize = no align = left|nobaseline text = "kehillah_wp_vacant" using = Font_Size_Small visible = "[Not({working})]" }}
 button_standard = {{ position = {{ 396 17 }} size = {{ 108 30 }} visible = "[Not({working})]" enabled = "[{OWNER}.IsLocalPlayer]" text = "kehillah_wp_appoint"
  onclick = "[GetCourtPositionType('{pos}').OpenAppointWindow({OWNER}.Self)]"
 }}
 # A bounded widget owns the native CourtPosition context for both controls;
 # a zero-sized container made the occupied actions disappear (1 Dec).
 widget = {{ position = {{ 440 0 }} size = {{ 66 64 }} visible = "[{working}]"
  datacontext = "[{employee}]"
  datacontext = "[{employee}.GetHeldCourtPositionByType(GetCourtPositionType('{pos}').Self)]"
  button_round = {{ position = {{ 0 17 }} size = {{ 30 30 }} enabled = "[{OWNER}.IsLocalPlayer]" onclick = "[CourtPosition.OpenReplaceWindow]" tooltip = "COURT_POSITION_REPLACE"
   button_change = {{ alwaystransparent = yes size = {{ 24 24 }} parentanchor = center }}
  }}
  button_round = {{ position = {{ 34 17 }} size = {{ 30 30 }} enabled = "[{OWNER}.IsLocalPlayer]" onclick = "[CourtPosition.OpenRevokeConfirmation]" tooltip = "COURT_POSITION_REVOKE"
   button_cancel = {{ alwaystransparent = yes size = {{ 24 24 }} parentanchor = center }}
  }}
 }}
}}
'''


def section(key, members):
    fold = f"GetVariableSystem.Exists('kehillah_wp_fold_{key}')"
    rows = ''.join(row(r) for r in members)
    return f'''vbox = {{ spacing = 3 ignoreinvisible = yes visible = "[{shown('kehillah_wp_'+key+'_any')}]"
 button = {{ size = {{ 512 54 }} onclick = "[GetVariableSystem.Toggle('kehillah_wp_fold_{key}')]"
  background = {{ using = Background_Area_Dark }}
  button_list_expand = {{ alwaystransparent = yes position = {{ 8 16 }} size = {{ 22 22 }} checked = "[Not({fold})]" }}
  icon = {{ alwaystransparent = yes position = {{ 34 5 }} size = {{ 44 44 }} texture = "gfx/interface/icons/kehillah_workplaces/kehillah_wp_{ICONS[key]}.dds" }}
  text_single = {{ position = {{ 86 5 }} size = {{ 250 26 }} autoresize = no align = left|nobaseline text = "kehillah_wp_{key}_heading" using = Font_Size_Medium }}
  text_single = {{ position = {{ 336 5 }} size = {{ 166 26 }} autoresize = no align = right|nobaseline text = "kehillah_wp_{key}_money" using = Font_Size_Medium }}
  text_single = {{ position = {{ 86 30 }} size = {{ 416 20 }} autoresize = no align = left|nobaseline text = "kehillah_wp_{key}_pillars" using = Font_Size_Small }}
 }}
 vbox = {{ spacing = 3 ignoreinvisible = yes visible = "[Not({fold})]"
{rows} }}
}}
'''


def build(roles):
    groups = group_roles(roles)
    values = ''
    guis = ''
    custom = ''

    def money(key):
        return f"[{OWNER}.MakeScope.ScriptValue('{key}')|2] [gold_i]"
    loc = {
        'kehillah_wp_title': 'Community Economy',
        'kehillah_wp_stat_working': sv('kehillah_employment_employed_value'),
        'kehillah_wp_stat_idle': sv('kehillah_wp_without_work_value'),
        'kehillah_wp_stat_vacant': sv('kehillah_wp_vacancies_value'),
        'kehillah_wp_label_working': 'Working',
        'kehillah_wp_label_idle': 'Without work',
        'kehillah_wp_label_vacant': 'Vacancies',
        'kehillah_wp_summary_tt': 'Able adult residents with and without a community job. The appointment window checks qualifications and existing commitments. Adults unable to work are dependents; children are excluded.',
        'kehillah_wp_vacancies_tt': 'Unlocked jobs with no worker. Each building below lists its own.',
        'kehillah_wp_staffing_tt': 'Staffed: '+sv('kehillah_wp_staffed_value')+' of '+sv('kehillah_wp_built_value')+' unlocked jobs.',
        'kehillah_wp_net': f"Net [{OWNER}.MakeScope.ScriptValue('kehillah_employment_retained_value')|+=2] [gold_i]/month",
        'kehillah_wp_money_line': 'Job income '+money('kehillah_employment_gold_value')+' · wages '+money('kehillah_employment_wages_value')+' · upkeep '+money('kehillah_employment_upkeep_value')+' · relief & giving '+money('kehillah_employment_giving_value'),
        'kehillah_wp_pillar_affluence': '#color_green Affluence '+sv('kehillah_employment_affluence_value')+'#!',
        'kehillah_wp_pillar_greatness': '#color_yellow Greatness '+sv('kehillah_employment_greatness_value')+'#!',
        'kehillah_wp_pillar_stability': '#color_light_blue Stability '+sv('kehillah_employment_stability_value')+'#!',
        'kehillah_wp_pillar_tt': 'From work: Affluence '+sv('kehillah_employment_affluence_value')+', Greatness '+sv('kehillah_employment_greatness_value')+', Stability '+sv('kehillah_employment_stability_value')+'.\nThe standing contribution of every staffed job to each pillar. A worker’s aptitude, experience and supplies change it.',
        'kehillah_wp_vacant': 'Vacant',
        'kehillah_wp_appoint': 'Appoint',
        'kehillah_wp_commitment': 'Between appointments · previous commitment still applies',
    }
    # Native breakdown lines (desc keys in kehillah_employment.py; 2026-12-01).
    loc.update({
        'kehillah_wp_bd_experience': 'Experience in this trade',
        'kehillah_wp_bd_diligent': '$trait_diligent$',
        'kehillah_wp_bd_supplies': 'Supplies',
        'kehillah_wp_bd_productivity': 'Wages paid last quarter',
        'kehillah_wp_bd_effectiveness': 'Worker’s effectiveness',
        'kehillah_wp_bd_earnings': 'Earnings (100 per [gold_i] a month)',
        'kehillah_wp_bd_base_gold': 'Trade and premises',
        'kehillah_wp_bd_base_affluence': 'The work itself',
        'kehillah_wp_bd_base_greatness': 'The work itself',
        'kehillah_wp_bd_base_stability': 'The work itself',
        'kehillah_wp_bd_base_care': 'The work itself',
    })
    for r in roles:
        loc[f"kehillah_wp_bd_suited_{r['good']}"] = f"$trait_{r['good']}$"
        loc[f"kehillah_wp_bd_unsuited_{r['bad']}"] = f"$trait_{r['bad']}$"
    for key, members in groups.items():
        for term in ['built', 'staffed']:
            values += block(f'kehillah_wp_{key}_{term}_value', 'value = 0\n'+'\n'.join('if = { limit = { kehillah_employment_'+r['id']+'_'+term+'_trigger = yes } add = 1 }' for r in members))
        values += block(f'kehillah_wp_{key}_vacancies_value', f'value = kehillah_wp_{key}_built_value subtract = kehillah_wp_{key}_staffed_value min = 0')
        guis += block('kehillah_wp_'+key+'_any', 'scope = character\nis_shown = { kehillah_wp_'+key+'_built_value > 0 }')
        for term in ['gold'] + [t for t, _ in PILLARS]:
            values += block(f'kehillah_wp_{key}_{term}_value', 'value = 0\n'+'\n'.join(f"add = kehillah_employment_{r['id']}_{term}_value" for r in members))
        loc['kehillah_wp_'+key+'_heading'] = GROUPS[key][0]+' · '+sv(f'kehillah_wp_{key}_staffed_value')+'/'+sv(f'kehillah_wp_{key}_built_value')+' staffed'
        loc['kehillah_wp_'+key+'_money'] = ('+'+money(f'kehillah_wp_{key}_gold_value')+'/month') if any(earns(r) for r in members) else ''
        loc['kehillah_wp_'+key+'_pillars'] = ' · '.join(name+' '+sv(f'kehillah_wp_{key}_{term}_value') for term, name in PILLARS if any(r[term] for r in members))
    for term in ['built', 'staffed', 'vacancies']:
        values += block('kehillah_wp_'+term+'_value', 'value = 0\n'+'\n'.join('add = kehillah_wp_'+k+'_'+term+'_value' for k in groups))
    values += block('kehillah_wp_staffed_share_value', 'value = 0\nif = { limit = { kehillah_wp_built_value > 0 } value = kehillah_wp_staffed_value multiply = 100 divide = kehillah_wp_built_value }\nmin = 0 max = 100')
    values += block('kehillah_wp_without_work_value', 'value = kehillah_employment_workers_value subtract = kehillah_employment_employed_value min = 0')
    for r in roles:
        k = r['id']
        loc['kehillah_wp_'+k+'_now'] = contribution(r)
        loc['kehillah_wp_'+k+'_open'] = vacancy(r)
        loc['kehillah_wp_'+k+'_experience'] = "Experience: [Character.MakeScope.ScriptValue('kehillah_employment_"+k+"_experience_value')|0]/100. Experienced from 32, Master from 80."
        values += block('kehillah_wp_'+k+'_base_income_value', 'value = '+(r.get('income_potential') or str(r['gold'])))
        grades = 'type = character\n'
        for grade, minimum in [('master', 80), ('experienced', 32)]:
            grades += f'text = {{ trigger = {{ kehillah_employment_{k}_experience_value >= {minimum} }} localization_key = kehillah_wp_{k}_stage_{grade} }}\n'
        grades += f'text = {{ trigger = {{ always = yes }} localization_key = kehillah_wp_{k}_stage_novice fallback = yes }}'
        custom += block('KehillahWorkplace'+k.title()+'Grade', grades)
        for grade in ['novice', 'experienced', 'master']:
            loc[f'kehillah_wp_{k}_stage_{grade}'] = grade.title()+" · [Character.MakeScope.ScriptValue('kehillah_employment_"+k+"_experience_value')|0]/100"
    # The Quarter tab is shared with the legacy household pane; its tooltip follows the rule.
    custom += block('KehillahEconomyTab', '''type = character
text = { trigger = { kehillah_employment_enabled_trigger = yes } localization_key = kehillah_wp_tab_employment }
text = { trigger = { always = yes } localization_key = kehillah_economy_open_tt fallback = yes }''')
    loc['kehillah_wp_tab_tt'] = "[DomicileWindow.GetCharacter.Custom('KehillahEconomyTab')]"
    loc['kehillah_wp_tab_employment'] = 'Community Economy: every job by building, who holds it, and what the community earns.'
    occupation = ''.join(f'text = {{ trigger = {{ has_court_position = {r["position"]} }} localization_key = {r["position"]} }}\n' for r in roles)
    custom += block('KehillahWorkplaceOccupation', 'type = character\n'+occupation+'text = { trigger = { always = yes } localization_key = kehillah_employment_available_state fallback = yes }')
    loc['kehillah_wp_person_employed'] = "[Character.Custom('KehillahWorkplaceOccupation')]"
    custom += block('KehillahWorkplacePersonState', '''type = character
text = { trigger = { kehillah_employment_has_job_trigger = yes } localization_key = kehillah_wp_person_employed }
text = { trigger = { NOT = { kehillah_business_worker_trigger = yes } } localization_key = kehillah_employment_dependent_state }
text = { trigger = { has_variable = kehillah_post_assignment_cooldown } localization_key = kehillah_wp_commitment }
text = { trigger = { has_variable = kehillah_employment_arrival_grace } localization_key = kehillah_employment_grace_state }
text = { trigger = { always = yes } localization_key = kehillah_employment_available_state fallback = yes }''')
    # Buildings keep one fixed order; staffing a job never reorders sections or rows.
    grouped = ''.join(section(key, members) for key, members in groups.items())
    source = (ROOT/'scripts/templates/kehillah_workplace_gui.txt').read_text(encoding='utf-8')
    source = source.replace('__GROUPS__', grouped)
    return dict(gui='types KehillahEmployment {\n'+source+'\n}\n', values=values, guis=guis, custom=custom, loc=loc)


WINDOW = '''widget = {
  name = "kehillah_workplace_window"
  # 2026-12-01 addendum: the same 600-wide side panel as Households and the
  # Library, not a centred overlay, so the Quarter keeps one header and close.
  visible = "[And(GetVariableSystem.Exists('kehillah_households_panel_open'),GetScriptedGui('kehillah_employment_visible').IsShown(GuiScope.SetRoot(DomicileWindow.GetCharacter.MakeScope).End))]"
  parentanchor = left
  allow_outside = yes
  size = { 600 690 }
  position = { 0 1 }
  using = Window_Background
  state = { name = _show using = Animation_FadeIn_Quick using = Sound_WindowShow_Standard }
  state = { name = _hide using = Animation_FadeOut_Quick using = Sound_WindowHide_Standard }
  datacontext = "[DomicileWindow.GetCharacter]"
  datacontext = "[DomicileWindow.GetCharacter.GetPrimaryTitle]"
  vbox = {
   using = Window_Margins
   layoutpolicy_horizontal = expanding
   layoutpolicy_vertical = expanding
   spacing = 8
   header_pattern = {
    layoutpolicy_horizontal = expanding
    blockoverride "header_text" { text = "kehillah_wp_title" max_width = 452 }
    blockoverride "button_close" { onclick = "[GetVariableSystem.Clear('kehillah_households_panel_open')]" }
   }
   kehillah_employment_body = { }
  }
 }'''


def block_span(text, name):
    """The whole widget block that carries `name`, by brace matching."""
    at = text.index(f'name = "{name}"')
    start = text.rindex('widget = {', 0, at)
    depth, i = 0, start
    while True:
        if text[i] == '{':
            depth += 1
        elif text[i] == '}':
            depth -= 1
            if depth == 0:
                return start, i + 1
        i += 1


def patch_window():
    """The workplace manager is a left side panel; legacy saves keep the old pane."""
    p = ROOT/'gui/window_domicile.gui'
    text = p.read_text(encoding='utf-8-sig')
    if 'name = "kehillah_workplace_window"' in text:
        start, end = block_span(text, 'kehillah_workplace_window')
        if text[start:end] != WINDOW:
            p.write_text(text[:start]+WINDOW+text[end:], encoding='utf-8-sig', newline='\n')
        return
    old = '''kehillah_employment_body = { visible = "[GetScriptedGui('kehillah_employment_visible').IsShown(GuiScope.SetRoot(DomicileWindow.GetCharacter.MakeScope).End)]" }'''
    assert old in text
    text = re.sub(r'(?m)^[ \t]*'+re.escape(old)+r'[ \t]*\n', '', text, count=1)
    start = text.index('name = "kehillah_domicile_households"')
    at = text.index('visible = "', start)
    end = text.index('\n', at)
    legacy = text[at:end]
    condition = legacy[len('visible = "['):-len(']"')]
    text = text[:at] + 'visible = "[And('+condition+',Not('+shown('kehillah_employment_visible')+'))]"' + text[end:]
    needle = '\n\tbutton_standard = {\n\t\t# 2026-11-29: hidden while a side panel'
    assert needle in text
    text = text.replace(needle, '\n '+WINDOW+'\n'+needle, 1)
    p.write_text(text, encoding='utf-8-sig', newline='\n')
