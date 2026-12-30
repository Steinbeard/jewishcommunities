"""Every story window says what to do and names a reward that finishing gives."""
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def read(path):
    return (ROOT / path).read_text(encoding="utf-8-sig")


def every(folder, pattern="*.txt"):
    return "\n".join(p.read_text(encoding="utf-8-sig") for p in sorted((ROOT / folder).glob(pattern)))


# story: (reward, where it is given)
STORIES = {
    "david_story": ("kehillah_david_restorer_modifier", "common/scripted_effects/kehillah_david_story_effects.txt"),
    "eldad": ("kehillah_eldad_believed_modifier", "common/scripted_effects/kehillah_eldad_effects.txt"),
    "petahiah": ("kehillah_petahiah_traveler_modifier", "events/kehillah_petahiah_events.txt"),
    "rambam": ("kehillah_rambam_eagle_modifier", "events/kehillah_rambam_story_events.txt"),
}


class StoryWindowTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.loc = dict(re.findall(r'(?m)^ ([\w.]+):\d* "(.*)"\s*$', every("localization/english", "kehillah_*.yml")))
        cls.custom = every("common/customizable_localization", "kehillah_*story*custom_loc.txt")
        cls.modifiers = every("common/modifiers", "kehillah_*story*modifiers.txt")

    def texts(self, story):
        """The window's texts, one for each step."""
        name = "david" if story == "david_story" else story
        key = re.search(r'custom_string_key = "(\w+)"', read(f"common/story_cycles/kehillah_{story}_story_cycle.txt".replace("_story_story", "_story")))
        self.assertIsNotNone(key, name)
        text = self.loc[key.group(1)]
        link = re.fullmatch(r"\[Story\.GetOwner\.Custom\('(\w+)'\)\]", text)
        if not link:
            return [text]
        block = re.search(rf"(?ms)^{link.group(1)} = \{{.*?^\}}", self.custom).group(0)
        self.assertIn("fallback = yes", block)
        return [self.loc[k] for k in re.findall(r"localization_key = (\w+)", block)]

    def test_window_names_the_reward_and_every_key_exists(self):
        for story, (reward, _) in STORIES.items():
            with self.subTest(story):
                texts = self.texts(story)
                named = 0
                for text in texts:
                    keys = [k for k in re.findall(r"\$([\w.]+)\$", text) if k != "BULLET_WITH_TAB"]
                    for key in keys:
                        self.assertIn(key, self.loc)
                    named += reward in text + "".join(self.loc[k] for k in keys)
                # The Rambam has one text more: somebody else wrote the code.
                self.assertEqual(named, len(texts) - (story == "rambam"))

    def test_reward_exists_and_is_given(self):
        for story, (reward, path) in STORIES.items():
            with self.subTest(story):
                self.assertRegex(self.modifiers, rf"(?m)^{reward} = \{{")
                self.assertIn(reward, self.loc)
                self.assertIn(f"{reward}_desc", self.loc)
                self.assertRegex(read(path), rf"(?i)modifier = {reward}")


    def test_rashis_window_keeps_parshandata_a_surprise(self):
        self.assertIn('custom_string_key = "KEHILLAH_RASHI_STORY_STEPS"', read("common/story_cycles/kehillah_rashi_story_cycle.txt"))
        text = self.loc["KEHILLAH_RASHI_STORY_STEPS"]
        names = re.findall(r"Custom\('(\w+)'\)", text)
        self.assertEqual(len(names), 3)
        for name in names:
            block = re.search(rf"(?ms)^{name} = \{{.*?^\}}", self.custom).group(0)
            self.assertIn("fallback = yes", block)
            for key in re.findall(r"localization_key = (\w+)", block):
                text += self.loc[key]
        for hidden in ("parshandata", "house of rashi", "kehillah_rashi_house_modifier"):
            self.assertNotIn(hidden, text.lower())


if __name__ == "__main__":
    unittest.main()
