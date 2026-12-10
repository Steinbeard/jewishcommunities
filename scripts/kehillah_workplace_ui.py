"""Community workplace manager; native appointments remain authoritative.

Called by kehillah_employment.py. GUI selections/folds live in VariableSystem,
never in save-game economy variables. No treasury, practice or hiring effects.
"""
import re
from functools import reduce
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OWNER = 'DomicileWindow.GetCharacter'
MARKET = 'TradeMarket'
MARKET_SCOPE = 'domicile.domicile_location.barony.trade_market'
ZERO = "'(CFixedPoint)0'"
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
ICONS = {'market': 'kosher_market', 'craft': 'craft_row', 'study': 'beit_midrash', 'yeshiva': 'yeshiva',
         'care': 'hekdesh', 'synagogue': 'synagogue', 'kahal': 'kahal_house',
         'bankers': 'bankers_row', 'funduq': 'funduq', 'wall': 'wall_and_gates'}
# 2026-12-01: the dyer finishes cloth; the new trades add their own goods.
from kehillah_trades import output_labels
GOODS = {'dyers': 'Dyed cloth', 'silk_weavers': 'Silk', 'goldsmiths': 'Jewelry',
         'tanners': 'Leather', 'glassmakers': 'Glass', 'clothiers': 'Cloth',
         'apothecaries': 'Medicaments', 'winery': 'Wine', 'copyists': 'Books', **output_labels()}


def earns(role):
    """The same rule as kehillah_employment.earns (imported late: that module calls this one)."""
    from kehillah_employment import earns as employment_earns
    return employment_earns(role)


LEDGER_ENTRIES = (
    ('taxes', 'Taxes', 'kehillah_employment_gold_value', 'kehillah_wp_seg_taxes_tt'),
    ('expenses', 'Total expenses', 'kehillah_wp_expenses_value', 'kehillah_wp_expenses_tt'),
)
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


# Former passive building revenue is produced by these posts only while staffed.
# Upgrades replace their lower tier; the highest constructed tier sets the amount.
BUILDING_JOB_INCOME = {
    'shammash': [('kehillah_synagogue_01', .20), ('kehillah_synagogue_02', .20), ('kehillah_synagogue_03', .25), ('kehillah_synagogue_04', .25), ('kehillah_synagogue_05', .30)],
    'neeman': [('kehillah_countinghouse_01', .30), ('kehillah_countinghouse_02', .30), ('kehillah_countinghouse_03', .40)],
    'shochet': [('kehillah_slaughterhouse_01', .20), ('kehillah_slaughterhouse_02', .35)],
    'pledge_keeper': [('kehillah_pledge_store_01', .15)],
    'strong_room_keeper': [('kehillah_strong_room_01', .05)],
    'fair_agent': [('kehillah_fair_stalls_01', .30)],
}


def has_income(role):
    return earns(role) or role['id'] in BUILDING_JOB_INCOME


def contribution(role):
    """A staffed post's communal tax (2026-12-02: pillars are icons beside it)."""
    k = role['id']
    if has_income(role):
        return f"+[{OWNER}.MakeScope.ScriptValue('kehillah_employment_{k}_gold_value')|2] [gold_i]"
    return ''


def vacancy(role):
    """An empty post's tax at its lowest, a Terrible holder's (Daniel, 2026-12-02):
    the least it brings in; a better holder pays more."""
    k = role['id']
    if has_income(role):
        return f"+[{OWNER}.MakeScope.ScriptValue('kehillah_wp_{k}_tax_low_value')|2] [gold_i] #weak (min)#!"
    return ''


# Fixed positions on a row's second line and a header's right side: an hbox of
# auto-sized text drifted below the row in the 2026-12-02 playtest.
GOLD_FILLED, GOLD_EMPTY, LINE_X, LINE_Y = 66, 104, 46, 31


def pillar_icons(role, working):
    """One icon per pillar the post moves, at fixed places after the tax. Filled:
    icon, coloured number and the job's native breakdown. Empty: the icon alone,
    its tooltip naming the pillar."""
    k = role['id']
    out = ''
    filled_x = LINE_X + (GOLD_FILLED if has_income(role) else 0)
    empty_x = LINE_X + (GOLD_EMPTY if has_income(role) else 0)
    for term in moves(role):
        value = f'kehillah_employment_{k}_{term}_value'
        out += (f'  widget = {{ position = {{ {filled_x} {LINE_Y} }} size = {{ 50 20 }} visible = "[{working}]"\n'
                f'   tooltipwidget = {{ widget_value_breakdown_tooltip = {{ datacontext = "[GuiScope.SetRoot({OWNER}.MakeScope).GetScriptValueBreakdown(\'{value}\')]"\n'
                f'    blockoverride "header_text" {{ text = "kehillah_wp_{term}_breakdown_heading" }}\n'
                f'   }} }}\n'
                f'   icon = {{ position = {{ 0 1 }} size = {{ 18 18 }} {ROW_ICONS[term]} }}\n'
                f'   text_single = {{ position = {{ 21 0 }} size = {{ 29 20 }} autoresize = no align = left|nobaseline text = "kehillah_wp_{k}_{term}_now" using = Font_Size_Small }}\n'
                f'  }}\n'
                f'  widget = {{ position = {{ {empty_x} {LINE_Y} }} size = {{ 22 20 }} visible = "[Not({working})]" tooltip = "kehillah_wp_adds_{term}"\n'
                f'   icon = {{ position = {{ 0 1 }} size = {{ 18 18 }} {ROW_ICONS[term]} }}\n'
                f'  }}\n')
        filled_x += 52
        empty_x += 24
    return out


def header_icons(key, members):
    """A building header's pillar totals, right-aligned at fixed places; the tax
    sits in the space before them."""
    terms = [term for term, _ in PILLARS if any(term in moves(r) for r in members)]
    out, right = '', 504
    for term in reversed(terms):
        right -= 50
        out += (f'  widget = {{ position = {{ {right} 7 }} size = {{ 50 20 }} tooltip = "kehillah_wp_{key}_{term}_tt"\n'
                f'   icon = {{ position = {{ 0 1 }} size = {{ 18 18 }} {ROW_ICONS[term]} }}\n'
                f'   text_single = {{ position = {{ 21 0 }} size = {{ 29 20 }} autoresize = no align = left|nobaseline text = "kehillah_wp_{key}_{term}_total" using = Font_Size_Small }}\n'
                f'  }}\n')
    out += (f'  text_single = {{ position = {{ {right - 90} 7 }} size = {{ 84 20 }} autoresize = no align = right|nobaseline '
            f'text = "kehillah_wp_{key}_money" using = Font_Size_Small }}\n')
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


