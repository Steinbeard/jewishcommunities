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
    'yeshiva': ('Yeshiva', 'kehillah_beit_midrash_03'),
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


YESHIVA_ROLES = ['rosh_yeshiva', 'students_proctor', 'responsa_clerk']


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
        if role['id'] in YESHIVA_ROLES:
            group = 'yeshiva'  # 2026-12-02: the head, the proctor and responsa sit with the students.
        elif role['id'] in ['sofer', 'copyists']:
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
ICONS = {'market': 'kosher_market', 'craft': 'craft_row', 'study': 'beit_midrash', 'yeshiva': 'beit_midrash',
         'care': 'hekdesh', 'synagogue': 'synagogue', 'kahal': 'kahal_house',
         'bankers': 'bankers_row', 'funduq': 'funduq', 'wall': 'wall_and_gates'}
# 2026-12-01: the dyer finishes cloth; the new trades add their own goods.
from kehillah_trades import output_labels
GOODS = {'dyers': 'Dyed cloth', 'silk_weavers': 'Silk', 'goldsmiths': 'Jewelry',
         'tanners': 'Leather', 'glassmakers': 'Glass', 'clothiers': 'Cloth',
         'apothecaries': 'Medicaments', 'winery': 'Wine', 'copyists': 'Books', **output_labels()}


def earns(role):
    """Matches kehillah_employment.earns: a trade pays communal taxes."""
    return bool(role.get('income_potential') or (role['family'] in ('commerce', 'craft') and role['gold'] > 0
                                                 and role['id'] not in ('bankers', 'factor')))


# Ledger entries read left to right, top to bottom.
LEDGER_ENTRIES = {
    'taxes': ('Taxes', 'kehillah_employment_gold_value', '|+=2'),
    'wages': ('Salaries', 'kehillah_employment_wages_value', '|2'),
    'upkeep': ('Basic needs', 'kehillah_employment_upkeep_value', '|2'),
    'relief': ('Relief', 'kehillah_employment_giving_value', '|2'),
}
# Match the order and accent colors of the realm's community pillar cards.
PILLAR_CARDS = [
    ('affluence', '0.537 0.710 0.584', 'texture = "gfx/interface/icons/prosperity_level_icons.dds" framesize = { 64 64 } frame = 3'),
    ('stability', '0.576 0.667 0.757', 'texture = "gfx/interface/icons/legitimacy_level_icon.dds" framesize = { 70 70 } frame = 3'),
    ('greatness', '0.843 0.741 0.525', 'texture = "gfx/interface/icons/icon_skill_learning.dds"'),
]
COLOURS = {'affluence': 'color_green', 'greatness': 'color_yellow', 'stability': 'color_light_blue'}


ROW_ICONS = {
    'affluence': 'texture = "gfx/interface/icons/prosperity_level_icons.dds" framesize = { 64 64 } frame = 3',
    'greatness': 'texture = "gfx/interface/icons/icon_skill_learning.dds"',
    'stability': 'texture = "gfx/interface/icons/legitimacy_level_icon.dds" framesize = { 70 70 } frame = 3',
}
# Effectiveness bands (kehillah_employment_<job>_quality_value): a terrible
# worker earns half the base, an excellent one a quarter more.
LOW_BAND, HIGH_BAND = 0.5, 1.25


def moves(role):
    return [term for term, _ in PILLARS if role[term] or (term == 'affluence' and earns(role))]


def contribution(role):
    """A staffed post's communal tax (2026-12-02: pillars are icons beside it)."""
    k = role['id']
    if earns(role):
        return f"+[{OWNER}.MakeScope.ScriptValue('kehillah_employment_{k}_gold_value')|2] [gold_i]"
    return ''


def vacancy(role):
    """An empty post's tax as a range, because it depends on who takes it
    (Daniel, 2026-12-02): a terrible worker at the low end, an excellent one at the top."""
    k = role['id']
    if earns(role):
        return (f"+[{OWNER}.MakeScope.ScriptValue('kehillah_wp_{k}_tax_low_value')|2]–"
                f"[{OWNER}.MakeScope.ScriptValue('kehillah_wp_{k}_tax_high_value')|2] [gold_i]")
    return ''


