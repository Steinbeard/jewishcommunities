"""The shipped arms match the generator, and no two communities look alike."""
import re
import unittest

import kehillah_community_arms as arms

READ = lambda rel: (arms.ROOT / rel).read_text(encoding='utf-8-sig')


class CommunityArms(unittest.TestCase):
    def test_named_files_are_current_and_complete(self):
        found = set()
        for name in arms.NAMED_FILES:
            text = READ(arms.ARMS + name)
            for title in re.findall(r'(?m)^(d_kehillah_\w+) = \{', text):
                found.add(title.removeprefix('d_kehillah_'))
                self.assertIn(arms.community_arms(title), text, title)
        self.assertEqual(found, set(arms.REGION_OF))

    def test_no_two_named_shields_are_alike(self):
        seen = {}
        for key in arms.REGION_OF:
            text = arms.community_arms('d_kehillah_' + key).split('\n', 1)[1]
            if 'pattern_solid' in text:  # its other colours never show
                text = re.sub(r'(?m)^\tcolor[23] = .*\n', '', text)
            self.assertNotIn(text, seen, f'{key} looks like {seen.get(text)}')
            seen[text] = key

    def test_founding_pools_exist(self):
        effect = READ('common/scripted_effects/kehillah_coa_effects.txt')
        pools = READ(arms.LISTS + 'kehillah_coa_templates.txt')
        templates = READ(arms.ARMS + 'kehillah_random_templates.txt')
        used = set(re.findall(r'generate_coa = (\w+)', effect))
        self.assertEqual(used, {'kehillah_community_' + r for r in arms.REGIONS})
        for region, r in arms.REGIONS.items():
            self.assertIn(f'\tkehillah_community_{region} = {{', pools)
            for look in r['looks']:
                self.assertIn(f'\t\t1 = kehillah_{region}_{look}\n', pools)
                self.assertIn(f'\tkehillah_{region}_{look} = {{', templates)


if __name__ == '__main__':
    unittest.main()
