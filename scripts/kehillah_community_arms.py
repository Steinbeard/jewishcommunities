"""Community heraldry: eight regional styles, one source for all of it.

REGIONS says how a region's shields look. The named communities and the pools
that newly founded communities draw from are both written from it, so the two
always share a visual language. Run this file to rewrite:

    common/coat_of_arms/coat_of_arms/kehillah_*title_coas.txt   (named)
    common/coat_of_arms/coat_of_arms/kehillah_random_templates.txt
    common/coat_of_arms/template_lists/kehillah_*.txt           (founded)
    common/scripted_effects/kehillah_coa_refresh_effects.txt    (old saves)

common/scripted_effects/kehillah_coa_effects.txt picks the pool by location.
See docs/implementation/2026-12-25-regional-community-arms.md.
"""
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent
ARMS = 'common/coat_of_arms/coat_of_arms/'
LISTS = 'common/coat_of_arms/template_lists/'

# Lamps by region; every other name is vanilla's ce_<name>.dds.
LAMPS = {
    'round_lamp': 'ce_kehillah_menorah_curved.dds',
    'straight_lamp': 'ce_kehillah_menorah_angular.dds',
    'ringed_lamp': 'ce_kehillah_menorah_angular_tiered.dds',
    'flaming_lamp': 'ce_kehillah_menorah_temple.dds',
    'lamp': 'ce_menorah.dds',
    'doorway': 'ce_kehillah_doorway.dds',
    'crown_of_torah': 'ce_kehillah_crown_of_torah.dds',
}


def texture(name):
    return LAMPS.get(name, f'ce_{name}.dds')


def emblem(tex, color1, color2, *spots):
    """One colored_emblem; tex is a file name or a list reference."""
    ref = tex if tex.startswith('list ') else f'"{tex}"'
    lines = [f'\tcolored_emblem = {{\n\t\ttexture = {ref}',
             f'\t\tcolor1 = "{color1}"\n\t\tcolor2 = "{color2}"\n\t\tcolor3 = "{color2}"']
    lines += [f'\t\tinstance = {{ position = {{ {x} {y} }} scale = {{ {s} {s} }} }}' for x, y, s in spots]
    return '\n'.join(lines) + '\n\t}\n'


FULL = (0.5, 0.5, 1.0)


# Frames. Each takes the look's trim colours and returns its emblems.
def no_frame(trim):
    return ''


def lozenges(trim):
    """Strewn over the field. Not lilies: at map size any lily is a cross."""
    return emblem('ce_lozenge.dds', trim[0], trim[0], *((x, y, 0.2) for x, y in (
        (0.18, 0.16), (0.5, 0.1), (0.82, 0.16), (0.1, 0.46), (0.9, 0.46), (0.25, 0.74), (0.75, 0.74), (0.5, 0.9))))


def scalloped(trim):
    return emblem('ce_border_shield_engrailed_01.dds', trim[0], trim[0], FULL)


def chequered(trim):
    return emblem('ce_border_shield_compony.dds', trim[0], trim[1], FULL)


def gilt(trim):
    return emblem('ce_border_shield.dds', trim[0], trim[0], (0.5, 0.5, 1.16))


def star(trim):
    return emblem('ce_octogon_plain_frame.dds', trim[0], trim[1], (0.5, 0.47, 0.92))


def doorway(trim):
    return emblem(texture('doorway'), trim[0], trim[1], FULL)


def pearls(trim):
    return emblem('ce_doted_roundel_frame.dds', trim[0], trim[1], (0.5, 0.47, 0.9))


Y, W, R, B, G, K, P = 'yellow', 'white', 'red', 'blue', 'green', 'black', 'purple'
SOLID, PALE, BEND, CHEVRON = 'solid', 'vertical_split_01', 'diagonal_split_01', 'chevron_01'