def workshop_input_models(role):
    from kehillah_employment import workshop_of
    from kehillah_quarter_mirror import TRACKS, chain_keys, workshop_keys

    shop = workshop_of(role['position'])
    sources = workshop_keys(shop) if shop and shop['inputs'] else []
    if role['id'] == 'market':
        market_track = next(track for track in TRACKS if track['key'] == 'market')
        sources = [key for key, needs in zip(chain_keys(market_track), market_track['needs'])
                   if any(good == 'trade_category_cereals' for good, _ in needs)]
    working = f"{OWNER}.GetCharacterEmployedAs('{role['position']}').IsValid"
    province = OWNER + '.GetDomicile.GetLocation'
    result = []
    for building in sources:
        check = 'kehillah_wp_' + building + '_exists'
        model = f"GetBuildingType('{building}').GetNeedsAtProvince({province})"
        visible = f'And3({working}, {shown(check)}, Not(IsDataModelEmpty({model})))'
        result.append((building, check, model, visible))
    return result


def input_label(key, tooltip, condition, style, width):
    return (f' text_single = {{ size = {{ {width} 19 }} autoresize = no align = left|nobaseline '
            f'text = "{key}" using = Font_Size_Small default_format = "{style}" '
            f'visible = "[{condition}]" tooltip = "{tooltip}" using = tooltip_se }}')


def input_row(role, market_status):
    from kehillah_employment import good_name, role_input_requirements
    inputs = role_input_requirements(role)
    if not inputs:
        return ''
    k = role['id']
    widgets = [' text_single = { size = { 54 19 } autoresize = no align = left|nobaseline text = "kehillah_wp_inputs_label" using = Font_Size_Small default_format = "#weak" }']
    models = workshop_input_models(role)
    fallback = None
    if models:
        shown_native = (visible for _, _, _, visible in models)
        any_native = reduce(lambda first, second: f'Or({first}, {second})', shown_native)
        fallback = f'Not({any_native})'
    market_exists = shown('kehillah_wp_input_market_exists')
    x = 54
    for index, (token, _) in enumerate(inputs):
        key = f'kehillah_wp_{k}_input_{index}'
        # Reserve space for the input's English label, then a short gap.
        width = len(good_name(token)) * 7 + 8
        full, some = market_status[index]
        start = f' visible = "[{fallback}]"' if fallback else ''
        widgets.append(f' widget = {{ position = {{ {x} 0 }} size = {{ {width} 19 }}{start}')
        for condition, style in (
            (f'And({market_exists}, {full})', '#P'),
            (f'And3({market_exists}, Not({full}), {some})', '#color_yellow'),
            (f'And3({market_exists}, Not({full}), Not({some}))', '#N'),
            (f'Not({market_exists})', '#weak'),
        ):
            widgets.append(input_label(key, key + '_tt', condition, style, width))
        widgets.append(' }')
        category = not token.startswith('trade_good_')
        if category and not token.startswith('trade_category_'):
            token = 'trade_category_' + token
        kind = 'TradeGoodCategory' if category else 'TradeGoodType'
        match = f"ObjectsEqual(GUIBuildingNeedItem.Get{kind}.Self, Get{kind}('{token}').Self)"
        match = f"And({'GUIBuildingNeedItem.IsCategoryNeed' if category else 'Not(GUIBuildingNeedItem.IsCategoryNeed)'}, {match})"
        for _, _, model, visible in models:
            widgets.append(f''' hbox = {{ position = {{ {x} 0 }} size = {{ {width} 19 }} ignoreinvisible = yes
  visible = "[{visible}]" datamodel = "[{model}]"
  item = {{ widget = {{ size = {{ {width} 19 }} visible = "[{match}]"
{input_label(key, key + '_delivery_tt', 'GUIBuildingNeedItem.IsCompletelyFilled', '#P', width)}
{input_label(key, key + '_delivery_tt', "And(Not(GUIBuildingNeedItem.IsCompletelyFilled), GreaterThan_CFixedPoint(GUIBuildingNeedItem.GetCurrentlyConsumedAmount, " + ZERO + "))", '#color_yellow', width)}
{input_label(key, key + '_delivery_tt', "And(Not(GUIBuildingNeedItem.IsCompletelyFilled), Not(GreaterThan_CFixedPoint(GUIBuildingNeedItem.GetCurrentlyConsumedAmount, " + ZERO + ")))", '#N', width)}
  }} }}
 }}''')
        x += width + 3
    return ' kehillah_workplace_input_strip = { position = { 46 51 } size = { 458 19 }\n' + '\n'.join(widgets) + '\n }\n'


