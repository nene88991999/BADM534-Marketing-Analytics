"""Check lecture timing, publication files, companions, and PDF page counts.

Run from any directory with Python 3 and pypdf. This checks source consistency;
rendered layout and the substantive interpretation require separate review.
"""
from pathlib import Path
import hashlib
import importlib.util
import json
import re
import unicodedata
from urllib.parse import unquote

from pypdf import PdfReader

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent


def require(condition, message):
    if not condition:
        raise ValueError(message)


def local_file(base, target):
    path = (base / unquote(target.split('#', 1)[0])).resolve()
    path.relative_to(ROOT)
    require(path.is_file(), f'Missing file: {path.relative_to(ROOT)}')
    return path


def check_art_caption(slide, page, label):
    for field in ('caption', 'description', 'notes'):
        require(bool(slide.get(field)), f'{label}: artwork has no {field}')
    normalize = lambda text: ' '.join(unicodedata.normalize('NFKC', text).split())
    projected = normalize(page.extract_text())
    require(normalize(slide['title']) in projected, f'{label}: artwork title is absent from PDF')
    require(normalize(slide['caption']) in projected, f'{label}: artwork caption is absent from PDF')


def main():
    sessions = json.loads((HERE / 'source/sessions.json').read_text())
    plan = json.loads((HERE / 'session_plan.json').read_text())
    manifest = json.loads((HERE / 'assets/manifest.json').read_text())
    course = json.loads((ROOT / 'course.json').read_text())
    spec = importlib.util.spec_from_file_location('lecture_builder', HERE / 'build_slides.py')
    builder = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(builder)
    require([s['number'] for s in sessions] == list(range(1, 16)), 'Expected 15 ordered meetings')
    require(len(plan['sessions']) == len(sessions), 'Plan and source meeting counts differ')
    arts, figures, files, counts = set(), set(), set(), []
    for s, planned in zip(sessions, plan['sessions']):
        label = f"Session {s['number']:02d}"
        count = len(s['slides']) + 1
        require(40 <= count <= 50, f'{label}: expected 40–50 slides')
        require(planned['slides'] == count, f'{label}: stale plan slide count')
        require(planned['title'] == s['title'], f'{label}: conflicting title')
        require(planned['date'] not in plan['no_class_dates'], f'{label}: scheduled during a break')
        require(planned['midpoint_activity'] == s['activity'], f'{label}: conflicting activity')
        end, last_slide = 0, 0
        for block in s['timing']:
            lo, hi = block['minutes']
            first, last = block['slides']
            require(lo == end and hi > lo, f'{label}: gap or overlap in meeting time')
            require(first == last_slide + 1 and last >= first, f'{label}: incomplete slide allocation')
            end, last_slide = hi, last
        require(end == 170 and last_slide == count, f'{label}: incomplete 170-minute plan')
        a = s['activity']
        require(a['start_minute'] <= 85 <= a['end_minute'], f'{label}: activity misses the midpoint')
        require(a['end_minute'] - a['start_minute'] == a['duration_minutes'] == 25,
                f'{label}: activity duration differs')
        require(s['slides'][a['first_slide'] - 2]['title'] == a['title'],
                f'{label}: worksheet and projected activity differ')
        files.add(local_file(HERE, a['worksheet']))
        for slide in s['slides']:
            if slide['kind'] == 'art':
                arts.add(slide['image'])
                local_file(HERE, f"assets/{slide['image']}.png")
            if slide['kind'] == 'figure':
                figures.add(str(local_file(HERE, slide['figure']).relative_to(ROOT)))
                require(bool(slide.get('description')), f'{label}: figure has no text description')
        companion = local_file(HERE, s['stem'] + '.md')
        require(companion.read_text() == builder.companion(s), f'{label}: stale Markdown companion')
        files.add(companion)
        tex = local_file(HERE, s['stem'] + '.tex').read_text()
        require(tex.count(r'\begin{frame}') == count, f'{label}: LaTeX frame count differs')
        pdf = PdfReader(local_file(HERE, s['stem'] + '.pdf'))
        require(len(pdf.pages) == count, f'{label}: PDF page count differs')
        for n, slide in enumerate(s['slides'], 1):
            if slide['kind'] == 'art':
                check_art_caption(slide, pdf.pages[n], f'{label}, slide {n + 1}')
            if slide.get('context'):
                # PDF kerning can introduce spaces inside words such as "Table".
                normalize = lambda text: ''.join(unicodedata.normalize('NFKC', text).split())
                require(normalize(slide['context']) in normalize(pdf.pages[n].extract_text()),
                        f'{label}, slide {n + 1}: context is absent from PDF')
        counts.append(count)
    core_art_count = len(arts)
    for case_file in ('tobacco_case.json', 'grubhub_case.json', 'utility_case.json'):
        case = json.loads((HERE / 'source' / case_file).read_text())
        pdf = PdfReader(local_file(HERE, case['stem'] + '.pdf'))
        require(len(pdf.pages) == len(case['slides']) + 1 == 45,
                f"{case['stem']}: case slide count differs")
        companion = local_file(HERE, case['stem'] + '.md')
        files.add(companion)
        for n, slide in enumerate(case['slides'], 1):
            if slide['kind'] == 'art':
                arts.add(slide['image'])
                local_file(HERE, f"assets/{slide['image']}.png")
                check_art_caption(slide, pdf.pages[n], f"{case['stem']}, slide {n + 1}")
                require(slide['caption'] in companion.read_text(),
                        f"{case['stem']}: companion lacks artwork caption")
    files.update([HERE / 'README.md', HERE / 'SESSION_PLAN.md', HERE / 'activities/README.md'])
    checked_links = 0
    for path in files:
        for target in re.findall(r'\[[^\]]*\]\(([^)]+)\)', path.read_text()):
            if target.startswith(('https:', 'http:', 'mailto:', '#')):
                continue
            local_file(path.parent, target)
            checked_links += 1
    require(arts == {a['id'] for a in manifest}, 'Artwork manifest and session usage differ')
    require(course['lectures']['artwork_count'] == len(arts), 'Course artwork count differs')
    for a in manifest:
        data = local_file(HERE / 'assets', a['file']).read_bytes()
        require(hashlib.sha256(data).hexdigest() == a['sha256'], f"Artwork hash differs: {a['id']}")
    combined = PdfReader(HERE / 'Marketing_Analytics_Lectures.pdf')
    require(len(combined.pages) == sum(counts), 'Combined deck page count differs')
    require(course['lectures']['slides'] == sum(counts), 'Course metadata has a stale slide count')
    print(json.dumps({'sessions': len(sessions), 'slides': sum(counts), 'slides_per_session': counts,
                      'minutes_per_session': 170, 'midpoint_activities': len(sessions),
                      'distinct_artworks': len(arts), 'scheduled_session_artworks': core_art_count,
                      'case_artworks': len(arts) - core_art_count,
                      'distinct_tikz_sources': len(figures),
                      'local_links_checked': checked_links}, indent=2))


if __name__ == '__main__':
    main()
