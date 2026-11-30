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
