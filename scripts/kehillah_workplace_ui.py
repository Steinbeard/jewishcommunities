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


def eq(key):
    return f"EqualTo_string(GetVariableSystem.Get('kehillah_wp_selected'),'{key}')"


def work_view():
    return "Not(Or(GetVariableSystem.Exists('kehillah_wp_people'),GetVariableSystem.Exists('kehillah_wp_develop')))"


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
    goods = {'dyers': 'Dyes', 'silk_weavers': 'Silk', 'goldsmiths': 'Jewelry',
             'tanners': 'Leather', 'glassmakers': 'Glass', 'clothiers': 'Cloth',
             'apothecaries': 'Medicaments', 'winery': 'Wine', 'copyists': 'Books'}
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


def row(role, group, occupied):
    k, pos = role['id'], role['position']
    employment = f"{OWNER}.GetCharacterEmployedAs('{pos}')"
    state = f'{employment}.IsValid'
    visible = f"And({shown('kehillah_employment_'+k+'_visible')},{state if occupied else 'Not('+state+')'})"
    return f'''button_standard = {{
 size = {{ 626 68 }} visible = "[{visible}]"
 down = "[{eq(k)}]"
 onclick = "[GetVariableSystem.Set('kehillah_wp_selected','{k}')]"
 tooltip = "kehillah_employment_{k}_tt"
 icon = {{ position = {{ 12 15 }} size = {{ 28 28 }} texture = "gfx/interface/icons/court_position_types/{pos}.dds" }}
 text_single = {{ position = {{ 52 6 }} size = {{ 290 24 }} text = "{pos}" using = Font_Size_Medium }}
 text_single = {{ position = {{ 52 33 }} size = {{ 290 22 }} text = "kehillah_wp_{k}_return" using = Font_Size_Small }}
 text_single = {{ position = {{ 352 18 }} size = {{ 254 26 }} text = "{'['+employment+'.GetShortUIName]' if occupied else 'kehillah_wp_vacant'}" using = Font_Size_Small }}
}}
'''


def inspector(role):
    k, pos = role['id'], role['position']
    employee = f"{OWNER}.GetCharacterEmployedAs('{pos}')"
    working = f'{employee}.IsValid'
    base = ''
    if role.get('income_potential') or role['gold']:
        base = f'''text_multi = {{ max_width = 346 autoresize = yes text = "kehillah_wp_{k}_base_income" using = Font_Size_Small visible = "[Not({working})]" }}
text_multi = {{ max_width = 346 autoresize = yes text = "kehillah_wp_{k}_actual_income" using = Font_Size_Small visible = "[{working}]" }}'''
    return f'''vbox = {{
 visible = "[{eq(k)}]" spacing = 12 ignoreinvisible = yes
 text_multi = {{ max_width = 346 autoresize = yes text = "{pos}" using = Font_Size_Big }}
 text_multi = {{ max_width = 346 autoresize = yes text = "kehillah_wp_{k}_premises" using = Font_Size_Small }}
 text_multi = {{ max_width = 346 autoresize = yes text = "kehillah_wp_{k}_return" using = Font_Size_Medium }}
 {base}
 text_multi = {{ max_width = 346 autoresize = yes text = "kehillah_wp_wage" using = Font_Size_Small tooltip = "kehillah_employment_ledger_tt" }}
 widget = {{ size = {{ 346 116 }} visible = "[{working}]"
  datacontext = "[{employee}]"
  portrait_head_small = {{ position = {{ 0 5 }} scale = 0.65 }}
  text_multi = {{ position = {{ 66 4 }} max_width = 274 autoresize = yes text = "[Character.GetShortUIName]" using = Font_Size_Medium }}
  text_multi = {{ position = {{ 66 36 }} max_width = 274 autoresize = yes text = "[Character.Custom('KehillahWorkplace{k.title()}Grade')]" using = Font_Size_Small }}
  text_single = {{ position = {{ 66 86 }} size = {{ 274 24 }} text = "kehillah_wp_{k}_experience" using = Font_Size_Small }}
 }}
 button_standard = {{ size = {{ 346 34 }} visible = "[Not({working})]" enabled = "[{OWNER}.IsLocalPlayer]" text = "kehillah_wp_appoint"
  onclick = "[GetCourtPositionType('{pos}').OpenAppointWindow({OWNER}.Self)]"
  tooltip = "kehillah_employment_{k}_tt"
 }}
 # A bounded widget owns the native CourtPosition context and both controls.
 # The previous zero-sized vbox made the occupied actions disappear.
 widget = {{ size = {{ 346 38 }} visible = "[{working}]"
  datacontext = "[{employee}.GetHeldCourtPositionByType(GetCourtPositionType('{pos}').Self)]"
  button_standard = {{ position = {{ 0 0 }} size = {{ 166 34 }} enabled = "[{OWNER}.IsLocalPlayer]" text = "kehillah_businesses_replace" onclick = "[CourtPosition.OpenReplaceWindow]" }}
  button_standard = {{ position = {{ 178 0 }} size = {{ 166 34 }} enabled = "[{OWNER}.IsLocalPlayer]" text = "kehillah_businesses_dismiss" onclick = "[CourtPosition.OpenRevokeConfirmation]" }}
 }}
 text_multi = {{ max_width = 346 autoresize = yes visible = "[Not({working})]" text = "kehillah_wp_picker_hint" using = Font_Size_Small }}
 text_multi = {{ max_width = 346 autoresize = yes text = "kehillah_wp_role_details" tooltip = "kehillah_employment_{k}_tt" using = Font_Size_Small }}
}}
'''


