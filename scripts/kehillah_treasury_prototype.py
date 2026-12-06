"""Build a disposable overlay for native Treasury probes; never mounts itself.
Usage: python scripts/kehillah_treasury_prototype.py ABSOLUTE_OUTPUT_DIRECTORY
Mount after this checkout in an isolated CK3 profile. Never use campaign saves.
"""
from pathlib import Path
import sys
ROOT = Path(__file__).resolve().parents[1]

def build(destination, with_treasury_flag=False):
    destination = Path(destination).resolve()
    if destination == ROOT or ROOT in destination.parents:
        raise ValueError('Prototype output must be outside the checkout')
    if destination.exists() and any(destination.iterdir()):
        raise ValueError('Use an empty disposable output directory')
    def write(name, text):
        path = destination / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding='utf-8-sig' if path.suffix == '.txt' else 'utf-8')
    government = (ROOT/'common/governments/kehillah_government.txt').read_text(encoding='utf-8-sig')
    assert government.count('government_rules = {') == 1
    government = government.replace('government_rules = {', 'government_rules = {\n\t\ttreasury = yes', 1)
    if with_treasury_flag:
        assert government.count('flags = {') == 1
        government = government.replace('flags = {', 'flags = {\n\t\tgovernment_has_treasury', 1)
    write('common/governments/kehillah_government.txt', government)
    write('common/modifiers/kehillah_treasury_probe_modifiers.txt', '''kehillah_treasury_probe_domicile = { domicile_monthly_gold_add = 1 }
kehillah_treasury_probe_salary = { monthly_treasury_from_salary_budget_base = 1 }
kehillah_treasury_probe_liege = { monthly_treasury_from_liege_add = 1 }
kehillah_treasury_probe_non_vassals = { monthly_treasury_from_non_vassals = 1 }
kehillah_treasury_probe_vassals = { monthly_treasury_from_vassals = 1 }
kehillah_treasury_probe_private = { monthly_income = 1 }
''')
    write('common/script_values/kehillah_treasury_probe_values.txt', '''kehillah_treasury_probe_gold_balance = { value = monthly_character_balance }
kehillah_treasury_probe_treasury_income = { value = monthly_character_treasury_income }
''')
    snapshot = """save_scope_value_as = { name = ke_probe_gold value = gold }
save_scope_value_as = { name = ke_probe_treasury value = treasury }
save_scope_value_as = { name = ke_probe_gold_balance value = monthly_character_balance }
save_scope_value_as = { name = ke_probe_treasury_income value = monthly_character_treasury_income }
debug_log_scopes = yes
"""
    actions = {
        1: snapshot,
        2: 'add_treasury = 10\n' + snapshot,
        3: 'pay_gold_to_treasury = { target = root value = 5 }\n' + snapshot,
        4: '''random_courtier = { save_scope_as = ke_treasury_worker save_scope_value_as = { name = ke_probe_worker_before value = gold } debug_log_scopes = yes }
if = { limit = { exists = scope:ke_treasury_worker } pay_treasury_to_gold = { target = scope:ke_treasury_worker value = 5 }
scope:ke_treasury_worker = { save_scope_value_as = { name = ke_probe_worker_after value = gold } debug_log_scopes = yes } }
''' + snapshot,
        5: 'add_character_modifier = kehillah_treasury_probe_domicile\n' + snapshot,
        6: 'remove_character_modifier = kehillah_treasury_probe_domicile\n' + snapshot,
        7: 'add_character_modifier = kehillah_treasury_probe_salary\n' + snapshot,
        8: 'remove_character_modifier = kehillah_treasury_probe_salary\n' + snapshot,
        9: 'add_character_modifier = kehillah_treasury_probe_liege\n' + snapshot,
        10: 'remove_character_modifier = kehillah_treasury_probe_liege\n' + snapshot,
        11: 'add_character_modifier = kehillah_treasury_probe_non_vassals\n' + snapshot,
        12: 'remove_character_modifier = kehillah_treasury_probe_non_vassals\n' + snapshot,
        13: 'add_character_modifier = kehillah_treasury_probe_vassals\n' + snapshot,
        14: 'remove_character_modifier = kehillah_treasury_probe_vassals\n' + snapshot,
        15: 'add_character_modifier = kehillah_treasury_probe_private\n' + snapshot,
        16: 'remove_character_modifier = kehillah_treasury_probe_private\n' + snapshot,
    }
    events = 'namespace = kehillah_treasury_probe\n'
    for number, effect in actions.items():
        effect = f'debug_log = KE_TREASURY_EVENT_{number}\n' + effect
        events += f'kehillah_treasury_probe.{number} = {{\n type = character_event\n hidden = yes\n immediate = {{\n{effect}\n}}\n}}\n'
    write('events/kehillah_treasury_probe_events.txt', events)
    write('descriptor.mod', 'name="Kehillah Treasury PROBE ONLY"\nsupported_version="1.21.*"\n')
    print(destination)

if __name__ == '__main__':
    import argparse
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('destination')
    parser.add_argument('--with-treasury-flag', action='store_true')
    args = parser.parse_args()
    build(args.destination, args.with_treasury_flag)
