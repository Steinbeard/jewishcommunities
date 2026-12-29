"""What it does to rulings and dockets that each answer is argued in its own way (2026-12-29).

Run from anywhere: python scripts/kehillah_din_ways_sim.py [sittings]
docs/implementation/2026-12-29-bet-din-ways-of-arguing.md has the results. The benches, the traits, the winner,
the steps and the docket are those of kehillah_din_sway_sim.py; this plays the same sittings under two rules:
  before  the branch's base (a35c3adb): an answer counts its old skill (OLD_SKILL), and a judge cites his book for
          the ruling or for another reading, whichever he likes, with his depth in it
  after   settled law and another reading are argued with Learning; depth counts only in the answer's own way, a book
          cited the other way adds the reading alone; an arrangement counts its skill several times and cites nothing;
          an AI judge leans to an answer whose way he has studied
Assumed here, beside BENCHES: each judge leans to the law or to analysis. In a volume he has read his depth in that
reading is the one BENCHES gives, and in the other it is one or two less. A topic that no order of the Mishnah treats
is known only from a code, for the ruling.
"""
import random
import sys
from collections import Counter

import kehillah_din_sway_sim as base
from kehillah_din_sway_sim import (ADEQUATE, BENCHES, CEILING, DEPTH, DOCKETS, EXC, FLOOR, LANDMARK, READ, SITTINGS,
                                   STEPS, STRONG, SWAY, value)
from kehillah_din_topics import TOPIC_ORDERS
from kehillah_generate_ruling_cases import AI_NONE, AI_OTHER, AI_OWN, load_cases

FACTOR = value("kehillah_din_arrangement_skill_factor")
STUDY_WEIGHT = value("kehillah_din_ai_study_weight")
WAYS = ("law", "reading", "arrangement")
# The skill of each answer whose skill changed, as it was before.
OLD_SKILL = {
    "diplomacy": ((2, 3), (4, 1), (5, 2), (7, 1), (11, 2), (13, 1), (14, 2), (15, 2), (16, 2), (18, 3), (21, 2), (28, 2),
                  (29, 3), (32, 1), (37, 2), (44, 2), (66, 3), (67, 2), (68, 2), (69, 2), (72, 2), (76, 2), (80, 2),
                  (105, 2), (114, 1), (115, 2), (117, 2)),
    "stewardship": ((2, 1), (11, 3), (13, 3), (21, 3), (23, 2), (27, 2), (31, 2), (33, 1), (37, 3), (47, 2), (61, 2),
                    (79, 2), (100, 2), (106, 2), (109, 2), (114, 2)),
}
OLD_SKILL = {answer: skill for skill, answers in OLD_SKILL.items() for answer in answers}


class Judge(base.Judge):
    def __init__(self, bench, prepared=0):
        super().__init__(bench, prepared)
        self.lean = random.choice(("law", "reading"))
        self.others = {}

    def depth(self, name, way):
        """His depth in a book in one way, or None if he has not read it, or if it cannot be argued that way."""
        d = self.book(name)
        if d is None or (name == "code" and way == "reading"):
            return None
        if name == "code" or way == self.lean:
            return d
        return self.others.setdefault(name, max(0, d - random.choice((1, 2))))

    def cite(self, topic, way):
        read = [(self.depth(n, way), n) for n in TOPIC_ORDERS[topic] or ("code",)]
        read = [r for r in read if r[0] is not None]
        return max(read) if read else None

    def odds(self, answer, new, cites):
        """(chance to persuade, its exceptional share, the book), citing in the way named, or None for no book."""
        way = answer["way"]
        if new and way == "arrangement":
            total = round(FACTOR * self.points(answer["skill"])) + self.prepared
            return min(CEILING, max(FLOOR, total)), 0, None
        src = self.cite(answer["topic"], cites) if cites else None
        exc = EXC * src[0] if src and not (new and cites != way) else 0
        total = self.points(answer["skill" if new else "old_skill"]) + self.prepared + (READ + 2 * exc * DEPTH / EXC if src else 0)
        total = min(CEILING, max(FLOOR, total))
        return total, min(exc, total), src and src[1]

    def best(self, answer, new):
        return max((self.odds(answer, new, c) for c in ("law", "reading", None)), key=lambda o: o[0])

    def weigh(self, answers, votes, new):
        weights = []
        for i, a in enumerate(answers):
            w = 30 + 20 * len(self.traits & set(a.get("plus", ())))
            if new and a["way"] != "arrangement":
                src = self.cite(a["topic"], a["way"])
                w += STUDY_WEIGHT if src and src[0] >= 1 else 0
            for v in votes:
                if v["answer"] == i and v["held"]:
                    w += SWAY[1] if v["exceptional"] else SWAY[0]
                    w += SWAY[2] if v["book"] and self.book(v["book"]) is None else 0
            weights.append(w * 0.25 ** len(self.traits & set(a.get("minus", ()))))
        return random.choices(range(3), weights)[0]

    def source(self, answer, new):
        """An AI judge's choice on the source screen. Before: 50 for the law, 25 for another reading, 25 for no book."""
        own = answer["way"] if new and answer["way"] != "arrangement" else "law"
        other = "reading" if own == "law" else "law"
        first, second, none = (AI_OWN, AI_OTHER, AI_NONE) if new else (50, 25, 25)
        open_ = [(c, w) for c, w in ((own, first), (other, second)) if self.cite(answer["topic"], c)] + [(None, none)]
        return random.choices([c for c, _w in open_], [w for _c, w in open_])[0]