def input_market_text(role, loc, checks):
    from kehillah_employment import good_name, role_input_requirements

    def market_check(token, suffix, condition):
        key = f'kehillah_wp_{token}_{suffix}'
        checks[key] = block(key, f'scope = character\nis_shown = {{ exists = {MARKET_SCOPE} {MARKET_SCOPE} = {{ {condition} }} }}')
        return shown(key)

    working = f"{OWNER}.GetCharacterEmployedAs('{role['position']}').IsValid"
    checks['kehillah_wp_input_market_exists'] = block('kehillah_wp_input_market_exists',
        f'scope = character\nis_shown = {{ exists = {MARKET_SCOPE} }}')
    states = []
    for index, (token, amount) in enumerate(role_input_requirements(role)):
        key = f"kehillah_wp_{role['id']}_input_{index}"
        label = good_name(token).capitalize()
        category = not token.startswith('trade_good_')
        if category and not token.startswith('trade_category_'):
            token = 'trade_category_' + token
        target = ('trade_good_category:' if category else 'trade_good_type:') + token
        surplus = 'trade_category_surplus' if category else 'trade_good_surplus'
        spare = market_check(token, 'spare', f'{surplus} = {{ target = {target} value > 0 }}')
        enough = (market_check(token, f'spare_{amount}', f'{surplus} = {{ target = {target} value >= {amount} }}')
                  if amount else spare)
        if category:
            good = f"GetTradeGoodCategory('{token}')"
            demand = f'{MARKET}.GetNeedForCategory({good})'
            shortage = f'{MARKET}.GetUnfulfilledNeedForCategory({good})'
        else:
            good = f"GetTradeGoodType('{token}')"
            demand = f'{MARKET}.GetTradeBalanceForGood({good}).GetNeed'
            lacks = market_check(token, 'shortage', f'trade_good_unfulfilled_need = {{ target = {target} value > 0 }}')
            shortage = f'Select_CFixedPoint({lacks}, {MARKET}.GetNetBalanceMagnitudeForGood({good}), {ZERO})'

        active = f'And({working}, GreaterThan_CFixedPoint({demand}, {ZERO}))'
        met = f'Not(GreaterThan_CFixedPoint({shortage}, {ZERO}))'
        partial = f'LessThan_CFixedPoint({shortage}, {demand})'
        full = f'Or(And({active}, {met}), And(Not({active}), {enough}))'
        some = f'Or(And({active}, {partial}), And(Not({active}), {spare}))'
        states.append((full, some))
        loc[key] = label

        covered = f'Subtract_CFixedPoint({demand}, {shortage})'
        forecast = f"Select_CString({enough}, '{key}_spare_full', Select_CString({spare}, '{key}_spare_partial', '{key}_spare_none'))"
        details = f"Select_CString({active}, '{key}_coverage', {forecast})"
        required = f'\nThe workshop needs {amount} units.' if amount else ''
        effect = f"[AddLocalizationIf({working}, 'kehillah_wp_{role['id']}_input_gold_line')]" if earns(role) else ''
        loc[key + '_tt'] = (f"#T {label}#!{required}\n"
                            f"[SelectLocalization({shown('kehillah_wp_input_market_exists')}, {details}, 'kehillah_wp_input_no_market')]{effect}")
        loc[key + '_delivery_tt'] = (f"#T {label}#!\n$BUILDING_NEED_AMOUNT$ supplied in "
                                     f"[{OWNER}.GetDomicile.GetLocation.GetBaronyNameExplicitlyNoTooltip].{effect}")
        loc[key + '_coverage'] = f"[{covered}|1]/[{demand}|1] units of total demand covered in [{MARKET}.GetName]."
        loc[key + '_spare_full'] = (f"[{MARKET}.GetName] has enough spare supply for this post." if amount
                                    else f"[{MARKET}.GetName] has spare supply.")
        loc[key + '_spare_partial'] = (f"[{MARKET}.GetName] has some spare supply, less than the {amount} units this workshop needs."
                                       if amount else loc[key + '_spare_full'])
        loc[key + '_spare_none'] = f"[{MARKET}.GetName] has no spare supply."
        if not category:
            remaining = f"[{MARKET}.GetSurplusForGood({good})|1]"
            for state in ('full', 'partial'):
                loc[f'{key}_spare_{state}'] += f"\n{remaining} units available."
    return states


# 2026-12-10: one shared job row. The 1.3 MB of per-job GUI text this replaced
# (93 pasted rows, each with its job's key baked into every expression) made
# CK3 use ~20 GB while loading the interface and stall boot for minutes; one
# type placed 93 times loads like no panel at all (D: probe boots, 10 Dec).
# Each placement passes only its CourtPositionType; the row derives the job id
# from loc (kehillah_wp_key_<position>) and reads every job-specific text,
# value and flag through a computed name. Job-specific loc is parsed only when
# shown, so moving the logic there costs nothing at load.
POSKEY = 'CourtPositionType.GetKey'
JOB = f"Localize(Concatenate('kehillah_wp_key_', {POSKEY}))"
MARKET_GLOBAL = OWNER + '.GetDomicile.GetLocation.GetTitle.GetTradeMarket'
NATIVE_SLOTS = 2


def job_name(prefix, suffix):
    return f"Concatenate(Concatenate('{prefix}', {JOB}), '{suffix}')"


def job_loc(prefix, suffix):
    return f"Localize({job_name(prefix, suffix)})"


def job_flag(name):
    return f"ObjectsEqual({job_loc('kehillah_wp_', '_f_' + name)}, 'yes')"


def job_shown(name):
    return f"GetScriptedGui({name}).IsShown(GuiScope.SetRoot({OWNER}.MakeScope).End)"


