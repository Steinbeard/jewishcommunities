"""Put the pointed hats in the barbershop's Headwear row. Rerun after every CK3 patch.

The row is one vanilla file, so the mod ships a copy of it with two changes: the hats are added
at the top, and "No Headwear" also takes off a pointed hat. Everything else is vanilla's text.
"""
import os
MOD = os.path.abspath(os.path.dirname(os.path.abspath(__file__)) + '/../..') + '/'
REL = 'gfx/portraits/portrait_modifiers/00_custom_headgear.txt'
VANILLA = 'E:/Program Files (x86)/Steam/steamapps/common/Crusader Kings III/game/' + REL
HATS = {'plain': 'Oil-Can Hat', 'soft': 'Soft Pointed Cap', 'knob': 'Knobbed Hat'}
SHADES = {'brown': 'Brown', 'dark': 'Dark Brown', 'grey': 'Grey', 'russet': 'Russet', 'tan': 'Tan', 'cream': 'Cream'}
raw = open(VANILLA, 'rb').read(); nl = '\r\n' if b'\r\n' in raw else '\n'; s = raw.decode('utf-8-sig').replace('\r\n', '\n')
old = '\tadd_accessory_modifiers = {\n\t\tgene = headgear\n\t\ttemplate = no_headgear\n\t}\n'
assert s.count(old) == 1, 'vanilla changed its No Headwear entry: check this script'
def entry(key, hat, valid):
    return f'''	{key} = {{
		dna_modifiers = {{
			accessory = {{ mode = add gene = headgear template = no_headgear value = 0 }}
			accessory = {{ mode = add gene = kehillah_pointed_hats {hat} }}
		}}
{valid}		weight = {{ base = 0 }}
	}}
'''
men = '''		is_valid_custom = {
			trigger_if = {
				limit = { exists = root }
				is_female = no
				is_adult = yes
			}
			trigger_else = { scope:female = no }
		}
'''
new = '\t# Jewish Communities: also takes off a pointed hat\n' + entry('no_headgear', 'template = no_pointed_hat value = 0', '')
new += '\n\t# Jewish Communities: pointed hats (scripts/pointed_hat/build_barbershop.py)\n'
new += ''.join(entry(f'pointed_hat_{h}_{c}', f'template = pointed_hat_{h} accessory = m_headgear_kehillah_pointed_hat_{h}_{c}', men) for h in HATS for c in SHADES)
new += '\t# Jewish Communities: end\n'
open(MOD + REL, 'wb').write(b'\xef\xbb\xbf' + s.replace(old, new).replace('\n', nl).encode())
f = MOD + 'localization/english/kehillah_portrait_modifiers_l_english.yml'
keep = [l for l in open(f, encoding='utf-8-sig').read().splitlines() if 'pointed_hat' not in l]
keep += [f' PORTRAIT_MODIFIER_custom_headgear_pointed_hat_{h}_{c}: "{hn}, {cn}"' for h, hn in HATS.items() for c, cn in SHADES.items()]
open(f, 'w', encoding='utf-8-sig', newline='\n').write('\n'.join(keep) + '\n')
