"""Put the pointed hats in vanilla's headgear gene and in the barbershop's Headwear row.
Rerun after every CK3 patch.

Each is one vanilla file, so the mod ships copies with the hats added. The gene cannot live in a
file of our own: a second gene with the same name replaces the first. A gene with a name of our own
does load, but the game never tinted the hats while they were in one.
"""
import os, re
MOD = os.path.abspath(os.path.dirname(os.path.abspath(__file__)) + '/../..') + '/'
GAME = 'E:/Program Files (x86)/Steam/steamapps/common/Crusader Kings III/game/'
HATS = {'plain': 'Oil-Can Hat', 'soft': 'Soft Pointed Cap', 'knob': 'Knobbed Hat'}
ACC = 'm_headgear_kehillah_pointed_hat_'

def copy(rel, change):
    raw = open(GAME + rel, 'rb').read(); nl = '\r\n' if b'\r\n' in raw else '\n'
    s = change(raw.decode('utf-8-sig').replace('\r\n', '\n'))
    open(MOD + rel, 'wb').write(b'\xef\xbb\xbf' + s.replace('\n', nl).encode())

def gene(s):
    start = s.index('\n\t\theadgear = {') + 1; depth = 0
    for m in re.finditer(r'#[^\n]*|[{}]', s[start:]):
        depth += {'{': 1, '}': -1}.get(m[0], 0)
        if m[0] == '}' and depth == 0: end = start + m.start(); break
    index = max(int(x) for x in re.findall(r'\bindex\s*=\s*(\d+)', s[start:end])) + 1
    new = '\n\t\t\t# Jewish Communities: pointed hats (scripts/pointed_hat/build_barbershop.py). Only men are given them.\n'
    for i, h in enumerate(HATS): new += f'''			kehillah_pointed_hat_{h} = {{
				index = {index + i}
				male = {{
					1 = {ACC}{h}
				}}
				female = male
				boy = male
				girl = male
			}}
'''
    end = s.rindex('\n', 0, end) + 1                         # start of the closing line
    return s[:end] + new + '\t\t\t# Jewish Communities: end\n' + s[end:]

def row(s):
    old = '\tadd_accessory_modifiers = {\n\t\tgene = headgear\n\t\ttemplate = no_headgear\n\t}\n'
    assert s.count(old) == 1, 'vanilla changed its No Headwear entry: check this script'
    new = old + '\n\t# Jewish Communities: pointed hats (scripts/pointed_hat/build_barbershop.py)\n'
    for h in HATS: new += f'''	add_accessory_modifiers = {{
		gene = headgear
		template = kehillah_pointed_hat_{h}
		is_valid_custom = {{
			trigger_if = {{
				limit = {{ exists = root }}
				is_female = no
				is_adult = yes
			}}
			trigger_else = {{ scope:female = no }}
		}}
	}}
'''
    return s.replace(old, new + '\t# Jewish Communities: end\n')

copy('common/genes/06_genes_special_accessories_headgear.txt', gene)
copy('gfx/portraits/portrait_modifiers/00_custom_headgear.txt', row)
f = MOD + 'localization/english/kehillah_portrait_modifiers_l_english.yml'
keep = [l for l in open(f, encoding='utf-8-sig').read().splitlines() if 'pointed_hat' not in l]
keep += [f' PORTRAIT_MODIFIER_custom_headgear_{ACC}{h}: "{n}"' for h, n in HATS.items()]
open(f, 'w', encoding='utf-8-sig', newline='\n').write('\n'.join(keep) + '\n')
