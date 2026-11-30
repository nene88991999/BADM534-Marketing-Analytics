# Freedom, Dependence, and Cigarette Advertising

A cigarette manufacturer can increase sales by presenting smoking as an expression of independence. The appeal gains force when women have faced real restrictions on their public lives, employment, and authority. A product can then acquire the meaning of resistance to those restrictions. The managerial question is whether that meaning attracts customers. The moral question concerns the reasons for attaching it to a product that can create dependence and serious disease.

Commercial effectiveness leaves this moral question unresolved. A campaign can understand its audience, predict brand choice, and allocate advertising efficiently while directing those abilities toward a harmful end. The central health outcome is lung and bronchus cancer mortality. Historical advertisements establish what consumers were shown; company records establish how the market was described; mortality records establish a population burden whose causes and timing require careful interpretation.

![Advertising appeals, company decisions, and mortality records supply different kinds of evidence. Campaign attribution requires exposure and counterfactual information.](../figures/M09_tobacco_evidence.png)

## Political Equality and Commercial Independence

The Nineteenth Amendment was ratified in 1920. The 1929 publicity associated with cigarettes as “torches of freedom” came afterward. Its significance lies in the commercial appropriation of emancipation language after the constitutional change. The constitutional milestone also did not eliminate the racial and institutional barriers many women continued to face (National Archives, 2021; Long, 2022).

Virginia Slims, introduced in 1968, extended the connection between smoking and women's progress. Several advertisements contrast earlier constraints on women with a modern woman displaying confidence and independence. The historical complaint can be justified while the proposed commercial response remains objectionable. A woman deserves political standing and freedom from subordination regardless of whether she purchases cigarettes. Making a cigarette a symbol of that standing creates a persuasive association without supplying a reason that smoking advances her freedom (Office on Smoking and Health, 2001, ch. 4).

![Political equality preceded the 1929 publicity campaign. The later brand campaign and company analysis belong to separate historical episodes.](../figures/M09_tobacco_history.png)

A 1974 advertisement places women excluded from a male workplace above a modern woman holding a cigarette. The comparison invites the viewer to recognize a real injustice, then transfers the emotional force of that recognition to the brand. The product association deserves scrutiny even if the historical complaint is persuasive. The important inference is the move from opposition to exclusion to a reason for consumption.

![Virginia Slims advertisement, 1974, SRITA img10494. Earlier workplace exclusion contrasts with a modern woman and the product.](../../03_Data_and_Code/Tobacco_Advertising/data/ads/img10494/ad.jpg)

A 1982 advertisement uses a fictional suppressant of female ambition beside a modern woman. Its message identifies the suppression of ambition as objectionable. The cigarette is placed on the side of overcoming that suppression. A 1990 advertisement similarly connects participation in a town council with the brand. Neither image supplies evidence that consuming the product expands political or occupational opportunity. Their persuasive force comes from symbolic association (SRITA, n.d., records img0906 and img10470).

![Virginia Slims advertisement, 1982, SRITA img0906. A fictional ambition suppressant contrasts with a contemporary woman.](../../03_Data_and_Code/Tobacco_Advertising/data/ads/img0906/ad.jpg)

The responsibility for this association belongs to the seller who constructs it. Women's demand for equality is a reason to examine the appropriation closely. Blaming emancipation for tobacco-related disease would repeat the campaign's own conflation of equality with consumption.

## The Observations and Their Denominators

The advertising corpus contains 36 records, with 12 selected at evenly spaced positions from each of three frozen SRITA galleries. The selection covers several brands and languages, including international examples. Ten records lack a publication year. These observations support close reading and reproducible coding of selected communications. Their frequency in a curated archive does not measure their prevalence in magazines, the number of people exposed, or the number persuaded. A missing publication year remains missing.

The company observations come from a May/June 1981 market analysis. Table 16 lists the 50 most populated trading areas, their population shares, media spending shares, a relative media index, and Virginia Slims' share of cigarette sales. Table 14 describes 20 magazines' readership profiles. Table 11 lists planned magazine placements as of April 1981. These tables describe the seller's allocation problem and information set (Princiotta, 1981, Tables 11, 14, and 16).

The health observations are national U.S. lung and bronchus cancer mortality rates from Table 15.9 of the Cancer Statistics Review. The annual series covers 1980–2017; earlier years appear as an aggregate period. The main comparison uses all-race Female and Male columns, retaining the source categories. Each rate is age adjusted to the 2000 U.S. standard population and expressed per 100,000. The annual records concern the year of death, which can be far removed from initiation or campaign contact (National Cancer Institute, 2020, Table 15.9).

![Brand share, advertising exposure, and standardized mortality have distinct denominators and interpretations.](../figures/M09_tobacco_denominators.png)

For age group $a$, let $D_a$ be lung-cancer deaths, $P_a$ the population, and $w_a$ the standard population weight. The age-adjusted rate is $100{,}000\sum_a w_aD_a/P_a$. Applying a fixed age distribution improves comparisons across years. It does not produce an observed death count. Multiplying this rate by an unadjusted population generally fails to recover deaths because the two calculations use different age weights.

Brand market share has a different denominator: cigarette sales across brands. A higher brand share can reflect switching among existing smokers. It need not imply more people smoking or more cigarettes consumed overall. Planned magazine pages differ again from impressions and unique reach. Summing readership across magazines double-counts people who read several titles. A sound empirical design preserves these distinctions before estimating any relationship.

## Data Production and Source Assessment

The three sources exist because institutions had different purposes. The company recorded variables relevant to sales and media allocation. Collectors and archivists preserved advertisements that survived and attracted their attention. Public-health institutions recorded deaths and classified causes. The resulting files are artifacts of these practices. Their existence is neither accidental nor a guarantee that every morally relevant feature was recorded.

![Institutional purposes shape the firm records, archived advertisements, and mortality series before statistical analysis begins.](../figures/M09_tobacco_artifacts.png)

The placement table offers a concrete reconciliation exercise. Its 18 listed women's-magazine rows sum to 292 pages, while the printed subtotal is 308. The 16-page difference remains unallocated. The printed all-magazine total is 620, so the reported women's-magazine subtotal represents 49.7% of that total. Replacing the subtotal with the sum of visible rows would change the historical record. Allocating the difference proportionately would invent placements. The unresolved discrepancy is a source-quality finding, with no inference of intentional falsification.

Joining the plan to the profile table requires another substantive choice. Correcting the printed spelling of Mademoiselle produces an exact name match. Metropolitan Home has no matching profile under that name; Apartment Life, Gourmet, and Redbook appear only in the profile table. Seventeen magazines match. A fuzzy join could hide the missing link by assigning a plausible-looking title. The analysis preserves unmatched observations and states which comparison uses the matched subset.

A trading area is a commercial geography. Its label may contain a city, several cities, or a wider territory. It cannot be joined to county mortality simply because a city name matches. The source's code prefixes provide a reproducible seven-block prediction split, but they do not constitute a verified geographic crosswalk. The date of market share is also unspecified in Table 16. The report's publication date supplies no substitute for the outcome's measurement period.

## Reproducing the Company's Regression

The relative media index compares an area's spending share with its population share. For trading area $i$, define

$$
I_i=100\frac{\text{share of brand media spending in area }i}{\text{share of population in area }i}.
$$

An index of 100 represents the national per-person allocation benchmark. An index of 200 represents twice that benchmark. The printed percentages are rounded, so a recalculated index can differ slightly from the printed integer. The regression uses the printed index to reproduce the original comparison.

Among the 50 areas, the fitted relationship is

