"""Build the PDF companion without installing dependencies or changing source prose."""
import argparse
from pathlib import Path
import re
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parents[2]
REPORT = ROOT / '01_Resources/41_Statistical_Claims_and_Decisions/DEEPER_POWER_ASSESSMENT.md'


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--pandoc', default='pandoc')
    parser.add_argument('--tectonic', default='tectonic')
    parser.add_argument('--assessment', choices=['power', 'consistency'], default='power')
    args = parser.parse_args()
    report = REPORT if args.assessment == 'power' else REPORT.with_name('INTERNAL_CONSISTENCY_ASSESSMENT.md')
    pandoc = str(Path(args.pandoc).resolve()) if '/' in args.pandoc else args.pandoc
    tectonic = str(Path(args.tectonic).resolve()) if '/' in args.tectonic else args.tectonic
    with tempfile.TemporaryDirectory(prefix='data-center-report-') as work:
        work = Path(work)
        preamble = r'''
\documentclass[11pt,letterpaper]{article}
\usepackage[margin=0.82in]{geometry}
\usepackage{fontspec}
\setmainfont{texgyrepagella-regular.otf}[BoldFont=texgyrepagella-bold.otf,ItalicFont=texgyrepagella-italic.otf,BoldItalicFont=texgyrepagella-bolditalic.otf]
\setmonofont{lmmono10-regular.otf}[Scale=0.85]
\usepackage{amsmath,amssymb,amsthm,booktabs,longtable,array,calc}
\usepackage{graphicx,xcolor,xurl,hyperref,caption}
\hypersetup{colorlinks=true,urlcolor=blue,linkcolor=blue,pdftitle={Data Centers, Electricity Prices, and Statistical Power},pdfauthor={Nathan Yang}}
\captionsetup{font=small,labelfont=bf}
\newtheorem{assumption}{Assumption}
\usepackage{microtype}
\usepackage{float,needspace}
\floatplacement{figure}{H}
\usepackage{fancyhdr}
\pagestyle{fancy}
\fancyhf{}
\fancyhead[L]{\small Marketing Analytics}
\fancyhead[R]{\small Data-Center Power Assessment}
\fancyfoot[C]{\thepage}
\setlength{\headheight}{15pt}
\setlength{\parindent}{0pt}
\setlength{\parskip}{4pt}
\emergencystretch=2em
\linespread{1.04}
\clubpenalty=10000
\widowpenalty=10000
\providecommand{\tightlist}{\setlength{\itemsep}{0pt}\setlength{\parskip}{0pt}}
\makeatletter
\def\maxwidth{\ifdim\Gin@nat@width>\linewidth\linewidth\else\Gin@nat@width\fi}
\def\maxheight{\ifdim\Gin@nat@height>0.70\textheight0.70\textheight\else\Gin@nat@height\fi}
\makeatother
\setkeys{Gin}{width=\maxwidth,height=\maxheight,keepaspectratio}
\title{Data Centers, Electricity Prices, and Statistical Power\\[0.5em]\large Precision, Small-Effect Claims, Heterogeneity, and Identification}
\author{By Nathan Yang}
\date{December 3, 2026}
\begin{document}
\maketitle
'''
        if args.assessment == 'consistency':
            preamble = preamble.replace('Data Centers, Electricity Prices, and Statistical Power',
                                         'Data Centers and Electricity Prices: Internal Consistency')
            preamble = preamble.replace('Precision, Small-Effect Claims, Heterogeneity, and Identification',
                                         'Capacity Accounting, Statistical Reporting, and Reproducibility')
            preamble = preamble.replace('Data-Center Power Assessment', 'Internal Consistency')
            preamble = preamble.replace(r'\setlength{\parskip}{4pt}', r'\setlength{\parskip}{3pt}')
            preamble = preamble.replace(r'\linespread{1.04}', r'\linespread{1.02}')
        tex = work / 'report.tex'
        subprocess.run([pandoc, str(report), '--from=markdown+raw_tex', '--to=latex', '--output', str(tex)],
                       cwd=report.parent, check=True)
        text = tex.read_text()
        def image_path(match):
            path = (report.parent / match.group(2)).resolve()
            vector = path.with_suffix('.pdf')
            if vector.is_file():
                path = vector
            return match.group(1) + '{' + str(path) + '}'
        text = re.sub(r'(\\includegraphics(?:\[[^\]]*\])?)\{([^}]+)\}', image_path, text)
        # The report tables are short; keep their headers and rows together.
        text = text.replace('\\begin{longtable}', '\\Needspace{12\\baselineskip}\n\\begin{longtable}')
        # Honor explicit first-paragraph indentation convention in generated TeX.
        text = re.sub(r'(\\label\{[^\n]*\}\}\s*)', r'\1\n\\noindent\n', text)
        if args.assessment == 'consistency':
            text = re.sub(r'(\\hypertarget\{[^\n]+\}\{%\n\\(?:sub)*section)',
                          r'\\Needspace{5\\baselineskip}\n\1', text)
            text = re.sub(r'\\Needspace\{5\\baselineskip\}(\n\\hypertarget\{[^\n]+\}\{%\n\\section)',
                          r'\\Needspace{8\\baselineskip}\1', text)
        tex.write_text(preamble + text + '\n\\end{document}\n')
        subprocess.run([tectonic, str(tex), '--outdir', str(work)], cwd=report.parent, check=True)
        destination = report.with_suffix('.pdf')
        payload = (work / 'report.pdf').read_bytes()
        if not payload.startswith(b'%PDF-'):
            raise ValueError('Build output is not a PDF')
        destination.write_bytes(payload)
        print(destination)


if __name__ == '__main__':
    main()
