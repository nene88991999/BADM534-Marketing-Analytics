"""Run the offline case, keeping frozen inputs separate from generated results."""
import argparse
from pathlib import Path
from common import HERE
import observed
import evidence
import simulations
import figures
import verify


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, default=HERE/'results')
    args = parser.parse_args()
    out = args.output.resolve()
    out.mkdir(parents=True, exist_ok=True)
    observed.main(out)
    evidence.main(out)
    simulations.main(out)
    figures.main(out)
    verify.main(out)
    print('Completed the observed, historical, and synthetic analyses:', out)


if __name__ == '__main__':
    main()