$$
\widehat{s}_i=1.4013+0.008009 I_i,
$$

where $s_i$ is brand market share measured in percentage points. A 100-point difference in the media index is associated with a 0.801-percentage-point difference in brand share. The sample correlation is 0.4286 and $R^2=0.1837$. These reproduce the report's rounded intercept of 1.40, slope of 0.008, and correlation of 0.43. The top 50 areas contain 79.34% of the population as measured in the source (Princiotta, 1981, Graph 3).

![The association between media intensity and brand share reproduces the historical report. Both quantities can respond to prior demand.](../figures/M09_tobacco_market.png)

The HC3 standard error of the slope is 0.00209. Removing each area in turn yields slopes from 0.00743 to 0.00883. These checks describe sensitivity to sampling variation and individual observations. They leave the allocation mechanism unresolved. The company report explicitly explains that market share helped determine media spending, making causal direction difficult to establish (Princiotta, 1981, printed p. 20).

The causal problem follows from the decision itself. A manager may spend more where the brand already sells well, where competitors are weak, or where demand is expected to increase. Those conditions also affect sales. A positive coefficient therefore combines any advertising response with selection into advertising. The empirical replication is successful even though the coefficient does not identify advertising lift. Reproducing a calculation and validating its causal interpretation are separate achievements.

## Audience Segmentation and Text Analysis

Magazine profiles reveal the variables used to describe potential audiences: age, sex composition, readership volume, and education. Standardizing median age, female share, the share aged 18–34, and the share who attended or graduated college gives each feature comparable numerical influence in a k-means calculation. With three clusters, the youngest cluster has mean magazine median age 28.2 and mean readership share aged 18–34 of 67.9%. Another cluster has corresponding values of 38.9 and 43.5%; the third has 42.4 and 35.6%. These averages describe magazines, not individual people or a person's joint characteristics.

The pipeline also reports two- and four-cluster solutions and a comparison with unstandardized features. The three-cluster memberships happen to agree under the two scaling choices in this small table. That agreement is a result to retain. It provides no general reason to ignore scaling in another dataset. A segmentation becomes a marketing decision only when someone decides what to offer the identified audience and why that offer is justified.

The image codes record six nonexclusive features. In the selected corpus, 13 ads invoke autonomy, six contrast earlier subordination with a modern position, 23 emphasize appearance, nine emphasize social belonging, ten offer broad health or bodily-comfort reassurance, and 15 contain a visible health warning. The initial annotations are AI-assisted and have no independent second coder. The counts describe this corpus and codebook. A visible warning, including one printed on a pictured pack, does not establish that the viewer noticed or understood it.

Text clustering supplies a different representation. TF–IDF features are constructed from short headline excerpts, excluding the analyst's visual descriptions and interpretive labels. Repeated wording can dominate similarity. Removing the recurring progress slogan leaves nine excerpts empty and changes the three-cluster partition substantially, with adjusted Rand index 0.222. A cluster that disappears after removing a slogan may have captured repeated copy rather than a distinct psychological mechanism.

A defensible qualitative reading returns to each image. Identify the visible feature, state the interpretation, consider an alternative, and record which observation would favor either interpretation. Compare the ad with internal documents and contemporary context. Independent coding and preserved disagreements improve an eventual research study; an automated label alone supplies neither interpretive agreement nor an effect on viewers. Combining documentary, content, and behavioral evidence is established practice in tobacco-media research (National Cancer Institute, 2008, ch. 1, pp. 8–9).

## Lung-Cancer Mortality and the Timing of Harm

In the national all-race female series, age-adjusted lung and bronchus cancer mortality rises from 24.13 deaths per 100,000 in 1980 to 41.60 in 2002. This is a 72.4% increase within the observed period. The rate then falls to 30.64 in 2017. The male series peaks earlier, at 90.56 in 1990, and falls to 44.49 by 2017. The two curves share a common vertical scale, and both the increase and subsequent decline remain visible (National Cancer Institute, 2020, Table 15.9).

![National lung and bronchus cancer mortality, age adjusted to the 2000 U.S. population. The female peak occurs in 2002; the male peak occurs in 1990 within the 1980–2017 annual series.](../figures/M09_tobacco_mortality.png)

Mortality makes the seriousness of the outcome concrete. Lung cancer can end a person's life, remove years of activity, and impose burdens on family members. A sales response therefore concerns more than a successful transaction. Cigarette smoking is an established cause of lung cancer, and the broader evidence links tobacco advertising and promotion to increased tobacco use. Those causal conclusions rest on bodies of evidence beyond the 36 ads and 50-area table (Office on Smoking and Health, 2001; National Cancer Institute, 2008).

The timing of deaths complicates campaign evaluation. Risk depends on exposure histories and can persist after the commercial message has changed. A period mortality rate combines people of different ages and birth cohorts, with different initiation dates, use histories, cessation experiences, and other exposures. A campaign launched in 1968 therefore has no single mortality lag that can be selected by finding the strongest correlation. Age adjustment removes a particular compositional difference; it does not isolate a campaign's contribution.

![Campaign contact, accumulated exposure, and later mortality operate on different time horizons. A period death rate combines multiple birth cohorts.](../figures/M09_tobacco_latency.png)

The defensible connection is a chain of evidence. Historical communications attach independence to cigarettes. Company records describe the commercial allocation and measurement behind the brand. Established health research connects smoking to lung cancer. The mortality series documents the scale and persistence of a serious population outcome. This chain grounds scrutiny of the practice. A numerical estimate of deaths caused by one campaign additionally requires a credible exposure contrast and counterfactual mortality path. The data supplied here do not identify that quantity, and its value is left unset.

## An Empirical Design That Matches the Claim

A campaign-effect estimand must specify the intervention, population, outcome, and horizon. For a birth cohort and defined market population, let $D_i(a,L)$ denote person $i$'s lung-cancer death outcome over horizon $L$ under campaign exposure regime $a$. A target effect could compare expected deaths under a specified campaign with expected deaths under a feasible alternative advertising regime. The alternative must be described: removing one brand's campaign while competitors continue is different from removing cigarette advertising altogether.

![Prior demand affects allocation and use. Campaign exposure may affect initiation and continued use; brand switching and later allocation create additional paths.](../figures/M09_tobacco_dag.png)

Estimating that contrast would require geographically and temporally defined exposure, suitable outcomes, and an assignment argument. Historical magazine circulation, placement dates, readership, residence, and birth cohort might improve measurement. They would still require attention to overlapping audiences, migration, competing campaigns, prices, tobacco policies, and prior demand. A contemporaneous sales regression controls neither lifetime exposure nor disease latency.

Treating women as the exposed group and men as an untreated control would assume that their counterfactual mortality trends were comparable. Their different historical exposure trajectories make that assumption consequential. A national launch date does not create a credible control group by itself. Likewise, controlling for subsequent smoking intensity could remove part of the pathway through which advertising affects disease. A control variable's availability supplies no reason to condition on it.

The synthetic difference-in-differences example makes the problem explicit. A comparison group's comprehension rate rises from 40% to 42%, while the treated group's rate rises from 50% to 59%. The calculated difference-in-differences is seven percentage points. The generating setup assigns a four-point treatment effect and a three-point differential untreated trend. More precise estimation of the seven-point contrast would not remove its three-point bias. The example concerns a protective message and demonstrates the role of the counterfactual trend; it estimates no historical cigarette effect.

## Prediction, Experiments, and Protective Decisions

