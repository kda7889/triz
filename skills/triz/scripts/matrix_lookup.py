"""Offline lookup in the bundled classical TRIZ matrix; Python standard library only."""
import argparse
import csv
import json
from pathlib import Path
import re

REFERENCES = Path(__file__).resolve().parents[1] / 'references'


def lookup(improving, worsening):
    if not 1 <= improving <= 39 or not 1 <= worsening <= 39:
        raise ValueError('Classical matrix parameters must be between 1 and 39')
    with (REFERENCES / 'matrix.csv').open(encoding='utf-8', newline='') as stream:
        for row in csv.DictReader(stream):
            if (int(row['Improving Parameter'][:2]), int(row['Worsening Parameter'][:2])) == (improving, worsening):
                value = row['Inventive Principles']
                return {
                    'edition': 'Classical 39-parameter matrix; bundled truinorva transcription',
                    'improving_row': row['Improving Parameter'],
                    'worsening_column': row['Worsening Parameter'],
                    'principles': [int(n) for n in re.findall(r'IP #(\d+)', value)],
                    'cell_text': value,
                    'source': 'references/matrix.csv; THIRD_PARTY_NOTICES.md',
                }
    raise ValueError('Cell missing from bundled matrix; do not infer a result')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('improving', type=int, help='Improving parameter: row, 1–39')
    parser.add_argument('worsening', type=int, help='Worsening parameter: column, 1–39')
    args = parser.parse_args()
    try:
        print(json.dumps(lookup(args.improving, args.worsening), indent=2, ensure_ascii=False))
    except ValueError as error:
        parser.error(str(error))
