"""How the court's pressure moves over the years, by arithmetic from the script's own values.

    python scripts/kehillah_court_pressure_sim.py

Growth is kehillah_court_pressure_growth_value for a community of the given adult members, of whom a fifth are slow to
settle, with one pair of rivals for every eighteen. A sitting hears three cases. The authority is held at one tier.
How strong the rulings are is worked out from the case flow's own rules (steps, 2026-12-31): each judge leans to one of the
three answers with even odds, the player argues once with a colleague who disagrees, and a book the public knows adds a step.
Not in it: crises, crowding, a Dayyan who prepares, refused rulings, and the ten a landmark sitting settles besides.
docs/implementation/2026-12-30-court-large-windows.md, and 2026-12-31-bet-din-case-flow-default.md
"""
import re
from itertools import product
from pathlib import Path

VALUES = Path(__file__).resolve().parents[1] / "common/script_values"


def numbers(name, prefix):
    text = (VALUES / name).read_text(encoding="utf-8-sig")
    return {k: float(v) for k, v in re.findall(rf"^{prefix}_(\w+) = (-?[\d.]+)", text, re.M)}


N = numbers("kehillah_court_values.txt", "kehillah_court")
FLOW = numbers("kehillah_din_flow_values.txt", "kehillah_din_flow")
STEPS = ("poor", "narrow", "good", "great", "excellent")
# Who presides: his Learning, the grades of study in the book he cites (None: he cites none), and whether the public knows it.
PLAYERS = {"unread": (8, None, False), "lightly read": (10, 1, True), "ordinary": (14, 2, True), "learned": (22, 5, True)}
# A court without a player argues nothing. How often the judge who speaks for the ruling has a book on the matter.
COURTS = {"AI, ordinary": 0.5, "AI, learned": 0.9}


def press(learning, grades, known):
    """What arguing with a colleague comes to: won, or he is angered (kehillah_din_flow_measure_bench_effect)."""
    source = 0 if grades is None else FLOW["source_known_points"] if known else FLOW["source_between_points"]
    win = FLOW["base_points"] + learning + source + (grades or 0) * FLOW["depth_points"]
    win = min(max(win, FLOW["win_floor"]), FLOW["win_ceiling"])
    return win / 100, (100 - win) * FLOW["soured_known" if known else "soured_between"] / 10000


def steps(presider):
    """The odds of each strength of a ruling, weak to excellent (kehillah_din_flow_strength_effect)."""
    odds = [0.0] * 5

    def add(chance, step):
        odds[min(max(step, 1), 5) - 1] += chance

    for two, three in product((1, 2, 3), repeat=2):  # the head answers 1
        votes, against = 1 + (two == 1) + (three == 1), two == three != 1
        if presider in COURTS:
            base = {3: 4, 2: 3, 1: 1}[votes] if not against else 2
            add(COURTS[presider] / 9, base)
            add((1 - COURTS[presider]) / 9, base - 1)
            continue
        learning, grades, known = PLAYERS[presider]
        if votes == 3:
            add(1 / 9, 4 + known)
            continue
        won, angered = press(learning, grades, known)
        add(won / 9, {2: 3, 3: 4}[votes + 1] + known)
        kept = 2 if against else {2: 3, 1: 1}[votes] + known
        add((1 - won - angered) / 9, kept)
        add(angered / 9, kept - 1)
    return odds


def growth(members, charter=1.0):
    """What a quarter adds."""
    step = N["pressure_crowd_step"]
    counted = min(members, step) + min(max(members - step, 0), step) * N["pressure_crowd_second"] + max(members - 2 * step, 0) * N["pressure_crowd_rest"]
    people = members * N["pressure_per_member"] + round(members * 0.22) * N["pressure_per_hard_head"] + members // 18 * N["pressure_per_rival_pair"]
    return (N["pressure_base_growth"] + people * counted / members) * N["pressure_growth_scale"] * charter


def settles(strength, tier):
    return int(N[f"relief_{strength}"] * N[f"relief_percent_{tier}"] / 100 + 0.5)


def run(members, tier, sitting, every, charter=1.0, years=10, start=20.0):
    """The waiting cases before each sitting, and after the last one. A sitting settles what it does on average."""
    waiting, before = start, []
    settled = 3 * sum(odds * settles(s, tier) for odds, s in zip(steps(sitting), STEPS))
    for quarter in range(1, years * 4 + 1):
        waiting = min(waiting + growth(members, charter), N["pressure_max"])
        if quarter % (every * 4) == 0:
            before.append(round(waiting))
            waiting = max(waiting - settled, 0)
    return before, round(waiting)


def main():
    print("One ruling settles:")
    for tier in ("ignored", "heeded", "respected", "revered"):
        print(f"  {tier:10}" + "  ".join(f"{s} {settles(s, tier)}" for s in STEPS))
    print("\nHow strong a ruling is, in the hundred, and the authority one ruling brings:")
    for who in (*PLAYERS, *COURTS):
        odds = steps(who)
        gain = sum(o * N[f"authority_{s}"] for o, s in zip(odds, STEPS))
        print(f"  {who:13}" + "  ".join(f"{s} {o * 100:.0f}" for s, o in zip(STEPS, odds)) + f"   authority {gain:.1f}")
    for members, where in ((10, "small"), (22, "middling"), (45, "large")):
        for charter, tier, name in ((1.0, "respected", "full jurisdiction, Respected"), (1.25, "heeded", "the lord's courts, Heeded")):
            print(f"\n{where}, {members} adults, {name}: {growth(members, charter) * 4:.1f} a year")
            for every in (1, 2, 3):
                for sitting in (*PLAYERS, *COURTS):
                    before, after = run(members, tier, sitting, every, charter)
                    print(f"  every {every} y, {sitting:13} before each sitting {before}, after the last {after}")


if __name__ == "__main__":
    main()
