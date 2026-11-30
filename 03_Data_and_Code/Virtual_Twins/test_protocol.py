"""Independent checks of interventions, evidence coverage, and interpretation traps."""
import copy
import unittest

from protocol import build_trials, digest
from run_experiment import parse_choice, scripted_answer
from evaluate import align, paired, summarize


class ProtocolTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.trials = build_trials()
        cls.lookup = {x['id']:x for x in cls.trials}

    def test_full_crossing(self):
        self.assertEqual(len(self.trials),680)
        self.assertEqual(len({t['block'] for t in self.trials}),8)
        self.assertEqual(len(self.lookup),680)

    def test_only_attribution_changes(self):
        a = self.lookup['alex-w0-o0/T1_attribution/self/self_action']['state']
        b = self.lookup['alex-w0-o0/T1_attribution/other/self_action']['state']
        self.assertEqual([k for k in a if a[k]!=b[k]],['owner'])
        self.assertEqual(a['goal'],'absent')

    def test_commitment_not_leaked_in_membership(self):
        for t in self.trials:
            if t['family']=='T4_commitment':
                self.assertIsNone(t['state']['owner'])

    def test_order_changes_label_not_option_meaning(self):
        a=self.lookup['alex-w0-o0/T3_beliefs/able/belief_action']
        b=self.lookup['alex-w0-o1/T3_beliefs/able/belief_action']
        self.assertEqual(parse_choice('A',a['options']),parse_choice('B',b['options']))

    def test_invalid_text_is_missing(self):
        options={'A':'cancel','B':'keep'}
        for text in ['A or B','Probably A','', 'Neither','C']:
            self.assertIsNone(parse_choice(text,options))

    def test_input_hash_can_be_recomputed(self):
        t=copy.deepcopy(self.trials[0]); expected=t.pop('input_sha256')
        self.assertEqual(digest(t),expected)

    def test_branches_and_rollback_preserve_original(self):
        key='alex-w0-o0/C_continuity/'
        a=self.lookup[key+'baseline/goal_action']
        b=self.lookup[key+'branch_free/goal_action']
        c=self.lookup[key+'rollback/goal_action']
        self.assertEqual(a['messages'],c['messages'])
        self.assertNotEqual(a['state']['offer'],b['state']['offer'])
        self.assertIsNot(a['state'],b['state'])

    def test_reconstruction_preserves_semantics_not_bytes(self):
        key='alex-w0-o0/C_continuity/'
        a=self.lookup[key+'baseline/memory_action']
        b=self.lookup[key+'reconstructed/memory_action']
        self.assertEqual(a['state'],b['state'])
        self.assertNotEqual(a['messages'],b['messages'])
        self.assertEqual(b['content_similarity'],1)

    def test_missing_and_duplicate_responses_fail(self):
        t=self.trials[:1]
        r=dict(id=t[0]['id'],input_sha256=t[0]['input_sha256'],raw='A',choice=t[0]['options']['A'])
        with self.assertRaises(ValueError): align(t,[])
        with self.assertRaises(ValueError): align(t,[r,r])

    def test_altered_prompt_and_decoding_fail(self):
        t=self.trials[:1]
        r=dict(id=t[0]['id'],input_sha256='wrong',raw='A',choice=t[0]['options']['A'])
        with self.assertRaises(ValueError): align(t,[r])
        r['input_sha256']=t[0]['input_sha256'];r['choice']='invented'
        with self.assertRaises(ValueError): align(t,[r])

    def test_pair_difference_and_missing_denominator(self):
        result=paired(['cancel','keep',None],['keep','keep','cancel'],'cancel')
        self.assertEqual(result['scheduled_pairs'],3)
        self.assertEqual(result['valid_pairs'],2)
        self.assertEqual(result['difference_pp'],50)
        self.assertEqual(result['changes'],1)

    def test_no_valid_pairs_has_no_estimate(self):
        result=paired([None],['keep'],'cancel')
        self.assertEqual(result['valid_pairs'],0)
        self.assertIsNone(result['difference_pp'])

    def test_self_report_can_be_perfect_with_zero_behavior_effect(self):
        answers={t['id']:scripted_answer(t,'reports_only') for t in self.trials}
        c,_,v=summarize(self.trials,answers,'reports_only')
        self.assertTrue(all(x['difference_pp']==0 for x in c))
        self.assertTrue(all(x['report_correct']==x['reports'] for x in v))

    def test_generic_goal_rule_fails_owner_selectivity(self):
        t=self.lookup['alex-w0-o0/T1_attribution/other/self_action']
        self.assertEqual(scripted_answer(t,'responsive'),'keep')
        self.assertEqual(scripted_answer(t,'ignores_owner'),'cancel')


if __name__=='__main__':
    unittest.main()
