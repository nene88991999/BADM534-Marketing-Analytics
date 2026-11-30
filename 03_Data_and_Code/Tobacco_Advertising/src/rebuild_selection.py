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
