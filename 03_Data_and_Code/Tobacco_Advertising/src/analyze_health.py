"""Describe lung-cancer mortality by sex while keeping campaign attribution open."""
import pandas as pd
from common import output_path, save_csv, save_json, save_chart, BLUE, ORANGE


def main(out):
    import matplotlib.pyplot as plt
    mortality = pd.read_csv(out / 'data/mortality.csv')
    mortality = mortality.loc[mortality.race.eq('All') & mortality.sex.isin(['Male', 'Female'])].copy()
    # Shared axes prevent a visual exaggeration of the sex comparison. Rates use
    # the 2000 U.S. standard population, all ages, per 100,000 persons of each sex.
    fig, ax = plt.subplots(figsize=(8.4, 4.7))
    for sex, color, marker in [('Female', ORANGE, 'o'), ('Male', BLUE, 's')]:
        m = mortality.loc[mortality.sex.eq(sex)].sort_values('year')
        ax.plot(m.year, m.deaths_per_100000, color=color, marker=marker,
                markevery=5, markersize=4, label=sex)
    ax.set(xlabel='Year of death', ylabel='Age-adjusted deaths per 100,000',
           ylim=(0, 100), title='U.S. Lung and Bronchus Cancer Mortality, All Ages')
    ax.legend(frameon=False); ax.spines[['top', 'right']].set_visible(False)
    save_chart(fig, out, 'lung_cancer_mortality')
    save_csv(mortality[['year', 'sex', 'deaths_per_100000']].sort_values(['sex', 'year']),
             out / 'mortality_plot_values.csv')
    anchors = []
    for sex in ['Female', 'Male']:
        m = mortality.loc[mortality.sex.eq(sex)]
        peak = m.loc[m.deaths_per_100000.idxmax()]
        first = float(m.loc[m.year.eq(1980), 'deaths_per_100000'].iloc[0])
        last = float(m.loc[m.year.eq(2017), 'deaths_per_100000'].iloc[0])
        anchors.append({'sex': sex, 'peak_year_in_1980_2017': int(peak.year),
                        'peak_rate': float(peak.deaths_per_100000),
                        'rate_1980': first, 'rate_2017': last,
                        'change_1980_to_peak_pct': float(100*(peak.deaths_per_100000/first-1)),
                        'change_peak_to_2017_pct': float(100*(last/peak.deaths_per_100000-1))})
    save_json(out / 'health_summary.json', {
        'mortality': anchors, 'standard_population': '2000 U.S., 19 age groups',
        'campaign_attributable_deaths': None,
        'reason': 'No identified campaign exposure contrast or counterfactual mortality path.',
        'outcome': 'Lung and bronchus cancer mortality; all causes of this cancer, not a smoking-attributable count.'})


if __name__ == '__main__':
    main(output_path())
