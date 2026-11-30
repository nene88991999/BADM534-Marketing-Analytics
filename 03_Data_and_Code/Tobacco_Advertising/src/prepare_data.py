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
