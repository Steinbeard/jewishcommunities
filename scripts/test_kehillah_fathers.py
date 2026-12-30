"""The fathers of the men who are alive at a start (scripts/kehillah_fathers.py)."""
import re
import unittest

import kehillah_acronyms as acronyms
import kehillah_fathers as fathers

STARTS = (867, 1066, 1178)
JEWISH = re.compile(r"rabbinism|karaism|kabarism|samaritan|haymanot|malabarism")


def people():
    """id -> (name, birth, death, father, female, Jewish) of every man and woman in our history files."""
    out = {}
    for path in fathers.HISTORY.glob("*.txt"):
        text = re.sub(r"#[^\n]*", "", path.read_text(encoding="utf-8-sig"))
        for key in re.findall(r"(?m)^([\w.]+)\s*=\s*\{", text):
            a, b = fathers.entry(text, key); body = text[a:b]
            born = re.search(r"(-?\d+)\.\d+\.\d+\s*=\s*\{[^{}]*\bbirth\b", body)
            died = re.search(r"(-?\d+)\.\d+\.\d+\s*=\s*\{(?:[^{}]|\{[^{}]*\})*\bdeath\b", body)
            out[key] = (fathers.field(body, "name"), int(born[1]) if born else None, int(died[1]) if died else 9999,
                        fathers.field(body, "father"), fathers.field(body, "female") == "yes",
                        bool(JEWISH.search((fathers.field(body, "rite") or "") + (fathers.field(body, "religion") or "") + (fathers.field(body, "faith") or ""))))
    return out


class Fathers(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.people = people()
        cls.alive = {k: next(y for y in STARTS if p[1] <= y < p[2]) for k, p in cls.people.items()
                     if p[1] is not None and p[5] and not p[4] and any(p[1] <= y < p[2] for y in STARTS)}

    def test_files_are_up_to_date(self):
        new = fathers.build()
        self.assertEqual([p.name for p, t in new.items() if p.read_bytes().decode("utf-8-sig").replace("\r\n", "\n") != t], [])

    def test_everybody_alive_at_a_start_has_a_father_or_a_reason(self):
        self.assertEqual([(k, self.people[k][0]) for k in self.alive if not self.people[k][3] and k not in fathers.UNKNOWN], [])
        self.assertEqual([k for k in fathers.UNKNOWN if self.people[k][3]], [], "listed as unknown, but has a father")

    def test_fathers_fit_their_sons(self):
        for son, dad in fathers.pairs().items():
            _, born, _, father, _, _ = self.people[son]; _, his, died, _, _, _ = self.people[dad]
            with self.subTest(son=son):
                self.assertEqual(father, dad)
                self.assertTrue(18 <= born - his <= 60, born - his)
                self.assertGreaterEqual(died, born, "died before his son was born")
                if dad == fathers.own(son) and son in self.alive: self.assertLess(died, self.alive[son], "still alive at the start")
                self.assertNotEqual(self.people[son][0], self.people[dad][0], "a son named after a father")

    def test_forebears_fit_too(self):
        """The fathers of fathers, who are in the generated file only: ages, no loops, and a court for the living."""
        for son, dad in fathers.parents().items():
            _, born, _, father, _, _ = self.people[son]; _, his, died, _, _, _ = self.people[dad]
            with self.subTest(son=son):
                self.assertEqual(father, dad)
                self.assertTrue(18 <= born - his <= 60, born - his)
                self.assertGreaterEqual(died, born)
                self.assertEqual(dad in self.alive, dad in fathers.COURTS, "alive at a start")
        for key in self.people:
            line = []
            while key in self.people:
                self.assertNotIn(key, line); line.append(key); key = self.people[key][3]

    def test_the_families_reach_their_founders(self):
        def founder(key):
            while self.people.get(key, (None,) * 4)[3] in self.people: key = self.people[key][3]
            return key
        for key, first in {"kehillah_maimon_hadayyan": "kehillah_maimuni_ovadya_i", "9000925": "kehillah_hillelite_hillel",
                           "9000860": "9000861", "9000749": "9000854", "9000741": "kehillah_father_of_9000726"}.items():
            self.assertEqual(founder(key), first)

    def test_the_ri_descends_from_rashi(self):
        """Rashi, Yocheved, Hannah, the Ri; and Rabbenu Tam is Yocheved's son."""
        def entry(key):
            for path in fathers.HISTORY.glob("*.txt"):
                text = path.read_text(encoding="utf-8-sig"); at = fathers.entry(text, key)
                if at: return text[at[0]:at[1]]
        line = ["9001123"]
        while (mother := fathers.field(entry(line[-1]), "mother")) and len(line) < 3:
            self.assertGreaterEqual(self.people[line[-1]][1] - self.people[mother][1], 18)
            self.assertLessEqual(self.people[line[-1]][1] - self.people[mother][1], 45)
            line.append(mother)
        self.assertEqual(line, ["9001123", "kehillah_hannah_bat_meir", "9002005"])
        self.assertEqual(fathers.field(entry("9002005"), "father"), "9000201")
        self.assertEqual(fathers.field(entry("kehillah_sefer_author_rabbenu_tam"), "mother"), "9002005")
        self.assertIn("give_nickname = nick_kehillah_rt_ri", entry("9001123"))
        for uncle in ("rashbam", "rivam"):
            body = entry(f"kehillah_{uncle}")
            self.assertEqual((fathers.field(body, "father"), fathers.field(body, "mother")), ("9002009", "9002005"))
            self.assertIn(f"give_nickname = nick_kehillah_rt_{uncle}", body)
        solomon = entry("kehillah_shlomo_ben_meir")
        self.assertEqual((fathers.field(solomon, "father"), fathers.field(solomon, "mother")), ("9002009", "9002005"))
        born = [self.people[k][1] for k in ("kehillah_rashbam", "kehillah_rivam", "kehillah_shlomo_ben_meir", "kehillah_sefer_author_rabbenu_tam")]
        self.assertEqual(born, sorted(born), "Rabbenu Tam is the youngest")
        self.assertLess(self.people["kehillah_rivam"][2], self.people["9002009"][2], "Rivam died before his father")

    def test_no_son_is_listed_twice(self):
        sons = [r[0] for r in fathers.ATTESTED + fathers.KNOWN + fathers.MADE_UP] + list(fathers.parents())
        self.assertEqual(len(sons), len(set(sons)))

    def test_every_name_has_a_letter(self):
        known = {n for names in acronyms.LETTERS.values() for n in names}
        used = {self.people[k][0] for k in self.alive} | {self.people[self.people[k][3]][0] for k in self.alive if self.people[k][3] in self.people}
        self.assertEqual(sorted(n for n in used - known if not n.startswith("kehillah_sefer_author_") and " " not in n), [])


if __name__ == "__main__":
    unittest.main()