def pillar_icons(role, working):
    """One icon per pillar the post moves. Filled: icon, coloured number and the
    job's native breakdown. Empty: the icon alone, its tooltip naming the pillar."""
    k = role['id']
    out = ''
    for term in moves(role):
        value = f'kehillah_employment_{k}_{term}_value'
        out += (f'  widget = {{ size = {{ 46 20 }} visible = "[{working}]"\n'
                f'   tooltipwidget = {{ widget_value_breakdown_tooltip = {{ datacontext = "[GuiScope.SetRoot({OWNER}.MakeScope).GetScriptValueBreakdown(\'{value}\')]" }} }}\n'
                f'   icon = {{ position = {{ 0 1 }} size = {{ 18 18 }} {ROW_ICONS[term]} }}\n'
                f'   text_single = {{ position = {{ 20 0 }} size = {{ 26 20 }} autoresize = no align = left|nobaseline text = "kehillah_wp_{k}_{term}_now" using = Font_Size_Small }}\n'
                f'  }}\n'
                f'  widget = {{ size = {{ 22 20 }} visible = "[Not({working})]" tooltip = "kehillah_wp_adds_{term}"\n'
                f'   icon = {{ position = {{ 0 1 }} size = {{ 18 18 }} {ROW_ICONS[term]} }}\n'
                f'  }}\n')
    return out


def header_icons(key, members):
    """A building header's pillar totals, each an icon and a coloured number."""
    out = ''
    for term, _ in PILLARS:
        if any(term in moves(r) for r in members):
            out += (f'   widget = {{ size = {{ 46 20 }} tooltip = "kehillah_wp_{key}_{term}_tt"\n'
                    f'    icon = {{ position = {{ 0 1 }} size = {{ 18 18 }} {ROW_ICONS[term]} }}\n'
                    f'    text_single = {{ position = {{ 20 0 }} size = {{ 26 20 }} autoresize = no align = left|nobaseline text = "kehillah_wp_{key}_{term}_total" using = Font_Size_Small }}\n'
                    f'   }}\n')
    return out


LEADER_HEADS = "GetScriptedGui('kehillah_wp_leader_heads_yeshiva').IsShown(GuiScope.SetRoot(" + OWNER + ".MakeScope).End)"


def vacant_visible(role, working):
    if role['id'] == 'rosh_yeshiva':
        return f'And(Not({working}), Not({LEADER_HEADS}))'
    return f'Not({working})'


def leader_heads(role, working):
    """A Rav or Karaite leader heads his own yeshiva while the seat is empty
    (kehillah_has_rosh_yeshiva_trigger, V29 section 3.2): show him, not Vacant."""
    if role['id'] != 'rosh_yeshiva':
        return ''
    return f''' widget = {{ position = {{ 254 0 }} size = {{ 140 56 }} visible = "[And(Not({working}), {LEADER_HEADS})]" tooltip = "kehillah_wp_leader_heads_tt"
  datacontext = "[{OWNER}]"
  portrait_head_small = {{ position = {{ 0 3 }} scale = 0.55 }}
  text_single = {{ position = {{ 52 7 }} size = {{ 88 22 }} autoresize = no align = left|nobaseline text = "[Character.GetShortUIName]" using = Font_Size_Small }}
  text_single = {{ position = {{ 52 30 }} size = {{ 88 20 }} autoresize = no align = left|nobaseline text = "kehillah_wp_leader_heads" using = Font_Size_Small }}
 }}
'''