def build(roles):
    groups = group_roles(roles)
    values = ''
    guis = ''
    custom = ''
    loc = {
        'kehillah_wp_title': 'Community · [DomicileWindow.GetCharacter.GetPrimaryTitle.GetNameNoTier]',
        'kehillah_wp_summary': sv('kehillah_employment_employed_value')+' working · '+sv('kehillah_wp_without_work_value')+' without work · '+sv('kehillah_wp_vacancies_value')+' vacant jobs',
        'kehillah_wp_summary_tt': 'Able adult residents with and without a community job. The native appointment picker checks qualifications and existing commitments. Adults unable to work are dependents; children are excluded.',
        'kehillah_wp_residents': 'Residents', 'kehillah_wp_develop': 'Develop Quarter',
        'kehillah_wp_back': 'Workplaces', 'kehillah_wp_vacant': 'Vacant · select to appoint',
        'kehillah_wp_appoint': 'Appoint resident',
        'kehillah_wp_wage': 'Wage: 0.04 [gold_i]/month · paid quarterly',
        'kehillah_wp_picker_hint': 'Choose a resident in the appointment window. A job needs its premises and an eligible worker.',
        'kehillah_wp_role_details': 'Aptitude, supplies & full effects',
        'kehillah_wp_choose': 'Choose a job',
        'kehillah_wp_choose_desc': 'Select a job on the left to inspect its work, resident and experience, or appoint someone to a vacancy.',
        'kehillah_wp_finances': "Expected retained: [DomicileWindow.GetCharacter.MakeScope.ScriptValue('kehillah_employment_retained_value')|2] [gold_i]/month · Details",
        'kehillah_wp_finance_note': 'Job income and communal support only. Other realm income and construction are separate.',
        'kehillah_wp_finance_title': 'Income & communal support',
        'kehillah_wp_money_income': "Job income: [DomicileWindow.GetCharacter.MakeScope.ScriptValue('kehillah_employment_gold_value')|2] [gold_i]/month",
        'kehillah_wp_money_wages': "Wages: [DomicileWindow.GetCharacter.MakeScope.ScriptValue('kehillah_employment_wages_value')|2] [gold_i]/month",
        'kehillah_wp_money_upkeep': "Communal upkeep: [DomicileWindow.GetCharacter.MakeScope.ScriptValue('kehillah_employment_upkeep_value')|2] [gold_i]/month",
        'kehillah_wp_money_giving': "Relief & giving: [DomicileWindow.GetCharacter.MakeScope.ScriptValue('kehillah_employment_giving_value')|2] [gold_i]/month",
        'kehillah_wp_money_retained': "Expected retained: [DomicileWindow.GetCharacter.MakeScope.ScriptValue('kehillah_employment_retained_value')|2] [gold_i]/month",
        'kehillah_wp_money_last': "Last quarter — wages [DomicileWindow.GetCharacter.MakeScope.ScriptValue('kehillah_employment_last_pay_value')|2]/[DomicileWindow.GetCharacter.MakeScope.ScriptValue('kehillah_employment_last_due_value')|2] [gold_i]\nGiving [DomicileWindow.GetCharacter.MakeScope.ScriptValue('kehillah_employment_last_giving_value')|2]/[DomicileWindow.GetCharacter.MakeScope.ScriptValue('kehillah_employment_last_giving_due_value')|2] [gold_i]",
        'kehillah_wp_money_note': 'Monthly estimates; support paid quarterly.\nOther income and construction are separate.',
        'kehillah_wp_guidance_vacant': 'Fill existing vacancies before expanding. Select a job to see its useful work and appoint a resident.',
        'kehillah_wp_guidance_full': 'Current jobs are staffed. Open Develop Quarter to see the premises that can create more work.',
        'kehillah_wp_people_intro': 'Residents and their current work. Qualifications and commitments are checked when making an appointment.',
        'kehillah_wp_develop_intro': 'Possible jobs, grouped by workplace. Check space, charter, regional access and cost in the Quarter before constructing.',
        'kehillah_wp_quarter': 'View Quarter',
        'kehillah_wp_commitment': 'Between appointments · previous commitment still applies',
        'kehillah_wp_jobs_link': 'View workplaces',
        'kehillah_wp_plan_note': 'This lists potential jobs, not a promise that every building fits or is constructible here.',
    }
    for key, members in groups.items():
        for term in ['built', 'staffed']:
            values += block(f'kehillah_wp_{key}_{term}_value', 'value = 0\n'+'\n'.join('if = { limit = { kehillah_employment_'+r['id']+'_'+term+'_trigger = yes } add = 1 }' for r in members))
        values += block(f'kehillah_wp_{key}_vacancies_value', f'value = kehillah_wp_{key}_built_value subtract = kehillah_wp_{key}_staffed_value min = 0')
        for state, condition in [('vacant',f'kehillah_wp_{key}_vacancies_value > 0'), ('staffed',f'kehillah_wp_{key}_built_value > 0 kehillah_wp_{key}_vacancies_value = 0')]:
            guis += block('kehillah_wp_'+key+'_'+state, 'scope = character\nis_shown = { '+condition+' }')
        loc['kehillah_wp_'+key+'_heading'] = GROUPS[key][0]+' · '+sv(f'kehillah_wp_{key}_staffed_value')+'/'+sv(f'kehillah_wp_{key}_built_value')+' staffed'
        loc['kehillah_wp_group_'+key+'_plan'] = GROUPS[key][0]+' · potential jobs'
    for term in ['built','staffed','vacancies']:
        values += block('kehillah_wp_'+term+'_value', 'value = 0\n'+'\n'.join('add = kehillah_wp_'+k+'_'+term+'_value' for k in groups))
    values += block('kehillah_wp_without_work_value','value = kehillah_employment_workers_value subtract = kehillah_employment_employed_value min = 0')
    custom += block('KehillahWorkplaceGuidance', 'type = character\ntext = { trigger = { kehillah_wp_vacancies_value > 0 } localization_key = kehillah_wp_guidance_vacant }\ntext = { trigger = { always = yes } localization_key = kehillah_wp_guidance_full fallback = yes }')
    rolekeys = ''
    for r in roles:
        k = r['id']
        rolekeys += f'text = {{ trigger = {{ has_court_position = {r["position"]} }} localization_key = kehillah_wp_key_{k} }}\n'
        loc['kehillah_wp_key_'+k] = k
        loc['kehillah_wp_'+k+'_premises'] = r['premises']
        loc['kehillah_wp_'+k+'_return'] = role_return(r)
        # An unbuilt tier has zero runtime output. Plans name the future product
        # without pretending that this zero is its construction forecast.
        future_return = re.sub(r' \+\[.*', ' production', role_return(r))
        loc['kehillah_wp_'+k+'_plan'] = r['premises']+'\nOpens: '+r['worker_label']+' · '+future_return
        loc['kehillah_wp_'+k+'_experience'] = "Experience: [Character.MakeScope.ScriptValue('kehillah_employment_"+k+"_experience_value')|0]/100"
        base = r.get('income_potential') or str(r['gold'])
        values += block('kehillah_wp_'+k+'_base_income_value','value = '+base)
        loc['kehillah_wp_'+k+'_base_income'] = "Base income: [DomicileWindow.GetCharacter.MakeScope.ScriptValue('kehillah_wp_"+k+"_base_income_value')|2] [gold_i]/month before aptitude and supplies"
        loc['kehillah_wp_'+k+'_actual_income'] = "Communal income: [DomicileWindow.GetCharacter.MakeScope.ScriptValue('kehillah_employment_"+k+"_gold_value')|2] [gold_i]/month"
        grades = 'type = character\n'
        for grade, minimum in [('master',80),('experienced',32)]:
            grades += f'text = {{ trigger = {{ kehillah_employment_{k}_experience_value >= {minimum} }} localization_key = kehillah_employment_{k}_{grade} }}\n'
        grades += f'text = {{ trigger = {{ always = yes }} localization_key = kehillah_employment_{k}_novice fallback = yes }}'
        custom += block('KehillahWorkplace'+k.title()+'Grade',grades)
    loc['kehillah_wp_key_none']='none'
    custom += block('KehillahWorkplaceRoleKey','type = character\n'+rolekeys+'text = { trigger = { always = yes } localization_key = kehillah_wp_key_none fallback = yes }')
    occupation = ''.join(f'text = {{ trigger = {{ has_court_position = {r["position"]} }} localization_key = {r["position"]} }}\n' for r in roles)
    custom += block('KehillahWorkplaceOccupation', 'type = character\n'+occupation+'text = { trigger = { always = yes } localization_key = kehillah_employment_available_state fallback = yes }')
    loc['kehillah_wp_person_employed'] = "[Character.Custom('KehillahWorkplaceOccupation')]"
    custom += block('KehillahWorkplacePersonState', '''type = character
text = { trigger = { kehillah_employment_has_job_trigger = yes } localization_key = kehillah_wp_person_employed }
text = { trigger = { NOT = { kehillah_business_worker_trigger = yes } } localization_key = kehillah_employment_dependent_state }
text = { trigger = { has_variable = kehillah_post_assignment_cooldown } localization_key = kehillah_wp_commitment }
text = { trigger = { has_variable = kehillah_employment_arrival_grace } localization_key = kehillah_employment_grace_state }
text = { trigger = { always = yes } localization_key = kehillah_employment_available_state fallback = yes }''')

    grouped = ''
    # Two passes put groups with vacancies before fully staffed workplaces.
    for state in ['vacant','staffed']:
        for key, members in groups.items():
            grouped += f'''vbox = {{ spacing = 5 ignoreinvisible = yes visible = "[{shown('kehillah_wp_'+key+'_'+state)}]"
 button_standard = {{ size = {{ 626 32 }} text = "kehillah_wp_{key}_heading" down = "[Not(GetVariableSystem.Exists('kehillah_wp_fold_{key}'))]" onclick = "[GetVariableSystem.Toggle('kehillah_wp_fold_{key}')]" }}
 vbox = {{ spacing = 4 ignoreinvisible = yes visible = "[Not(GetVariableSystem.Exists('kehillah_wp_fold_{key}'))]"
'''
            for occupied in [False, True]:
                grouped += ''.join(row(r,key,occupied) for r in members)
            grouped += '}\n}\n'
    plans = ''
    for key, members in groups.items():
        plans += f'''vbox = {{ spacing = 5 ignoreinvisible = yes
button_standard = {{ size = {{ 1024 34 }} text = "kehillah_wp_group_{key}_plan" onclick = "[GetVariableSystem.Toggle('kehillah_wp_plan_{key}')]" }}
vbox = {{ spacing = 8 ignoreinvisible = yes visible = "[GetVariableSystem.Exists('kehillah_wp_plan_{key}')]"
'''
        for r in members:
            plans += f'''text_multi = {{ visible = "[{shown('kehillah_employment_'+r['id']+'_unbuilt')}]" max_width = 994 autoresize = yes text = "kehillah_wp_{r['id']}_plan" using = Font_Size_Medium }}\n'''
        plans += '}\n}\n'
    source = (ROOT/'scripts/templates/kehillah_workplace_gui.txt').read_text(encoding='utf-8')
    source = source.replace('__GROUPS__',grouped).replace('__INSPECTORS__',''.join(inspector(r) for r in roles)).replace('__PLANS__',plans)
    return dict(gui='types KehillahEmployment {\n'+source+'\n}\n',values=values,guis=guis,custom=custom,loc=loc)


