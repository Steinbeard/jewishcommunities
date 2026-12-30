"""Generate the rule-gated unified economy. Legacy position IDs/properties survive.

Run after building-role, business and communal-office generators. No save conversion.
"""
import json
import os
import re
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = json.loads((ROOT / 'scripts/kehillah_employment_catalog.json').read_text(encoding='utf-8'))
ROLES = DATA['roles']
import sys
sys.path.insert(0, str(ROOT / 'scripts'))
from kehillah_quarter_mirror import WORKSHOPS
from kehillah_trades import service_rows
from kehillah_budget import PILLARS as BUDGET_PILLARS, budget_of
# 2026-12-01: a workshop job's supplies are its own district building's met
# need (read back as that building's output), not the broad category guess.
WORKSHOP_BY_ID = {w['key']: w for w in WORKSHOPS if w.get('output')}  # services and builders: kehillah_trades.service_rows()
for _role in ROLES:
    if _role['id'] in WORKSHOP_BY_ID:
        _role['supply'] = 'workshop_' + _role['id']
# Producers need no inputs: their only gate is the county's own potential
# (the Vintner and Silk Weaver still had the broad market/craft check).
PRODUCERS = {'winery', 'silk_weavers'}
# Food offices read their own input's shortage, like services (2026-12-01).
OFFICE_INPUTS = {'shochet': [['trade_good_cattle', [5]]], 'bodek': [['trade_good_cattle', [5]]],
                 'master_baker': [['trade_category_cereals', [5]]]}
MARKET_INPUTS = {'none': [], 'books': ['books'], 'care': ['cereals', 'medicaments'],
                 'banking': ['precious_metals'], 'travel': ['beasts_of_burden', 'comforts'],
                 'craft': ['fabrics', 'dyes', 'base_metals'], 'market': ['cereals']}
SERVICE_INPUTS = {t['key']: t['inputs'] for t in service_rows()} | OFFICE_INPUTS
SUPPLY_INPUTS = dict(MARKET_INPUTS)
SUPPLY_INPUTS.update({f'workshop_{key}': [good for good, _ in shop['inputs']] for key, shop in WORKSHOP_BY_ID.items()})
SUPPLY_INPUTS.update({f'service_{key}': [good for good, _ in inputs] for key, inputs in SERVICE_INPUTS.items()})
for _role in ROLES:
    if _role['id'] in PRODUCERS:
        _role['supply'] = 'none'
    if _role['id'] in OFFICE_INPUTS:
        _role['supply'] = 'service_' + _role['id']
# 2026-12-01 (Daniel): performance uses the job's skill; learning speed uses a
# second skill by job family. A few jobs move to the skill that fits them.
SKILL_OVERRIDES = {'chirographer': 'intrigue', 'tax_assessor': 'intrigue', 'court_agent': 'intrigue',
                   'strong_room_keeper': 'martial'}
LEARN_SKILL = {'craft': 'learning', 'commerce': 'diplomacy', 'scholarship': 'learning', 'administration': 'diplomacy',
               'care': 'learning', 'defense': 'martial', 'diplomacy': 'intrigue'}
for _role in ROLES:
    _role['skill'] = SKILL_OVERRIDES.get(_role['id'], _role['skill'])
    _role['learn'] = LEARN_SKILL[_role['family']]


def personal_lines(role, include_experience=True):
    """A worker's own aptitude terms, in the worker's scope, each with a desc."""
    k = role['id']
    return (f'add = {{ value = {role["skill"]} multiply = 3 max = 60 desc = court_position_skill_{role["skill"]} }}\n'
            f'if = {{ limit = {{ has_trait = {role["good"]} }} add = {{ value = 5 desc = kehillah_wp_bd_suited_{role["good"]} }} }}\n'
            f'if = {{ limit = {{ has_trait = diligent }} add = {{ value = 5 desc = kehillah_wp_bd_diligent }} }}\n'
            f'if = {{ limit = {{ has_trait = {role["bad"]} }} add = {{ value = -10 desc = kehillah_wp_bd_unsuited_{role["bad"]} }} }}\n'
            + (f'add = {{ value = kehillah_employment_{k}_experience_value multiply = 0.3 desc = kehillah_wp_bd_experience }}\n'
               if include_experience else ''))


def output_bands(score):
    body = 'value = 0.5\n'
    for index, (threshold, multiplier) in enumerate([(80, 1.25), (60, 1.0625), (40, .875), (20, .6875)]):
        branch = 'if' if index == 0 else 'else_if'
        body += f'{branch} = {{ limit = {{ {score} >= {threshold} }} value = {multiplier} }}\n'
    return body


def gold_breakdown(role):
    """Attribute changes from base gold, holding funding fixed for the input effect."""
    k, pos = role['id'], role['position']
    prefix = f'kehillah_employment_{k}'
    holder = lambda script: f'value = 0\nevery_court_position_holder = {{ type = {pos}\n{script}}}\n'
    supplies = f'multiply = kehillah_employment_supply_{role["supply"]}_value\n'
    funding = 'multiply = kehillah_employment_productivity_value\n'
    premises = premises_line(role, 'domicile')
    personal = holder(personal_lines(role))
    scores = {
        'personal_output': personal,
        'premises_output': personal + premises,
        'funded_output': personal + premises + funding,
        'untrained_output': holder(personal_lines(role, include_experience=False)) + premises + supplies + funding,
    }
    values = ''
    for name, score in scores.items():
        values += block(f'{prefix}_{name}_score', score + 'min = 0 max = 100')
        values += block(f'{prefix}_{name}_value', output_bands(f'{prefix}_{name}_score'))
    comparisons = [
        ('aptitude_gold_pct', 'personal_output', None),
        ('premises_gold_pct', 'premises_output', 'personal_output'),
        ('funding_gold_pct', 'funded_output', 'premises_output'),
        ('supply_gold_pct', 'quality', 'funded_output'),
        ('experience_gold_pct', 'quality', 'untrained_output'),
    ]
    for label, after, before in comparisons:
        baseline = f'{prefix}_{before}_value' if before else '1'
        values += block(f'{prefix}_{label}_value',
                        f'value = {prefix}_{after}_value\nsubtract = {baseline}\nmultiply = 100')
    return values


def premises_line(role, domicile):
    """Tier II of a trade's own building: better premises, +10 aptitude (2026-12-01,
    replacing the income doubling; tier II also opens a specialist)."""
    tier2 = [b for b in role['buildings'] if b.endswith('_02') and (b.startswith('kehillah_trade_') or b.startswith('kehillah_winery_'))]
    if not tier2 or role.get('specialist') or role['id'] in ('copyists',):
        return ''
    return (f'if = {{ limit = {{ {domicile} ?= {{ has_domicile_building_or_higher = {tier2[0]} }} }} '
            'add = { value = 10 desc = kehillah_wp_bd_premises } }\n')


def workshop_of(position):
    """The Jewish quarter workshop this post works in, if any."""
    return next((w for w in WORKSHOPS if w.get('position') == position), None)


def good_name(token):
    """trade_category_precious_metals -> precious metals; trade_good_cattle -> cattle."""
    return re.sub(r'^trade_(category|good)_', '', token).replace('_', ' ')


def role_inputs(role):
    return [good_name(token) for token in SUPPLY_INPUTS[role['supply']]]


def role_input_requirements(role):
    shop = workshop_of(role['position'])
    amounts = {good: tiers[0] for good, tiers in shop['inputs'] if len(set(tiers)) == 1} if shop else {}
    return [(token, amounts.get(token)) for token in SUPPLY_INPUTS[role['supply']]]


UNPAID_BUSINESSES = {
    b['key'] for b in json.loads((Path(__file__).resolve().parent / 'kehillah_business_catalog.json').read_text(encoding='utf-8'))['businesses']
    if not any(t.get('income', 0) > 0 for t in b['track'] + b.get('extra', []))
}


def earns(role):
    """A trade: its household keeps earnings and pays communal taxes and ma'aser.
    Everyone else is a communal official on a salary. Bankers and factors earn
    through loans and routes, which this cannot see, so they stay salaried."""
    # 2026-12-02: every business carries an income_potential reference, even
    # the study-house tutor and hekdesh provisioner, whose income is zero.
    if role.get('income_potential') and role['id'] in UNPAID_BUSINESSES:
        return False
    return bool(role.get('income_potential') or (role['family'] in ('commerce', 'craft') and role['gold'] > 0
                                                 and role['id'] not in ('bankers', 'factor')))
