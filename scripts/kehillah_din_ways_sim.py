"""What it does to rulings and dockets that each answer is argued in its own way (2026-12-29).

Run from anywhere: python scripts/kehillah_din_ways_sim.py [sittings]
docs/implementation/2026-12-29-bet-din-ways-of-arguing.md has the results. The benches, the traits, the winner,
the steps and the docket are those of kehillah_din_sway_sim.py; this plays the same sittings under four rules:
  no kinds  before the kinds of argument (a35c3adb): a judge cites his book for the ruling or for another reading,
            whichever he likes, with his depth in it
  Learning  the first build (master at 8d70fa8a): settled law and another reading are argued with Learning; depth
            counts only in the answer's own way, a book cited the other way adds the reading alone; an arrangement
            counts its skill several times and cites nothing; an AI judge leans to an answer whose way he has studied
  half      each answer has its own skill again, and study of the other kind counts by half
  one screen  the same, and the judge cites with his answer: the best book for its kind, with no other choice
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
from kehillah_generate_ruling_cases import load_cases

FACTOR = value("kehillah_din_arrangement_skill_factor")
STUDY_WEIGHT = value("kehillah_din_ai_study_weight")
OTHER_KIND = value("kehillah_din_other_kind_depth_factor")
WAYS = ("law", "reading", "arrangement")
OTHER = {"law": "reading", "reading": "law"}
RULES = ("no kinds", "Learning", "half", "one screen")
# An AI judge's weights on the source screen of the second and third rules: the answer's own way, the other, no book.
AI_OWN, AI_OTHER, AI_NONE = 50, 10, 25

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

    def odds(self, answer, rules, cites):
        """(chance to persuade, its exceptional share, the book), citing in the way named, or None for no book."""
        way = answer["way"]
        skill = "learning" if rules == "Learning" and way != "arrangement" else answer["skill"]
        if rules != "no kinds" and way == "arrangement":
            total = round(FACTOR * self.points(skill)) + self.prepared
            return min(CEILING, max(FLOOR, total)), 0, None
        src = self.cite(answer["topic"], cites) if cites else None
        depth = src[0] if src and (rules == "no kinds" or cites == way) else 0
        points, exc = DEPTH * depth, EXC * depth
        if rules in ("half", "one screen") and cites == way:
            other = self.cite(answer["topic"], OTHER[way])
            half = int(OTHER_KIND * DEPTH * other[0] + 0.5) if other else 0
            if half > points:
                points, src = half, src or other  # a reading known only from a code is argued from the code
        total = self.points(skill) + self.prepared + (READ + points + exc if src else 0)
        total = min(CEILING, max(FLOOR, total))
        return total, min(exc, total), src and src[1]

    def best(self, answer, rules):
        choices = (answer["way"],) if rules == "one screen" else ("law", "reading", None)
        return max((self.odds(answer, rules, c) for c in choices), key=lambda o: o[0])

    def weigh(self, answers, votes, rules):
        weights = []
        for i, a in enumerate(answers):
            w = 30 + 20 * len(self.traits & set(a.get("plus", ())))
            if rules != "no kinds" and a["way"] != "arrangement":
                src = self.cite(a["topic"], a["way"])
                w += STUDY_WEIGHT if src and src[0] >= 1 else 0
            for v in votes:
                if v["answer"] == i and v["held"]:
                    w += SWAY[1] if v["exceptional"] else SWAY[0]
                    w += SWAY[2] if v["book"] and self.book(v["book"]) is None else 0
            weights.append(w * 0.25 ** len(self.traits & set(a.get("minus", ()))))
        return random.choices(range(3), weights)[0]

    def source(self, answer, rules):
        """An AI judge's choice on the source screen. With no kinds: 50 for the law, 25 for another reading, 25 for no book."""
        if rules == "one screen":
            return answer["way"]
        own = answer["way"] if rules != "no kinds" and answer["way"] != "arrangement" else "law"
        first, second, none = (50, 25, 25) if rules == "no kinds" else (AI_OWN, AI_OTHER, AI_NONE)
        open_ = [(c, w) for c, w in ((own, first), (OTHER[own], second)) if self.cite(answer["topic"], c)] + [(None, none)]
        return random.choices([c for c, _w in open_], [w for _c, w in open_])[0]


def ruling(case, bench, rules, player, stats):
    answers, votes = case["answers"], []
    for seat, judge in enumerate(bench):
        if seat == 0 and player:
            i = max(range(3), key=lambda k: judge.best(answers[k], rules)[0])
            chance, exc, book = judge.best(answers[i], rules)
        else:
            i = judge.weigh(answers, votes, rules)
            chance, exc, book = judge.odds(answers[i], rules, judge.source(answers[i], rules))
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


def play(head_kind, others, player, prepared, rules, sittings, seed=1229):
    random.seed(seed)
    cases, steps, dockets, stats = load_cases(), Counter(), Counter(), Counter()
    for _ in range(sittings):
        bench = [Judge(kind, prepared) for kind in (head_kind, others, others)]
        score = 0
        for case in random.sample(cases, 3):
            step = ruling(case, bench, rules, player, stats)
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
    print(f"{sittings} sittings of three cases; an arrangement's skill x{FACTOR:g}, study weight {STUDY_WEIGHT:g}, other kind x{OTHER_KIND:g}. Percent.")
    print(f"{'':48}" + "".join(f"{s:>10}" for s in STEPS) + "  |" + "".join(f"{d:>10}" for d in DOCKETS))
    for who, *setting in SITTINGS:
        lines = []
        for rules in RULES:
            s, d, stats = play(*setting, rules, sittings)
            print(f"{who + ', ' + rules:48}" + "".join(f"{x:10.1f}" for x in s) + "  |" + "".join(f"{x:10.1f}" for x in d))
            for group in ("player", "others"):
                if stats[group, "law", "chosen"]:
                    lines.append(f"    {rules}, {group}: {ways_line(stats, group)}")
        print("\n".join(lines))


if __name__ == "__main__":
    main()