def ruling(case, bench, new, player, stats):
    answers, votes = case["answers"], []
    for seat, judge in enumerate(bench):
        if seat == 0 and player:
            i = max(range(3), key=lambda k: judge.best(answers[k], new)[0])
            chance, exc, book = judge.best(answers[i], new)
        else:
            i = judge.weigh(answers, votes, new)
            chance, exc, book = judge.odds(answers[i], new, judge.source(answers[i], new))
        roll = random.uniform(0, 100)
        votes.append({"answer": i, "held": roll < chance, "exceptional": roll < exc, "book": book})
        who = "player" if seat == 0 and player else "others"
        stats[who, answers[i]["way"], "chosen"] += 1
        stats[who, answers[i]["way"], "held"] += roll < chance
    tally = []
    for i in range(3):
        mine = [v for v in votes if v["answer"] == i]
        tally.append((len(mine), sum(v["held"] for v in mine), i == votes[0]["answer"], i))
    count, persuaded, _head, win = max(tally)
    won = [v for v in votes if v["answer"] == win and v["held"]]
    exceptional = any(v["exceptional"] for v in won)
    if persuaded >= 3 or (persuaded == 2 and exceptional):
        return 4
    if persuaded == 2 or (persuaded == 1 and exceptional):
        return 3
    if persuaded == 1:
        return 2 if count == 3 or won[0]["book"] else 1
    return 0


def cases_with_old_skills():
    cases = load_cases()
    for c in cases:
        for p, a in enumerate(c["answers"], 1):
            a["old_skill"] = OLD_SKILL.get((c["n"], p), a["skill"])
        assert {a["old_skill"] for a in c["answers"]} == {"learning", "diplomacy", "stewardship"}, c["n"]
    return cases


def play(head_kind, others, player, prepared, new, sittings, seed=1229):
    random.seed(seed)
    cases, steps, dockets, stats = cases_with_old_skills(), Counter(), Counter(), Counter()
    for _ in range(sittings):
        bench = [Judge(kind, prepared) for kind in (head_kind, others, others)]
        score = 0
        for case in random.sample(cases, 3):
            step = ruling(case, bench, new, player, stats)
            steps[step] += 1
            score += step - 1
        dockets[3 if score >= LANDMARK else 2 if score >= STRONG else 1 if score >= ADEQUATE else 0] += 1
    return ([100 * steps[i] / (3 * sittings) for i in range(5)], [100 * dockets[i] / sittings for i in range(4)], stats)


def ways_line(stats, who):
    total = sum(stats[who, w, "chosen"] for w in WAYS)
    return "  ".join(f"{w} {100 * stats[who, w, 'chosen'] / total:.0f}% chosen, {100 * stats[who, w, 'held'] / max(1, stats[who, w, 'chosen']):.0f}% persuade"
                     for w in WAYS)


def main():
    sittings = int(sys.argv[1]) if len(sys.argv) > 1 else 40000
    print(f"{sittings} sittings of three cases; an arrangement's skill x{FACTOR:g}, study weight {STUDY_WEIGHT:g}. Percent.")
    print(f"{'':46}" + "".join(f"{s:>10}" for s in STEPS) + "  |" + "".join(f"{d:>10}" for d in DOCKETS))
    for who, *setting in SITTINGS:
        lines = []
        for name, new in (("before", False), ("after", True)):
            s, d, stats = play(*setting, new, sittings)
            print(f"{who + ', ' + name:46}" + "".join(f"{x:10.1f}" for x in s) + "  |" + "".join(f"{x:10.1f}" for x in d))
            for group in ("player", "others"):
                if stats[group, "law", "chosen"]:
                    lines.append(f"    {name}, {group}: {ways_line(stats, group)}")
        print("\n".join(lines))


if __name__ == "__main__":
    main()