def row(role):
    """One fixed row per job (56 tall). Filling or emptying it never moves the row."""
    k, pos = role['id'], role['position']
    employee = f"{OWNER}.GetCharacterEmployedAs('{pos}')"
    working = f'{employee}.IsValid'
    return f'''widget = {{
 size = {{ 512 56 }} visible = "[{shown('kehillah_employment_'+k+'_visible')}]"
 background = {{ using = Background_Area }}
 widget = {{ position = {{ 0 0 }} size = {{ 250 56 }} tooltip = "kehillah_employment_{k}_tt"
  icon = {{ position = {{ 10 14 }} size = {{ 28 28 }} texture = "gfx/interface/icons/court_position_types/{pos}.dds" }}
  text_single = {{ position = {{ 46 6 }} size = {{ 202 24 }} autoresize = no align = left|nobaseline text = "{pos}" using = Font_Size_Medium }}
  hbox = {{ position = {{ 46 31 }} size = {{ 202 20 }} spacing = 6 ignoreinvisible = yes
   text_single = {{ text = "kehillah_wp_{k}_now" using = Font_Size_Small align = nobaseline visible = "[{working}]" }}
   text_single = {{ text = "kehillah_wp_{k}_open" using = Font_Size_Small align = nobaseline visible = "[Not({working})]" }}
{pillar_icons(role, working)}   expand = {{}}
  }}
 }}
 widget = {{ position = {{ 254 0 }} size = {{ 184 56 }} visible = "[{working}]"
  datacontext = "[{employee}]"
  datacontext = "[{employee}.GetHeldCourtPositionByType(GetCourtPositionType('{pos}').Self)]"
  portrait_head_small = {{ position = {{ 0 3 }} scale = 0.55 }}
  text_single = {{ position = {{ 52 7 }} size = {{ 130 22 }} autoresize = no align = left|nobaseline text = "[Character.GetShortUIName]" using = Font_Size_Small }}
  # 2026-12-02 (Daniel): vanilla's coloured aptitude level, as the Court window
  # shows it, with vanilla's aptitude breakdown; then the stage in this trade.
  text_single = {{ position = {{ 52 30 }} size = {{ 130 20 }} autoresize = no align = left|nobaseline text = "kehillah_wp_{k}_holder" using = Font_Size_Small
   tooltipwidget = {{ court_position_aptitude_breakdown_tooltip = {{ datacontext = "[CourtPosition.GetAptitudeTooltip]"
    blockoverride "header_text" {{ text = "COURT_POSITION_aptitude_description_position" }}
    blockoverride "modifier_list" {{ text = "[CourtPosition.GetEmployerBonuses]" }}
   }} }}
  }}
 }}
{leader_heads(role, working)} text_single = {{ position = {{ 262 17 }} size = {{ 120 22 }} autoresize = no align = left|nobaseline text = "kehillah_wp_vacant" using = Font_Size_Small visible = "[{vacant_visible(role, working)}]" }}
 button_standard = {{ position = {{ 396 13 }} size = {{ 108 30 }} visible = "[Not({working})]" enabled = "[{OWNER}.IsLocalPlayer]" text = "kehillah_wp_appoint"
  onclick = "[GetCourtPositionType('{pos}').OpenAppointWindow({OWNER}.Self)]"
 }}
 # A bounded widget owns the native CourtPosition context for both controls;
 # a zero-sized container made the occupied actions disappear (1 Dec).
 widget = {{ position = {{ 440 0 }} size = {{ 66 56 }} visible = "[{working}]"
  datacontext = "[{employee}]"
  datacontext = "[{employee}.GetHeldCourtPositionByType(GetCourtPositionType('{pos}').Self)]"
  button_round = {{ position = {{ 0 13 }} size = {{ 30 30 }} enabled = "[{OWNER}.IsLocalPlayer]" onclick = "[CourtPosition.OpenReplaceWindow]" tooltip = "COURT_POSITION_REPLACE"
   button_change = {{ alwaystransparent = yes size = {{ 24 24 }} parentanchor = center }}
  }}
  button_round = {{ position = {{ 34 13 }} size = {{ 30 30 }} enabled = "[{OWNER}.IsLocalPlayer]" onclick = "[CourtPosition.OpenRevokeConfirmation]" tooltip = "COURT_POSITION_REVOKE"
   button_cancel = {{ alwaystransparent = yes size = {{ 24 24 }} parentanchor = center }}
  }}
 }}
}}
'''


# 2026-12-02 (Daniel): the yeshiva's students under its posts. No cap on the
# roll (V29 section 10.1), so no empty seats; a line says when none are enrolled.
STUDENTS = '''text_single = { size = { 512 26 } autoresize = no align = left|nobaseline text = "kehillah_wp_students_heading" using = Font_Size_Small default_format = "#high" margin_left = 12 }
vbox = { spacing = 2
 datamodel = "[Title.MakeScope.GetList('kehillah_yeshiva_students')]"
 item = { widget = {
  datacontext = "[Scope.Char]"
  size = { 512 44 } background = { using = Background_Area }
  portrait_head_small = { position = { 6 0 } scale = 0.45 }
  text_single = { position = { 52 4 } size = { 300 20 } autoresize = no align = left|nobaseline text = "[Character.GetShortUIName]" using = Font_Size_Small }
  text_single = { position = { 52 22 } size = { 450 18 } autoresize = no align = left|nobaseline text = "[Character.Custom('KehillahWorkplaceStudentState')]" using = Font_Size_Small }
 } }
}
widget = { visible = "[IsDataModelEmpty(Title.MakeScope.GetList('kehillah_yeshiva_students'))]" size = { 512 30 } background = { using = Background_Area }
 text_single = { position = { 12 4 } size = { 488 22 } autoresize = no align = left|nobaseline text = "kehillah_wp_yeshiva_empty" using = Font_Size_Small default_format = "#weak" }
}
'''


