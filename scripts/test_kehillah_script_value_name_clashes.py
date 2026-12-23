"""No two script values may share CK3's 32-bit name hash.

2026-12-23: in a live test one script value returned another's number, with nothing in any log.
The two names had the same MurmurHash3 (seed 0), the only such pair among 78,446 names, so CK3
appears to look script values up by that hash. With this many generated names a clash is a real
possibility; the cure is to rename one of the two in its generator.
"""
import re
import unittest
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
VANILLA = Path("E:/Program Files (x86)/Steam/steamapps/common/Crusader Kings III/game/common/script_values")
K = 0xFFFFFFFF


def murmur3(data, h=0):
    whole = len(data) // 4 * 4
    for i in range(0, len(data), 4):
        k = int.from_bytes(data[i:i + 4], "little") * 0xCC9E2D51 & K
        h ^= ((k << 15 | k >> 17) & K) * 0x1B873593 & K
        if i < whole:
            h = ((h << 13 | h >> 19) & K) * 5 + 0xE6546B64 & K
    h ^= len(data)
    h = (h ^ h >> 16) * 0x85EBCA6B & K
    h = (h ^ h >> 13) * 0xC2B2AE35 & K
    return h ^ h >> 16


def clashes(names):
    seen = defaultdict(set)
    for name in names:
        seen[murmur3(name.encode())].add(name)
    return [sorted(same) for same in seen.values() if len(same) > 1]


def value_names():
    """The mod's script values, and vanilla's where the game is installed."""
    names = set()
    for folder in (ROOT / "common/script_values", VANILLA):
        for path in folder.glob("*.txt"):
            names |= set(re.findall(r"^(\w+)\s*=", path.read_text(encoding="utf-8-sig", errors="replace"), re.M))
    return names


class NameClashTests(unittest.TestCase):
    def test_the_hash_finds_the_clash_seen_in_the_game(self):
        pair = ["kehillah_reading_work_bavli_nezikin_aggadah_target_t7_df",
                "kht_old_kehillah_lib_mastery_chance_work_seder_rav_amram_t6_d2"]
        self.assertEqual(clashes(pair), [pair])

    def test_no_two_script_values_share_a_hash(self):
        names = value_names()
        self.assertGreater(len(names), 10000)
        self.assertEqual(clashes(names), [])


if __name__ == "__main__":
    unittest.main()