def job_row_type():
    employee = f'{OWNER}.GetCharacterEmployedAs({POSKEY})'
    working = f'{employee}.IsValid'
    held = f'{employee}.GetHeldCourtPositionByType(CourtPositionType.Self)'
    rosh = f"And(ObjectsEqual({JOB}, 'rosh_yeshiva'), {LEADER_HEADS})"
    income = job_flag('income')
    pillars = ''
    for term, _ in PILLARS:
        pillars += (f'   widget = {{ size = {{ 52 20 }} visible = "[And({job_flag(term)}, {working})]"\n'
                    f'    tooltipwidget = {{ widget_value_breakdown_tooltip = {{ datacontext = "[GuiScope.SetRoot({OWNER}.MakeScope).GetScriptValueBreakdown({job_name("kehillah_employment_", "_" + term + "_value")})]"\n'
                    f'     blockoverride "header_text" {{ text = "kehillah_wp_{term}_breakdown_heading" }}\n'
                    f'    }} }}\n'
                    f'    icon = {{ position = {{ 0 1 }} size = {{ 18 18 }} {ROW_ICONS[term]} }}\n'
                    f'    text_single = {{ position = {{ 21 0 }} size = {{ 29 20 }} autoresize = no align = left|nobaseline text = "[{job_loc("kehillah_wp_", "_" + term + "_now")}]" using = Font_Size_Small }}\n'
                    f'   }}\n'
                    f'   widget = {{ size = {{ 24 20 }} visible = "[And({job_flag(term)}, Not({working}))]" tooltip = "kehillah_wp_adds_{term}"\n'
                    f'    icon = {{ position = {{ 0 1 }} size = {{ 18 18 }} {ROW_ICONS[term]} }}\n'
                    f'   }}\n')
    province = OWNER + '.GetDomicile.GetLocation'
    # A flowcontainer packs needs left to right; an hbox spread two needs to
    # opposite ends of the strip (Daniel's live check, 2026-12-10).
    natives, native_any = '', []
    for slot in range(NATIVE_SLOTS):
        building = job_loc('kehillah_wp_', f'_bld_{slot}')
        model = f'GetBuildingType({building}).GetNeedsAtProvince({province})'
        exists = job_shown(f"Concatenate(Concatenate('kehillah_wp_', {building}), '_exists')")
        visible = f"And3(And({job_flag(f'native{slot}')}, {working}), {exists}, Not(IsDataModelEmpty({model})))"
        native_any.append(visible)
        natives += (f'  flowcontainer = {{ position = {{ 54 0 }} ignoreinvisible = yes spacing = 8 visible = "[{visible}]" datamodel = "[{model}]"\n'
                    f'   item = {{ widget = {{ size = {{ 96 19 }} tooltip = "kehillah_wp_need_delivery_tt" using = tooltip_se\n'
                    f'    text_single = {{ size = {{ 96 19 }} autoresize = no align = left|nobaseline text = "kehillah_wp_need_label" using = Font_Size_Small default_format = "#P" visible = "[GUIBuildingNeedItem.IsCompletelyFilled]" }}\n'
                    f'    text_single = {{ size = {{ 96 19 }} autoresize = no align = left|nobaseline text = "kehillah_wp_need_label" using = Font_Size_Small default_format = "#color_yellow" visible = "[And(Not(GUIBuildingNeedItem.IsCompletelyFilled), GreaterThan_CFixedPoint(GUIBuildingNeedItem.GetCurrentlyConsumedAmount, {ZERO}))]" }}\n'
                    f'    text_single = {{ size = {{ 96 19 }} autoresize = no align = left|nobaseline text = "kehillah_wp_need_label" using = Font_Size_Small default_format = "#N" visible = "[And(Not(GUIBuildingNeedItem.IsCompletelyFilled), Not(GreaterThan_CFixedPoint(GUIBuildingNeedItem.GetCurrentlyConsumedAmount, {ZERO})))]" }}\n'
                    f'   }} }}\n'
                    f'  }}\n')
    fallback = f"And({job_flag('inputs')}, Not(Or({native_any[0]}, {native_any[1]})))"
    return f'''type kehillah_wp_job_row = widget {{
 size = {{ 512 74 }} visible = "[{job_shown(job_name('kehillah_employment_', '_visible'))}]"
 background = {{ using = Background_Area }}
 widget = {{ position = {{ 0 0 }} size = {{ 250 56 }} tooltip = "[{job_loc('kehillah_employment_', '_tt')}]"
  icon = {{ position = {{ 10 14 }} size = {{ 28 28 }} texture = "[CourtPositionType.GetIcon]" }}
  text_single = {{ position = {{ 46 6 }} size = {{ 202 24 }} autoresize = no align = left|nobaseline text = "[CourtPositionType.GetNameNoTooltip]" using = Font_Size_Medium }}
  flowcontainer = {{ position = {{ {LINE_X} {LINE_Y} }} ignoreinvisible = yes
   text_single = {{ size = {{ {GOLD_FILLED} 20 }} autoresize = no align = left|nobaseline text = "[{job_loc('kehillah_wp_', '_now')}]" using = Font_Size_Small visible = "[And({income}, {working})]" }}
   text_single = {{ size = {{ {GOLD_EMPTY} 20 }} autoresize = no align = left|nobaseline text = "[{job_loc('kehillah_wp_', '_open')}]" using = Font_Size_Small visible = "[And({income}, Not({working}))]" }}
{pillars}  }}
 }}
 widget = {{ position = {{ 254 0 }} size = {{ 184 56 }} visible = "[{working}]"
  datacontext = "[{employee}]"
  datacontext = "[{held}]"
  portrait_head_small = {{ position = {{ 0 3 }} scale = 0.55 }}
  text_single = {{ position = {{ 45 6 }} size = {{ 136 24 }} autoresize = no align = left|nobaseline text = "[Character.GetShortUIName]" using = Font_Size_Small }}
  widget = {{ name = "kehillah_wp_aptitude_hover" position = {{ 45 31 }} size = {{ 76 20 }} alwaystransparent = no using = tooltip_se
   text_single = {{ size = {{ 76 20 }} autoresize = no alwaystransparent = yes align = left|nobaseline text = "kehillah_wp_holder_aptitude" using = Font_Size_Small }}
   tooltipwidget = {{ court_position_aptitude_breakdown_tooltip = {{ datacontext = "[CourtPosition.GetAptitudeTooltip]"
    blockoverride "header_text" {{ text = "COURT_POSITION_aptitude_description_position" }}
    blockoverride "modifier_list" {{ text = "[CourtPosition.GetEmployerBonuses]" }}
   }} }}
  }}
  widget = {{ name = "kehillah_wp_experience_hover" position = {{ 125 31 }} size = {{ 59 20 }} alwaystransparent = no tooltip = "kehillah_wp_row_experience_tt" using = tooltip_se
   text_single = {{ size = {{ 59 20 }} autoresize = no alwaystransparent = yes align = left|nobaseline text = "kehillah_wp_row_experience_stage" using = Font_Size_Small default_format = "#low" }}
  }}
 }}
 kehillah_workplace_input_strip = {{ position = {{ 46 51 }} size = {{ 458 19 }} visible = "[{job_flag('inputs')}]"
  text_single = {{ size = {{ 54 19 }} autoresize = no align = left|nobaseline text = "kehillah_wp_inputs_label" using = Font_Size_Small default_format = "#weak" }}
  text_single = {{ position = {{ 54 0 }} size = {{ 404 19 }} autoresize = no align = left|nobaseline text = "[{job_loc('kehillah_wp_', '_inputs_market')}]" using = Font_Size_Small visible = "[{fallback}]" tooltip = "[{job_loc('kehillah_wp_', '_inputs_tt')}]" }}
{natives} }}
 widget = {{ position = {{ 254 0 }} size = {{ 140 56 }} visible = "[And(Not({working}), {rosh})]" tooltip = "kehillah_wp_leader_heads_tt"
  datacontext = "[{OWNER}]"
  portrait_head_small = {{ position = {{ 0 3 }} scale = 0.55 }}
  text_single = {{ position = {{ 52 7 }} size = {{ 88 22 }} autoresize = no align = left|nobaseline text = "[Character.GetShortUIName]" using = Font_Size_Small }}
  text_single = {{ position = {{ 52 30 }} size = {{ 88 20 }} autoresize = no align = left|nobaseline text = "kehillah_wp_leader_heads" using = Font_Size_Small }}
 }}
 text_single = {{ position = {{ 262 17 }} size = {{ 120 22 }} autoresize = no align = left|nobaseline text = "kehillah_wp_vacant" using = Font_Size_Small visible = "[And(Not({working}), Not({rosh}))]" }}
 button_standard = {{ position = {{ 396 13 }} size = {{ 108 30 }} visible = "[Not({working})]" enabled = "[{OWNER}.IsLocalPlayer]" text = "kehillah_wp_appoint"
  onclick = "[CourtPositionType.OpenAppointWindow({OWNER}.Self)]"
 }}
 # A bounded widget owns the native CourtPosition context for both controls;
 # a zero-sized container made the occupied actions disappear (1 Dec).
 widget = {{ position = {{ 440 0 }} size = {{ 66 56 }} visible = "[{working}]"
  datacontext = "[{employee}]"
  datacontext = "[{held}]"
  button_round = {{ position = {{ 0 13 }} size = {{ 30 30 }} enabled = "[{OWNER}.IsLocalPlayer]" onclick = "[CourtPosition.OpenReplaceWindow]" tooltip = "COURT_POSITION_REPLACE"
   button_change = {{ alwaystransparent = yes size = {{ 24 24 }} parentanchor = center }}
  }}
  button_round = {{ position = {{ 34 13 }} size = {{ 30 30 }} enabled = "[{OWNER}.IsLocalPlayer]" onclick = "[CourtPosition.OpenRevokeConfirmation]" tooltip = "COURT_POSITION_REVOKE"
   button_cancel = {{ alwaystransparent = yes size = {{ 24 24 }} parentanchor = center }}
  }}
 }}
}}
'''


