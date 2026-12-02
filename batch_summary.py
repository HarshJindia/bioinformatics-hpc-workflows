"""Summarize numeric tables in a manifest-driven workflow."""

import argparse
import csv
import json
import math
import re
import statistics
from pathlib import Path


def read_manifest(path):
    path = Path(path).resolve()
    with path.open(newline='') as f:
        reader = csv.DictReader(f)
        if not reader.fieldnames or not {'sample_id', 'input_csv'} <= set(reader.fieldnames):
            raise ValueError('Manifest requires sample_id and input_csv')
        rows = list(reader)
    if not rows:
        raise ValueError('Manifest is empty')
    seen = set()
    for row in rows:
        sid = row['sample_id']
        if not re.fullmatch(r'[A-Za-z0-9][A-Za-z0-9_-]{0,79}', sid or '') or sid in seen:
            raise ValueError('Sample identifiers must be unique, filesystem-safe labels')
        seen.add(sid)
        source = (path.parent / row['input_csv']).resolve()
        if not source.is_file():
            raise ValueError(f'Missing input for {sid}')
        row['input_csv'] = source
    return rows


def summarize_table(path):
    with Path(path).open(newline='') as file:
        reader = csv.DictReader(file)
        if not reader.fieldnames or len(reader.fieldnames) != len(set(reader.fieldnames)):
            raise ValueError('Expected unique column names')
        vals = {name: [] for name in reader.fieldnames}
        n = 0
        for row in reader:
            n += 1
            for name in vals:
                try:
                    number = float(row[name])
                except (TypeError, ValueError):
                    continue
                if math.isfinite(number):
                    vals[name].append(number)
    return {'rows': n, 'columns': {name: {'n_numeric': len(x), 'mean': statistics.fmean(x) if x else None,
            'min': min(x) if x else None, 'max': max(x) if x else None} for name, x in vals.items()}}


def run(manifest, out, index=None):
    rows = read_manifest(manifest)
    if index is not None and not 0 <= index < len(rows):
        raise IndexError('Task index outside manifest')
    selection = rows if index is None else [rows[index]]
    out = Path(out)
    out.mkdir(parents=True, exist_ok=True)
    for row in selection:
        summary = {'sample_id': row['sample_id'], **summarize_table(row['input_csv'])}
        output = out / (row['sample_id'] + '.json')
        # Exclusive creation avoids silently overwriting previous results.
        with output.open('x') as handle:
            json.dump(summary, handle, indent=2, allow_nan=False)
            handle.write('\n')
    return len(selection)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--manifest', required=True, type=Path)
    parser.add_argument('--out', required=True, type=Path)
    parser.add_argument('--index', type=int)
    args = parser.parse_args()
    print(f'Completed {run(args.manifest, args.out, args.index)} task(s)')
