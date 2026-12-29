"""The painted court position icons, one object per position.

GetIcon resolves gfx/interface/icons/court_position_types/<position>.dds, so
those files are the art itself. No generator may copy another icon over them.

The paintings are sheets of 3 by 3 objects on a flat colour, kept in
scripts/icon_sources/positions/ on Daniel's machine and not in Git. Rebuild
from the sheets with: python scripts/kehillah_position_icons.py
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FOLDER = ROOT / "gfx/interface/icons/court_position_types"
SHEETS = ROOT / "scripts/icon_sources/positions"

# Sheet: its nine positions, row by row. A later sheet replaces an earlier one.
# t5 is painted on green, the others on magenta.
LAYOUT = {
    "o1": [
        "kehillah_adventurer_dayyan_position",
        "kehillah_office_bet_din_shamash_position",
        "kehillah_office_communal_scribe_position",
        "kehillah_office_archivist_position",
        "kehillah_office_chirographer_position",
        "kehillah_office_responsa_clerk_position",
        "kehillah_office_court_agent_position",
        "shtadlan_kehillah_position",
        "kehillah_office_tov_ha_ir_position",
    ],
    "o2": [
        "treasurer_kehillah_position",
        "kehillah_office_neeman_position",
        "kehillah_office_strong_room_keeper_position",
        "kehillah_office_tax_assessor_position",
        "kehillah_office_kuppah_collector_position",
        "gabbai_tzedakah_kehillah_position",
        "kehillah_office_pledge_keeper_position",
        "kehillah_office_assayer_position",
        "kehillah_office_bill_broker_position",
    ],
    "o3": [
        "kehillah_office_chazzan_position",
        "kehillah_office_shammash_position",
        "kehillah_office_synagogue_gabbai_position",
        "kehillah_office_darshan_position",
        "kehillah_office_maggid_position",
        "kehillah_office_paytan_position",
        "kehillah_office_genizah_keeper_position",
        "sofer_kehillah_position",
        "kehillah_office_kahal_shamash_position",
    ],
    "o4": [
        "rosh_yeshiva_kehillah_position",
        "kehillah_office_resh_kallah_position",
        "kehillah_office_resh_sidra_position",
        "kehillah_office_kollel_head_position",
        "kehillah_office_librarian_position",
        "kehillah_office_students_proctor_position",
        "kehillah_office_rofe_position",
        "kehillah_office_hospice_keeper_position",
        "mikvah_attendant_kehillah_position",
    ],
    "o5": [
        "shochet_kehillah_position",
        "kehillah_office_bodek_position",
        "kehillah_office_master_baker_position",
        "kehillah_office_tamchui_steward_position",
        "kehillah_office_hostel_keeper_position",
        "kehillah_office_funduq_keeper_position",
        "kehillah_office_dragoman_position",
        "kehillah_office_shaliach_position",
        "kehillah_office_fair_agent_position",
    ],
    "o6": [
        "kehillah_office_broker_position",
        "kehillah_office_market_inspector_position",
        "kehillah_office_guild_warden_position",
        "kehillah_office_gatekeeper_position",
        "kehillah_office_tower_warden_position",
        "kehillah_office_wall_warden_position",
        "kehillah_office_watch_captain_position",
        "kehillah_office_watch_sergeant_position",
        "kehillah_office_chevra_kadisha_position",
    ],
    "t1": [
        "kehillah_business_brocade_weavers_position",
        "kehillah_business_silk_weavers_position",
        "kehillah_business_curtain_makers_position",
        "kehillah_business_clothiers_position",
        "kehillah_business_tailors_position",
        "kehillah_business_dyers_position",
        "kehillah_business_fullers_position",
        "kehillah_business_shoemakers_position",
        "kehillah_business_saddlers_position",
    ],
    "t2": [
        "kehillah_business_tanners_position",
        "kehillah_business_cordoban_leatherworkers_position",
        "kehillah_business_parchment_makers_position",
        "kehillah_business_bookbinders_position",
        "kehillah_business_copyists_position",
        "kehillah_business_ink_makers_position",
        "kehillah_business_goldsmiths_position",
        "kehillah_business_gem_setters_position",
        "kehillah_business_metalsmiths_position",
    ],
    "t3": [
        "kehillah_business_glassmakers_position",
        "kehillah_business_bead_makers_position",
        "kehillah_business_carpenters_position",
        "kehillah_business_stonemasons_position",
        "kehillah_business_chandlers_position",
        "kehillah_business_wax_refiners_position",
        "kehillah_business_soap_makers_position",
        "kehillah_business_apothecaries_position",
        "kehillah_business_perfumers_position",
    ],
    "t4": [
        "kehillah_business_beekeepers_position",
        "kehillah_business_butter_makers_position",
        "kehillah_business_dairy_position",
        "kehillah_business_fishers_position",
        "kehillah_business_fish_salters_position",
        "kehillah_business_olive_press_position",
        "kehillah_business_oil_merchants_position",
        "kehillah_business_orchard_position",
        "kehillah_business_preserves_makers_position",
    ],
    "t5": [
        "kehillah_business_spice_sellers_position",
        "kehillah_business_winery_position",
        "kehillah_business_cellar_masters_position",
        "kehillah_business_purple_dyers_position",
        "kehillah_business_market_position",
        "kehillah_business_factor_position",
        "kehillah_business_bankers_position",
        "kehillah_business_tutor_position",
        "kehillah_business_provisioner_position",
    ],
    "fix": [
        "kehillah_office_kahal_shamash_position",
        "kehillah_office_chirographer_position",
        "kehillah_business_shoemakers_position",
        "kehillah_office_dragoman_position",
        "rosh_yeshiva_kehillah_position",
        "kehillah_business_tutor_position",
        "kehillah_business_factor_position",
        "kehillah_office_court_agent_position",
        "kehillah_business_metalsmiths_position",
    ],
}


def require_painted(keys):
    """Fail a generator run when a position has no icon of its own."""
    missing = [key for key in keys if not (FOLDER / f"{key}.dds").is_file()]
    assert not missing, f"paint an icon for: {missing} (scripts/kehillah_position_icons.py)"


def cut_out(path):
    """The sheet with its flat background made clear and its spill removed."""
    import numpy as np
    from PIL import Image
    a = np.asarray(Image.open(path).convert("RGB")).astype(float)
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    green = a[2, 2, 1] > 200 and a[2, 2, 0] < 120
    spill = g - np.maximum(r, b) if green else np.minimum(r, b) - g
    alpha = 1 - np.clip((spill - 90) / 120, 0, 1)
    ground = np.array([0, 255.0, 0]) if green else np.array([255.0, 0, 255.0])
    c = np.clip((a - ground * (1 - alpha[..., None])) / np.maximum(alpha, 0.05)[..., None], 0, 255)
    if green:
        c[..., 1] = np.minimum(c[..., 1], np.maximum(c[..., 0], c[..., 2]))
    else:
        extra = np.clip(np.minimum(c[..., 0], c[..., 2]) - c[..., 1], 0, None)
        c[..., 0] -= extra
        c[..., 2] -= extra
    return np.dstack([c, alpha * 255])


def gaps(profile, parts=3):
    """Cut a row or column profile where it is emptiest near each third."""
    import numpy as np
    reach, cuts = len(profile) // parts // 4, [0]
    for i in range(1, parts):
        middle = i * len(profile) // parts
        window = np.arange(middle - reach, middle + reach)
        empty = window[profile[window] == profile[window].min()]
        cuts.append(int(empty[np.argmin(abs(empty - middle))]))
    return cuts + [len(profile)]


def icon(a, longest=64, canvas=70):
    """One object, shrunk with colour weighted by alpha, on vanilla's soft shadow."""
    import numpy as np
    from PIL import Image, ImageFilter
    ys, xs = np.where(a[..., 3] > 40)
    a = a[ys.min():ys.max() + 1, xs.min():xs.max() + 1]
    h, w = a.shape[:2]
    size = (round(w * longest / max(h, w)), round(h * longest / max(h, w)))
    weight = a[..., 3] / 255

    def shrink(channel):
        return np.asarray(Image.fromarray(channel.astype("float32")).resize(size, Image.LANCZOS))

    alpha = np.clip(shrink(weight), 0, 1)
    colour = [np.clip(shrink(a[..., i] * weight) / np.maximum(alpha, 1e-3), 0, 255) for i in range(3)]
    small = Image.fromarray(np.dstack(colour + [alpha * 255]).round().clip(0, 255).astype("uint8"))
    art = Image.new("RGBA", (canvas, canvas))
    art.paste(small, ((canvas - size[0]) // 2, (canvas - size[1]) // 2))
    unit = canvas / 60
    shade = art.getchannel("A").filter(ImageFilter.GaussianBlur(unit * 1.2)).point(lambda v: int(v * 0.55))
    out = Image.new("RGBA", art.size)
    out.paste((0, 0, 0, 255), (round(unit), round(unit * 1.3)), shade)
    out.alpha_composite(art)
    return out


def main():
    from kehillah_activity_art import write_bgra
    for sheet, names in LAYOUT.items():
        art = cut_out(SHEETS / f"{sheet}.png")
        rows = gaps((art[..., 3] > 60).sum(1))
        for r in range(3):
            row = art[rows[r]:rows[r + 1]]
            columns = gaps((row[..., 3] > 60).sum(0))
            for c in range(3):
                write_bgra(FOLDER / f"{names[r * 3 + c]}.dds", icon(row[:, columns[c]:columns[c + 1]]), 70, True)
    print(len({n for names in LAYOUT.values() for n in names}), "position icons written")


if __name__ == "__main__":
    main()
