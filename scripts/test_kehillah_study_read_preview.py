"""Read previews: success amounts, standing gates, first/repeat and refund guards."""
import re
import unittest
from pathlib import Path
from kehillah_track_chance import parse, tokenize
ROOT=Path(__file__).resolve().parents[1]
DEFS=dict((k,v) for k,op,v in parse(tokenize((ROOT/"common/script_values/kehillah_study_flow_generated_values.txt").read_text(encoding="utf-8-sig")))[0])
BASE={"kehillah_study_mastery_xp_by_standing_low":1,"kehillah_study_mastery_xp_by_standing_popular":2,"kehillah_study_mastery_xp_by_standing_esteemed":3,"kehillah_study_mastery_xp_by_standing_authoritative":4,"kehillah_study_mastery_xp_by_standing_foundational":5,"kehillah_learn_torah_xp_repeat_pass":1,"kehillah_talmud_torah_rabbi_xp_first_mastery":1,"kehillah_talmud_torah_rabbi_xp_repeat_mastery":1,"kehillah_study_sacred_standing":8,"kehillah_study_sacred_piety":50,"kehillah_reread_piety_value":17,"kehillah_talmud_torah_first_mastery_piety":25,"kehillah_talmud_torah_repeat_mastery_piety":10,"kehillah_talmud_torah_first_mastery_learning_xp":40,"kehillah_talmud_torah_repeat_mastery_learning_xp":20,"minor_spiritual_fulfillment_value":3,"miniscule_spiritual_fulfillment_value":1,"kehillah_book_learning_xp_large":80,"kehillah_book_learning_xp_small":40,"kehillah_book_liturgy_piety":15}

class Values:
    def __init__(self,standing,first=True,follower=True,work="work_tanakh_torah"):
        self.state=BASE|{"kehillah_study_read_standing":standing,"kehillah_current_first_read_trigger":"yes" if first else "no","kehillah_talmud_torah_follower_trigger":"yes" if follower else "no","is_playable_character":"yes","var:kehillah_study_current_work":"flag:"+work}
    def scalar(self,name):
        if name in self.state:return self.state[name]
        try:return float(name)
        except ValueError:return self.body(DEFS[name]) if name in DEFS else name
    def condition(self,nodes):
        chosen=True
        for key,op,value in nodes:
            if key=="trigger_if":
                chosen=self.condition(next(v for k,_,v in value if k=="limit"))
                if chosen and not self.condition([n for n in value if n[0]!="limit"]):return False
            elif key=="trigger_else":
                if not chosen and not self.condition(value):return False
            elif key=="always":
                if value=="no":return False
            elif key=="OR":
                if not any(self.condition([n]) for n in value):return False
            elif key=="AND":
                if not self.condition(value):return False
            elif key=="NOT":
                if self.condition(value):return False
            elif key=="kehillah_is_book_trigger":return False  # the works here are named ones
            else:
                a,b=self.scalar(key),self.scalar(value)
                if op==">=":
                    if a<b:return False
                elif op==">":
                    if a<=b:return False
                elif a!=b:return False
        return True
    def body(self,nodes,total=0):
        previous=False
        for key,op,value in nodes:
            if key in ("if","else_if","else"):
                eligible=key=="if" or not previous
                limit=next((v for k,o,v in value if k=="limit"),[])
                active=eligible and self.condition(limit)
                if active:total=self.body([n for n in value if n[0]!="limit"],total)
                previous=active if key=="if" else previous or active
            elif key=="value":total=self.scalar(value)
            elif key=="add":total+=self.scalar(value)
        return total
    def reward(self,key):return self.scalar("kehillah_study_read_"+key)

