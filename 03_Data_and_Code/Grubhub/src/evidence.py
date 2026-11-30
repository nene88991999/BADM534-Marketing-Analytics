"""Retrieve selected complaint paragraphs and compare text clusters with teaching codes."""
import re
import numpy as np
import pandas as pd
from sklearn.cluster import KMeans
from sklearn.feature_extraction.text import TfidfVectorizer
from common import DATA, read_json, write_csv


def main(out):
    lines = read_json(DATA/'raw/FTC_Illinois_Complaint_2024_extracted.json')['lines']
    paragraphs, current = {}, None
    for line in lines:
        text = line['text'].strip()
        if text.startswith('Case: 1:24-cv-12923'):
            continue
        if re.match(r'^(?:[A-Z]|[IVX]{1,4})\.\s+', text):
            current = None
            continue
        match = re.match(r'^(\d{1,3})\.\s+(.+)', text)
        if match:
            current = int(match[1])
            paragraphs[current] = dict(page=line['page'], lines=[text])
        elif current is not None:
            paragraphs[current]['lines'].append(text)
    units = read_json(DATA/'transcribed/evidence_units.json')
    rows = []
    for item in units:
        p = paragraphs[item['paragraph']]
        text = ' '.join(p['lines'])
        # Figure OCR is excluded after its caption; retain the preceding paragraph.
        text = re.split(r'Figure \d+\.', text)[0].strip()
        assert len(text) > 40
        rows.append(dict(**item, page=p['page'], text=text))
    frame = pd.DataFrame(rows)
    vectorizer = TfidfVectorizer(stop_words='english', ngram_range=(1, 2), min_df=1)
    matrix = vectorizer.fit_transform(frame.text)
    model = KMeans(n_clusters=3, random_state=534, n_init=20).fit(matrix)
    frame['text_cluster'] = model.labels_ + 1
    write_csv(frame, out/'evidence_paragraphs.csv')
    words = vectorizer.get_feature_names_out()
    terms = [dict(cluster=i+1, terms='; '.join(words[np.argsort(center)[-8:][::-1]]))
        for i, center in enumerate(model.cluster_centers_)]
    write_csv(pd.DataFrame(terms), out/'text_cluster_terms.csv')
    write_csv(pd.crosstab(frame.theme, frame.text_cluster).reset_index(), out/'text_cluster_codes.csv')
    # Search is a candidate-retrieval step; the cited paragraphs require close reading.
    query = vectorizer.transform(['fee disclosure service delivery price', 'cancel membership retention'])
    scores = matrix @ query.T
    for i, label in enumerate(['fee_query', 'exit_query']):
        frame[label] = scores.toarray()[:, i]
    write_csv(frame[['paragraph', 'page', 'theme', 'fee_query', 'exit_query']], out/'text_retrieval.csv')