for _role in ROLES:
    if _role['id'] == 'sofer':
        _role['buildings'] += ['kehillah_study_sofer_01', 'kehillah_study_sofer_02']
        _role['premises'] = 'Beit Midrash → Sofer’s Room'
    if _role['id'] == 'copyists':
        _role['buildings'] += ['kehillah_study_sofer_02']
        _role['premises'] = 'Beit Midrash → Scriptorium'
BITS = [2 ** n for n in range(16)]
TAX_WHOLE_MAX = 99  # largest whole-gold line per workplace (2026-12-08)
LEVELS = ['terrible', 'poor', 'average', 'good', 'excellent']
WAGE_MONTH = 0.015  # the usual pay; a budget may set another rate (scripts/kehillah_budget.py)


def write(path, text):
    p = ROOT / path
    p.parent.mkdir(parents=True, exist_ok=True)
    save_text(p, text, encoding='utf-8-sig' if p.suffix in ['.txt', '.yml'] else 'utf-8')


def save_text(path, text, encoding='utf-8-sig', newline='\n'):
    """Write complete generated files atomically, skipping identical content.

    Windows intermittently rejects reopening a just-rewritten destination.
    A sibling temporary file also prevents a failed write truncating scripts.
    """
    path = Path(path)
    assert path.resolve().is_relative_to(ROOT.resolve()), path
    data = text.encode(encoding)
    if path.exists() and path.read_bytes() == data:
        return
    temporary = None
    try:
        with tempfile.NamedTemporaryFile(dir=path.parent, prefix='.kehillah-', suffix='.tmp', delete=False) as output:
            temporary = Path(output.name)
            output.write(data)
        os.replace(temporary, path)
    finally:
        if temporary is not None and temporary.exists():
            temporary.unlink()


def loc_quote(value):
    # CK3 localization uses a single literal backslash for line breaks.
    return json.dumps(value, ensure_ascii=False).replace(r'\\n', r'\n')


def block(name, body):
    return name + ' = {\n' + body + '\n}\n'


def span(text, key):
    """Locate a brace property, ignoring quoted strings/comments when counting."""
    masked = re.sub(r'"(?:[^"\\]|\\.)*"|#[^\n]*', lambda m: ' ' * len(m[0]), text)
    hit = re.search(r'(?m)^\s*' + re.escape(key) + r'\s*=\s*\{', masked)
    if not hit:
        return None
    start = masked.index('{', hit.start())
    depth, end = 1, start + 1
    while depth:
        depth += (masked[end] == '{') - (masked[end] == '}')
        end += 1
    return hit.start(), start + 1, end - 1, end


def replace_body(text, key, transform):
    found = span(text, key)
    if not found:
        return text + '\n' + block(key, transform(''))
    _, a, b, _ = found
    return text[:a] + transform(text[a:b]) + text[b:]


def branch(old, new):
    if '# KE_EMP_BRANCH' in old:
        found = span(old, 'else')
        assert found, old
        old = old[found[1]:found[2]]
    return '\n# KE_EMP_BRANCH\nif = { limit = { kehillah_employment_enabled_trigger = yes }\n' + new + '\n}\nelse = {\n' + old.strip() + '\n}\n# KE_EMP_END\n'


def append_once(old, extra):
    old = re.sub(r'\s*# KE_EMP_APPEND\b.*?# KE_EMP_APPEND_END\s*', '\n', old, flags=re.S)
    return old.rstrip() + '\n# KE_EMP_APPEND\n' + extra + '\n# KE_EMP_APPEND_END\n'


def patch_positions():
    """Preserve native rules/qualifications and old-save behavior property by property."""
    targets = {r['position']: r for r in ROLES}
    seen = set()
    for path in (ROOT / 'common/court_positions/types').glob('*.txt'):
        original = text = path.read_text(encoding='utf-8-sig')
        for pos, role in targets.items():
            found = span(text, pos)
            if not found:
                continue
            seen.add(pos)
            _, a, b, _ = found
            body = text[a:b]
            k = role['id']
            body = replace_body(body, 'aptitude', lambda old: branch(old,
                f'value = kehillah_employment_{k}_personal_aptitude_value'))
            others = '\n'.join('has_court_position = ' + r['position'] for r in ROLES if r != role)
            extra = ('trigger_if = { limit = { kehillah_employment_enabled_trigger = yes }\n'
                     'scope:employee = { kehillah_business_worker_trigger = yes\n'
                     'is_courtier_of = scope:liege\ncustom_tooltip = { text = kehillah_employment_one_job_tt\nNOR = {\n' + others + '\n} }\n'
                     '}\n}')
            body = replace_body(body, 'valid_character', lambda old: append_once(old, extra))
            for prop in ['salary', 'received_salary']:
                if not span(body, prop):
                    continue
                def money(old):
                    if '# KE_EMP_BRANCH' in old:
                        # The marker is inside the gold expression, not the salary block.
                        return replace_body(old, 'gold', lambda inner: branch(inner, 'value = 0'))
                    hit = re.search(r'\bgold\s*=\s*(-?[\d.]+)', old)
                    if hit:
                        gold = block('gold', branch('value = ' + hit[1], 'value = 0'))
                        return old[:hit.start()] + gold + old[hit.end():]
                    if span(old, 'gold'):
                        return replace_body(old, 'gold', lambda inner: branch(inner, 'value = 0'))
                    return old
                body = replace_body(body, prop, money)
            for hook in ['received', 'revoked', 'invalidated', 'vacated']:
                action = ''
                held_vacancy = f'kehillah_employment_{k}_held_vacancy'
                if hook == 'received':
                    # 2026-12-01 (Daniel): no reassignment cooldown; a dismissed resident can work again at once.
                    action += 'scope:employee ?= { remove_variable = kehillah_post_assignment_cooldown }\n'
                else:
                    action += 'scope:employee ?= { kehillah_employment_clear_badges_effect = yes '
                    if hook in ['invalidated', 'vacated']:
                        action += 'remove_variable = kehillah_post_assignment_cooldown '
                    action += '}\n'
                action += 'scope:liege ?= {\n'
                if hook in ['received', 'vacated']:
                    action += f'kehillah_employment_release_vacancy_effect = {{ HELD_VACANCY = {held_vacancy} }}\n'
                elif hook == 'revoked':
                    action += f'kehillah_employment_hold_vacancy_effect = {{ HELD_VACANCY = {held_vacancy} }}\n'
                action += 'trigger_event = kehillah_employment.1\n}'
                body = replace_body(body, 'on_court_position_' + hook,
                                    lambda old, action=action: append_once(old, 'if = { limit = { kehillah_employment_enabled_trigger = yes }\n' + action + '\n}'))
            text = text[:a] + body + text[b:]
        if text != original:
            save_text(path, text, encoding='utf-8-sig', newline='\n')
    assert seen == set(targets), set(targets) - seen


def built(role):
    parts = ['domicile ?= { has_domicile_building_or_higher = ' + b + ' }' for b in role['buildings']]
    out = parts[0] if len(parts) == 1 else 'OR = { ' + ' '.join(parts) + ' }'
    return out + (' ' + role['requires'] if role.get('requires') else '')


def patch_block(path, key, new, trigger=False):
    p = ROOT / path
    text = p.read_text(encoding='utf-8-sig')
    def wrap(old):
        if trigger:
            # Idempotent trigger equivalent of a value/effect branch.
            if '# KE_EMP_TRIGGER' in old:
                f = span(old, 'trigger_else')
                old = old[f[1]:f[2]]
            return '\n# KE_EMP_TRIGGER\ntrigger_if = { limit = { kehillah_employment_enabled_trigger = yes }\n' + new + '\n}\ntrigger_else = {\n' + old.strip() + '\n}\n'
        return branch(old, new)
    save_text(p, replace_body(text, key, wrap), encoding='utf-8-sig', newline='\n')


