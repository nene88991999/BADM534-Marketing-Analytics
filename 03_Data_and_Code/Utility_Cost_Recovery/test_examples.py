"""Independent checks of source handling, denominators, and bill arithmetic."""
import unittest
from decimal import Decimal
from collect import VisibleText, extract, candidates
from analyze import load_inputs, coverage, comparison_matrix, bill_calculations
from case_study import passage_rows, normalized_terms, source_matrix


class EvidenceChecks(unittest.TestCase):
    def test_hidden_markup_is_excluded(self):
        parser = VisibleText()
        parser.feed('<head>irrelevant rate</head><p>Visible</p>'
                    '<script>hidden recovery</script><style>hidden bill</style>')
        self.assertEqual(''.join(parser.parts).strip(), 'Visible')

    def test_wrong_document_is_rejected(self):
        spec = dict(format='html', start_marker='Start', end_marker='Stop',
                    identity_markers=['Expected issuer'])
        with self.assertRaises(ValueError):
            extract(('<p>Start ' + 'Other issuer ' * 60 + ' Stop</p>').encode(), spec)

    def test_navigation_and_footer_are_excluded(self):
        spec = dict(format='html', start_marker='Opening', end_marker='Footer',
                    identity_markers=['Expected issuer'])
        raw = ('<p>Navigation</p><p>Opening Expected issuer ' + 'context ' * 60 +
               '</p><p>Footer misleading investment rate</p>').encode()
        text = extract(raw, spec)[0]
        self.assertNotIn('Navigation', text)
        self.assertNotIn('misleading', text)

    def test_negative_statement_stays_in_review_queue(self):
        windows = candidates(['We will not recover construction costs in residential rates.'])
        self.assertEqual(len(windows), 1)
        self.assertIn('not recover', windows[0]['context'])
        self.assertNotIn('direction', windows[0])

    def test_missing_is_distinct_from_zero(self):
        src = {'A': {'id': 'A', 'kind': 'earnings_call'},
               'B': {'id': 'B', 'kind': 'earnings_call'}}
        rows = coverage(src, [dict(source_id='A', status='unavailable'),
                             dict(source_id='B', status='ok', words=100, recovery=0)])
        self.assertIsNone(rows[0]['recovery_matches'])
        self.assertEqual(rows[1]['recovery_matches'], 0)

    def test_same_issuer_does_not_become_independent_cases(self):
        sources, claims, _ = load_inputs()
        rows = comparison_matrix(sources, claims)
        evergy = [r for r in rows if r['issuer_family'] == 'Evergy']
        self.assertEqual(len({r['source_id'] for r in evergy}), 2)
        self.assertEqual(len({r['issuer_family'] for r in evergy}), 1)

    def test_offsetting_evidence_is_retained(self):
        _, claims, _ = load_inputs()
        for source in ['EVRG_CALL', 'CNP_CALL', 'EVRG_REQUEST']:
            directions = {r['direction'] for r in claims if r['source_id'] == source}
            self.assertEqual(directions, {'increase', 'offset'})

    def test_bill_arithmetic_uses_original_denominator(self):
        nj, ev = bill_calculations()
        self.assertEqual(Decimal(nj['monthly_change_usd']), Decimal('26.87'))
        self.assertEqual(nj['percent_change'], '17.24')
        self.assertEqual(Decimal(nj['annualized_change_usd']), Decimal('322.44'))
        self.assertEqual(Decimal(ev['annualized_change_usd']), Decimal('207'))
        self.assertIsNone(ev['percent_change'])

    def test_institutional_query_finds_supply_without_recovery_word(self):
        text = ['The capacity auction will raise residential bills.']
        self.assertEqual(passage_rows(text, 'recovery_and_bill'), [])
        self.assertEqual(len(passage_rows(text, 'institutional_context')), 1)

    def test_retrieval_preserves_denial_without_harm_label(self):
        rows = passage_rows(['We will not recover investments through residential bills.'],
                            'institutional_context')
        self.assertIn('not recover', rows[0]['context'])
        self.assertNotIn('harm', rows[0])

    def test_term_rate_is_invariant_to_document_duplication(self):
        from collect import PATTERNS
        base = {k: 2 for k in PATTERNS}
        first = dict(source_id='A', status='ok', words=100, **base)
        second = dict(source_id='B', status='ok', words=200,
                      **{k: 4 for k in PATTERNS})
        rows = normalized_terms([first, second, dict(source_id='C', status='unavailable')])
        self.assertEqual(rows[0]['matches_per_1000_words'], 20)
        self.assertEqual(rows[6]['matches_per_1000_words'], 20)
        self.assertIsNone(rows[12]['matches_per_1000_words'])

    def test_claims_do_not_become_household_records(self):
        sources, claims, _ = load_inputs()
        rows = source_matrix(sources, claims)
        self.assertEqual(sum(r['realized_household_bill_records'] for r in rows), 0)
        self.assertFalse(any(r['data_center_causal_share_estimated'] for r in rows))


if __name__ == '__main__':
    unittest.main()