# frame; charge centre and size; looks: name -> (pattern, field, field 2, trim,
# charge colour); charges: weights for newly founded communities. The lamp
# leads every pool with about six draws in ten.
REGIONS = {
    'ashkenaz': dict(
        frame=no_frame, y=0.5, size=0.82,
        looks={
            'red': (SOLID, R, K, (), Y), 'black': (SOLID, K, R, (), Y),
            'halves': (PALE, R, K, (), Y), 'bend': (BEND, R, K, (), Y),
            'red_silver': (SOLID, R, K, (), W), 'halves_silver': (PALE, K, R, (), W),
        },
        charges={'round_lamp': 6, 'scales': 1, 'lion_rampant': 1, 'tower': 1, 'star_06': 1}),
    'france': dict(
        frame=lozenges, y=0.47, size=0.6,
        looks={
            'blue': (SOLID, B, P, (Y,), Y), 'purple': (SOLID, P, B, (Y,), Y),
            'blue_silver': (SOLID, B, P, (Y,), W), 'purple_silver': (SOLID, P, B, (Y,), W),
            'halves': (PALE, B, P, (Y,), Y),
        },
        charges={'lamp': 6, 'grapes': 1, 'pomegranate': 1, 'lion_rampant': 1, 'harp': 1}),
    'england': dict(
        frame=scalloped, y=0.46, size=0.6,
        looks={
            'red': (SOLID, R, B, (W,), W), 'blue': (SOLID, B, R, (W,), W), 'black': (SOLID, K, B, (W,), W),
            'green': (SOLID, G, B, (W,), W), 'purple': (SOLID, P, B, (W,), W),
            'halves': (PALE, B, R, (W,), W), 'bend': (BEND, B, K, (W,), W), 'chevron': (CHEVRON, R, B, (W,), W),
        },
        charges={'lamp': 6, 'tower': 2, 'stag': 1, 'lion_passant': 1}),
    'sepharad': dict(
        frame=chequered, y=0.45, size=0.52,
        looks={
            'red': (SOLID, R, K, (Y, K), Y), 'green': (SOLID, G, R, (Y, R), Y), 'black': (SOLID, K, R, (Y, R), Y),
            'blue': (SOLID, B, R, (Y, R), Y), 'purple': (SOLID, P, R, (Y, R), Y),
            'red_silver': (SOLID, R, K, (W, K), W), 'green_silver': (SOLID, G, R, (W, R), W),
            'blue_silver': (SOLID, B, R, (W, R), W), 'black_silver': (SOLID, K, R, (W, R), W),
        },
        charges={'ringed_lamp': 6, 'castle': 1, 'pomegranate': 1, 'lion_passant': 1, 'tower': 1}),
    'romania': dict(  # Italy and Byzantium
        frame=gilt, y=0.46, size=0.62,
        looks={
            'red': (SOLID, R, P, (Y,), Y), 'purple': (SOLID, P, R, (Y,), Y), 'blue': (SOLID, B, P, (Y,), Y),
            'black': (SOLID, K, P, (Y,), Y), 'red_silver': (SOLID, R, P, (Y,), W),
            'purple_silver': (SOLID, P, R, (Y,), W), 'blue_silver': (SOLID, B, P, (Y,), W),
            'green_silver': (SOLID, G, P, (Y,), W),
        },
        charges={'flaming_lamp': 6, 'ship_mast': 1, 'grapes': 1, 'tree': 1, 'lion_passant': 1}),
    'maghreb': dict(
        frame=star, y=0.47, size=0.47,
        looks={
            'red': (SOLID, R, G, (G, W), W), 'black': (SOLID, K, G, (G, W), W), 'blue': (SOLID, B, G, (G, W), W),
            'purple': (SOLID, P, G, (G, W), Y), 'green': (SOLID, G, K, (K, W), W), 'blue_dark': (SOLID, B, K, (K, W), Y),
        },
        charges={'ringed_lamp': 6, 'hand': 2, 'star_08': 1, 'palm_tree': 1}),
    'levant': dict(  # Egypt, the Levant and Yemen
        frame=doorway, y=0.53, size=0.6,
        looks={
            'black_red': (SOLID, K, R, (R, Y), Y), 'blue_green': (SOLID, B, G, (G, W), W),
            'green_black': (SOLID, G, K, (K, W), W), 'red_black': (SOLID, R, K, (K, Y), Y),
            'red_green': (SOLID, R, G, (G, W), W), 'blue_black': (SOLID, B, K, (K, Y), Y),
            'green_red': (SOLID, G, R, (R, Y), Y), 'black_green': (SOLID, K, G, (G, W), W),
        },
        charges={'straight_lamp': 6, 'mena_rosette': 1, 'key': 1, 'palm_tree': 1, 'grain': 1}),
    'babylonia': dict(  # Babylonia, Persia and the roads east
        frame=pearls, y=0.47, size=0.6,
        looks={
            'green': (SOLID, G, K, (K, W), Y), 'red': (SOLID, R, K, (K, W), Y), 'blue': (SOLID, B, K, (K, W), Y),
            'purple': (SOLID, P, K, (K, W), Y), 'black_red': (SOLID, K, R, (R, W), Y),
            'black_blue': (SOLID, K, B, (B, W), Y), 'black_green': (SOLID, K, G, (G, W), Y),
        },
        charges={'lamp': 6, 'palm_tree': 1, 'tree': 1, 'grain': 1, 'persian_sun_lion': 1}),
}