def patch_vacancy_alert():
    """The vacant-post alert fires for every role; give the communal offices its text and click too."""
    offices = [r for r in ROLES if not r['position'].startswith('kehillah_business_')]
    def fillable(r):
        return 'kehillah_employment_post_fillable_trigger = { JOB = ' + r['id'] + ' POSITION = ' + r['position'] + ' }'
    p = ROOT / 'common/scripted_triggers/kehillah_business_advice_triggers.txt'
    text = p.read_text(encoding='utf-8-sig')
    if 'kehillah_employment_post_fillable_trigger' not in text:
        text = text.rstrip() + """
# A built, vacant post that a courtier can take. JOB = employment role id, POSITION = its court position.
kehillah_employment_post_fillable_trigger = {
\tkehillah_employment_$JOB$_built_trigger = yes
\tNOT = { employs_court_position = $POSITION$ }
\tany_courtier = { can_be_employed_as = $POSITION$ }
}
"""
        save_text(p, text)
    p = ROOT / 'common/scripted_effects/kehillah_business_advice_effects.txt'
    text = p.read_text(encoding='utf-8-sig')
    lines = ['\telse_if = { limit = { ' + fillable(r) + ' } open_appoint_court_position_window = ' + r['position'] + ' }' for r in offices]
    missing = [l for l in lines if l not in text]
    if missing:
        save_text(p, replace_body(text, 'kehillah_business_alert_appoint_effect', lambda old: old.rstrip() + '\n' + '\n'.join(missing) + '\n'))
    p = ROOT / 'common/customizable_localization/kehillah_business_advice_custom_loc.txt'
    text = p.read_text(encoding='utf-8-sig')
    lines = ['\ttext = { trigger = { ' + fillable(r) + ' } localization_key = kehillah_vacancy_' + r['id'] + '_opportunity }' for r in offices]
    missing = [l for l in lines if l not in text]
    if missing:
        fallback = next(l for l in text.splitlines() if 'kehillah_business_advice_no_operator fallback = yes' in l)
        save_text(p, text.replace(fallback, '\n'.join(missing) + '\n' + fallback, 1))
    p = ROOT / 'localization/english/kehillah_business_advice_l_english.yml'
    text = p.read_text(encoding='utf-8-sig')
    lines = [' kehillah_vacancy_' + r['id'] + '_opportunity:0 "Someone at court can fill the vacant post of #high $' + r['position'] + '$#!."' for r in offices]
    missing = [l for l in lines if l not in text]
    if missing:
        save_text(p, text.rstrip() + '\n' + '\n'.join(missing) + '\n')


def job_tooltip_texts(loc):
    """The job row's tooltips, as the leader's Custom() texts (2026-12-24).

    A text looked up by name inside a tooltip knows neither the window nor its character, so every
    number in it was blank and each frame of hovering logged errors. In a Custom() text ROOT is the
    leader. A text inside such a text is blank again, so a filled post has one flat text.
    """
    custom = ''
    for role in ROLES:
        k = role['id']
        factors, supply = f'kehillah_employment_{k}_gold_factors', f'kehillah_wp_{k}_input_gold_line'
        for key in loc:
            if re.fullmatch(rf'kehillah_employment_{k}_(tt|gold_factors)|kehillah_wp_{k}_(input_\d+_tt|input_gold_line)', key):
                loc[key] = loc[key].replace('DomicileWindow.GetCharacter', 'ROOT.Char')
        filled = f'trigger = {{ employs_court_position = {role["position"]} }}'
        always = 'trigger = { always = yes }'
        for kind, base, extra in [('Tip', f'kehillah_employment_{k}_tt', factors),
                                  ('Inputs', f'kehillah_wp_{k}_inputs_tt', supply),
                                  ('Supply', 'kehillah_wp_nothing', supply)]:
            texts = ''
            if kind == 'Inputs' and loc.get(base):
                texts += 'text = { trigger = { NOT = { exists = domicile.domicile_location.barony.trade_market } } localization_key = kehillah_wp_input_no_market }\n'
            if kind != 'Supply' and not loc.get(base):
                base, extra = 'kehillah_wp_nothing', ''
            if loc.get(extra):
                key = extra
                if kind != 'Supply':
                    key = base + '_filled'
                    loc[key] = f'${base}$${extra}$'
                texts += f'text = {{ {filled} localization_key = {key} }}\n'
            custom += block(f'KehillahJob{kind}_{k}', f'type = character\n{texts}text = {{ {always} localization_key = {base} fallback = yes }}')
    loc['kehillah_wp_nothing'] = '#weak #!'
    return custom


def integrate():
    # Keep the proven integer-goods backend. Its old income/XP bonuses are removed
    # immediately after refresh, before the new ledger is applied.
    path = ROOT / 'common/scripted_effects/kehillah_business_effects.txt'
    text = path.read_text(encoding='utf-8-sig')
    text = replace_body(text, 'kehillah_business_clear_income_effect', lambda old: append_once(old, 'kehillah_employment_clear_income_effect = yes'))
    text = replace_body(text, 'kehillah_business_refresh_effect', lambda old: append_once(old,
        'if = { limit = { kehillah_employment_enabled_trigger = yes } kehillah_employment_refresh_effect = yes }'))
    save_text(path, text, encoding='utf-8-sig', newline='\n')
    patch_block('common/script_values/kehillah_script_values.txt', 'kehillah_prosperity_baseline_value', 'value = kehillah_employment_baseline_value')
    for key, value in [('kehillah_offices_stability_value', 'stability'), ('kehillah_offices_greatness_value', 'greatness')]:
        patch_block('common/script_values/kehillah_communal_office_values.txt', key, 'value = kehillah_employment_' + value + '_value')
    for key in ['kehillah_post_tutor_institution_value', 'kehillah_post_provisioner_institution_value']:
        patch_block('common/script_values/kehillah_posts_values.txt', key, 'value = 0')
    jobs_ready = 'OR = { ' + ' '.join('AND = { kehillah_employment_' + r['id'] + '_built_trigger = yes NOT = { employs_court_position = ' + r['position'] + ' } any_courtier = { can_be_employed_as = ' + r['position'] + ' } }' for r in ROLES) + ' }'
    vacancies = 'OR = { ' + ' '.join('AND = { kehillah_employment_' + r['id'] + '_built_trigger = yes NOT = { employs_court_position = ' + r['position'] + ' } }' for r in ROLES) + ' }'
    patch_block('common/scripted_triggers/kehillah_business_advice_triggers.txt', 'kehillah_business_staffing_advice_trigger', 'kehillah_business_advice_available_trigger = yes\n' + jobs_ready, trigger=True)
    patch_block('common/scripted_triggers/kehillah_business_advice_triggers.txt', 'kehillah_business_has_vacancy_trigger', vacancies, trigger=True)
    patch_block('common/scripted_triggers/kehillah_business_advice_triggers.txt', 'kehillah_business_unassigned_head_trigger', 'kehillah_business_worker_trigger = yes NOT = { kehillah_employment_occupied_trigger = yes }', trigger=True)
    patch_vacancy_alert()
    # New pane uses the established Community entry points and preserves shared UI edits.
    p = ROOT / 'gui/window_domicile.gui'
    text = p.read_text(encoding='utf-8-sig')
    marker = '\t\t\thbox = {\n\t\t\t\tspacing = 8\n\t\t\t\tbutton_standard = { size = { 244 28 } text = "kehillah_businesses_households"'
    if 'kehillah_employment_body = {' not in text:
        assert marker in text
        text = text.replace(marker, '\t\t\tkehillah_employment_body = { visible = "[GetScriptedGui(\'kehillah_employment_visible\').IsShown(GuiScope.SetRoot(DomicileWindow.GetCharacter.MakeScope).End)]" }\n\t\t\tvbox = {\n\t\t\t visible = "[Not(GetScriptedGui(\'kehillah_employment_visible\').IsShown(GuiScope.SetRoot(DomicileWindow.GetCharacter.MakeScope).End))]"\n' + marker, 1)
        text = text.replace('\t\t\t# 2026-11-29 live sweep: pins', '\t\t\t} # Legacy economy body\n\t\t\t# 2026-11-29 live sweep: pins', 1)
        save_text(p, text, encoding='utf-8-sig', newline='\n')