def job_row_loc(role, models, market_status, loc, placeholder):
    """Per-job loc the shared row reads by computed name (2026-12-10)."""
    from kehillah_employment import role_input_requirements
    k, pos = role['id'], role['position']
    yes = lambda b: 'yes' if b else 'no'
    loc[f'kehillah_wp_key_{pos}'] = k
    loc[f'kehillah_wp_stagefn_{pos}'] = f'KehillahWorkplace{k.title()}Stage'
    loc[f'kehillah_wp_{k}_f_income'] = yes(has_income(role))
    loc[f'kehillah_wp_{k}_f_earns'] = yes(earns(role))
    for term, _ in PILLARS:
        loc[f'kehillah_wp_{k}_f_{term}'] = yes(term in moves(role))
    inputs = role_input_requirements(role)
    loc[f'kehillah_wp_{k}_f_inputs'] = yes(inputs)
    for slot in range(NATIVE_SLOTS):
        loc[f'kehillah_wp_{k}_f_native{slot}'] = yes(slot < len(models))
        loc[f'kehillah_wp_{k}_bld_{slot}'] = models[slot][0] if slot < len(models) else placeholder
    loc.setdefault(f'kehillah_wp_{k}_input_gold_line', '')
    if not inputs:
        loc[f'kehillah_wp_{k}_inputs_market'] = ''
        loc[f'kehillah_wp_{k}_inputs_tt'] = ''
        return
    market_exists = shown('kehillah_wp_input_market_exists')
    parts, tips = [], []
    for index, (full, some) in enumerate(market_status):
        key = f'kehillah_wp_{k}_input_{index}'
        label = loc[key]
        for style, code in (('P', '#P'), ('Y', '#color_yellow'), ('N', '#N'), ('W', '#weak')):
            loc[f'{key}_c{style}'] = f'{code} {label}#!'
        pick = (f"SelectLocalization(And({market_exists}, {full}), '{key}_cP', "
                f"SelectLocalization(And3({market_exists}, Not({full}), {some}), '{key}_cY', "
                f"SelectLocalization({market_exists}, '{key}_cN', '{key}_cW')))")
        parts.append(f'[{pick}]')
        tips.append(f'${key}_tt$')
    loc[f'kehillah_wp_{k}_inputs_market'] = '   '.join(parts).replace(MARKET + '.', MARKET_GLOBAL + '.')
    loc[f'kehillah_wp_{k}_inputs_tt'] = '\n\n'.join(tips)
    for name in list(loc):
        if name.startswith(f'kehillah_wp_{k}_input_') and isinstance(loc[name], str):
            loc[name] = loc[name].replace(MARKET + '.', MARKET_GLOBAL + '.')


def row(role, market_status):
    """One placement of the shared job row (2026-12-10)."""
    return f'''kehillah_wp_job_row = {{ datacontext = "[GetCourtPositionType('{role['position']}')]" }}
'''


