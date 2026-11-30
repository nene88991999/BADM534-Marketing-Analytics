"""Independent source, denominator, monetary, and simulation checks."""
import hashlib
import json
from pathlib import Path
import numpy as np
import pandas as pd
from common import HERE, DATA, money, read_json, write_json


def main(out):
    checks = []
    manifest = read_json(HERE/'source_manifest.json')
    for entry in manifest['files']:
        path = HERE/entry['path']
        assert hashlib.sha256(path.read_bytes()).hexdigest() == entry['sha256'], path
    checks.append('All frozen inputs match SHA-256 manifest')
    menu = read_json(DATA/'observed/menu_snapshot.json')['records']
    assert len(menu) == 30 and len({r['restaurant_id'] for r in menu}) == 30
    assert sum(r['status']=='fees_displayed' for r in menu) == 29
    assert sum(r['status']=='closed' for r in menu) == 1
    counts = pd.read_csv(out/'service_rates.csv')
    assert counts.menus.sum() == 29 and counts.denominator.eq(29).all()
    checks.append('30 sampled menus, 29 observed fee schedules, one closed menu retained')
    bag = pd.read_csv(out/'bag_decomposition.csv')
    assert np.allclose(bag.computed_pretax_pretip_amount, [14.97, 50.66, 52.45])
    assert bag[['tax','tip','checkout_total']].isna().all().all()
    assert money('52.45')-money('50.66') == money('1.79')
    assert money('7')+money('2.49')+money('5')+money('1.29')+money('.79') == money('16.57')
    checks.append('Historical and current monetary sums reconcile; unknown checkout fields remain missing')
    units = pd.read_csv(out/'evidence_paragraphs.csv')
    assert len(units)==14 and units.paragraph.is_unique
    assert '7.49' in units.loc[units.paragraph.eq(47),'text'].iloc[0]
    assert 'six-click' in units.loc[units.paragraph.eq(85),'text'].iloc[0]
    checks.append('Selected historical paragraphs retain numerical and process anchors')
    trial = pd.read_csv(out/'synthetic/experiment.csv')
    effects = pd.read_csv(out/'synthetic/experiment_effects.csv')
    for r in effects.itertuples():
        independent = 0.
        for _, block in trial.groupby('urgency'):
            a = block.loc[block.delayed.eq(1),r.outcome]
            b = block.loc[block.delayed.eq(0),r.outcome]
            independent += len(block)/len(trial)*(a.sum()/len(a)-b.sum()/len(b))
        assert abs(100*independent-r.effect_pp) < 1e-6
    assert trial.participant.is_unique and trial.synthetic.all()
    assert effects.n_assigned.eq(1600).all()
    choice = pd.read_csv(out/'synthetic/choice_profiles.csv')
    assert abs(choice.hypothetical_choice_share.sum()-1) < 1e-7
    clv = pd.read_csv(out/'synthetic/retention.csv')
    assert clv.unwanted_charges_pv_usd.iloc[0] == 0
    assert clv.firm_margin_pv_usd.is_monotonic_increasing
    checks.append('All-participant synthetic effects, choice probabilities, and retention boundary checked')
    assert len(list((out/'figures').glob('*.tex'))) == 8
    checks.append('Eight editable TikZ figures generated from tables or explicit conceptual relationships')
    write_json(out/'verification.json', dict(status='passed', checks=checks,
        scope='Offline numerical reproduction; current menus are a single convenience snapshot.'))


if __name__ == '__main__':
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument('--output', type=Path, default=HERE/'results')
    main(parser.parse_args().output.resolve())