def section(key, members):
    """One-line building header (34 tall): fold arrow, glyph, name and staffing,
    then its taxes and coloured pillar totals on the right."""
    fold = f"GetVariableSystem.Exists('kehillah_wp_fold_{key}')"
    rows = ''.join(row(r) for r in members)
    if key == 'yeshiva':
        rows += STUDENTS
    return f'''vbox = {{ spacing = 2 ignoreinvisible = yes visible = "[{shown('kehillah_wp_'+key+'_any')}]"
 button = {{ size = {{ 512 34 }} onclick = "[GetVariableSystem.Toggle('kehillah_wp_fold_{key}')]" tooltip = "kehillah_wp_{key}_tt"
  background = {{ using = Background_Area_Dark }}
  button_list_expand = {{ alwaystransparent = yes position = {{ 6 6 }} size = {{ 22 22 }} checked = "[Not({fold})]" }}
  icon = {{ alwaystransparent = yes position = {{ 32 3 }} size = {{ 28 28 }} texture = "gfx/interface/icons/kehillah_workplaces/kehillah_wp_{ICONS[key]}.dds" }}
  text_single = {{ position = {{ 66 5 }} size = {{ 230 24 }} autoresize = no align = left|nobaseline text = "kehillah_wp_{key}_heading" using = Font_Size_Medium }}
  hbox = {{ position = {{ 296 6 }} size = {{ 208 22 }} spacing = 8 ignoreinvisible = yes
   expand = {{}}
   text_single = {{ text = "kehillah_wp_{key}_money" using = Font_Size_Small align = nobaseline }}
{header_icons(key, members)}  }}
 }}
 vbox = {{ spacing = 2 ignoreinvisible = yes visible = "[Not({fold})]"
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

    def num(key, fmt='0'):
        return f"[{OWNER}.MakeScope.ScriptValue('{key}')|{fmt}]"
    # 2026-12-01 (Daniel's playtest): short, data-led tooltips; coloured numbers.
    loc = {
        'kehillah_wp_title': 'Community Economy',
        'kehillah_wp_stat_working': sv('kehillah_employment_occupied_value'),
        'kehillah_wp_stat_idle': sv('kehillah_wp_without_work_value'),
        'kehillah_wp_stat_vacant': sv('kehillah_wp_vacancies_value'),
        'kehillah_wp_label_working': 'At work or study',
        'kehillah_wp_label_idle': 'Without work',
        'kehillah_wp_label_vacant': 'Vacant posts',
        'kehillah_wp_working_tt': '#T Working or studying#!\nTradespeople: '+num('kehillah_wp_trades_staffed_value')+', keeping their earnings and paying communal taxes\nCommunal officials: '+num('kehillah_employment_salaried_value')+', on a communal salary'
            +'\n\nAlso occupied, without a post:\nYeshiva students: '+num('kehillah_employment_students_value')+'\nTraders on routes: '+num('kehillah_employment_traders_value'),
        'kehillah_wp_idle_tt': '#T Without work#!\nAble adults with no post, study or route: '+num('kehillah_wp_without_work_value')+'\nRelief: #N '+money('kehillah_employment_relief_value')+'#! a month, met first from ma’aser\nHardship: #N −'+num('kehillah_employment_hardship_value')+'#! Affluence\n\n#I Click to see who they are#!',
        'kehillah_wp_vacancies_tt': '#T Vacancies#!\nUnfilled posts: '+num('kehillah_wp_vacancies_value')+' of '+num('kehillah_wp_built_value'),
        'kehillah_wp_net': f"[{OWNER}.MakeScope.ScriptValue('kehillah_employment_retained_value')|+=2] [gold_i]",
        'kehillah_wp_balance_label': 'Net gold per month',
        'kehillah_wp_net_tt': ('#T The community’s funds, each month#!'
                               '\nCommunal taxes from trades: #P +'+money('kehillah_employment_gold_value')+'#!'
                               '\nSalaries of communal officials: #N −'+money('kehillah_employment_wages_value')+'#!'
                               '\nBasic needs, '+num('kehillah_employment_adults_value')+' adults: #N −'+money('kehillah_employment_upkeep_value')+'#!'
                               '\nRelief that ma’aser doesn’t cover: #N −'+money('kehillah_employment_giving_value')+'#!'
                               '\n\n#T Ma’aser#! is not the community’s money. Trading households give a tenth of their earnings ('+money('kehillah_employment_maaser_value')+') straight to the poor. It pays relief for those without work ('+money('kehillah_employment_relief_value')+') before the community has to.'
                               '\n#weak Settled each quarter.#!'),
        'kehillah_wp_seg_taxes_tt': '#T Communal taxes#!\nEach trade pays the community a share of what it earns: #P +'+money('kehillah_employment_gold_value')+'#! a month.',
        'kehillah_wp_seg_wages_tt': '#T Salaries#!\nCommunal officials ('+num('kehillah_employment_salaried_value')+') are paid from the community’s funds: #N −'+money('kehillah_employment_wages_value')+'#! a month. Tradespeople live on their own earnings.',
        'kehillah_wp_seg_upkeep_tt': '#T Basic needs#!\nEvery adult resident ('+num('kehillah_employment_adults_value')+') costs the community a little each month: #N −'+money('kehillah_employment_upkeep_value')+'#!.',
        'kehillah_wp_seg_relief_tt': '#T Relief#!\nRelief for those without work is '+money('kehillah_employment_relief_value')+' a month. Ma’aser pays the first '+money('kehillah_employment_maaser_value')+'; the community pays the rest: #N −'+money('kehillah_employment_giving_value')+'#!.',
        'kehillah_wp_card_affluence': 'Affluence',
        'kehillah_wp_card_greatness': 'Greatness',
        'kehillah_wp_card_stability': 'Stability',
        'kehillah_wp_work_contributions': 'Contributions from work',
        'kehillah_wp_pillar_affluence': '#color_green +'+sv('kehillah_employment_affluence_value')+'#!',
        'kehillah_wp_pillar_greatness': '#color_yellow +'+sv('kehillah_employment_greatness_value')+'#!',
        'kehillah_wp_pillar_stability': '#color_light_blue +'+sv('kehillah_employment_stability_value')+'#!',
        'kehillah_wp_auto': 'Let residents fill vacant posts',
        'kehillah_wp_auto_tt': 'Each quarter, residents without work take the open post that suits them best. Posts you fill by hand are left alone.',
        'kehillah_wp_vacant': 'Vacant',
        'kehillah_wp_appoint': 'Appoint',
        'kehillah_wp_commitment': 'Between appointments',
        'kehillah_wp_bd_household': 'Household earnings after taxes and ma’aser',
        'kehillah_wp_bd_premises': 'Better premises',
        'kehillah_wp_idle_heading': 'Without work · '+sv('kehillah_wp_without_work_value'),
        # 2026-12-01 (Daniel): routes and students in the same view.
        'kehillah_wp_routes_heading': f"Trade routes · [{OWNER}.GetCurrentTradeRouteCount]/[{OWNER}.GetMaxTradeRouteCount]",
        'kehillah_wp_routes_tt': '#T Trade routes#!\nRoutes the community runs, and who travels them. A trader on a route is occupied and draws no relief.',
        'kehillah_wp_routes_open': 'Trade window',
        'kehillah_wp_route_free': 'An open route',
        'kehillah_wp_route_found': 'Found one',
        'kehillah_wp_route_free_tt': 'The community could run one more route. Open the Trade window to found it.',
        'kehillah_wp_route_trader': "[SelectLocalization(TradeRoute.GetTrader.IsValid, 'kehillah_wp_route_has_trader', 'kehillah_wp_route_no_trader')]",
        'kehillah_wp_route_has_trader': 'Trader: [TradeRoute.GetTrader.GetShortUIName]',
        'kehillah_wp_route_no_trader': '#weak No trader#!',
        'kehillah_wp_students_heading': 'Students · '+sv('kehillah_yeshiva_student_count_value'),
        'kehillah_wp_leader_heads': 'Leads it himself',
        'kehillah_wp_leader_heads_tt': 'With the seat empty, the community’s ordained leader heads the yeshiva himself. Appoint a Rosh Yeshiva to free him.',
        'kehillah_wp_idle_window': 'Without work',
        'kehillah_wp_idle_none': 'Everyone able to work has a post, a place at the yeshiva or a route.',
        'kehillah_wp_yeshiva_empty': 'No students enrolled.',
        'kehillah_wp_person_student': 'Yeshiva student',
        'kehillah_wp_person_trader': 'Trader on a route',
        'kehillah_wp_student_here': 'Studying here',
        'kehillah_wp_student_away': '#weak Away from the yeshiva#!',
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
            values += block(f'kehillah_wp_{key}_{term}_value', 'value = 0\n'+'\n'.join(
                ('if = { limit = { OR = { kehillah_employment_rosh_yeshiva_staffed_trigger = yes kehillah_has_rosh_yeshiva_trigger = yes } } add = 1 }'
                 if term == 'staffed' and r['id'] == 'rosh_yeshiva' else
                 'if = { limit = { kehillah_employment_'+r['id']+'_'+term+'_trigger = yes } add = 1 }') for r in members))
        values += block(f'kehillah_wp_{key}_vacancies_value', f'value = kehillah_wp_{key}_built_value subtract = kehillah_wp_{key}_staffed_value min = 0')
        guis += block('kehillah_wp_'+key+'_any', 'scope = character\nis_shown = { kehillah_wp_'+key+'_built_value > 0 }')
        for term in ['gold'] + [t for t, _ in PILLARS]:
            values += block(f'kehillah_wp_{key}_{term}_value', 'value = 0\n'+'\n'.join(f"add = kehillah_employment_{r['id']}_{term}_value" for r in members))
        loc['kehillah_wp_'+key+'_heading'] = GROUPS[key][0]+' · '+sv(f'kehillah_wp_{key}_staffed_value')+'/'+sv(f'kehillah_wp_{key}_built_value')
        moves = [term for term, _ in PILLARS if any(r[term] or (term == 'affluence' and earns(r)) for r in members)]
        coloured = ' '.join(f"#{COLOURS[term]} +"+sv(f'kehillah_wp_{key}_{term}_value')+'#!' for term in moves)
        taxed = any(earns(r) for r in members)
        loc['kehillah_wp_'+key+'_money'] = ('+'+money(f'kehillah_wp_{key}_gold_value')) if taxed else ''
        for term, name in PILLARS:
            loc[f'kehillah_wp_{key}_{term}_total'] = f"#{COLOURS[term]} +"+sv(f'kehillah_wp_{key}_{term}_value')+'#!'
            loc[f'kehillah_wp_{key}_{term}_tt'] = f'{name} from {GROUPS[key][0]}: #P +'+sv(f'kehillah_wp_{key}_{term}_value')+'#!'
        loc['kehillah_wp_'+key+'_tt'] = ('#T '+GROUPS[key][0]+'#!\n'+sv(f'kehillah_wp_{key}_staffed_value')+' of '+sv(f'kehillah_wp_{key}_built_value')+' posts filled'
            + (('\nCommunal taxes: #P +'+money(f'kehillah_wp_{key}_gold_value')+'#!/month') if taxed else '')
            + ''.join(f'\n{name}: #P +'+sv(f'kehillah_wp_{key}_{term}_value')+'#!' for term, name in PILLARS if term in moves))
    for term in ['built', 'staffed', 'vacancies']:
        values += block('kehillah_wp_'+term+'_value', 'value = 0\n'+'\n'.join('add = kehillah_wp_'+k+'_'+term+'_value' for k in groups))
    values += block('kehillah_wp_trades_staffed_value', 'value = 0\n' + '\n'.join(f"if = {{ limit = {{ kehillah_employment_{r['id']}_staffed_trigger = yes }} add = 1 }}" for r in roles if earns(r)))
    values += block('kehillah_wp_cost_share_value', 'value = 0\nif = { limit = { kehillah_employment_gold_value > 0 } value = kehillah_employment_wages_value add = kehillah_employment_upkeep_value add = kehillah_employment_giving_value multiply = 100 divide = kehillah_employment_gold_value }\nmin = 0 max = 100')
    guis += block('kehillah_wp_idle_person', 'scope = character\nis_shown = { kehillah_business_worker_trigger = yes NOT = { kehillah_employment_occupied_trigger = yes } }')
    guis += block('kehillah_wp_leader_heads_yeshiva', 'scope = character\nis_shown = { NOT = { employs_court_position = rosh_yeshiva_kehillah_position } kehillah_has_rosh_yeshiva_trigger = yes }')
    custom += block('KehillahWorkplaceStudentState', '''type = character