# Named communities: region -> community -> (look, charge). Some charges carry
# a meaning; the rest are chosen to keep neighbours apart.
COMMUNITIES = {
    'ashkenaz': {
        'worms': ('red', 'round_lamp'), 'speyer': ('halves', 'round_lamp'), 'mainz': ('bend', 'scales'),
        'cologne': ('halves_silver', 'round_lamp'), 'praha': ('black', 'round_lamp'),
        'vienna': ('red_silver', 'round_lamp'),
        'regensburg': ('red', 'star_and_crescent'),  # the community's signet
        'trier': ('black', 'tower'),  # the Roman gate
        'metz': ('halves', 'lion_rampant'), 'wurzburg': ('bend', 'round_lamp'), 'frankfurt': ('red', 'tower'),
    },
    'france': {
        'troyes': ('blue', 'grapes'),  # Rashi's vineyards
        'paris': ('blue', 'lamp'), 'rouen': ('purple', 'lamp'), 'auxerre': ('halves', 'lamp'),
        'orleans': ('purple', 'pomegranate'), 'narbonne': ('blue', 'lion_rampant'),  # its Nesi'im claimed David
        'beziers': ('purple_silver', 'lamp'), 'posquieres': ('blue_silver', 'lamp'),
        'lunel': ('blue_silver', 'crescent'),  # ha-Yarhi, "of the moon": Lunel's scholars (Daniel)
        'marseille': ('blue', 'ship_mast'), 'lyon': ('purple_silver', 'grapes'),
        'arles': ('purple', 'lion_rampant'),
    },
    'england': {
        'london_1178': ('red', 'tower'), 'york_1178': ('halves', 'lamp'), 'lincoln': ('blue', 'lamp'),
        'norwich': ('black', 'castle'), 'oxford': ('bend', 'lamp'), 'winchester': ('red', 'lamp'),
        'gloucester': ('chevron', 'lamp'), 'cambridge': ('purple', 'lamp'), 'northampton': ('green', 'lamp'),
        'bury': ('black', 'lamp'),
    },
    'sepharad': {
        'toledo': ('red', 'castle'), 'cordoba': ('green', 'ringed_lamp'), 'granada': ('black', 'pomegranate'),
        'lucena': ('black', 'ringed_lamp'), 'saragossa': ('blue_silver', 'lion_passant'),
        'seville': ('green_silver', 'ringed_lamp'), 'malaga': ('blue_silver', 'ringed_lamp'),
        'denia': ('blue', 'ship_mast'), 'barcelona': ('blue', 'ringed_lamp'), 'gerona': ('red', 'ringed_lamp'),
        'tudela': ('purple', 'ringed_lamp'), 'huesca': ('green', 'pomegranate'),
        'calatayud': ('black_silver', 'castle'), 'tarragona': ('blue', 'tower'),
        'leon': ('purple', 'lion_rampant'), 'burgos': ('red_silver', 'castle'),
        'almeria': ('red_silver', 'ringed_lamp'), 'talavera_karaites': ('green', 'key'),
        'calatrava': ('red', 'tower'), 'jaen': ('black_silver', 'ringed_lamp'),
    },
    'romania': {
        'rome': ('red', 'flaming_lamp'), 'constantinople': ('purple', 'flaming_lamp'),
        'palermo': ('green_silver', 'flaming_lamp'), 'bari': ('blue_silver', 'ship_mast'),
        'oria': ('blue', 'flaming_lamp'), 'lucca': ('black', 'flaming_lamp'),
        'otranto': ('blue_silver', 'flaming_lamp'), 'thebes': ('purple', 'tree'),  # silk, so a mulberry
        'salonica': ('purple_silver', 'ship_mast'), 'salerno': ('red_silver', 'flaming_lamp'),
        'cyprus_karaites': ('green_silver', 'grapes'), 'attaleia_karaites': ('blue', 'ship_mast'),
        'trebizond_karaites': ('red', 'lion_passant'),
        'venosa': ('black', 'grapes'),
        'trani': ('red_silver', 'ship_mast'),
        'taranto': ('purple_silver', 'flaming_lamp'),
        'capua': ('black', 'lion_passant'),
        'naples': ('blue', 'grapes'),
        'benevento': ('red', 'tree'),
        'messina': ('green_silver', 'ship_mast'),
        'corinth': ('purple', 'grapes'),
        'chalcis': ('red', 'ship_mast'),
        'halmyros': ('blue_silver', 'tree'),
        'chios': ('green_silver', 'tree'),
        'rhodes': ('purple_silver', 'lion_passant'),
        'nicaea': ('purple', 'lion_passant'),
        'seleucia': ('blue_silver', 'lion_passant'),
        'verona': ('black', 'tree'),
    },
    'maghreb': {
        'kairouan': ('red', 'ringed_lamp'), 'mahdia': ('blue', 'ringed_lamp'), 'fez': ('black', 'hand'),
        'djerba': ('red', 'hand'), 'qala_hammad': ('black', 'ringed_lamp'), 'sijilmasa': ('purple', 'star_08'),
        'sale': ('blue_dark', 'ringed_lamp'), 'tahert': ('green', 'ringed_lamp'), 'wargla_karaites': ('green', 'palm_tree'),
        'gabes': ('blue_dark', 'palm_tree'),
    },
    'levant': {
        'fustat': ('black_red', 'straight_lamp'),  # after the lamp Maimonides drew
        'fustat_shamiyyin': ('black_green', 'straight_lamp'), 'alexandria': ('blue_green', 'straight_lamp'),
        'damascus': ('green_black', 'mena_rosette'), 'aleppo': ('red_black', 'castle'),
        'jerusalem': ('red_green', 'tower_and_wall'), 'tiberias': ('blue_black', 'fish'),
        'historical_sanhedrin_tiberias': ('blue_black', 'straight_lamp'), 'tyre': ('blue_green', 'ship_mast'),
        'sanaa': ('green_red', 'straight_lamp'), 'ramla_karaites': ('red_black', 'straight_lamp'),
        'gharbiya_karaites': ('green_red', 'grain'), 'ascalon_karaites': ('red_green', 'palm_tree'),
        'aden': ('blue_black', 'ship_mast'), 'qus': ('green_black', 'palm_tree'),
    },
    'babylonia': {
        'baghdad': ('green', 'palm_tree'), 'sura': ('red', 'tree'), 'pumbedita': ('green', 'grain'),
        'pumbedita_academy': ('black_blue', 'lamp'), 'exilarchate': ('red', 'lion_rampant'),  # the House of David
        # Also the badge of the Hakhamim, which the game copies from this title.
        'gaonate': ('black_blue', 'crown_of_torah'),
        'isfahan': ('blue', 'persian_sun_lion'), 'balkh': ('red', 'lamp'), 'mosul': ('purple', 'lamp'),
        'basra': ('blue', 'palm_tree'), 'hamadan': ('purple', 'star_08'),  # Esther's tomb; her name means star
        'samarkand': ('black_green', 'star_16'), 'nahavand_karaites': ('green', 'lamp'),
        'qumis_karaites': ('blue', 'lamp'), 'tustar_karaites': ('black_red', 'persian_lion'),
        'kaifeng': ('black_red', 'lamp'), 'khanfu': ('red', 'persian_sun_lion'), 'kollam': ('blue', 'grain'),
        'wasit': ('black_green', 'palm_tree'),
        'nisibis': ('purple', 'tree'),
        'nishapur': ('green', 'tree'),
        'merv': ('black_blue', 'grain'),
        'siraf': ('blue', 'tree'),
        'tiflis': ('red', 'grain'),
        'derbent': ('black_green', 'lamp'),
    },
}
REGION_OF = {key: region for region, towns in COMMUNITIES.items() for key in towns}