class ReadPreviewTests(unittest.TestCase):
    def test_torah_first_read_with_and_without_tenet(self):
        for follower,xp,piety,learning in [(True,6,75,40),(False,5,50,0)]:
            v=Values(11,follower=follower)
            self.assertEqual([v.reward(k) for k in ["xp","piety","learning","fulfillment"]],[xp,piety,learning,3])

    def test_standing_reward_and_sacred_boundaries(self):
        for standing,xp in [(4,1),(5,2),(6,2),(7,3),(8,4),(9,5),(11,5)]:
            v=Values(standing,follower=False)
            self.assertEqual(v.reward("xp"),xp)
            self.assertEqual(v.reward("piety"),50 if standing>=8 else 0)
            self.assertEqual(v.reward("fulfillment"),3 if standing>=8 else 0)

    def test_reread_is_not_given_first_read_rewards(self):
        v=Values(11,first=False)
        self.assertEqual([v.reward(k) for k in ["xp","piety","learning","fulfillment"]],[2,77,20,1])

    def test_book_learning_reward_applies_once(self):
        self.assertEqual(Values(7,work="work_moreh_nevukhim").reward("learning"),120)
        self.assertEqual(Values(7,first=False,work="work_moreh_nevukhim").reward("learning"),20)

    def test_read_has_explicit_tooltip_and_refund_wraps_the_actual_payment(self):
        text=(ROOT/"events/kehillah_study_torah_events.txt").read_text(encoding="utf-8-sig")
        read=text.split("name = kehillah_study_torah.0002.read",1)[1].split("name = kehillah_study_torah.0002.never_mind",1)[0]
        self.assertIn("kehillah_reading_read_option_tt_effect = yes",read)
        cancel=text.split("name = kehillah_study_torah.0002.never_mind",1)[1].split("\n\tafter =",1)[0]
        self.assertIn("var:kehillah_study_opening_paid ?= 1",cancel)
        self.assertEqual(cancel.count("add_piety = kehillah_learn_torah_piety_cost"),1)
        self.assertIn("custom_tooltip = KEHILLAH_STUDY_OPENING_REFUND",cancel)
        self.assertIn("remove_variable = kehillah_study_opening_paid",text.split("name = kehillah_study_torah.0002.never_mind",1)[1])

    def test_read_breakdown_covers_every_book_once(self):
        """Each book reaches its groups once per method it can roll with (and once for a first reading), and every name exists."""
        import json
        from kehillah_mastery_methods import METHODS
        from kehillah_track_chance import track_profiles
        text=(ROOT/"common/script_values/kehillah_study_option_tooltip_generated_values.txt").read_text(encoding="utf-8-sig")
        defs={k for k,_,_ in parse(tokenize(text))[0]}
        order=json.loads((ROOT/"scripts/kehillah_library_catalog.json").read_text(encoding="utf-8-sig"))["order"]
        order.remove("work_authored_01")  # a book written in play is looked up by itself, below
        profiles=track_profiles(ROOT,METHODS)
        for group in range(1,5):
            body=text.split(f"\nkehillah_study_option_g{group}_read = {{",1)[1].split("\n}",1)[0]
            used=re.findall(r"flag:(\w+) .*add = (\w+) }",body)
            self.assertEqual([w for w,_ in used],[w for w in order for _ in (["first",*profiles[w]] if w in profiles else [None])])
            self.assertFalse({name for _,name in used}-defs)
            self.assertIn("kehillah_bind_book_trigger",body)

    def test_opening_title_has_a_name_for_every_course(self):
        custom=(ROOT/"common/customizable_localization/kehillah_study_flow_custom_loc.txt").read_text(encoding="utf-8-sig")
        loc=(ROOT/"localization/english/kehillah_study_flow_l_english.yml").read_text(encoding="utf-8-sig")
        title=custom.split("KehillahStudyOpeningTitle = {",1)[1].split("\n}",1)[0]
        keys=re.findall(r"localization_key = (\w+)",title)
        self.assertEqual(len(keys),4)
        for key in keys:self.assertEqual(loc.count(f" {key}:0 "),1,key)

if __name__ == "__main__":unittest.main()