text = { trigger = { kehillah_yeshiva_student_present_trigger = yes } localization_key = kehillah_wp_student_here }
text = { trigger = { always = yes } localization_key = kehillah_wp_student_away fallback = yes }''')
    values += block('kehillah_wp_staffed_share_value', 'value = 0\nif = { limit = { kehillah_wp_built_value > 0 } value = kehillah_wp_staffed_value multiply = 100 divide = kehillah_wp_built_value }\nmin = 0 max = 100')
    values += block('kehillah_wp_without_work_value', 'value = kehillah_employment_workers_value subtract = kehillah_employment_occupied_value min = 0')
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
        # 2026-12-02: the row shows the holder's aptitude and stage together.
        loc[f'kehillah_wp_{k}_holder'] = "[CourtPosition.GetAptitudeText|V] · [Character.Custom('KehillahWorkplace"+k.title()+"Stage')]"
        for term, _ in PILLARS:
            loc[f'kehillah_wp_{k}_{term}_now'] = f"#{COLOURS[term]} +[{OWNER}.MakeScope.ScriptValue('kehillah_employment_{k}_{term}_value')|0]#!"
        base = 'kehillah_wp_'+k+'_base_income_value'
        values += block('kehillah_wp_'+k+'_tax_low_value', f'value = {base} multiply = {LOW_BAND}')
        values += block('kehillah_wp_'+k+'_tax_high_value', f'value = {base} multiply = {HIGH_BAND}')
        stages = 'type = character\n'
        for grade, minimum in [('master', 80), ('experienced', 32)]:
            stages += f'text = {{ trigger = {{ kehillah_employment_{k}_experience_value >= {minimum} }} localization_key = kehillah_wp_stage_{grade} }}\n'
        stages += 'text = { trigger = { always = yes } localization_key = kehillah_wp_stage_novice fallback = yes }'
        custom += block('KehillahWorkplace'+k.title()+'Stage', stages)
    for grade in ['novice', 'experienced', 'master']:
        loc['kehillah_wp_stage_'+grade] = grade.title()
    for term, name in PILLARS:
        loc['kehillah_wp_adds_'+term] = f'Adds {name} once someone holds the post; how much depends on their aptitude.'
    # The Quarter tab is shared with the legacy household pane; its tooltip follows the rule.
    custom += block('KehillahEconomyTab', '''type = character
