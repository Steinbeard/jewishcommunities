"""The hunt and university overrides are vanilla plus one gate line. Fails when a
CK3 patch changes either file, which means the generator needs re-running."""
import re
import unittest

from kehillah_activity_gate_overrides import FOLDER, GATES, ROOT, gate_line
from kehillah_revival_build import GAME


def text(path):
    return path.read_bytes().decode("utf-8-sig").replace("\r\n", "\n")


class ActivityGates(unittest.TestCase):
    def test_only_the_gate_differs_from_installed_vanilla(self):
        for name, (_, trigger) in GATES.items():
            with self.subTest(name):
                ours = text(ROOT / FOLDER / name)
                self.assertEqual(ours.count(gate_line(trigger)), 1)
                body = ours.split("\n", 3)[3].replace(gate_line(trigger), "")
                self.assertEqual(body, text(GAME / FOLDER / name))

    def test_the_unlock_perk_is_out_of_reach_of_three_starting_perks(self):
        triggers = text(ROOT / "common/scripted_triggers/kehillah_activity_gate_triggers.txt")
        perk, = re.findall(r"has_perk = (\w+)", triggers)
        tree = text(ROOT / "common/lifestyle_perks/00_learning_2_scholarship_tree_perks.txt")
        blocks = {b.split(" ", 1)[0]: b for b in re.split(r"^(?=\w+_perk = \{)", tree, flags=re.M)[1:]}
        self.assertIn("kehillah_perk_university_visit_effect", blocks[perk])
        self.assertEqual(tree.count("kehillah_perk_university_visit_effect"), 1)

        def depth(name):
            parents = re.findall(r"^\tparent = (\w+)", blocks[name], re.M)
            return 1 + min(map(depth, parents), default=0)

        self.assertGreaterEqual(depth(perk), 4)


if __name__ == "__main__":
    unittest.main()