A prediction model addresses a narrower question than campaign causality. Holding out each of seven trading-area code-prefix groups, ridge regression with media intensity and population share yields mean absolute error of 0.475 percentage points. A mean-only benchmark fitted within each training fold yields 0.508. Preprocessing is fitted inside each fold. The modest predictive improvement concerns historical brand share, with no inference about autonomy or consumer welfare.

A separate 30/10/10 split demonstrates conformal calibration. The ninth of ten absolute calibration residuals supplies a 0.971-percentage-point interval radius at the nominal 80% level. Nine of ten held-out outcomes fall inside their intervals. Finite-sample coverage theory requires exchangeability; a purposive historical sample of trading areas does not establish that condition for future markets. Negative lower bounds would also need interpretation for a share outcome. Computation of an interval alone does not validate its use.

A protective experiment can ask whether an explanation improves risk comprehension. In the synthetic setup, 800 people are randomized equally between two messages; correct-answer probabilities are 55% and 65%. The fixed-seed realization yields a 6.25-percentage-point estimated difference and a normal 95% interval from −0.53 to 13.03 points. The generating effect is ten points, even though this realization does not reject a zero difference at the conventional threshold. Treating that outcome as evidence that the explanation has no effect would confuse weak detection with a small effect.

Prospective power should be calculated for a decision-relevant magnitude before seeing the result. For a five-point improvement from 55% to 60%, a two-sided normal approximation gives power of 0.111, 0.299, and 0.817 with 100, 400, and 1,600 people per arm. The calculations describe an imposed design. They supply no license to experiment by encouraging cigarette initiation. A contemporary study would require an ethically appropriate intervention, consent procedures, and relevant institutional review.

## Choice, Retention, and the Objective Being Optimized

A synthetic cessation-support choice task varies a monthly fee, access to human support, and ease of exit. Relative to an outside option with utility zero, set utility to $V=-0.08p+0.7h+1.0e$, where $p$ is the fee in dollars and $h,e$ are binary attributes. The eight profiles follow a complete two-by-two-by-two design. The probability of choosing a profile against the outside option is $\exp(V)/(1+\exp(V))$. These probabilities follow specified preferences; they are not estimated responses to the historical ads. A real conjoint study would need randomized profiles, respondent data, an appropriate model, and scrutiny of the task's consequences.

Retention value exposes a conflict between the firm's objective and a person's ability to leave. Suppose the firm receives a \$100 contribution at the end of each year a customer continues, the conditional annual continuation probability is $r$, the discount rate is 5%, and the horizon is ten years. The present value is

$$
V(r)=\sum_{t=1}^{10}\frac{100r^t}{1.05^t}.
$$

With continuation probabilities 0.60, 0.80, and 0.95, values are \$132.84, \$298.91, and \$600.81. These are synthetic financial amounts. Continued purchase can arise from satisfaction, dependence, limited alternatives, or several mechanisms together. The calculation values persistence for the firm without identifying its source or moral value. An intervention that makes exit harder may increase the same metric that an intervention improving genuine satisfaction increases.

A protective allocation problem changes both the objective and the constraints. Suppose a public-health organization has \$20,000 for four channels, known capacities, and hypothetical expected improvements in comprehension. Maximizing the expected number of additional people who understand risk gives 385 under the stated linear, nonoverlapping-response assumptions. Requiring at least \$16,000 to reach two designated underserved channels gives 376. The access requirement changes who is reached. Its justification comes from reasons concerning access and exclusion; the number \$16,000 is an exercise assumption, not a conclusion supplied by moral philosophy.

## Maxims, Autonomy, and Reasonable Rejection

A maxim identifies the circumstances of action, what the agent intends to do, and the purpose. One reconstructed maxim for scrutiny is: when independence is a valued social ideal, associate an addictive product with that ideal to expand profitable demand. This is an analytical reconstruction from the communication and allocation evidence, rather than a quotation of an executive's private intention. Its moral assessment asks whether the practice treats the audience's capacity to choose as a constraint on action, or primarily as a means of inducing purchases (Kant, 1785, 4:421, 4:429).

The objection does not require treating women as incapable of judgment. Respect for their judgment demands attention to the conditions under which reasons are presented. An appeal can invoke a real injustice while directing the response toward a product whose consequences frustrate future self-direction. A warning's physical presence does not establish comprehension, and a completed purchase does not establish that the seller's persuasive practice is justifiable. Those are empirical and normative questions with different requirements.

Noumenal freedom is not another latent variable to be recovered by a more flexible model. The Kantian distinction cautions against treating observed choice as an exhaustive account of a person's practical standing. Prediction can describe regularities in behavior while leaving the authority to set one's ends unresolved. A high probability of purchase therefore cannot settle whether the means used to obtain that purchase respect the person.

A Scanlonian assessment compares principles that affected people could reasonably reject. Consider a principle permitting a seller to associate a dependence-producing product with emancipation whenever the association raises expected sales. A prospective customer can object to having a demand for independence recruited into a practice that risks dependence and serious illness. A family member can object to foreseeable burdens of disease. These objections concern identifiable personal interests; a sum of transactions does not answer them (Scanlon, 1998, ch. 5).

![A reasoned assessment connects an empirical premise to a normative premise, examines the strongest objection and reply, and compares feasible principles.](../figures/M09_tobacco_reasons.png)

The strongest reply invokes adult freedom to choose, the value some customers place on smoking, and the burdens that restrictions can impose. That reply deserves examination. A feasible alternative might preserve truthful product information while prohibiting deceptive health reassurance and refraining from presenting smoking as a route to equality. The question is whether the additional commercial advantage of the more manipulative appeal supplies an adequate answer to the affected person's objection. Corporate profit is not itself a person's experience, though effects on workers, owners, and others can create personal reasons that must be stated concretely.

The mortality evidence strengthens the seriousness of the health objection. It does not convert reasonable rejection into a formula that sums deaths against revenue. Nor does the absence of a campaign-specific death estimate remove the obligation to justify the practice. Grounds for investigation, a judgment about a persuasive means, and a precise liability calculation can require different evidence. Maintaining those distinctions prevents technical uncertainty from doing moral work it has not earned.

## Classroom Deliberation

At the midpoint, compare img10494 with img0906 and the market-analysis table. Work in groups representing a prospective customer, a family member, a marketing analyst, and a public-health decision maker. Identify the appeal, the proposed commercial objective, and the strongest personal objection. State which premise is visible in the records and which requires further evidence or a normative commitment.

Each group proposes one empirical design and one principle governing the campaign. The design must specify exposure, outcome, timing, and a comparison population. The principle must withstand the strongest objection from another group. Revise any claim that treats archive counts as exposure, brand share as initiation, or the female–male mortality contrast as an identified campaign effect. Deliver a reasoned judgment about what the firm ought to do, with a concrete condition that would change that judgment.

## Readings