text = { trigger = { kehillah_employment_enabled_trigger = yes } localization_key = kehillah_wp_tab_employment }
text = { trigger = { always = yes } localization_key = kehillah_economy_open_tt fallback = yes }''')
    loc['kehillah_wp_tab_tt'] = "[DomicileWindow.GetCharacter.Custom('KehillahEconomyTab')]"
    loc['kehillah_wp_tab_employment'] = '#T Community Economy#!\\n#I Click to view every job by building, who holds it, and what the community earns#!'
    occupation = ''.join(f'text = {{ trigger = {{ has_court_position = {r["position"]} }} localization_key = {r["position"]} }}\n' for r in roles)
    custom += block('KehillahWorkplaceOccupation', 'type = character\n'+occupation+'text = { trigger = { always = yes } localization_key = kehillah_employment_available_state fallback = yes }')
    loc['kehillah_wp_person_employed'] = "[Character.Custom('KehillahWorkplaceOccupation')]"
    custom += block('KehillahWorkplacePersonState', '''type = character
text = { trigger = { kehillah_employment_has_job_trigger = yes } localization_key = kehillah_wp_person_employed }
text = { trigger = { has_variable = kehillah_yeshiva_enrolled } localization_key = kehillah_wp_person_student }
text = { trigger = { exists = assigned_trade_route } localization_key = kehillah_wp_person_trader }
text = { trigger = { NOT = { kehillah_business_worker_trigger = yes } } localization_key = kehillah_employment_dependent_state }
text = { trigger = { has_variable = kehillah_post_assignment_cooldown } localization_key = kehillah_wp_commitment }
text = { trigger = { always = yes } localization_key = kehillah_employment_available_state fallback = yes }''')
    # Buildings keep one fixed order; staffing a job never reorders sections or rows.
    grouped = ''.join(section(key, members) for key, members in groups.items())
    source = (ROOT/'scripts/templates/kehillah_workplace_gui.txt').read_text(encoding='utf-8')
    source = source.replace('__GROUPS__', grouped)
    ledger_rows = ''
    for index, (name, (label, value, fmt)) in enumerate(LEDGER_ENTRIES.items()):
        loc[f'kehillah_wp_ledger_{name}_label'] = label
        amount = f"[{OWNER}.MakeScope.ScriptValue('{value}'){fmt}]"
        loc[f'kehillah_wp_ledger_{name}_amount'] = amount if name == 'taxes' else f'#N -{amount}#!'
        x = 175 + (index % 2) * 167
        y = 6 + (index // 2) * 24
        ledger_rows += f'''   widget = {{ position = {{ {x} {y} }} size = {{ 157 24 }} tooltip = "kehillah_wp_seg_{name}_tt"
    text_single = {{ position = {{ 0 0 }} size = {{ 97 24 }} autoresize = no align = left|nobaseline text = "kehillah_wp_ledger_{name}_label" using = Font_Size_Small alwaystransparent = yes }}
    text_single = {{ position = {{ 97 0 }} size = {{ 60 24 }} autoresize = no align = right|nobaseline text = "kehillah_wp_ledger_{name}_amount" using = Font_Size_Medium alwaystransparent = yes }}
   }}