def reparent_scribes():
    source = ROOT / 'common/domiciles/buildings/kehillah_domicile_buildings.txt'
    text = source.read_text(encoding='utf-8-sig')
    clones = ''
    for old, new, parent in [('kehillah_sofer_workshop_01', 'kehillah_study_sofer_01', 'kehillah_beit_midrash_01'), ('kehillah_sofer_workshop_02', 'kehillah_study_sofer_02', 'kehillah_study_sofer_01')]:
        f = span(text, old)
        body = text[f[1]:f[2]]
        body = re.sub(r'previous_building\s*=\s*\w+', 'previous_building = ' + parent, body, count=1)
        body = replace_body(body, 'can_construct', lambda oldbody: append_once(oldbody, 'kehillah_employment_enabled_trigger = yes\nNOT = { domicile ?= { has_domicile_building_or_higher = kehillah_sofer_workshop_01 } }'))
        if 'allowed_domicile_types' not in body:
            body = '\nallowed_domicile_types = { kehillah_quarter }\n' + body
        # Strip the old gate marker inherited on repeat generation.
        body = body.replace('trigger_if = { limit = { kehillah_employment_enabled_trigger = yes } always = no }', '')
        clones += block(new, body)
    write('common/domiciles/buildings/kehillah_employment_buildings.txt', clones)
    for old in ['kehillah_sofer_workshop_01', 'kehillah_sofer_workshop_02', 'kehillah_copyists_01']:
        f = span(text, old)
        body = text[f[1]:f[2]]
        restriction = 'domicile ?= { has_domicile_building_or_higher = kehillah_sofer_workshop_01 }' if old == 'kehillah_sofer_workshop_02' else 'always = no'
        if old == 'kehillah_sofer_workshop_01':
            body = re.sub(r'\n[ \t]*allowed_domicile_types\s*=\s*\{[^}]*\}', '', body)
        elif old == 'kehillah_sofer_workshop_02' and 'allowed_domicile_types' not in body:
            body = '\nallowed_domicile_types = { kehillah_quarter }\n' + body
        body = replace_body(body, 'can_construct', lambda oldbody: append_once(oldbody, 'trigger_if = { limit = { kehillah_employment_enabled_trigger = yes } ' + restriction + ' }'))
        text = text[:f[1]] + body + text[f[2]:]
    save_text(source, text, encoding='utf-8-sig', newline='\n')
    for path, key, new in [('common/scripted_triggers/kehillah_business_triggers.txt', 'kehillah_business_copyists_built_trigger', 'OR = { domicile ?= { has_domicile_building_or_higher = kehillah_study_sofer_02 } domicile ?= { has_domicile_building_or_higher = kehillah_sofer_workshop_02 } domicile ?= { has_domicile_building_or_higher = kehillah_copyists_01 } }'), ('common/script_values/kehillah_business_values.txt', 'kehillah_business_copyists_income_potential_value', 'value = 0.1 if = { limit = { domicile ?= { kehillah_sofer_facility_2_present_trigger = yes } } value = 0.25 }'), ('common/script_values/kehillah_business_values.txt', 'kehillah_business_copyists_output_potential_value', 'value = 0 if = { limit = { domicile ?= { kehillah_sofer_facility_2_present_trigger = yes } } value = 2 }')]:
        patch_block(path, key, new, trigger='trigger' in path)


def patch_localization():
    p = ROOT / 'localization/english/kehillah_employment_l_english.yml'
    loc = p.read_text(encoding='utf-8-sig')
    custompath = ROOT / 'common/customizable_localization/kehillah_employment_custom_loc.txt'
    custom = custompath.read_text(encoding='utf-8-sig')
    common = json.loads((ROOT / 'scripts/templates/kehillah_employment_localization.json').read_text(encoding='utf-8'))

    def sources(scope):
        # 2026-12-01 (Daniel): the same short, signed lines as the Stability tooltip.
        sv = lambda name, fmt='0': f"[{scope}.ScriptValue('kehillah_employment_{name}_value')|{fmt}]"
        return (f"Base: #P +[{scope}.ScriptValue('kehillah_prosperity_baseline_floor_value')|0]#!\\nTrades: #P +[{scope}.ScriptValue('kehillah_in_prosperity_trades_value')|0]#!\\nEmployment: #P +{sv('security')}#!"
                f"\\nHardship: #N −{sv('hardship')}#!\\nCharter and context: {sv('context', '+=0')}")
    pairs = [
      ('localization/english/kehillah_business_advice_l_english.yml', 'kehillah_business_economy_tt', 'KehillahEmploymentEconomyTooltip', 'character', "#T Affluence from the economy#!\\n" + sources('Character.MakeScope')),
      ('localization/english/kehillah_business_l_english.yml', 'kehillah_businesses_summary', 'KehillahEmploymentSummary', 'character', "Employment: [DomicileWindow.GetCharacter.MakeScope.ScriptValue('kehillah_employment_employed_value')|0] working · Manage community"),
    ]
    for path, key, func, scope, fresh in pairs:
        source = ROOT / path
        text = source.read_text(encoding='utf-8-sig')
        pattern = r'(?m)^ ' + re.escape(key) + r':0 (".*")$'
        match = re.search(pattern, text)
        assert match, key
        wrapper = f"[{('DomicileWindow.GetCharacter' if key == 'kehillah_businesses_summary' else 'Character')}.Custom('{func}')]"
        if json.loads(match[1]) != wrapper:
            text = re.sub(pattern, lambda m: ' ' + key + ':0 ' + json.dumps(wrapper), text)
            save_text(source, text, encoding='utf-8-sig', newline='\n')
        loc += ' ' + key + '_employment_new:0 ' + loc_quote(fresh) + '\n'
        custom += block(func, f'type = {scope}\ntext = {{ trigger = {{ always = yes }} localization_key = {key}_employment_new fallback = yes }}')
    for key, label in [('kehillah_study_sofer_01', 'Sofer’s Room'), ('kehillah_study_sofer_02', 'Scriptorium')]:
        loc += ' ' + key + ':0 ' + json.dumps(label,ensure_ascii=False) + '\n'
        loc += ' ' + key + '_domicile_building:0 ' + json.dumps(label,ensure_ascii=False) + '\n'
        loc += ' ' + key + '_domicile_building_desc:0 "A room in the Beit Midrash for the community’s scribes. Opens employment through the existing Sofer and Copyist roles."\n'
    for path in ['localization/english/kehillah_business_l_english.yml', 'localization/english/kehillah_business_advice_l_english.yml', 'localization/english/kehillah_communal_offices_l_english.yml']:
        source = ROOT / path
        text = source.read_text(encoding='utf-8-sig')
        text = text.replace('with a shared household livelihood or modest communal support.', 'with income and support governed by the selected community economy.')
        text = text.replace('Given to a household member, it also earns that family its livelihood.', 'Appoint a resident to operate the premises.')
        text = text.replace('Need more work for households?', 'Need more work for residents?')
        save_text(source, text,encoding='utf-8-sig',newline='\n')
    save_text(p, loc,encoding='utf-8-sig',newline='\n')
    save_text(custompath, custom,encoding='utf-8-sig',newline='\n')


def format_outputs():
    paths = [*ROOT.glob('common/**/kehillah_employment*.txt'), ROOT / 'events/kehillah_employment_events.txt', ROOT / 'gui/kehillah_employment.gui']
    paths += [ROOT / 'common/court_positions/types' / n for n in ['kehillah_business_positions.txt', 'kehillah_communal_offices.txt', 'kehillah_minor_positions.txt', 'kehillah_officers.txt']]
    paths += [ROOT / p for p in ['common/domiciles/buildings/kehillah_domicile_buildings.txt', 'common/scripted_triggers/kehillah_business_triggers.txt', 'common/scripted_triggers/kehillah_business_advice_triggers.txt', 'common/script_values/kehillah_business_values.txt', 'common/on_action/kehillah_mutual_aid_on_actions.txt', 'common/script_values/kehillah_breakdown_values.txt', 'common/script_values/kehillah_communal_office_values.txt', 'common/script_values/kehillah_domain_view_values.txt', 'common/script_values/kehillah_mutual_aid_values.txt', 'common/script_values/kehillah_posts_values.txt', 'common/script_values/kehillah_script_values.txt', 'common/scripted_effects/kehillah_business_effects.txt', 'common/scripted_effects/kehillah_household_economy_effects.txt', 'common/scripted_triggers/kehillah_mutual_aid_triggers.txt']]
    for p in paths:
        text = p.read_text(encoding='utf-8-sig')
        depth, lines = 0, []
        for line in text.splitlines():
            stripped = line.strip()
            masked = re.sub(r'"(?:[^"\\]|\\.)*"|#[^\n]*', '', stripped)
            indent = max(0, depth - (len(masked) - len(masked.lstrip('}'))))
            lines.append('\t' * indent + stripped if stripped else '')
            depth += masked.count('{') - masked.count('}')
        assert depth == 0, (p, depth)
        save_text(p, '\n'.join(lines) + '\n', encoding='utf-8-sig', newline='\n')


