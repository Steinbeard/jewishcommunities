"""How much a persuasive argument that sways later judges strengthens rulings and dockets (2026-12-29).

Run from anywhere: python scripts/kehillah_din_sway_sim.py [sittings]
docs/implementation/2026-12-29-bet-din-answer-topics-and-sway.md has the results. Reads the game's numbers
from the script values and the forty cases from kehillah_din_ruling_cases_data*.py, and plays sittings of
three cases with and without the sway. The rules are the game's:
  an AI judge's choice   base 30, +20 for each trait in the answer's plus, the sway, then x0.25 for each in minus
  the chance to persuade the skill's points, then a book he has read on the answer's topic and his depth in it
  the winner             most votes, then the answer whose judge persuaded, then the head of the court
  the ruling's step      kehillah_din_set_ruling_step_effect; its docket points -1, 0, 1, 2, 3
  the docket             5 or more a landmark, 3 strong, -1 adequate, less failed
What the game does not fix is assumed here, in BENCHES: how skilled and how well read a judge is.
"""
import random
import re
import sys
from collections import Counter
from pathlib import Path

from kehillah_din_topics import TOPIC_ORDERS
from kehillah_generate_ruling_cases import load_cases

ROOT = Path(__file__).resolve().parents[1]
VALUES = "\n".join(p.read_text(encoding="utf-8-sig") for p in (ROOT / "common/script_values").glob("kehillah*.txt"))


def value(name):
    return float(re.search(rf"^{name} = (-?[\d.]+)", VALUES, re.M)[1])


PER_POINT, KNEE = value("kehillah_din_argument_skill_per_point"), value("kehillah_din_argument_skill_knee")
PAST, SKILL_MAX = value("kehillah_din_argument_skill_past_knee_divisor"), value("kehillah_din_argument_skill_max")
FLOOR, CEILING = value("kehillah_din_argument_chance_floor"), value("kehillah_din_argument_chance_ceiling")
READ, DEPTH = value("kehillah_din_cite_reliability_book_read"), value("kehillah_din_cite_reliability_per_depth")
EXC = value("kehillah_din_cite_exceptional_per_depth")
LANDMARK, STRONG, ADEQUATE = (value(f"kehillah_bet_din_session_threshold_{t}") for t in ("landmark", "strong", "adequate"))
SWAY = tuple(value(f"kehillah_din_sway_{k}") for k in ("held", "exceptional", "unread"))
STEPS = ("weak", "narrow", "sound", "strong", "excellent")
DOCKETS = ("failed", "adequate", "strong", "landmark")
OPPOSED = [set(x.split()) for x in (
    "brave craven", "calm wrathful", "chaste lustful", "content ambitious", "diligent lazy", "fickle stubborn",
    "forgiving vengeful", "generous greedy", "gregarious shy", "honest deceitful", "humble arrogant", "just arbitrary",
    "patient impatient", "temperate gluttonous", "trusting paranoid", "zealous cynical", "compassionate callous",
    "compassionate sadistic")]
TRAITS = sorted(set().union(*OPPOSED))

# learning, other skills (mean; both spread by 4), chance to have read a book on a matter, weights of depth 0 to 3.
BENCHES = {
    "ordinary judges": (12, 8, 0.5, (40, 35, 20, 5)),
    "learned judges": (18, 10, 0.8, (15, 30, 35, 20)),
    "a great scholar": (28, 14, 0.95, (0, 10, 40, 50)),
}
PREPARED = value("kehillah_bet_din_prepared_bonus")
# name, who presides, the other two, whether a player presides (he takes his best chance), a prepared court.
SITTINGS = (
    ("ordinary judges, an AI presides", "ordinary judges", "ordinary judges", False, 0),
    ("ordinary judges, a player presides", "ordinary judges", "ordinary judges", True, 0),
    ("learned judges, an AI presides", "learned judges", "learned judges", False, 0),
    ("learned judges, a player presides", "learned judges", "learned judges", True, 0),
    ("a great scholar plays, prepared court", "a great scholar", "learned judges", True, PREPARED),
)