# Charges that want their own size, as a share of the region's.
SIZE = {'castle': 0.88, 'tower': 0.95, 'tower_and_wall': 0.92, 'crescent': 1.25, 'ship_mast': 1.12, 'lion_rampant': 0.92,
        'pomegranate': 0.95, 'crown_of_torah': 1.1, 'persian_lion': 0.92}


def round2(v):
    return round(v, 3)


def charge(region, look, name):
    r = REGIONS[region]
    metal, y, size = r['looks'][look][4], r['y'], round2(r['size'] * SIZE.get(name, 1))
    if name == 'star_and_crescent':
        return emblem('ce_crescent.dds', metal, metal, (0.5, 0.62, 0.62)) + emblem('ce_star_06.dds', metal, metal, (0.5, 0.36, 0.36))
    if name == 'crown_of_torah':
        return emblem(texture(name), W, Y, (0.5, y, size))
    return emblem(texture(name), metal, metal, (0.5, y, size))


def body(region, look, charges):
    r = REGIONS[region]
    pattern, a, b, trim, _ = r['looks'][look]
    # Three colours are always given, so vanilla patterns with a third are safe.
    return (f'\tpattern = "pattern_{pattern}.dds"\n\tcolor1 = "{a}"\n\tcolor2 = "{b}"\n\tcolor3 = "{b}"\n'
            + r['frame'](trim) + charges)


