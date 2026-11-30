"""Build the 45-slide Utility Calls case as an alternative 170-minute class sequence."""
import argparse
import json
from pathlib import Path
from build_slides import ROOT, esc, frame_tex, companion, compile_one


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--tectonic', required=True)
    args = parser.parse_args()
    case = json.loads((ROOT/'source/utility_case.json').read_text())
    assert len(case['slides']) == 44
    tex = ('\\input{theme.tex}\n\\title{Marketing Analytics}\n\\subtitle{'+esc(case['title'])+'}\n'
           '\\author{By Nathan Yang}\n\\date{}\n\\begin{document}\n'
           '\\begin{frame}\\titlepage\\end{frame}\n'+''.join(frame_tex(s) for s in case['slides'])+
           '\\end{document}\n')
    (ROOT/(case['stem']+'.tex')).write_text(tex)
    md = companion(case).replace('Session 00. M5–M6, M9. 170 minutes.',
        'Utility Calls case. M5–M6, M9. 170 minutes. Alternative class sequence; no additional scheduled meeting.')
    (ROOT/(case['stem']+'.md')).write_text(md)
    compile_one(case, str(Path(args.tectonic).resolve()))
    from pypdf import PdfReader
    assert len(PdfReader(ROOT/(case['stem']+'.pdf')).pages) == 45
    print('Built', case['stem'], 'with 45 slides.')


if __name__ == '__main__':
    main()