def legacy_row(role, market_status):
    """The pre-2026-12-10 pasted row, kept for reference; no longer emitted."""
    k, pos = role['id'], role['position']
    employee = f"{OWNER}.GetCharacterEmployedAs('{pos}')"
    working = f'{employee}.IsValid'
    return f'''widget = {{
 size = {{ 512 74 }} visible = "[{shown('kehillah_employment_'+k+'_visible')}]"
 background = {{ using = Background_Area }}
 widget = {{ position = {{ 0 0 }} size = {{ 250 56 }} tooltip = "kehillah_employment_{k}_tt"
  icon = {{ position = {{ 10 14 }} size = {{ 28 28 }} texture = "gfx/interface/icons/court_position_types/{pos}.dds" }}
  text_single = {{ position = {{ 46 6 }} size = {{ 202 24 }} autoresize = no align = left|nobaseline text = "{pos}" using = Font_Size_Medium }}
  text_single = {{ position = {{ 46 31 }} size = {{ 104 20 }} autoresize = no align = left|nobaseline text = "kehillah_wp_{k}_now" using = Font_Size_Small visible = "[{working}]" }}
  text_single = {{ position = {{ 46 31 }} size = {{ 104 20 }} autoresize = no align = left|nobaseline text = "kehillah_wp_{k}_open" using = Font_Size_Small visible = "[Not({working})]" }}
{pillar_icons(role, working)} }}
 widget = {{ position = {{ 254 0 }} size = {{ 184 56 }} visible = "[{working}]"
  datacontext = "[{employee}]"
  datacontext = "[{employee}.GetHeldCourtPositionByType(GetCourtPositionType('{pos}').Self)]"
  portrait_head_small = {{ position = {{ 0 3 }} scale = 0.55 }}
  text_single = {{ position = {{ 45 6 }} size = {{ 136 24 }} autoresize = no align = left|nobaseline text = "[Character.GetShortUIName]" using = Font_Size_Small }}
  widget = {{ name = "kehillah_wp_aptitude_hover" position = {{ 45 31 }} size = {{ 76 20 }} alwaystransparent = no using = tooltip_se
   text_single = {{ size = {{ 76 20 }} autoresize = no alwaystransparent = yes align = left|nobaseline text = "kehillah_wp_{k}_holder" using = Font_Size_Small }}
   tooltipwidget = {{ court_position_aptitude_breakdown_tooltip = {{ datacontext = "[CourtPosition.GetAptitudeTooltip]"
    blockoverride "header_text" {{ text = "COURT_POSITION_aptitude_description_position" }}
    blockoverride "modifier_list" {{ text = "[CourtPosition.GetEmployerBonuses]" }}
   }} }}
  }}
  widget = {{ name = "kehillah_wp_experience_hover" position = {{ 125 31 }} size = {{ 59 20 }} alwaystransparent = no tooltip = "kehillah_wp_{k}_experience" using = tooltip_se
   text_single = {{ size = {{ 59 20 }} autoresize = no alwaystransparent = yes align = left|nobaseline text = "kehillah_wp_{k}_experience_stage" using = Font_Size_Small default_format = "#low" }}
  }}
 }}
{input_row(role, market_status)}{leader_heads(role, working)} text_single = {{ position = {{ 262 17 }} size = {{ 120 22 }} autoresize = no align = left|nobaseline text = "kehillah_wp_vacant" using = Font_Size_Small visible = "[{vacant_visible(role, working)}]" }}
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


def section(key, members, market_status):
    """One-line building header (34 tall): fold arrow, glyph, name and staffing,
    then its taxes and coloured pillar totals on the right."""
    fold = f"GetVariableSystem.Exists('kehillah_wp_fold_{key}')"
    rows = ''.join(row(r, market_status.get(r['id'], [])) for r in members)
    if key == 'yeshiva':
        rows += STUDENTS
    return f'''vbox = {{ spacing = 2 ignoreinvisible = yes visible = "[{shown('kehillah_wp_'+key+'_any')}]"
 button = {{ size = {{ 512 34 }} onclick = "[GetVariableSystem.Toggle('kehillah_wp_fold_{key}')]" tooltip = "kehillah_wp_{key}_tt"
  background = {{ using = Background_Area_Dark }}
  button_list_expand = {{ alwaystransparent = yes position = {{ 6 6 }} size = {{ 22 22 }} checked = "[Not({fold})]" }}
  icon = {{ alwaystransparent = yes position = {{ 32 3 }} size = {{ 28 28 }} texture = "gfx/interface/icons/kehillah_workplaces/kehillah_wp_{ICONS[key]}.dds" }}
  text_single = {{ position = {{ 66 5 }} size = {{ 196 24 }} autoresize = no align = left|nobaseline text = "kehillah_wp_{key}_heading" using = Font_Size_Medium }}
{header_icons(key, members)} }}
 vbox = {{ spacing = 2 ignoreinvisible = yes visible = "[Not({fold})]"
{rows} }}
}}
'''


def build(roles):
    from kehillah_employment import role_input_requirements
    groups = group_roles(roles)
    values = ''
    guis = ''
    custom = ''
    input_checks = {}
    input_states = {}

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
        'kehillah_wp_label_working': 'Work or study',
        'kehillah_wp_label_idle': 'Without work',
        'kehillah_wp_label_vacant': 'Vacant posts',
        'kehillah_wp_working_tt': '#T Working or studying#!\nTradespeople: '+num('kehillah_wp_trades_staffed_value')+', keeping their earnings and paying communal taxes\nCommunal officials: '+num('kehillah_employment_salaried_value')+', on a communal salary'
            +'\n\nAlso occupied, without a post:\nYeshiva students: '+num('kehillah_employment_students_value')+'\nTraders on routes: '+num('kehillah_employment_traders_value'),
        'kehillah_wp_idle_tt': '#T Without work#!\nAble adults with no post, study or route: '+num('kehillah_wp_without_work_value')+'\nRelief from the Treasury: #N −'+money('kehillah_employment_giving_value')+'#! a month\nHardship: #N −'+num('kehillah_employment_hardship_value')+'#! Affluence\n\n#I Click to see who they are#!',
        'kehillah_wp_vacancies_tt': '#T Vacancies#!\nUnfilled posts: '+num('kehillah_wp_vacancies_value')+' of '+num('kehillah_wp_built_value'),
        'kehillah_wp_net': f"[{OWNER}.MakeScope.ScriptValue('kehillah_employment_retained_value')|+=2]",
        'kehillah_wp_monthly_gold': 'Community Treasury',
        'kehillah_wp_balance_label': 'Work balance',
        'kehillah_wp_net_tt': ('#T Estimated monthly work balance#!'
                               '\nCommunal taxes from trades: #P +'+money('kehillah_employment_gold_value')+'#!'
                               '\nTo Treasury from work (95%): #P +'+money('kehillah_employment_treasury_work_value')+'#!'
                               '\nLeadership salary from work (5%): '+money('kehillah_employment_leader_work_salary_value')
                               +'\nSalaries of communal officials: #N −'+money('kehillah_employment_wages_value')+'#!'
                               '\nBasic needs, '+num('kehillah_employment_adults_value')+' adults: #N −'+money('kehillah_employment_needs_value')+'#!'
                               '\nInstitutional upkeep: #N −'+money('kehillah_institutional_upkeep_value')+'#!'
                               '\nRelief for those without work: #N −'+money('kehillah_employment_giving_value')+'#!'
                               '\n\n#weak Paid quarterly from the Treasury as funds allow. Income from outside work, such as tribute, shows in the vanilla Treasury tooltip.#!'),
        'kehillah_wp_seg_taxes_tt': '#T Communal receipts from staffed jobs#!\nTrades and income-producing posts contribute #P +'+money('kehillah_employment_gold_value')+'#! a month before [kehillah_income_modifiers|E] and the 95% Treasury / 5% leadership split.\n\nHover the Taxes row to see each staffed job’s contribution. Hover a job’s income to inspect its worker, aptitude, premises and supplies.',
        'kehillah_wp_income_sources_heading': 'Income from staffed jobs',
        'kehillah_wp_expenses_tt': ("#T Monthly allocation and expenses#!\n"
            "Leadership share (5%): "+money('kehillah_employment_leader_work_salary_value')+"\n"
            "Salaries: "+money('kehillah_employment_wages_value')+"\n"
            "Basic needs: "+money('kehillah_employment_needs_value')+"\n"
            "Institutional upkeep: "+money('kehillah_institutional_upkeep_value')+"\n"
            "Relief paid from communal funds: "+money('kehillah_employment_giving_value')+
            "\n\nMa'aser covers relief first. This total includes the portion paid by the community."),
        'kehillah_wp_card_affluence': 'Affluence',
        'kehillah_wp_card_greatness': 'Greatness',
        'kehillah_wp_card_stability': 'Stability',
        'kehillah_wp_work_contributions': 'From work',
        'kehillah_wp_pillar_affluence': '#color_green +'+sv('kehillah_employment_affluence_value')+'#!',
        'kehillah_wp_pillar_greatness': '#color_yellow +'+sv('kehillah_employment_greatness_value')+'#!',
        'kehillah_wp_pillar_stability': '#color_light_blue +'+sv('kehillah_employment_stability_value')+'#!',
        'kehillah_wp_auto': 'Let residents fill vacant posts',
        'kehillah_wp_auto_tt': 'Each quarter, vacant posts go to the available residents with the highest aptitude for each job. If you dismiss someone, that post stays vacant until you appoint a replacement.',
        'kehillah_wp_vacant': 'Vacant',
        'kehillah_wp_appoint': 'Appoint',
        'kehillah_wp_commitment': 'Between appointments',
        'kehillah_wp_bd_household': 'Household earnings after taxes and charity',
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
    loc.update({
        'kehillah_wp_inputs_label': 'Inputs',
        'kehillah_wp_input_no_market': 'Market supply data is unavailable here.',
    })
    # Native breakdown lines (desc keys in kehillah_employment.py; 2026-12-01).
    loc.update({
        'kehillah_wp_bd_experience': 'Experience in this trade',
        'kehillah_wp_bd_diligent': '$trait_diligent$',
        'kehillah_wp_bd_supplies': 'Supplies',
        'kehillah_wp_bd_productivity': 'Wages paid last quarter',
        'kehillah_wp_bd_local_custom': 'Local customers',
        'kehillah_wp_bd_effectiveness': 'Work effectiveness',
        'kehillah_wp_bd_earnings': 'Earnings (100 per [gold_i] a month)',
        'kehillah_wp_bd_base_gold': 'Trade and premises',
        'kehillah_wp_bd_base_affluence': 'Base contribution',
        'kehillah_wp_bd_base_greatness': 'Base contribution',
        'kehillah_wp_bd_base_stability': 'Base contribution',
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
        taxed = any(has_income(r) for r in members)
        loc['kehillah_wp_'+key+'_money'] = ('+'+money(f'kehillah_wp_{key}_gold_value')) if taxed else ''
        for term, name in PILLARS:
            loc[f'kehillah_wp_{key}_{term}_total'] = f"#{COLOURS[term]} +"+sv(f'kehillah_wp_{key}_{term}_value')+'#!'
            loc[f'kehillah_wp_{key}_{term}_tt'] = (f"#{COLOURS[term]} {name}#! from {GROUPS[key][0]} "
                                                   f"#{COLOURS[term]} +{sv(f'kehillah_wp_{key}_{term}_value')}#!")
        loc['kehillah_wp_'+key+'_tt'] = ('#T '+GROUPS[key][0]+'#!\n'+sv(f'kehillah_wp_{key}_staffed_value')+' of '+sv(f'kehillah_wp_{key}_built_value')+' posts filled'
            + (('\nCommunal taxes: #P +'+money(f'kehillah_wp_{key}_gold_value')+'#!/month') if taxed else '')
            + ''.join(f'\n{name}: #P +'+sv(f'kehillah_wp_{key}_{term}_value')+'#!' for term, name in PILLARS if term in moves))
    for term in ['built', 'staffed', 'vacancies']:
        values += block('kehillah_wp_'+term+'_value', 'value = 0\n'+'\n'.join('add = kehillah_wp_'+k+'_'+term+'_value' for k in groups))
    values += block('kehillah_wp_trades_staffed_value', 'value = 0\n' + '\n'.join(f"if = {{ limit = {{ kehillah_employment_{r['id']}_staffed_trigger = yes }} add = 1 }}" for r in roles if earns(r)))
    values += block('kehillah_wp_cost_share_value', 'value = 0\nif = { limit = { kehillah_employment_gold_value > 0 } value = kehillah_employment_wages_value add = kehillah_employment_upkeep_value add = kehillah_employment_giving_value add = kehillah_employment_leader_work_salary_value multiply = 100 divide = kehillah_employment_gold_value }\nmin = 0 max = 100')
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
        if role_input_requirements(r):
            input_states[k] = input_market_text(r, loc, input_checks)
            for building, check, _, _ in workshop_input_models(r):
                input_checks[check] = block(check, f'''scope = character