def patch_window():
    """A separate, wide overlay; retain the old window for legacy saves."""
    p = ROOT/'gui/window_domicile.gui'
    text = p.read_text(encoding='utf-8-sig')
    if 'name = "kehillah_workplace_window"' in text:
        start = text.index('name = "kehillah_workplace_window"')
        end = text.index('kehillah_workplace_finance =',start)
        chunk = text[start:end]
        revised = chunk.replace('   using = Window_Margins\n   spacing = 8',
                                '   using = Window_Margins\n   layoutpolicy_horizontal = expanding\n   layoutpolicy_vertical = expanding\n   spacing = 8')
        if revised != chunk:
            p.write_text(text[:start]+revised+text[end:],encoding='utf-8-sig',newline='\n')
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
    window = '''
 widget = {
  name = "kehillah_workplace_window"
  visible = "[And(GetVariableSystem.Exists('kehillah_households_panel_open'),GetScriptedGui('kehillah_employment_visible').IsShown(GuiScope.SetRoot(DomicileWindow.GetCharacter.MakeScope).End))]"
  parentanchor = center
  size = { 1120 690 }
  using = Window_Background
  datacontext = "[DomicileWindow.GetCharacter]"
  datacontext = "[DomicileWindow.GetCharacter.GetPrimaryTitle]"
  vbox = {
   using = Window_Margins
   layoutpolicy_horizontal = expanding
   layoutpolicy_vertical = expanding
   spacing = 8
   header_pattern = {
    layoutpolicy_horizontal = expanding
    blockoverride "header_text" { text = "kehillah_wp_title" max_width = 920 }
    blockoverride "button_close" {
     onclick = "[GetVariableSystem.Clear('kehillah_households_panel_open')]"
     onclick = "[GetVariableSystem.Clear('kehillah_wp_ledger')]"
    }
   }
   kehillah_employment_body = { }
  }
  kehillah_workplace_finance = { parentanchor = bottom|right position = { -24 -60 } }
 }
'''
    needle = '\n\tbutton_standard = {\n\t\t# 2026-11-29: hidden while a side panel'
    assert needle in text
    text = text.replace(needle,window+needle,1)
    p.write_text(text,encoding='utf-8-sig',newline='\n')
