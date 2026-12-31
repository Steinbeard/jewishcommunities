"""How the court's pressure moves over the years, by arithmetic from the script's own values.

    python scripts/kehillah_court_pressure_sim.py

Growth is kehillah_court_pressure_growth_value for a community of the given adult members, of whom a fifth are slow to
settle, with one pair of rivals for every eighteen. A sitting hears three cases. The authority is held at one tier.
Not in it: crises, crowding, a Dayyan who prepares, refused rulings, and the ten a landmark sitting settles besides.
docs/implementation/2026-12-30-court-large-windows.md
"""
import re
from pathlib import Path

TEXT = (Path(__file__).resolve().parents[1] / "common/script_values/kehillah_court_values.txt").read_text(encoding="utf-8-sig")
N = {k: float(v) for k, v in re.findall(r"^kehillah_court_(\w+) = (-?[\d.]+)", TEXT, re.M)}
SITTINGS = {"weak": ("poor", "narrow", "good"), "sound": ("good",) * 3, "strong": ("good", "great", "great"), "excellent": ("excellent",) * 3}


def growth(members, charter=1.0):
    """What a quarter adds."""
    step = N["pressure_crowd_step"]
    counted = min(members, step) + min(max(members - step, 0), step) * N["pressure_crowd_second"] + max(members - 2 * step, 0) * N["pressure_crowd_rest"]
    people = members * N["pressure_per_member"] + round(members * 0.22) * N["pressure_per_hard_head"] + members // 18 * N["pressure_per_rival_pair"]
    return (N["pressure_base_growth"] + people * counted / members) * N["pressure_growth_scale"] * charter


def settles(strength, tier):
    return int(N[f"relief_{strength}"] * N[f"relief_percent_{tier}"] / 100 + 0.5)


def run(members, tier, sitting, every, charter=1.0, years=10, start=20.0):
    """The waiting cases before each sitting, and after the last one."""
    waiting, before = start, []
    for quarter in range(1, years * 4 + 1):
        waiting = min(waiting + growth(members, charter), N["pressure_max"])
        if quarter % (every * 4) == 0:
            before.append(round(waiting))
            for strength in SITTINGS[sitting]:
                waiting = max(waiting - settles(strength, tier), 0)
    return before, round(waiting)


def main():
    print("One ruling settles:")
    for tier in ("ignored", "heeded", "respected", "revered"):
        print(f"  {tier:10}" + "  ".join(f"{s} {settles(s, tier)}" for s in ("poor", "narrow", "good", "great", "excellent")))
    for members, where in ((10, "small"), (22, "middling"), (45, "large")):
        for charter, tier, name in ((1.0, "respected", "full jurisdiction, Respected"), (1.25, "heeded", "the lord's courts, Heeded")):
            print(f"\n{where}, {members} adults, {name}: {growth(members, charter) * 4:.1f} a year")
            for every in (1, 2, 3):
                for sitting in SITTINGS:
                    before, after = run(members, tier, sitting, every, charter)
                    print(f"  every {every} y, {sitting:9} before each sitting {before}, after the last {after}")


if __name__ == "__main__":
    main()