is_shown = {{ domicile.domicile_location ?= {{ any_built_regular_district = {{
 district_type = district_type:kehillah_jewish_quarter_district
 has_building = {building}
}} }} }}''')
            if earns(r):
                reason = 'Combined input effect' if len(input_states[k]) > 1 else 'Input effect'
                loc[f'kehillah_wp_{k}_input_gold_line'] = (
                    f"\n{reason} [{OWNER}.MakeScope.ScriptValue('kehillah_employment_{k}_supply_gold_pct_value')|+=2]% of base gold.")
        loc['kehillah_wp_'+k+'_open'] = vacancy(r)
        gold_effect = (f"\n\nGold from experience [{OWNER}.MakeScope.ScriptValue('kehillah_employment_{k}_experience_gold_pct_value')|+=2^]% of base"
                       if earns(r) else '')
        loc[f'kehillah_wp_{k}_experience'] = (
            f"#T Experience · [Character.Custom('KehillahWorkplace{k.title()}Stage')]#!"
            f"\n#V [Character.MakeScope.ScriptValue('kehillah_employment_{k}_experience_value')|1^] / 100#! XP"
            f"\n#V [Character.MakeScope.ScriptValue('kehillah_employment_{k}_monthly_xp_value')|2^]#! XP/month #weak (gained quarterly)#!"
            + gold_effect)
        base_income = 'value = ' + (r.get('income_potential') or str(r['gold']))
        # Each independent trade serves local customers. Specialist posts share
        # their workshop's business and keep their existing income potential.
        if earns(r) and not r.get('specialist'):
            base_income += '\nadd = { value = kehillah_employment_trade_local_custom_month desc = kehillah_wp_bd_local_custom }'
        # This is part of job income, not a building modifier: the job's
        # staffed gate and aptitude/supply bands apply to the full amount.
        for index, (building, amount) in enumerate(reversed(BUILDING_JOB_INCOME.get(k, []))):
            branch = 'if' if index == 0 else 'else_if'
            base_income += f'\n{branch} = {{ limit = {{ domicile ?= {{ has_domicile_building_or_higher = {building} }} }} add = {amount} }}'
        values += block('kehillah_wp_'+k+'_base_income_value', base_income)
        grades = 'type = character\n'
        for grade, minimum in [('master', 80), ('experienced', 32)]:
            grades += f'text = {{ trigger = {{ kehillah_employment_{k}_experience_value >= {minimum} }} localization_key = kehillah_wp_{k}_stage_{grade} }}\n'
        grades += f'text = {{ trigger = {{ always = yes }} localization_key = kehillah_wp_{k}_stage_novice fallback = yes }}'
        custom += block('KehillahWorkplace'+k.title()+'Grade', grades)
        for grade in ['novice', 'experienced', 'master']:
            loc[f'kehillah_wp_{k}_stage_{grade}'] = grade.title()+" · [Character.MakeScope.ScriptValue('kehillah_employment_"+k+"_experience_value')|0]/100"
        # 2026-12-02: the row shows the holder's aptitude and stage together.
        loc[f'kehillah_wp_{k}_holder'] = "[CourtPosition.GetAptitudeText|V]"
        loc[f'kehillah_wp_{k}_experience_stage'] = f"[Character.Custom('KehillahWorkplace{k.title()}Stage')]"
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
    # 2026-12-10: loc for the shared job row (see job_row_type).
    placeholder = next(m[0] for r in roles for m in workshop_input_models(r))
    for r in roles:
        job_row_loc(r, workshop_input_models(r), input_states.get(r['id'], []), loc, placeholder)
    stage = f"Character.Custom(Localize(Concatenate('kehillah_wp_stagefn_', {POSKEY})))"
    loc.update({
        'kehillah_wp_holder_aptitude': '[CourtPosition.GetAptitudeText|V]',
        'kehillah_wp_row_experience_stage': f'[{stage}]',
        'kehillah_wp_row_experience_tt': (
            f"#T Experience · [{stage}]#!"
            f"\n#V [Character.MakeScope.ScriptValue({job_name('kehillah_employment_', '_experience_value')})|1^] / 100#! XP"
            f"\n#V [Character.MakeScope.ScriptValue({job_name('kehillah_employment_', '_monthly_xp_value')})|2^]#! XP/month #weak (gained quarterly)#!"
            f"[SelectLocalization({job_flag('earns')}, 'kehillah_wp_row_experience_gold', 'kehillah_wp_row_empty')]"),
        'kehillah_wp_row_experience_gold': (
            f"\n\nGold from experience [{OWNER}.MakeScope.ScriptValue({job_name('kehillah_employment_', '_experience_gold_pct_value')})|+=2^]% of base"),
        'kehillah_wp_row_empty': '',
        'kehillah_wp_need_label': "[SelectLocalization(GUIBuildingNeedItem.IsCategoryNeed, 'kehillah_wp_need_cat', 'kehillah_wp_need_good')]",
        'kehillah_wp_need_cat': '[GUIBuildingNeedItem.GetTradeGoodCategory.GetNameNoTooltip]',
        'kehillah_wp_need_good': '[GUIBuildingNeedItem.GetTradeGoodType.GetNameNoTooltip]',
        'kehillah_wp_need_delivery_tt': (
            f"#T $kehillah_wp_need_label$#!\n$BUILDING_NEED_AMOUNT$ supplied in "
            f"[{OWNER}.GetDomicile.GetLocation.GetBaronyNameExplicitlyNoTooltip].[{job_loc('kehillah_wp_', '_input_gold_line')}]"),
    })
    for grade in ['novice', 'experienced', 'master']:
        loc['kehillah_wp_stage_'+grade] = grade.title()
    for term, name in PILLARS:
        heading = f"#{COLOURS[term]} {name}#!"
        loc[f'kehillah_wp_{term}_breakdown_heading'] = heading
        loc[f'kehillah_wp_adds_{term}'] = f'#T {heading}#!\nA worker in this post contributes to {name}.'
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
    guis += ''.join(input_checks.values())
    grouped = ''.join(section(key, members, input_states) for key, members in groups.items())
    source = (ROOT/'scripts/templates/kehillah_workplace_gui.txt').read_text(encoding='utf-8')
    source = source.replace('__GROUPS__', grouped)
    values += block('kehillah_wp_expenses_value',
                    'value = kehillah_employment_gold_value subtract = kehillah_employment_retained_value')
    ledger_rows = ''
    for index, (name, label, value, tooltip) in enumerate(LEDGER_ENTRIES):
        loc[f'kehillah_wp_ledger_{name}_label'] = label
        loc[f'kehillah_wp_ledger_{name}_amount'] = num(value, '2')
        y = 45 + index * 22
        if name == 'taxes':
            hover = f'''tooltipwidget = {{ widget_value_breakdown_tooltip = {{ datacontext = "[GuiScope.SetRoot({OWNER}.MakeScope).GetScriptValueBreakdown('kehillah_employment_gold_value')]"
    blockoverride "header_text" {{ text = "kehillah_wp_income_sources_heading" }}
   }} }}'''
        else:
            hover = f'tooltip = "{tooltip}"'
        ledger_rows += f'''   widget = {{ position = {{ 10 {y} }} size = {{ 226 22 }} {hover}
    text_single = {{ position = {{ 26 0 }} size = {{ 126 22 }} autoresize = no align = left|nobaseline text = "kehillah_wp_ledger_{name}_label" using = Font_Size_Small alwaystransparent = yes }}
    text_single = {{ position = {{ 152 0 }} size = {{ 74 22 }} autoresize = no align = right|nobaseline text = "kehillah_wp_ledger_{name}_amount" using = Font_Size_Small alwaystransparent = yes }}
   }}
