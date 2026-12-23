"""The hunt and university overrides are vanilla plus one gate line. Fails when a
CK3 patch changes either file, which means the generator needs re-running."""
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


if __name__ == "__main__":
    unittest.main()