'''
    cards = ''
    for i, (term, colour, icon) in enumerate(PILLAR_CARDS):
        cards += f'''  widget = {{ position = {{ {i * 173} 121 }} size = {{ 166 32 }} background = {{ using = Background_Area_Dark }}
   tooltipwidget = {{ widget_value_breakdown_tooltip = {{ datacontext = "[GuiScope.SetRoot({OWNER}.MakeScope).GetScriptValueBreakdown('kehillah_employment_{term}_value')]" }} }}
   icon = {{ size = {{ 166 3 }} texture = "gfx/interface/colors/white.dds" color = {{ {colour} 1 }} alwaystransparent = yes }}
   icon = {{ position = {{ 8 5 }} size = {{ 24 24 }} {icon} alwaystransparent = yes }}
   text_single = {{ position = {{ 38 4 }} size = {{ 76 25 }} autoresize = no align = left|nobaseline text = "kehillah_wp_card_{term}" using = Font_Size_Small alwaystransparent = yes }}
   text_single = {{ position = {{ 114 4 }} size = {{ 44 25 }} autoresize = no align = right|nobaseline text = "kehillah_wp_pillar_{term}" using = Font_Size_Medium alwaystransparent = yes }}
  }}
'''
    source = source.replace('__LEDGER_ROWS__', ledger_rows.rstrip('\n')).replace('__PILLARS__', cards.rstrip('\n'))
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
    blockoverride "button_close" { onclick = "[GetVariableSystem.Clear('kehillah_households_panel_open')]" onclick = "[GetVariableSystem.Clear('kehillah_wp_show_idle')]" }
   }
   kehillah_employment_body = { }
  }
  # 2026-12-02 (Daniel): Without work opens its own small window beside the
  # panel, in the vanilla side-window style, listing those people.
  widget = {
   name = "kehillah_workplace_idle_window"
   visible = "[GetVariableSystem.Exists('kehillah_wp_show_idle')]"
   position = { 604 0 }
   size = { 380 540 }
   allow_outside = yes
   using = Window_Background
   state = { name = _show using = Animation_FadeIn_Quick }
   vbox = {
    using = Window_Margins
    layoutpolicy_horizontal = expanding
    layoutpolicy_vertical = expanding
    spacing = 6
    header_pattern = {
     layoutpolicy_horizontal = expanding
     blockoverride "header_text" { text = "kehillah_wp_idle_window" max_width = 260 }
     blockoverride "button_close" { onclick = "[GetVariableSystem.Clear('kehillah_wp_show_idle')]" }
    }
    text_multi = { size = { 340 40 } autoresize = no text = "kehillah_wp_idle_none" using = Font_Size_Small default_format = "#weak"
     visible = "[EqualTo_CFixedPoint(DomicileWindow.GetCharacter.MakeScope.ScriptValue('kehillah_wp_without_work_value'), '(CFixedPoint)0')]"
    }
    scrollbox = {
     layoutpolicy_horizontal = expanding
     layoutpolicy_vertical = expanding
     blockoverride "scrollbox_content" { vbox = { spacing = 2 ignoreinvisible = yes
      datamodel = "[DomicileWindow.GetCharacter.GetPrimaryTitle.MakeScope.GetList('kehillah_employment_people')]"
      item = { widget = {
       datacontext = "[Scope.Char]"
       visible = "[GetScriptedGui('kehillah_wp_idle_person').IsShown(GuiScope.SetRoot(Character.MakeScope).End)]"
       size = { 330 48 } background = { using = Background_Area }
       portrait_head_small = { position = { 4 1 } scale = 0.5 }
       text_single = { position = { 54 5 } size = { 270 20 } autoresize = no align = left|nobaseline text = "[Character.GetShortUIName]" using = Font_Size_Small }
       text_single = { position = { 54 25 } size = { 270 18 } autoresize = no align = left|nobaseline text = "[Character.Custom('KehillahWorkplacePersonState')]" using = Font_Size_Small }
      } }
     } }
    }
   }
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
