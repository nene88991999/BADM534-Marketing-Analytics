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
