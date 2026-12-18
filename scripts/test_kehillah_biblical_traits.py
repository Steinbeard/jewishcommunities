"""Audit authored biblical/tzadik profiles against native trait definitions."""
import os
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
GAME = Path(os.environ.get("CK3_GAME_PATH", r"E:\Program Files (x86)\Steam\steamapps\common\Crusader Kings III\game"))
MAJOR = {"9000501", "9000502", "kehillah_sefer_author_joshua", "kehillah_sefer_author_samuel_prophet", "kehillah_ancient_isaiah", "kehillah_sefer_author_jeremiah", "kehillah_sefer_author_ezra", "kehillah_sefer_author_nehemiah"}

def blocks(text):
    # Strip comments before counting braces; nested dated blocks stay together.
    text=re.sub(r"#[^\n]*", "", text)
    for match in re.finditer(r"^(\w+)\s*=\s*\{",text,re.M):
        start=match.end(); end=start; depth=1
        while depth and end<len(text):
            depth+=(text[end]=="{")-(text[end]=="}"); end+=1
        yield match[1],text[start:end-1]

class BiblicalTraits(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        if not (GAME/"common/traits").is_dir(): raise unittest.SkipTest("Set CK3_GAME_PATH to the installed game for native trait categories")
        cls.traits={}
        for base in [GAME,ROOT]:
            for p in (base/"common/traits").glob("*.txt"):
                cls.traits.update(blocks(p.read_text(encoding="utf-8-sig")))
        cls.history={}
        for p in (ROOT/"history/characters").glob("*.txt"):
            cls.history.update(blocks(p.read_text(encoding="utf-8-sig")))
        cls.targets={ident for ident,body in cls.history.items() if re.search(r"\btrait\s*=\s*saint\b",body)}
        registry=(ROOT/"common/scripted_effects/kehillah_biblical_tzadikim_effects.txt").read_text(encoding="utf-8-sig")
        cls.targets.update(re.findall(r"CHARACTER\s*=\s*([\w]+)",registry))
        cls.targets.update(MAJOR)

    def test_every_tzadik_and_major_profile_has_personality_and_education(self):
        for ident in self.targets:
            with self.subTest(character=ident):
                self.assertIn(ident,self.history)
                body=self.history[ident]
                traits=re.findall(r"\btrait\s*=\s*(\w+)",body)
                personality=[t for t in traits if re.search(r"\bcategory\s*=\s*personality\b",self.traits.get(t,""))]
                education=[t for t in traits if re.search(r"\bcategory\s*=\s*education\b",self.traits.get(t,""))]
                self.assertEqual(len(personality),3,personality)
                self.assertEqual(len(education),1,education)
                self.assertRegex(body,r"disallow_random_traits\s*=\s*yes")

    def test_profiles_use_valid_nonconflicting_traits(self):
        for ident in self.targets:
            traits=re.findall(r"\btrait\s*=\s*(\w+)",self.history[ident])
            self.assertEqual(len(traits),len(set(traits)),ident)
            for trait in traits:
                self.assertTrue(trait in self.traits,(ident,trait))
                opposing=re.search(r"\bopposites\s*=\s*\{([^}]*)\}",self.traits[trait])
                if opposing:
                    self.assertFalse(set(opposing[1].split()) & set(traits),(ident,trait))

    def test_moshe_profile_and_representative_roles_remain_distinct(self):
        for ident,education in {"kehillah_sefer_author_moses":"education_learning_5", "kehillah_bib_joseph":"education_stewardship_4", "kehillah_ancient_deborah":"education_martial_4", "kehillah_ancient_esther":"education_intrigue_4"}.items():
            self.assertRegex(self.history[ident],r"trait\s*=\s*"+education+r"\b")
        self.assertRegex(self.history["kehillah_sefer_author_moses"],r"trait\s*=\s*stuttering\b")
        self.assertRegex(self.history["9000501"],r"trait\s*=\s*lifestyle_poet\b")

if __name__ == "__main__": unittest.main()