- (Princiotta, 1981). *Virginia Slims Market Analysis*, May/June, Tables 11, 14, and 16; Graph 3; printed p. 20. [UCSF record](https://www.industrydocuments.ucsf.edu/docs/qlhk0130). [Local PDF](../../03_Data_and_Code/Tobacco_Advertising/data/raw/virginia_slims_market_analysis.pdf).
- (National Cancer Institute, 2020). *SEER Cancer Statistics Review, 1975–2017*, Table 15.9, lung and bronchus. [Source PDF](https://seer.cancer.gov/csr/1975_2017/results_merged/sect_15_lung_bronchus.pdf). [Local PDF](../../03_Data_and_Code/Tobacco_Advertising/data/raw/seer_lung_1975_2017.pdf).
- (National Cancer Institute, 2008). *The Role of the Media in Promoting and Reducing Tobacco Use*, chs. 1 and 5. [Publication](https://cancercontrol.cancer.gov/brp/tcrb/monographs/monograph-19). [Overview and conclusions](../../03_Data_and_Code/Tobacco_Advertising/data/raw/nci_media_conclusions_2008.pdf). [Themes and targets](../../03_Data_and_Code/Tobacco_Advertising/data/raw/nci_media_themes_2008.pdf).
- (Office on Smoking and Health, 2001). *Women and Smoking: A Report of the Surgeon General*, chs. 3–4. [Marketing and historical context](https://www.ncbi.nlm.nih.gov/sites/books/NBK44302/).
- (SRITA, n.d.). Historical advertising galleries and individual image records. [Archive](https://tobacco.stanford.edu/). [Image corpus and source records](../../03_Data_and_Code/Tobacco_Advertising/data/ads/).
- (National Archives, 2021). *19th Amendment to the U.S. Constitution: Women's Right to Vote*. [Historical record](https://www.archives.gov/historical-docs/19th-amendment).
- (Long, 2022). *Housing the Edward L. Bernays Scrapbooks in the Manuscript Division*. [Library of Congress](https://blogs.loc.gov/preservation/2022/11/housing-bernays-scrapbooks/).
- (Kant, 1785). *Groundwork of the Metaphysics of Morals*, 4:421 and 4:428–435. [Public-domain translation](https://www.gutenberg.org/ebooks/5682).
- (Scanlon, 1998). *What We Owe to Each Other*, ch. 5. [Publisher](https://www.hup.harvard.edu/books/9780674004238).

## Complete Python Pipeline

Run the programs from the [case folder](../../03_Data_and_Code/Tobacco_Advertising/README.md) with its pinned environment. The frozen images, PDFs, transcriptions, annotations, and source manifest remain beside the code. `src/run.py` rebuilds results without network access. `src/verify.py` checks source hashes, independent numerical formulas, held-out baselines, source-table anchors, and synthetic constraints. The [data dictionary](../../03_Data_and_Code/Tobacco_Advertising/DATA_DICTIONARY.md) defines inputs, units, and outputs.

<!-- PYTHON_PIPELINE_START -->

### Paths and Output

Python source: [common.py](../../03_Data_and_Code/Tobacco_Advertising/src/common.py)

```python
"""Paths and deterministic output for the historical tobacco case."""
from pathlib import Path
import argparse
import json
import os
import tempfile

HERE = Path(__file__).resolve().parents[1]
DATA = HERE / 'data'
BLUE, ORANGE, GRAY = '#13294B', '#FF5F05', '#6C7075'
os.environ.setdefault('MPLCONFIGDIR', str(Path(tempfile.gettempdir()) / 'marketing-tobacco-mpl'))


def output_path():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out', type=Path, default=HERE / 'results')
    out = parser.parse_args().out.resolve()
    out.mkdir(parents=True, exist_ok=True)
    return out


def save_json(path, value):
    path.write_text(json.dumps(value, indent=2, sort_keys=True, allow_nan=False) + '\n')


def save_csv(frame, path):
    frame.to_csv(path, index=False, float_format='%.9g')


def save_chart(fig, out, name):
    import matplotlib.pyplot as plt
    dest = out / 'figures'
    dest.mkdir(exist_ok=True)
    fig.savefig(dest / (name + '.png'), dpi=170, bbox_inches='tight')
    fig.savefig(dest / (name + '.pdf'), bbox_inches='tight',
                metadata={'CreationDate': None, 'ModDate': None})
    plt.close(fig)
```

### Systematic Image Selection

Python source: [rebuild_selection.py](../../03_Data_and_Code/Tobacco_Advertising/src/rebuild_selection.py)

```python
"""Recover the systematic image selection from the three frozen gallery pages."""
from html.parser import HTMLParser
from urllib.parse import urlsplit
import json
from common import DATA


class GalleryParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.records = []

    def handle_starttag(self, tag, attrs):
        values = dict(attrs)
        if tag != 'a' or 'img-wrapper' not in values.get('class', '').split():
            return
        url = values['data-src'].split('?')[0].rstrip('/') + '/'
        self.records.append({'record_url': url,
                             'thumbnail_url': values['data-thumbnail'],
                             'archive_id': urlsplit(url).path.strip('/').split('/')[-1]})


def selected_records():
    selected = []
    for stratum, name in [('mass_marketing', 'stanford_mass_marketing'),
                           ('lets_smoke', 'stanford_lets_smoke'),
                           ('virginia_slims', 'stanford_virginia_slims')]:
        parser = GalleryParser()
        parser.feed((DATA/'raw'/f'{name}.html').read_text())
        frame = parser.records
        assert len({x['archive_id'] for x in frame}) == len(frame)
        positions = sorted({round(i*(len(frame)-1)/11) for i in range(12)})
        assert len(positions) == 12
        for index in positions:
            selected.append({'stratum': stratum, 'position': index+1,
                             'frame_count': len(frame), **frame[index]})
    return selected


if __name__ == '__main__':
    observed = selected_records()
    assert observed == json.loads((DATA/'selection_frame.json').read_text())
    print('Reproduced the selection of', len(observed), 'images from frozen galleries.')
```

### Source Tables and Image Records

Python source: [prepare_data.py](../../03_Data_and_Code/Tobacco_Advertising/src/prepare_data.py)

```python
"""Extract frozen public tables and join the ad records to separate course annotations."""
import hashlib
import json
import re
import pandas as pd
from pypdf import PdfReader
from common import DATA, output_path, save_csv, save_json
from rebuild_selection import selected_records


def field(text, label):
    labels = ['Theme', 'Collection', 'Published', 'Brand', 'Manufacturer',
              'Format', 'Tobacco Type', 'Quote', 'Comments', 'Keywords']
    match = re.search(re.escape(label) + r':\s*(.*?)(?=\s(?:' +
                      '|'.join(labels) + r'):|$)', text)
    return match.group(1).strip() if match else ''


def main(out):
    dest = out / 'data'
    dest.mkdir(parents=True, exist_ok=True)
    frame = json.loads((DATA / 'selection_frame.json').read_text())
    assert frame == selected_records(), 'Selection must reproduce from frozen gallery pages.'
    ads = []
    for record in frame:
        key = record['archive_id']
        source = json.loads((DATA / 'ads' / key / 'source.json').read_text())
        year = field(source['catalog_text'], 'Published')
        ads.append({
            'archive_id': key, 'stratum': record['stratum'],
            'gallery_position': record['position'], 'frame_count': record['frame_count'],
            'year': int(year) if re.fullmatch(r'\d{4}', year) else None,
            'brand': field(source['catalog_text'], 'Brand'),
            'manufacturer': field(source['catalog_text'], 'Manufacturer'),
            'image_path': f'data/ads/{key}/ad.jpg',
            'image_sha256': hashlib.sha256((DATA / 'ads' / key / 'ad.jpg').read_bytes()).hexdigest(),
            'record_url': record['record_url']})
    ads = pd.DataFrame(ads)
    ads['year'] = ads['year'].astype('Int64')
    annotations = pd.read_csv(DATA / 'ad_annotations.csv')
    ads = ads.merge(annotations, on='archive_id', validate='one_to_one', how='outer', indicator=True)
    assert ads['_merge'].eq('both').all(), 'Every selected image needs its annotation.'
    save_csv(ads.drop(columns='_merge'), dest / 'ads.csv')

    # Table 15.9 is national mortality, not SEER incidence. The 1975-1979
    # aggregate is retained separately and never treated as five annual values.
    reader = PdfReader(DATA / 'raw/seer_lung_1975_2017.pdf')
    page = reader.pages[8].extract_text()
    assert 'Table 15.9' in page and 'Year of Death:' in page
    mortality, periods = [], []
    for line in page.splitlines():
        parts = line.split()
        if len(parts) != 10 or not re.fullmatch(r'\d{4}(?:-\d{4})?', parts[0]):
            continue
        for race, offset in [('All', 1), ('White', 4), ('Black', 7)]:
            for sex, index in [('Both', 0), ('Male', 1), ('Female', 2)]:
                row = {'period': parts[0], 'sex': sex, 'race': race,
                       'deaths_per_100000': float(parts[offset + index]),
                       'adjustment': 'age_adjusted_2000', 'age': 'All ages',
                       'source_pdf_page': 9, 'source_table': '15.9'}
                if '-' in parts[0]:
                    periods.append(row)
                else:
                    row['year'] = int(parts[0]); mortality.append(row)
    mortality = pd.DataFrame(mortality)
    assert len(mortality) == 38 * 9
    save_csv(mortality, dest / 'mortality.csv')
    save_csv(pd.DataFrame(periods), dest / 'mortality_periods.csv')
    for name in ['trading_areas', 'magazine_profiles', 'magazine_plan']:
        save_csv(pd.read_csv(DATA / 'transcribed' / (name + '.csv')), dest / (name + '.csv'))
    save_json(out / 'data_quality.json', {
        'ads': len(ads), 'unknown_ad_years': int(ads['year'].isna().sum()),
        'duplicate_image_hashes': int(ads['image_sha256'].duplicated().sum()),
        'annual_mortality_rows': len(mortality),
        'mortality_years': [1980, 2017],
        'mortality_units': 'age-adjusted lung and bronchus deaths per 100,000 population',
        'source_dates_are_not_download_dates': True})


if __name__ == '__main__':
    main(output_path())
```

### Trading-Area Regression and Prediction

Python source: [analyze_markets.py](../../03_Data_and_Code/Tobacco_Advertising/src/analyze_markets.py)

```python
"""Reproduce a historical advertising association and evaluate prediction separately."""
import numpy as np
import pandas as pd
from scipy.stats import linregress
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import Ridge
from sklearn.model_selection import LeaveOneGroupOut
from common import output_path, save_csv, save_json, save_chart, BLUE, ORANGE


def main(out):
    import matplotlib.pyplot as plt
    df = pd.read_csv(out / 'data/trading_areas.csv')
    assert len(df) == 50 and df['rank'].nunique() == 50
    df['recomputed_media_index'] = 100 * df.media_spending_pct / df.population_pct
    x, y = df.media_index.to_numpy(), df.market_share_pct.to_numpy()
    slope, intercept, r, p, se = linregress(x, y)
    X = np.column_stack([np.ones(len(x)), x])
    beta = np.linalg.lstsq(X, y, rcond=None)[0]
    assert np.allclose(beta, [intercept, slope])
    residual = y - X @ beta
    inv = np.linalg.inv(X.T @ X)
    leverage = np.sum((X @ inv) * X, axis=1)
    hc3 = inv @ (X.T @ np.diag((residual / (1 - leverage)) ** 2) @ X) @ inv
    deleted = []
    for i in range(len(df)):
        keep = np.arange(len(df)) != i
        deleted.append(linregress(x[keep], y[keep]).slope)
    stats = {'n': len(df), 'intercept': float(intercept), 'slope': float(slope),
             'pearson_r': float(r), 'r_squared': float(r*r),
             'hc3_slope_se': float(np.sqrt(hc3[1, 1])),
             'slope_per_100_index_points': float(100*slope),
             'leave_one_out_slope_min': float(min(deleted)),
             'leave_one_out_slope_max': float(max(deleted)),
             'reported_intercept': 1.40, 'reported_slope': 0.008, 'reported_r': 0.43,
             'population_pct_sum_in_top50': float(df.population_pct.sum()),
             'source_scope': '1980 media shares; market-share date unspecified in Table 16',
             'interpretation': 'Descriptive association among selected trading areas, not advertising lift.'}
    save_json(out / 'market_regression.json', stats)
    df['fitted_market_share_pct'] = X @ beta
    df['residual_pp'] = residual
    df['leverage'] = leverage
    save_csv(df, out / 'market_fits.csv')
    fig, ax = plt.subplots(figsize=(7.6, 4.7))
    ax.scatter(x, y, c=BLUE, s=30, alpha=.85, label='50 trading areas')
    xx = np.array([x.min(), x.max()])
    ax.plot(xx, intercept+slope*xx, c=ORANGE, label='Descriptive linear fit')
    for area in ['Los Angeles', 'Charlotte', 'Metro N.Y.']:
        row = df.loc[df.area.eq(area)].iloc[0]
        ax.annotate(area, (row.media_index, row.market_share_pct), xytext=(5, 5), textcoords='offset points', fontsize=8)
    ax.set(xlabel='Media index (national per-person benchmark = 100)',
           ylabel='Virginia Slims share of cigarette sales (%)',
           title='Commercial Reach and Brand Share')
    ax.legend(frameon=False); ax.spines[['top', 'right']].set_visible(False)
    save_chart(fig, out, 'market_association')

    # Trading-area code-prefix groups are kept intact. Preprocessing is fitted inside each training fold.
    features = df[['media_index', 'population_pct']]
    records = []
    for train, test in LeaveOneGroupOut().split(features, y, groups=df.region):
        model = make_pipeline(StandardScaler(), Ridge(alpha=10))
        model.fit(features.iloc[train], y[train])
        prediction = model.predict(features.iloc[test])
        for j, estimate in zip(test, prediction):
            records.append({'rank': int(df.iloc[j]['rank']), 'region': int(df.iloc[j]['region']),
                            'observed_pct': float(y[j]), 'predicted_pct': float(estimate),
                            'training_mean_pct': float(y[train].mean())})
    prediction = pd.DataFrame(records).sort_values('rank')
    save_csv(prediction, out / 'market_predictions.csv')
    save_json(out / 'prediction_metrics.json', {
        'split': 'leave one of seven trading-area code prefixes out', 'n': len(prediction),
        'ridge_mae_pp': float(np.mean(abs(prediction.observed_pct-prediction.predicted_pct))),
        'mean_baseline_mae_pp': float(np.mean(abs(prediction.observed_pct-prediction.training_mean_pct))),
        'target': 'historical brand market share, not consumer harm or autonomy'})

    # Split conformal is a computational illustration on a purposive historical
    # sample. Nominal exchangeability coverage is not asserted for future markets.
    rng = np.random.default_rng(534)
    perm = rng.permutation(len(df)); train, cal, test = perm[:30], perm[30:40], perm[40:]
    model = make_pipeline(StandardScaler(), Ridge(alpha=10)).fit(features.iloc[train], y[train])
    scores = np.sort(abs(y[cal] - model.predict(features.iloc[cal])))
    alpha = .20
    rank = int(np.ceil((len(cal)+1)*(1-alpha)))
    q = float(scores[rank-1])
    pred = model.predict(features.iloc[test])
    cover = (y[test] >= pred-q) & (y[test] <= pred+q)
    save_csv(pd.DataFrame({'rank': df.iloc[test]['rank'].to_numpy(), 'observed_pct': y[test],
                         'prediction_pct': pred, 'lower_pct': pred-q, 'upper_pct': pred+q,
                         'covered': cover}), out / 'conformal_intervals.csv')
    save_json(out / 'conformal_summary.json', {
        'training_n':30, 'calibration_n':10, 'test_n':10, 'alpha':alpha,
        'order_statistic_rank':rank, 'radius_pp':q, 'test_coverage':float(cover.mean()),
        'status':'Illustrative split; no future-market coverage claim.'})


if __name__ == '__main__':
    main(output_path())
```

### Media Joins and Segmentation

Python source: [analyze_media.py](../../03_Data_and_Code/Tobacco_Advertising/src/analyze_media.py)

```python
"""Assess the archived media plan, readership segments, and unmatched publication names."""
import numpy as np
import pandas as pd
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import silhouette_score, adjusted_rand_score
from common import DATA, output_path, save_csv, save_json, save_chart, BLUE, ORANGE, GRAY


def main(out):
    import matplotlib.pyplot as plt
    profiles = pd.read_csv(out / 'data/magazine_profiles.csv')
    plan = pd.read_csv(out / 'data/magazine_plan.csv')
    # A source spelling is normalized explicitly. A possible publication rename
    # is not silently resolved. Metropolitan Home remains unmatched.
    profiles['join_name'] = profiles.magazine.replace({'Madamoiselle':'Mademoiselle'})
    plan['join_name'] = plan.magazine
    joined = plan.merge(profiles, on='join_name', how='outer', validate='one_to_one',
                        indicator=True, suffixes=('_plan', '_profile'))
    save_csv(joined, out / 'media_join.csv')
    covered = joined.loc[joined['_merge'].eq('both')].copy()
    rows = [{'category':'Listed women\'s magazine pages', 'pages':int(plan.planned_pages.sum())},
            {'category':'Additional pages in reported subtotal', 'pages':16},
            {'category':'Other reported magazine pages', 'pages':620-308}]
    save_csv(pd.DataFrame(rows), out / 'planned_page_reconciliation.csv')
    summary = {'listed_womens_pages':int(plan.planned_pages.sum()), 'reported_womens_pages':308,
               'unallocated_womens_pages':308-int(plan.planned_pages.sum()),
               'reported_total_magazine_pages':620, 'reported_womens_share':308/620,
               'matched_magazines':len(covered),
               'unmatched_plan':joined.loc[joined['_merge'].eq('left_only'),'magazine_plan'].tolist(),
               'unmatched_profiles':joined.loc[joined['_merge'].eq('right_only'),'magazine_profile'].tolist(),
               'unit':'planned advertising pages as of April 1981; not realized impressions'}
    assert summary['listed_womens_pages'] == 292 and summary['matched_magazines'] == 17
    save_json(out / 'media_summary.json', summary)

    # Standardize four readership descriptors; publication audiences may overlap.
    columns = ['median_age','female_pct','age18_34_pct','college_pct']
    z = StandardScaler().fit_transform(profiles[columns])
    sensitivity = []
    for k in [2,3,4]:
        fitted = KMeans(n_clusters=k, n_init=30, random_state=534).fit(z)
        sensitivity.append({'k':k,'silhouette':float(silhouette_score(z,fitted.labels_))})
        if k == 3:
            labels = fitted.labels_
    # Stable label order: increasing average reader age, not arbitrary KMeans IDs.
    order = sorted(set(labels), key=lambda c: profiles.loc[labels==c,'median_age'].mean())
    profiles['segment'] = [order.index(c)+1 for c in labels]
    raw = KMeans(n_clusters=3,n_init=30,random_state=534).fit_predict(profiles[columns])
    save_csv(pd.DataFrame(sensitivity), out / 'segment_sensitivity.csv')
    save_csv(profiles, out / 'magazine_segments.csv')
    save_csv(profiles.groupby('segment')[columns].mean().reset_index(), out / 'segment_profiles.csv')
    save_json(out / 'segment_summary.json', {'n':20,'k':3,'features':columns,
              'raw_vs_scaled_adjusted_rand':float(adjusted_rand_score(labels,raw)),
              'scope':'Segments of magazine readership profiles; no individual psychographic claims.'})
    fig, ax = plt.subplots(figsize=(7.6,4.8))
    for segment,color,marker in [(1,BLUE,'o'),(2,ORANGE,'s'),(3,GRAY,'^')]:
        d=profiles.loc[profiles.segment.eq(segment)]
        ax.scatter(d.median_age,d.age18_34_pct,c=color,marker=marker,s=50,label=f'Segment {segment}')
    for name in ['Self','True Story','Cuisine','Cosmopolitan']:
        r=profiles.loc[profiles.magazine.eq(name)].iloc[0]
        ax.annotate(name,(r.median_age,r.age18_34_pct),xytext=(5,4),textcoords='offset points',fontsize=8)
    ax.set(xlabel='Median reader age (years)',ylabel='Readers aged 18-34 (%)',title='Readership Profiles in the 1981 Report')
    ax.legend(frameon=False);ax.spines[['top','right']].set_visible(False)
    save_chart(fig,out,'readership_segments')

    # A bipartite edge list preserves plan-category membership without suggesting
    # person-to-person influence or deduplicated audience reach.
    edges=plan[['magazine','planned_pages']].rename(columns={'magazine':'target','planned_pages':'weight_pages'})
    edges.insert(0,'source','Virginia Slims');edges['edge_type']='planned_1981_advertising'
    save_csv(edges,out/'media_network.csv')


if __name__ == '__main__':
    main(output_path())
```

### Image Codes and Text Clusters

Python source: [analyze_ads.py](../../03_Data_and_Code/Tobacco_Advertising/src/analyze_ads.py)

```python
"""Describe the frozen ad corpus; retain image context beside text clusters."""
import html
import os
import numpy as np
import pandas as pd
from sklearn.cluster import KMeans
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics import adjusted_rand_score
from common import HERE, output_path, save_csv, save_json, save_chart, BLUE, ORANGE


def main(out):
    import matplotlib.pyplot as plt
    ads = pd.read_csv(out / 'data/ads.csv')
    codes = ['autonomy_appeal', 'historical_subordination_contrast',
             'appearance_appeal', 'social_belonging', 'health_reassurance', 'visible_warning']
    assert ads[codes].isin([0, 1]).all().all()
    counts = pd.DataFrame({'code': codes, 'count': ads[codes].sum().to_numpy(),
                           'denominator': len(ads)})
    counts['sample_pct'] = counts['count'] / counts.denominator * 100
    save_csv(counts, out / 'ad_code_counts.csv')
    save_csv(ads.groupby(['stratum', 'year'], dropna=False).size().rename('count').reset_index(),
             out / 'ad_year_counts.csv')

    # Short excerpts are the text input. Visual descriptions and course codes are
    # deliberately excluded, since they already contain the analyst's interpretation.
    documents = ads.headline_excerpt.fillna('')
    vectorizer = TfidfVectorizer(lowercase=True, ngram_range=(1, 2), min_df=1)
    X = vectorizer.fit_transform(documents)
    terms = vectorizer.get_feature_names_out()
    rows, summaries = [], []
    for k in [2, 3, 4]:
        model = KMeans(n_clusters=k, random_state=534, n_init=30).fit(X)
        labels = model.labels_
        for key, cluster in zip(ads.archive_id, labels):
            rows.append({'archive_id': key, 'k': k, 'cluster': int(cluster)})
        for cluster in range(k):
            top = np.argsort(model.cluster_centers_[cluster])[-6:][::-1]
            summaries.append({'k': k, 'cluster': cluster, 'n': int(sum(labels == cluster)),
                              'top_terms': '; '.join(terms[top])})
    save_csv(pd.DataFrame(rows), out / 'text_clusters.csv')
    save_csv(pd.DataFrame(summaries), out / 'text_cluster_terms.csv')

    # A predeclared sensitivity removes the repeated progress slogan. Blank
    # documents stay in the corpus and have zero feature vectors.
    changed = documents.str.replace("You've come a long way, baby", '', regex=False)
    X2 = TfidfVectorizer(lowercase=True, ngram_range=(1, 2)).fit_transform(changed)
    baseline = KMeans(n_clusters=3, random_state=534, n_init=30).fit_predict(X)
    alternative = KMeans(n_clusters=3, random_state=534, n_init=30).fit_predict(X2)
    save_json(out / 'text_sensitivity.json', {
        'n': len(ads), 'k': 3, 'empty_after_slogan_removal': int(changed.str.strip().eq('').sum()),
        'adjusted_rand_index': float(adjusted_rand_score(baseline, alternative)),
        'annotation_status': 'AI-assisted visual coding; no independent second coder',
        'scope': 'Lexical grouping of selected excerpts; no estimate of persuasion or exposure.'})

    fig, ax = plt.subplots(figsize=(8, 4.7))
    labels = [x.replace('_', ' ').capitalize() for x in codes]
    ax.barh(labels[::-1], counts['count'][::-1], color=BLUE)
    ax.set(xlim=(0, 36), xlabel='Selected advertisements (denominator = 36)',
           title='Appeals in a Curated Historical Corpus')
    for i, value in enumerate(counts['count'][::-1]):
        ax.text(value + .4, i, str(value), va='center', color=ORANGE)
    ax.spines[['top', 'right']].set_visible(False)
    save_chart(fig, out, 'ad_appeals')

    cards = []
    for row in ads.itertuples():
        image = os.path.relpath(HERE / row.image_path, out)
        year = 'Year unrecorded' if pd.isna(row.year) else str(int(row.year))
        labels = ', '.join(code.replace('_', ' ') for code in codes if getattr(row, code))
        cards.append(f'<article id="{row.archive_id}"><h2>{row.archive_id}: {year}</h2>'
                     f'<a href="{html.escape(image)}"><img loading="lazy" src="{html.escape(image)}" '
                     f'alt="{html.escape(row.visual_description)}"></a>'
                     f'<p>{html.escape(row.visual_description)}</p><p>Codes: {html.escape(labels)}</p>'
                     f'<p>Language: {html.escape(row.language)}. '
                     f'<a href="{html.escape(row.record_url)}">SRITA catalog record</a>.</p></article>')
    (out / 'ad_gallery.html').write_text('<!doctype html><html lang="en"><meta charset="utf-8">'
        '<meta name="viewport" content="width=device-width,initial-scale=1">'
        '<title>Tobacco Advertising: Historical Evidence</title><style>'
        'body{font:18px/1.5 system-ui;color:#13294B;background:#eadcc9;max-width:1200px;margin:auto;padding:2rem}'
        'main{display:grid;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));gap:2rem}'
        'article{background:white;padding:1rem;border-top:4px solid #FF5F05}img{width:100%;height:340px;object-fit:contain}'
        'h1{line-height:1.2}h2{font-size:1.1rem}a{color:#13294B}</style>'
        '<h1>Tobacco Advertising: Historical Evidence</h1>'
        '<p>36 selected advertisements with critical annotations. Source: Stanford Research into the Impact '
        'of Tobacco Advertising. Original rights remain with their holders. These archive selections do '
        'not measure campaign exposure. Annotations are AI-assisted and have no independent second coder.</p>'
        '<main>' + ''.join(cards) + '</main></html>')


if __name__ == '__main__':
    main(output_path())
```

### Lung-Cancer Mortality

Python source: [analyze_health.py](../../03_Data_and_Code/Tobacco_Advertising/src/analyze_health.py)

```python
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
```

### Synthetic Decisions and Experiments

Python source: [decision_examples.py](../../03_Data_and_Code/Tobacco_Advertising/src/decision_examples.py)

```python
"""Synthetic choices, retention, experiments, power, and protective media allocation.

All inputs here are teaching assumptions. No values are estimated from the ads,
company report, or health series. The randomization concerns risk communication.
"""
import itertools
import numpy as np
import pandas as pd
from scipy.optimize import linprog
from scipy.special import expit
from scipy.stats import norm
from common import output_path, save_csv, save_json, save_chart, BLUE, ORANGE


def main(out):
    import matplotlib.pyplot as plt
    rng = np.random.default_rng(534)
    # A fully crossed 2x2x2 hypothetical cessation-support choice task.
    # Utility = -0.08*fee + 0.7*human_support + 1.0*easy_exit, relative to no service.
    profiles = []
    for fee, support, exit_easy in itertools.product([0, 10], [0, 1], [0, 1]):
        utility = -.08*fee + .7*support + 1.0*exit_easy
        profiles.append({'monthly_fee_dollars': fee, 'human_support': support,
                         'easy_exit': exit_easy, 'utility': utility,
                         'choice_probability_vs_outside': expit(utility), 'synthetic': True})
    save_csv(pd.DataFrame(profiles), out / 'synthetic_choice_profiles.csv')

    # End-of-year contribution, conditional continuation r, ten years, 5% discount.
    # r represents continuation, not welfare or addiction itself.
    retention = []
    for r in [.60, .80, .95]:
        value = sum(100 * r**t / 1.05**t for t in range(1, 11))
        retention.append({'continuation_probability': r, 'annual_margin_dollars': 100,
                          'discount_rate': .05, 'years': 10, 'present_value_dollars': value,
                          'synthetic': True})
    save_csv(pd.DataFrame(retention), out / 'synthetic_retention.csv')

    # Randomized comprehension study. A protective explanation is assigned with
    # probability 1/2; outcomes are simulated correct answers, not smoking uptake.
    n = 800
    treatment = np.repeat([0, 1], n//2); rng.shuffle(treatment)
    u = rng.uniform(size=n)
    outcome0, outcome1 = (u < .55).astype(int), (u < .65).astype(int)
    observed = np.where(treatment == 1, outcome1, outcome0)
    experiment = pd.DataFrame({'person': np.arange(n), 'treatment': treatment,
                               'correct': observed, 'synthetic': True})
    save_csv(experiment, out / 'synthetic_experiment.csv')
    means = experiment.groupby('treatment').correct.mean()
    estimate = float(means[1]-means[0])
    se = float(np.sqrt(sum(means[g]*(1-means[g])/(n/2) for g in [0, 1])))
    save_json(out / 'synthetic_experiment_summary.json', {
        'n': n, 'n_per_arm': n//2, 'true_probability_difference': .10,
        'estimated_difference': estimate, 'normal_se': se,
        'normal_interval_95': [estimate-1.96*se, estimate+1.96*se], 'synthetic': True})

    # Prospective normal-approximation power for a prespecified 5-point effect.
    # No observed-power calculation and no substitution of nonrejection for safety.
    power = []
    for per_arm in [100, 400, 1600]:
        p0, p1 = .55, .60
        se_alt = np.sqrt((p0*(1-p0)+p1*(1-p1))/per_arm)
        critical = norm.ppf(.975)
        noncentrality = (p1-p0)/se_alt
        value = norm.sf(critical-noncentrality)+norm.cdf(-critical-noncentrality)
        power.append({'per_arm': per_arm, 'effect_pp': 5, 'alpha': .05,
                      'normal_approx_power': value, 'synthetic': True})
    save_csv(pd.DataFrame(power), out / 'synthetic_power.csv')

    # Synthetic DiD: the treated group has its own untreated trend. A 4-point
    # protective effect and a 3-point differential trend generate a 7-point DiD.
    did = pd.DataFrame({'group': ['comparison', 'comparison', 'treated', 'treated'],
                        'post': [0, 1, 0, 1], 'untreated_rate': [.40, .42, .50, .55],
                        'treatment_effect': [0, 0, 0, .04],
                        'synthetic': True})
    did['correct_rate'] = did.untreated_rate + did.treatment_effect
    save_csv(did, out / 'synthetic_did.csv')
    did_estimate = (.59-.50)-(.42-.40)
    save_json(out / 'synthetic_did_summary.json', {
        'did': did_estimate, 'true_effect': .04, 'differential_untreated_trend': .03,
        'identity_checked': bool(np.isclose(did_estimate, .04+.03)), 'synthetic': True})

    # Protective outreach, four channels. Benefits are hypothetical additional
    # people who understand risk per $1,000, with nonoverlap and constant returns.
    channels = pd.DataFrame({'channel': ['clinics', 'libraries', 'adult_education', 'local_radio'],
                              'benefit_per_1000': [20, 15, 24, 10],
                              'capacity_1000': [8, 8, 5, 10],
                              'underserved': [1, 1, 0, 0]})
    records = []
    for minimum in [0, 16]:
        solution = linprog(-channels.benefit_per_1000.to_numpy(),
            A_ub=np.array([np.ones(4), -channels.underserved.to_numpy()]),
            b_ub=[20, -minimum], bounds=list(zip(np.zeros(4), channels.capacity_1000)), method='highs')
        assert solution.success
        for row, spend in zip(channels.itertuples(), solution.x):
            records.append({'minimum_underserved_1000': minimum, 'channel': row.channel,
                            'spend_1000': spend, 'expected_additional_people': spend*row.benefit_per_1000,
                            'synthetic': True})
    save_csv(channels.assign(synthetic=True), out / 'synthetic_allocation_inputs.csv')
    allocation = pd.DataFrame(records)
    save_csv(allocation, out / 'synthetic_allocations.csv')
    fig, ax = plt.subplots(figsize=(7, 4))
    ax.plot([r['continuation_probability'] for r in retention],
            [r['present_value_dollars'] for r in retention], marker='o', color=BLUE)
    ax.set(xlabel='Conditional annual continuation probability', ylabel='Firm present value ($)',
           title='Synthetic Retention Value: $100 Annual Margin, Ten Years')
    ax.spines[['top', 'right']].set_visible(False); save_chart(fig, out, 'synthetic_retention')


if __name__ == '__main__':
    main(output_path())
```

### Complete Offline Run

Python source: [run.py](../../03_Data_and_Code/Tobacco_Advertising/src/run.py)

```python
"""Rebuild the complete case offline from frozen inputs."""
from common import output_path
import prepare_data
import analyze_markets
import analyze_media
import analyze_ads
import analyze_health
import decision_examples
import export_tikz


def main():
    out = output_path()
    for step in [prepare_data, analyze_markets, analyze_media, analyze_ads,
                 analyze_health, decision_examples, export_tikz]:
        step.main(out)
        print('Completed', step.__name__)
    print('Results:', out)


if __name__ == '__main__':
    main()
```

### Independent Checks

Python source: [verify.py](../../03_Data_and_Code/Tobacco_Advertising/src/verify.py)

```python
"""Check documentary anchors, independent calculations, and output consistency."""
import hashlib
import json
import numpy as np
import pandas as pd
from PIL import Image
from common import DATA, HERE, output_path, save_json


def main(out):
    manifest = json.loads((HERE / 'source_manifest.json').read_text())['sources']
    for item in manifest:
        assert hashlib.sha256((HERE/item['path']).read_bytes()).hexdigest() == item['sha256'], item['path']
    ads = pd.read_csv(out/'data/ads.csv')
    assert len(ads) == ads.archive_id.nunique() == 36
    assert ads.year.isna().sum() == 10
    assert ads.groupby('stratum').size().eq(12).all()
    for row in ads.itertuples():
        with Image.open(HERE/row.image_path) as im:
            im.verify()
    counts = pd.read_csv(out/'ad_code_counts.csv').set_index('code')
    assert counts['count'].equals(ads[counts.index].sum().rename('count'))
    assert counts.loc['visible_warning', 'count'] == 15

    df = pd.read_csv(out/'data/trading_areas.csv')
    # Independent centered-moments formula, using the printed table's precision.
    x, y = df.media_index, df.market_share_pct
    slope = ((x-x.mean())*(y-y.mean())).sum()/((x-x.mean())**2).sum()
    intercept = y.mean()-slope*x.mean()
    fit = json.loads((out/'market_regression.json').read_text())
    assert np.isclose(fit['slope'], slope)
    assert round(slope, 3) == .008 and round(intercept, 2) == 1.40
    assert round(x.corr(y), 2) == .43
    assert df.loc[df['rank'].eq(1), 'media_index'].item() == 89
    assert df.loc[df['rank'].eq(50), 'market_share_pct'].item() == 1.21
    prediction = pd.read_csv(out/'market_predictions.csv')
    assert prediction['rank'].nunique() == 50
    for group in sorted(df.region.unique()):
        expected = df.loc[df.region.ne(group), 'market_share_pct'].mean()
        assert np.allclose(prediction.loc[prediction.region.eq(group), 'training_mean_pct'], expected)

    media = json.loads((out/'media_summary.json').read_text())
    assert (media['listed_womens_pages'], media['reported_womens_pages'],
            media['unallocated_womens_pages']) == (292, 308, 16)
    assert media['matched_magazines'] == 17
    mortality = pd.read_csv(out/'data/mortality.csv')
    female = mortality.loc[mortality.sex.eq('Female') & mortality.race.eq('All')].set_index('year')
    assert female.deaths_per_100000.idxmax() == 2002
    assert female.loc[2002, 'deaths_per_100000'] == 41.60
    assert female.loc[2017, 'deaths_per_100000'] == 30.64
    assert json.loads((out/'health_summary.json').read_text())['campaign_attributable_deaths'] is None
    choices = pd.read_csv(out/'synthetic_choice_profiles.csv')
    assert len(choices) == 8 and choices.synthetic.all()
    assert np.isclose(choices.iloc[0].choice_probability_vs_outside, .5)
    clv = pd.read_csv(out/'synthetic_retention.csv')
    for row in clv.itertuples():
        ratio = row.continuation_probability/1.05
        assert np.isclose(row.present_value_dollars, 100*ratio*(1-ratio**10)/(1-ratio))
    allocation = pd.read_csv(out/'synthetic_allocations.csv')
    for minimum, group in allocation.groupby('minimum_underserved_1000'):
        assert np.isclose(group.spend_1000.sum(), 20)
        assert group.loc[group.channel.isin(['clinics', 'libraries']), 'spend_1000'].sum() >= minimum
    save_json(out/'verification.json', {'status':'passed', 'frozen_inputs':len(manifest),
        'ads':36, 'trading_areas':50, 'magazine_profiles':20,
        'checks':['SHA-256 inputs', 'image decoding', 'table anchors', 'independent OLS moments',
                  'held-out baseline construction', 'unreconciled source total retained',
                  'government table anchors', 'synthetic closed-form CLV', 'allocation constraints'],
        'interpretation':'Execution and documentary consistency; no claim of independent annotation or causal identification.'})
    print('Passed source, calculation, and output checks.')


if __name__ == '__main__':
    main(output_path())
```

<!-- PYTHON_PIPELINE_END -->