def community_arms(title, original=None):
    """The named arms of one title. `original` is unused; old callers pass it."""
    key = title.removeprefix('d_kehillah_')
    if key not in REGION_OF:
        raise KeyError(f'{key}: add it to COMMUNITIES in kehillah_community_arms.py')
    region = REGION_OF[key]
    look, name = COMMUNITIES[region][key]
    return f'{title} = {{\n{body(region, look, charge(region, look, name))}}}\n'


NAMED_FILES = ['kehillah_title_coas.txt', 'kehillah_spike_title_coas.txt', 'kehillah_karaite_title_coas.txt',
               'kehillah_shamiyyin_coas.txt', 'kehillah_kaifeng_title_coas.txt']


def write(rel, text, bom=False):
    data = (text.rstrip('\n') + '\n').replace('\n', '\r\n').encode('utf-8-sig' if bom else 'utf-8')
    (ROOT / rel).write_bytes(data)


def rewrite_named():
    for name in NAMED_FILES:
        text = (ROOT / ARMS / name).read_text(encoding='utf-8-sig')
        titles = re.findall(r'(?m)^(d_kehillah_\w+)\s*=\s*\{', text)
        head = ('# Editorial community heraldry; generated by scripts/kehillah_community_arms.py.\n'
                '# Regional styles are artistic choices, not historical arms.\n\n')
        write(ARMS + name, head + '\n'.join(community_arms(t) for t in titles), bom=True)


def rewrite_founding():
    head = '# Generated by scripts/kehillah_community_arms.py; edit REGIONS there.\n'
    templates, pools, lists = [], [], []
    for region, r in REGIONS.items():
        ref = f'list "kehillah_{region}_charges"'
        for look in r['looks']:
            metal = r['looks'][look][4]
            text = body(region, look, emblem(ref, metal, metal, (0.5, r['y'], r['size'])))
            templates.append(f'\tkehillah_{region}_{look} = {{\n' + re.sub(r'(?m)^', '\t', text.rstrip('\n')) + '\n\t}\n')
        pools.append(f'\tkehillah_community_{region} = {{\n' + ''.join(f'\t\t1 = kehillah_{region}_{k}\n' for k in r['looks']) + '\t}\n')
        lists.append(f'\tkehillah_{region}_charges = {{\n' + ''.join(f'\t\t{n} = "{texture(k)}"\n' for k, n in r['charges'].items()) + '\t}\n')
    write(ARMS + 'kehillah_random_templates.txt', head + 'template = {\n' + ''.join(templates) + '}')
    write(LISTS + 'kehillah_coa_templates.txt', head + '# The founding effect selects one regional pool, once.\ncoat_of_arms_template_lists = {\n' + ''.join(pools) + '}')
    write(LISTS + 'kehillah_colored_emblem_lists.txt', head + '# The menorah leads every region; the other charges are rarer.\ncolored_emblem_texture_lists = {\n' + ''.join(lists) + '}')


def rewrite_refresh():
    """Saves keep the arms they stored; this brings one up to date."""
    lines = ''.join(f'\ttitle:d_kehillah_{key} ?= {{ reset_coa = yes }}\n' for key in REGION_OF)
    write('common/scripted_effects/kehillah_coa_refresh_effects.txt',
          '# Generated by scripts/kehillah_community_arms.py. Only event kehillah_coa_debug.2 calls it.\n'
          'kehillah_refresh_named_arms_effect = {\n' + lines + '}')


if __name__ == '__main__':
    rewrite_named()
    rewrite_founding()
    rewrite_refresh()