'''
    cards = ''
    for i, (term, colour, icon) in enumerate(PILLAR_CARDS):
        cards += f'''   widget = {{ position = {{ 10 {23 + i * 22} }} size = {{ 226 22 }}
    tooltipwidget = {{ widget_value_breakdown_tooltip = {{ datacontext = "[GuiScope.SetRoot({OWNER}.MakeScope).GetScriptValueBreakdown('kehillah_employment_{term}_value')]" }} }}
    icon = {{ position = {{ 0 1 }} size = {{ 20 20 }} {icon} alwaystransparent = yes }}
    text_single = {{ position = {{ 26 0 }} size = {{ 126 22 }} autoresize = no align = left|nobaseline text = "kehillah_wp_card_{term}" using = Font_Size_Small fontcolor = {{ {colour} 1 }} alwaystransparent = yes }}
    text_single = {{ position = {{ 152 0 }} size = {{ 74 22 }} autoresize = no align = right|nobaseline text = "kehillah_wp_pillar_{term}" using = Font_Size_Medium alwaystransparent = yes }}
   }}
'''
    source = source.replace('__LEDGER_ROWS__', ledger_rows.rstrip('\n')).replace('__PILLARS__', cards.rstrip('\n'))
    return dict(gui='types KehillahEmployment {\n'+job_row_type()+source+'\n}\n', values=values, guis=guis, custom=custom, loc=loc)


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