def brings(role, pillar):
    """Whether this job brings the pillar. A trade's Affluence is what it earns."""
    return bool(role[pillar] or (pillar == 'affluence' and earns(role)))


def generate():
    from kehillah_building_roles import has_parameter_expr
    # 2026-12-01 (Daniel): the employment economy is the only economy; the test
    # game rule is removed. The household-economy branches stay unreachable until removed.
    enabled = 'kehillah_employment_enabled_trigger = { always = yes }\n'
    triggers = enabled + block('kehillah_employment_has_job_trigger', 'OR = {\n' + '\n'.join('has_court_position = ' + r['position'] for r in ROLES) + '\n}')
    # 2026-12-01 (Daniel): enrolled yeshiva students and traders on a route are
    # occupied, not without work: no relief, no hardship, never auto-staffed.
    triggers += block('kehillah_employment_studying_or_trading_trigger',
                      'OR = {\nhas_variable = kehillah_yeshiva_enrolled\nexists = assigned_trade_route\n}')
    triggers += block('kehillah_employment_occupied_trigger',
                      'OR = {\nkehillah_employment_has_job_trigger = yes\nkehillah_employment_studying_or_trading_trigger = yes\n}')
    # Communal officials draw a salary; tradespeople live from their earnings.
    triggers += block('kehillah_employment_salaried_job_trigger',
                      'OR = {\n' + '\n'.join('has_court_position = ' + r['position'] for r in ROLES if not earns(r)) + '\n}')
    # 2026-12-27 (pillar budgets): which budget pays each of them (scripts/kehillah_budget.py).
    for pillar in BUDGET_PILLARS:
        triggers += block(f'kehillah_budget_{pillar}_post_trigger',
                          'OR = {\n' + '\n'.join('has_court_position = ' + r['position'] for r in ROLES
                                                  if not earns(r) and budget_of(r) == pillar) + '\n}')
        # Everyone else whose work brings this pillar: a raise is paid to them too (2026-12-29).
        triggers += block(f'kehillah_budget_{pillar}_other_trigger',
                          'OR = {\n' + '\n'.join('has_court_position = ' + r['position'] for r in ROLES
                                                  if brings(r, pillar) and (earns(r) or budget_of(r) != pillar)) + '\n}')
    values = f'''# Employment economy, community leader scope unless marked.
kehillah_employment_wage_month = {WAGE_MONTH}
kehillah_employment_upkeep_month = 0.004
kehillah_employment_relief_month = 0.012
kehillah_employment_trade_local_custom_month = 0.16
''' + '''kehillah_employment_productivity_value = {
 value = 1
 if = { limit = { primary_title ?= { has_variable = kehillah_employment_funding } }
  value = primary_title.var:kehillah_employment_funding multiply = 0.5 add = 0.5
 }
 min = 0.5 max = 1
}
'''
    # Coarse, source-backed market needs; absence is explicitly uncertain (0.75).
    for key, categories in MARKET_INPUTS.items():
        content = 'value = 1\n'
        if categories:
            content = 'value = 0.75\nif = { limit = { exists = domicile.domicile_location.barony.trade_market }\nvalue = 1\n'
            for category_index, category in enumerate(categories):
                penalty = (round((category_index + 1) * 500 / len(categories)) - round(category_index * 500 / len(categories))) / 1000
                content += ('if = { limit = { domicile.domicile_location.barony.trade_market = { '
                            'trade_category_unfulfilled_need = { target = trade_good_category:trade_category_' + category + ' value >= 1 } } } subtract = ' + format(penalty, '.3f') + ' }\n')
            content += '}\nmin = 0.5 max = 1'
        values += block('kehillah_employment_supply_' + key + '_value', content)
    for w in WORKSHOP_BY_ID.values():
        # Full effectiveness only while the workshop's need is met, which shows as
        # its output on the quarter's province (live probe 2026-12-01). Without
        # the building (no worker yet) the job is idle anyway.
        content = 'value = 0.5\n'
        for tier, building in reversed(list(enumerate(w['domicile']))):
            head = 'if' if tier == len(w['domicile']) - 1 else 'else_if'
            content += (f'{head} = {{ limit = {{ domicile ?= {{ has_domicile_building_or_higher = {building} }} '
                        f'domicile.domicile_location ?= {{ production_of_trade_good_type = {{ target = trade_good_type:trade_good_{w["output"]} '
                        f'value >= {w["output_amount"][tier]} }} }} }} value = 1 }}\n')
        content += 'min = 0.5 max = 1'
        values += block('kehillah_employment_supply_workshop_' + w['key'] + '_value', content)
    # Services and builders make no good to read back, so they read the town
    # market's shortage of each specific input (kehillah_trades_catalog.json).
    for key, inputs in SERVICE_INPUTS.items():
        content = 'value = 0.75\nif = { limit = { exists = domicile.domicile_location.barony.trade_market }\nvalue = 1\n'
        for good, _ in inputs:
            trig = 'trade_category_unfulfilled_need' if good.startswith('trade_category_') else 'trade_good_unfulfilled_need'
            target = ('trade_good_category:' if good.startswith('trade_category_') else 'trade_good_type:') + good
            content += (f'if = {{ limit = {{ domicile.domicile_location.barony.trade_market = {{ {trig} = '
                        f'{{ target = {target} value >= 1 }} }} }} subtract = {0.5 / len(inputs):g} }}\n')
        content += '}\nmin = 0.5 max = 1'
        values += block('kehillah_employment_supply_service_' + key + '_value', content)
    modifiers = ''
    loc = {}
    custom = block('KehillahEmploymentWorkerState', """type = character
text = { trigger = { kehillah_employment_has_job_trigger = yes } localization_key = kehillah_employment_employed_state }
text = { trigger = { NOT = { kehillah_business_worker_trigger = yes } } localization_key = kehillah_employment_dependent_state }
text = { trigger = { always = yes } localization_key = kehillah_employment_available_state fallback = yes }""")
    clear_badges = ''
    refresh_roles = ''
    practice = ''
    ai = ''
    summands = {key: [] for key in ['affluence', 'greatness', 'stability', 'gold', 'care', 'native_gold']}
    scripted_gui = block('kehillah_employment_visible', 'scope = character\nis_shown = { kehillah_employment_enabled_trigger = yes government_has_flag = government_is_kehillah }')
    # 2026-12-01 (Daniel): residents find their own work by default. Off means the
    # leader appoints everyone; manual appointments are never undone either way.
    scripted_gui += block('kehillah_employment_auto_staffing', '''scope = character
is_shown = { primary_title ?= { NOT = { has_variable = kehillah_employment_manual_staffing } } }
is_valid = { is_ai = no }
effect = {
 if = { limit = { primary_title ?= { has_variable = kehillah_employment_manual_staffing } }
  primary_title = { remove_variable = kehillah_employment_manual_staffing }
  kehillah_employment_auto_staff_effect = yes
 }
 else = { primary_title ?= { set_variable = kehillah_employment_manual_staffing } }
}''')
    office_by_id = {o['key']: o for o in json.loads((ROOT / 'scripts/kehillah_office_catalog.json').read_text(encoding='utf-8'))['offices']}
    for role in ROLES:
        k, pos = role['id'], role['position']
        exp = 'kehillah_employment_' + k + '_experience'
        triggers += block('kehillah_employment_' + k + '_built_trigger', built(role))
        triggers += block('kehillah_employment_' + k + '_staffed_trigger',
                          f'kehillah_employment_{k}_built_trigger = yes\nany_court_position_holder = {{ type = {pos} kehillah_business_worker_trigger = yes is_courtier_of = prev }}')
        values += block('kehillah_employment_' + k + '_experience_value', f'value = 0\nif = {{ limit = {{ has_variable = {exp} }} value = var:{exp} }}\nmin = 0 max = 100')
        # Learning speed uses the job family's second skill (2026-12-01, Daniel).
        values += block('kehillah_employment_' + k + '_growth_value',
                        f'value = 2\nadd = {{ value = {role["learn"]} divide = 10 max = 2 }}\n'
                        f'if = {{ limit = {{ has_trait = diligent }} add = 1 }}\nif = {{ limit = {{ has_trait = {role["good"]} }} add = 1 }}\n'
                        'if = { limit = { has_trait = lazy } subtract = 1 }\nif = { limit = { has_trait = impatient } subtract = 1 }\nmin = 1 max = 6')
        values += block(f'kehillah_employment_{k}_monthly_xp_value',
                        f'value = 100\nsubtract = kehillah_employment_{k}_experience_value\n'
                        f'min = 0\nmax = kehillah_employment_{k}_growth_value\ndivide = 3')
        # Every term carries a desc, so native breakdown tooltips (the court
        # window's aptitude and GetScriptValueBreakdown in the panel) list it.
        personal = personal_lines(role)
        values += block('kehillah_employment_' + k + '_personal_aptitude_value', 'value = 0\n' + personal + 'min = 0 max = 100')
        values += block('kehillah_employment_' + k + '_aptitude_value',
                        f'value = 0\nevery_court_position_holder = {{ type = {pos}\n'
                        + personal +  # in the holder's scope
                        '}\n' + premises_line(role, 'domicile') +
                        f'multiply = {{ value = kehillah_employment_supply_{role["supply"]}_value desc = kehillah_wp_bd_supplies }}\n'
                        # A salaried post answers to what its own budget paid last quarter.
                        f'multiply = {{ value = {"kehillah_employment_productivity_value" if earns(role) else f"kehillah_budget_{budget_of(role)}_work_value"} desc = kehillah_wp_bd_productivity }}\nmin = 0 max = 100')
        # These five Q bands match native aptitude breakpoints and do not multiply XP twice.
        values += block('kehillah_employment_' + k + '_quality_value', output_bands(f'kehillah_employment_{k}_aptitude_value'))
        if earns(role):
            values += gold_breakdown(role)
        base_income = f'kehillah_wp_{k}_base_income_value'
        from kehillah_workplace_ui import BUILDING_JOB_INCOME
        income_potential = role.get('income_potential') or role['gold'] or k in BUILDING_JOB_INCOME
        for term in ['gold', 'affluence', 'greatness', 'stability', 'care']:  # gold first: Affluence reads it
            base = role['stability'] if term == 'care' and role['family'] == 'care' else (0 if term == 'care' else role[term])
            scalar = base_income if term == 'gold' and income_potential else None
            body = (f'value = 0\nif = {{ limit = {{ kehillah_employment_{k}_staffed_trigger = yes }}\n'
                    f'add = {{ value = {scalar or base} desc = kehillah_wp_bd_base_{term} }}\n'
                    f'multiply = {{ value = kehillah_employment_{k}_quality_value desc = kehillah_wp_bd_effectiveness }}\n}}')
            if term == 'gold' and earns(role):
                # 2026-12-24 (pillars step 2): good and bad business, and a trade that found
                # new buyers (kehillah_earnings_values.txt). One look at the leader's title.
                body = body[:-1] + (
                    f'if = {{ limit = {{ primary_title ?= {{ has_variable = kehillah_boon_fair var:kehillah_boon_fair = flag:{k} }} }} multiply = {{ value = kehillah_boon_factor desc = kehillah_wp_bd_boon }} }}\n'
                    f'if = {{ limit = {{ primary_title ?= {{ has_variable = kehillah_boon_work var:kehillah_boon_work = flag:{k} }} }} multiply = {{ value = kehillah_boon_factor desc = kehillah_wp_bd_boon }} }}\n'
                    'if = { limit = { primary_title ?= { OR = { has_variable = kehillah_earnings has_variable = kehillah_earnings_standing } } } multiply = { value = kehillah_earnings_mult_value desc = kehillah_wp_bd_times } }\n}')
            if term == 'affluence' and earns(role):
                # 2026-12-01 (Daniel): a commercial job's Affluence is what it earns,
                # 100 points per gold a month, so its tier, the worker's skill and
                # experience and its supplies all count (gold already carries quality).
                base = 1
                body = (f'value = 0\nadd = {{ value = kehillah_employment_{k}_gold_value multiply = 100 desc = kehillah_wp_bd_earnings }}')
            if term in BUDGET_PILLARS and base:
                # A raised budget lifts its own pillar from every job, whoever pays the worker
                # (Daniel, 2026-12-29).
                body += (f'\nif = {{ limit = {{ kehillah_budget_{term}_paid_value > 1 }} '
                         f'multiply = {{ value = kehillah_budget_{term}_zeal_value desc = kehillah_wp_bd_good_pay }} }}')
            name = f'kehillah_employment_{k}_{term}_value'
            values += block(name, body)
            if scalar or base:
                summands[term].append(name)
        if earns(role):
            # Gross earnings are three times the communal tax: the household keeps
            # 1.7 of it after taxes (1) and ma'aser (0.3, a tenth of gross).
            values += block(f'kehillah_employment_{k}_household_value',
                            f'value = 0\nadd = {{ value = kehillah_employment_{k}_gold_value multiply = 1.7 desc = kehillah_wp_bd_household }}')
        # Retained old native gold is cancelled once, rather than paid a second time.
        native_levels = None
        if k in office_by_id and office_by_id[k]['kind'] == 'gold':
            native_levels = [.03 * (i + 1) for i in range(5)]
        if k == 'shochet':
            native_levels = [.05 * (i + 1) for i in range(5)]
        if native_levels:
            # Cancel the gold CK3 actually grants at the holder's personal aptitude.
            values += block(f'kehillah_employment_{k}_holder_aptitude_value',
                            f'value = 0\nevery_court_position_holder = {{ type = {pos} '
                            f'add = kehillah_employment_{k}_personal_aptitude_value }}')
            body = f'value = 0\nif = {{ limit = {{ employs_court_position = {pos} }}\nvalue = {native_levels[0]}\n'
            for i, threshold in enumerate([80, 60, 40, 20]):
                body += f'{"if" if i == 0 else "else_if"} = {{ limit = {{ kehillah_employment_{k}_holder_aptitude_value >= {threshold} }} value = {native_levels[4-i]:.6g} }}\n'
            values += block(f'kehillah_employment_{k}_native_gold_value', body + '}')
            summands['native_gold'].append(f'kehillah_employment_{k}_native_gold_value')
        for grade in ['novice', 'experienced', 'master']:
            mid = f'kehillah_employment_{k}_{grade}'
            modifiers += block(mid, f'icon = {role["skill"]}_positive')
            loc[mid] = grade.title() + ' ' + role['worker_label']
            loc[mid + '_desc'] = f"Professional experience as {role['worker_label']}. Practice improves aptitude; this badge adds no second output bonus. Experience remains when employment ends."
            clear_badges += f'if = {{ limit = {{ has_character_modifier = {mid} }} remove_character_modifier = {mid} }}\n'
        refresh_roles += f'''if = {{ limit = {{ kehillah_employment_{k}_staffed_trigger = yes }}
 every_court_position_holder = {{ type = {pos}
  if = {{ limit = {{ NOT = {{ has_variable = {exp} }} }}
   set_variable = {{ name = {exp} value = kehillah_post_{k}_experience_value }}
  }}
  if = {{ limit = {{ NOT = {{ var:kehillah_employment_job ?= flag:{k} }} }} kehillah_employment_clear_badges_effect = yes set_variable = {{ name = kehillah_employment_job value = flag:{k} }} }}
'''
        related = [r for r in ROLES if r != role and r['family'] == role['family']]
        seed = 'value = 0 ' + ' '.join('min = kehillah_employment_' + r['id'] + '_experience_value' for r in related) + ' multiply = 0.25 max = 20'
        legacy_seed = f'value = kehillah_post_{k}_experience_value' if role['kind'] == 'business' else 'value = 0'
        refresh_roles = refresh_roles.replace(f'value = kehillah_post_{k}_experience_value', 'value = { ' + seed + ' min = { ' + legacy_seed + ' } }')
        # Legacy five and offices have no old business-specific XP value: start at 0.
        if role['kind'] != 'business':
            refresh_roles = refresh_roles.replace(f'value = kehillah_post_{k}_experience_value', 'value = 0')
        for i, (grade, minimum) in enumerate([('master', 80), ('experienced', 32), ('novice', 0)]):
            mid = f'kehillah_employment_{k}_{grade}'
            refresh_roles += f'{"if" if i == 0 else "else_if"} = {{ limit = {{ kehillah_employment_{k}_experience_value >= {minimum} }}\nif = {{ limit = {{ NOT = {{ has_character_modifier = {mid} }} }} kehillah_employment_clear_badges_effect = yes add_character_modifier = {mid} set_variable = {{ name = kehillah_employment_job value = flag:{k} }} }}\n}}\n'
        refresh_roles += '}\n}\n'
        practice += f'''if = {{ limit = {{ kehillah_employment_{k}_staffed_trigger = yes }}
 every_court_position_holder = {{ type = {pos}
  if = {{ limit = {{ NOT = {{ has_variable = kehillah_employment_practiced }} }}
   set_variable = {{ name = kehillah_employment_practiced value = yes days = 80 }}
   set_variable = {{ name = {exp} value = {{ value = kehillah_employment_{k}_experience_value add = kehillah_employment_{k}_growth_value max = 100 }} }}
  }}
 }}
}}
'''
        # 2026-12-19 (Sura analysis): a Gaon heads his own academy; the post
        # is not filled under him. (The generated file was patched to match;
        # this script was not re-run.)
        gaon_gate = ' NOT = {{ kehillah_is_gaon_trigger = yes }}'.format() if k == 'rosh_yeshiva' else ''
        staffing = f'''if = {{ limit = {{ kehillah_employment_{k}_built_trigger = yes{gaon_gate} }}
 kehillah_employment_fill_vacancy_effect = {{ POSITION = {pos} HELD_VACANCY = kehillah_employment_{k}_held_vacancy }}
}}
'''
        # 2026-12-29 (Daniel): the Sofer before the trades. Workers run out before
        # the end of this list, and without a Sofer a community cannot copy books.
        ai = staffing + ai if k == 'sofer' else ai + staffing
        scripted_gui += block(f'kehillah_employment_{k}_visible', f'scope = character\nis_shown = {{ kehillah_employment_enabled_trigger = yes kehillah_employment_{k}_built_trigger = yes }}')
        scripted_gui += block(f'kehillah_employment_{k}_unbuilt', f'scope = character\nis_shown = {{ NOT = {{ kehillah_employment_{k}_built_trigger = yes }} }}')
        custom += block('KehillahEmployment' + k.title() + 'State', f'''type = character
text = {{ trigger = {{ employs_court_position = {pos} }} localization_key = kehillah_employment_{k}_occupied }}
text = {{ trigger = {{ always = yes }} localization_key = kehillah_employment_vacant fallback = yes }}''')
        loc[f'kehillah_employment_{k}_occupied'] = f"[DomicileWindow.GetCharacter.GetCharacterEmployedAs('{pos}').GetShortUIName]"
        loc[f'kehillah_employment_{k}_detail'] = f"{role['family'].title()} · Income [DomicileWindow.GetCharacter.MakeScope.ScriptValue('kehillah_employment_{k}_gold_value')|2] [gold_i]/month"
        # 2026-12-01 (Daniel): short, data-led, vanilla-style job tooltip.
        sv_ = lambda name, fmt: f"[DomicileWindow.GetCharacter.MakeScope.ScriptValue('kehillah_employment_{k}_{name}')|{fmt}]"
        tt = f"#T {role['title']}#!\\n#weak {role['premises']}#!\\n[{role['skill']}|E], learns with [{role['learn']}|E]"
        # 2026-12-02: what the workshop buys and makes, from the district mirror;
        # the old catch-all "parent-track production supplies" text is gone.
        shop = workshop_of(pos)
        inputs = role_inputs(role)
        if inputs:
            tt += f"\\nNeeds {', '.join(inputs)} from the market"
        if shop and shop.get('output'):
            tt += f"\\nMakes {good_name(shop['output'])}"
        tt += '\\n'
        if earns(role):
            tt += (f"\\nCommunal tax: #P +{sv_('gold_value', '2')}#! [gold_i]/month"
                   f"\\nHousehold keeps: {sv_('household_value', '2')} [gold_i]/month")
        else:
            tt += (f"\\nSalary: [DomicileWindow.GetCharacter.MakeScope.ScriptValue('kehillah_budget_{budget_of(role)}_wage_value')|3] [gold_i]/month"
                   f" from the {budget_of(role).title()} budget")
        for term, name in [('affluence', 'Affluence'), ('greatness', 'Greatness'), ('stability', 'Stability')]:
            if role[term] or (term == 'affluence' and earns(role)):
                tt += f"\\n{name}: #P +{sv_(term + '_value', '0')}#!"
        if earns(role):
            base_gold = f"[DomicileWindow.GetCharacter.MakeScope.ScriptValue('kehillah_wp_{k}_base_income_value')|2]"
            tt += f"\\nBase gold: {base_gold} [gold_i]/month"
            factors_key = f'kehillah_employment_{k}_gold_factors'
            factors = '\\n#weak Changes as a share of base gold#!'
            for factor, label in [('aptitude', 'Aptitude'), ('premises', 'Premises'),
                                  ('funding', 'Funding'), ('supply', 'Missing inputs')]:
                if factor == 'premises' and not premises_line(role, 'domicile'):
                    continue
                if factor == 'supply' and not inputs:
                    continue
                factors += f"\\n{label} {sv_(factor + '_gold_pct_value', '+=2')}%"
            loc[factors_key] = factors
        loc[f'kehillah_employment_{k}_tt'] = tt
        loc[f'kehillah_employment_{k}_plan'] = role['title'] + ' · ' + role['premises']
    # Each staffed job is one named line, so a native breakdown tooltip of the
    # total lists who contributes what (2026-12-01).
    position_of = {r['id']: r['position'] for r in ROLES}
    for term, names in summands.items():
        lines = []
        for name in names:
            k = name[len('kehillah_employment_'):-len('_' + term + '_value')]
            if k in position_of and term != 'native_gold':
                lines.append(f'if = {{ limit = {{ kehillah_employment_{k}_staffed_trigger = yes }} '
                             f'add = {{ value = {name} desc = {position_of[k]} }} }}')
            else:
                lines.append('add = ' + name)
        values += block('kehillah_employment_' + term + '_value', 'value = 0\n' + '\n'.join(lines))
    from kehillah_workplace_ui import build as build_workplaces
    workplace_ui = build_workplaces(ROLES)
    values += workplace_ui['values']
    scripted_gui += workplace_ui['guis']
    custom += workplace_ui['custom']
    # A worker's trade by its post's name, for a message.
    custom += block('KehillahTradeName', 'type = character\n' + ''.join(
        f'text = {{ trigger = {{ has_court_position = {r["position"]} }} localization_key = {r["position"]} }}\n' for r in ROLES if earns(r))
        + 'text = { trigger = { always = yes } localization_key = kehillah_trade_name_other fallback = yes }\n')
    loc.update(workplace_ui['loc'])
    custom += job_tooltip_texts(loc)
    write('common/scripted_triggers/kehillah_employment_triggers.txt', triggers)
    write('common/scripted_guis/kehillah_employment_gui.txt', scripted_gui)
    write('common/customizable_localization/kehillah_employment_custom_loc.txt', custom)
    # Legacy (before 2026-12-08): the whole tax total was split into anonymous
    # power-of-two pieces, all labelled "Employment operating income". Still
    # defined and still cleared so saves that carry them are cleaned up; no
    # longer applied.
    for sign in ['plus', 'minus']:
        for bit in BITS:
            modifiers += block(f'kehillah_employment_income_{sign}_{bit}', f'domicile_monthly_gold_add = {bit / 1000 * (1 if sign == "plus" else -1):g}')
            label = ('Work income rounding' if bit < 5 else
                     'Staffed workplace income' if sign == 'plus' else 'Work income adjustment')
            key = f'kehillah_employment_income_{sign}_{bit}'
            loc[key] = f"[Concept('kehillah_work_income', '{label}')|E]"
            loc[key + '_desc'] = '$game_concept_kehillah_work_income_desc$'
    # 2026-12-08: the domicile income tooltip names where the money comes from.
    # 2026-12-30: one modifier, kehillah_communal_taxes_modifier, scaled by the
    # sum of every workplace; its scale value names each workplace. Officers whose
    # court position already grants native gold (shown under the officer's own
    # name) are taken off in one line.
    # The table modifiers of 2026-12-08, one for every amount, stay defined only
    # so that kehillah_employment_clear_legacy_income_effect can take them off
    # leaders in older saves. Nothing grants them.
    from kehillah_workplace_ui import group_roles, GROUPS
    native_ids = {n[len('kehillah_employment_'):-len('_native_gold_value')] for n in summands['native_gold']}
    tax_groups = {key: [r['id'] for r in members if r['id'] in native_ids] for key, members in group_roles(ROLES).items()}
    assert {n for ns in tax_groups.values() for n in ns} == native_ids, 'an officer with native gold has no workplace'
    tax_mods = []  # every table modifier, for the legacy clear effect
    lines = ''
    for key in tax_groups:
        lines += (f'if = {{ limit = {{ kehillah_wp_{key}_gold_value > 0 }} '
                  f'add = {{ value = kehillah_wp_{key}_gold_value desc = kehillah_communal_taxes_from_{key} }} }}\n')
        loc[f'kehillah_communal_taxes_from_{key}'] = GROUPS[key][0]
    values += block('kehillah_communal_taxes_value', 'value = 0\n' + lines
                    + 'if = { limit = { kehillah_employment_native_gold_value > 0 } '
                      'subtract = { value = kehillah_employment_native_gold_value desc = kehillah_communal_taxes_officers } }')
    modifiers += block('kehillah_communal_taxes_modifier', 'icon = stewardship_positive\ndomicile_monthly_gold_add = 1\n'
                       'scale = {\nvalue = kehillah_communal_taxes_value\ndesc = kehillah_communal_taxes_scale_desc\n'
                       'display_mode = scaled\nshow_base_value = no\n}')
    loc['kehillah_communal_taxes_modifier'] = "[Concept('kehillah_work_income', 'Communal Taxes')|E]"
    loc['kehillah_communal_taxes_modifier_desc'] = 'What the staffed workplaces of the Quarter pay the community each month.'
    loc['kehillah_communal_taxes_scale_desc'] = 'All workplaces'
    loc['kehillah_communal_taxes_officers'] = 'Paid through officers’ posts, listed under their names'
    for key, natives in tax_groups.items():
        label = GROUPS[key][0]
        for sign in (['plus', 'minus'] if natives else ['plus']):
            for unit, top, scale in [('gold', TAX_WHOLE_MAX, 1), ('cents', 99, 100)]:
                for n in range(1, top + 1):
                    mid = f'kehillah_communal_tax_{key}_{sign}_{unit}_{n}'
                    amount = n / scale * (1 if sign == 'plus' else -1)
                    modifiers += block(mid, f'domicile_monthly_gold_add = {amount:.2f}')
                    tax_label = f'Communal taxes: {label}' if sign == 'plus' else f"{label}: officers’ fees listed above"
                    loc[mid] = f"[Concept('kehillah_work_income', '{tax_label}')|E]"
                    tax_mods.append(mid)
    write('common/modifiers/kehillah_employment_modifiers.txt', modifiers)
    legacy = [f'kehillah_employment_income_{sign}_{bit}' for sign in ['plus', 'minus'] for bit in BITS]
    clear_income = '\n'.join(f'if = {{ limit = {{ has_character_modifier = {m} }} remove_character_modifier = {m} }}' for m in legacy + tax_mods)
    apply_income = '''# Once for each leader: the fixed-amount modifiers of saves made before 2026-12-30.
kehillah_employment_clear_legacy_income_effect = {
 if = { limit = { NOT = { has_variable = kehillah_taxes_merged } }
  set_variable = kehillah_taxes_merged
''' + clear_income + '\n}\n}\n'
    apply_income += '''kehillah_employment_clear_income_effect = {
 kehillah_employment_clear_legacy_income_effect = yes
 if = { limit = { has_character_modifier = kehillah_communal_taxes_modifier } remove_character_modifier = kehillah_communal_taxes_modifier }
}
# The scale is measured when the modifier is given, so it is taken off and given again.
kehillah_employment_income_effect = {
 kehillah_employment_clear_income_effect = yes
 if = { limit = { NOT = { kehillah_communal_taxes_value = 0 } } add_character_modifier = kehillah_communal_taxes_modifier }
}
'''
    # Large common parts are hand-readable templates, still generated/idempotent.
    shared = (ROOT / 'scripts/templates/kehillah_employment_shared.txt').read_text(encoding='utf-8-sig')
    effects = apply_income + block('kehillah_employment_clear_badges_effect', clear_badges + 'remove_variable = kehillah_employment_job')
    effects += block('kehillah_employment_roles_refresh_effect', refresh_roles)
    effects += block('kehillah_employment_practice_effect', practice)
    # Quarterly: each trading household receives its own earnings (not from the
    # treasury). Leader scope, inside kehillah_employment_quarter_effect.
    household = ''.join(f'if = {{ limit = {{ kehillah_employment_{r["id"]}_staffed_trigger = yes }}\n'
                        f'every_court_position_holder = {{ type = {r["position"]} add_gold = {{ value = scope:ke_employer.kehillah_employment_{r["id"]}_household_value multiply = 3 }} }}\n}}\n'
                        for r in ROLES if earns(r))
    effects += block('kehillah_employment_household_pay_effect', household or 'debug_log = "no trades"')
    # 2026-12-24 (pillars step 2): a trade at work finds new buyers (kehillah_trade_boon_effect).
    effects += block('kehillah_trade_boon_pick_effect', 'random_list = {\n' + ''.join(
        f'10 = {{\ntrigger = {{\nkehillah_employment_{r["id"]}_staffed_trigger = yes\nprimary_title = {{\n'
        f'NOT = {{ AND = {{ has_variable = kehillah_boon_fair var:kehillah_boon_fair = flag:{r["id"]} }} }}\n'
        f'NOT = {{ AND = {{ has_variable = kehillah_boon_work var:kehillah_boon_work = flag:{r["id"]} }} }}\n}}\n}}\n'
        f'random_court_position_holder = {{ type = {r["position"]} save_scope_as = kehillah_boon_worker }}\n'
        f'primary_title = {{ set_variable = {{ name = kehillah_boon_$SLOT$ value = flag:{r["id"]} years = 5 }} }}\n}}\n'
        for r in ROLES if earns(r)) + '}\n')
    effects += block('kehillah_employment_auto_staff_effect', ai)
    write('common/scripted_effects/kehillah_employment_effects.txt', effects + shared)
    values += (ROOT / 'scripts/templates/kehillah_employment_values.txt').read_text(encoding='utf-8')
    write('common/script_values/kehillah_employment_values.txt', values)
    write('gui/kehillah_employment.gui', workplace_ui['gui'])
    loc.update(json.loads((ROOT / 'scripts/templates/kehillah_employment_localization.json').read_text(encoding='utf-8')))
    write('localization/english/kehillah_employment_l_english.yml', 'l_english:\n' + '\n'.join(' ' + k + ':0 ' + loc_quote(v) for k, v in loc.items()) + '\n')
    reparent_scribes()
    p = ROOT / 'common/scripted_triggers/kehillah_employment_triggers.txt'
    text = p.read_text(encoding='utf-8-sig')
    text = replace_body(text, 'kehillah_employment_sofer_built_trigger', lambda _: 'domicile ?= { kehillah_sofer_facility_1_present_trigger = yes }')
    save_text(p, text)
    patch_positions()
    integrate()
    from kehillah_workplace_ui import patch_window as patch_workplace_window
    patch_workplace_window()
    patch_localization()
    for building_file in (ROOT / 'common/domiciles/buildings').glob('kehillah*.txt'):
        content = building_file.read_text(encoding='utf-8-sig')
        content = re.sub(r'(?m)^(\s*)gold = ', r'\1treasury_or_gold = ', content)
        save_text(building_file, content, encoding='utf-8-sig')
    format_outputs()


if __name__ == '__main__':
    generate()