class Judge:
    def __init__(self, bench, prepared=0):
        self.prepared = prepared
        learning, other, self.read, self.depths = BENCHES[bench]
        self.skills = {"learning": learning, "diplomacy": other, "stewardship": other}
        self.skills = {k: max(0, round(random.gauss(v, 4))) for k, v in self.skills.items()}
        self.traits = set()
        while len(self.traits) < 3:
            t = random.choice(TRAITS)
            if not any(t in pair and pair & self.traits for pair in OPPOSED):
                self.traits.add(t)
        self.books = {}

    def book(self, name):
        """His depth in a book, or None if he has not read it."""
        if name not in self.books:
            self.books[name] = random.choices(range(4), self.depths)[0] if random.random() < self.read else None
        return self.books[name]

    def source(self, topic):
        """The best book he can cite on a topic: a volume of the Talmud, or a code where the Talmud has none."""
        names = TOPIC_ORDERS[topic] or ("code",)
        read = [(self.book(n), n) for n in names if self.book(n) is not None]
        return max(read) if read else None

    def points(self, skill):
        s = self.skills[skill]
        s = s if s <= KNEE else KNEE + (s - KNEE) / PAST
        return min(SKILL_MAX, round(s * PER_POINT))

    def chance(self, answer, cites=True):
        src = self.source(answer["topic"]) if cites else None
        exc = EXC * src[0] if src else 0
        total = self.points(answer["skill"]) + self.prepared + (READ + DEPTH * src[0] + exc if src else 0)
        total = min(CEILING, max(FLOOR, total))
        return total, min(exc, total), src and src[1]

    def choose(self, answers, votes, sway):
        weights = []
        for i, a in enumerate(answers):
            w = 30 + 20 * len(self.traits & set(a.get("plus", ())))
            for v in votes:
                if v["answer"] == i and v["held"]:
                    w += sway[1] if v["exceptional"] else sway[0]
                    if v["book"] and self.book(v["book"]) is None:
                        w += sway[2]
            weights.append(w * 0.25 ** len(self.traits & set(a.get("minus", ()))))
        return random.choices(range(3), weights)[0]


def ruling(case, bench, sway, player):
    """(step 0 to 4, did the head's answer win, did all three agree)."""
    answers, votes = case["answers"], []
    for seat, judge in enumerate(bench):
        if seat == 0 and player:
            i = max(range(3), key=lambda k: judge.chance(answers[k])[0])
            cites = True
        else:
            i = judge.choose(answers, votes, sway)
            cites = random.random() < 0.75  # citing 50 or more against 25 for no book
        chance, exc, book = judge.chance(answers[i], cites)
        roll = random.uniform(0, 100)
        votes.append({"answer": i, "held": roll < chance, "exceptional": roll < exc, "book": book})
    tally = []
    for i in range(3):
        mine = [v for v in votes if v["answer"] == i]
        tally.append((len(mine), sum(v["held"] for v in mine), i == votes[0]["answer"], i))
    count, persuaded, _head, win = max(tally)
    won = [v for v in votes if v["answer"] == win and v["held"]]
    exceptional = any(v["exceptional"] for v in won)
    if persuaded >= 3 or (persuaded == 2 and exceptional):
        step = 4
    elif persuaded == 2 or (persuaded == 1 and exceptional):
        step = 3
    elif persuaded == 1:
        step = 2 if count == 3 or won[0]["book"] else 1
    else:
        step = 0
    return step, win == votes[0]["answer"], count == 3


def play(head_kind, others, player, prepared, sway, sittings, seed=1229):
    random.seed(seed)
    cases = load_cases()
    steps, dockets, head, agreed = Counter(), Counter(), 0, 0
    for _ in range(sittings):
        bench = [Judge(kind, prepared) for kind in (head_kind, others, others)]
        score = 0
        for case in random.sample(cases, 3):
            step, mine, all_three = ruling(case, bench, sway, player)
            steps[step] += 1
            score += step - 1
            head += mine
            agreed += all_three
        dockets[3 if score >= LANDMARK else 2 if score >= STRONG else 1 if score >= ADEQUATE else 0] += 1
    n = 3 * sittings
    return ([100 * steps[i] / n for i in range(5)], [100 * dockets[i] / sittings for i in range(4)],
            100 * head / n, 100 * agreed / n)


def main():
    sittings = int(sys.argv[1]) if len(sys.argv) > 1 else 40000
    print(f"{sittings} sittings of three cases; sway held {SWAY[0]:g}, exceptional {SWAY[1]:g}, unread {SWAY[2]:g}. Percent.")
    print(f"{'':46}" + "".join(f"{s:>10}" for s in STEPS) + "  |" + "".join(f"{d:>10}" for d in DOCKETS) + "  | head wins  all agree")
    for who, *setting in SITTINGS:
        for name, sway in (("before", (0, 0, 0)), ("after", SWAY)):
            s, d, h, a = play(*setting, sway, sittings)
            print(f"{who + ', ' + name:46}" + "".join(f"{x:10.1f}" for x in s) + "  |"
                  + "".join(f"{x:10.1f}" for x in d) + f"  |{h:10.1f}{a:11.1f}")


if __name__ == "__main__":
    main()
