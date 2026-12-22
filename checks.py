"""Checks on the Note S16 partial charges that need no random-number generator.

Reads note_s16_partial_charges.csv (transcription of Tables S10-S21 of the Supporting
Information) and prints numbered observations.
"""

import csv
from collections import defaultdict
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
rows = list(csv.DictReader(open(HERE / 'note_s16_partial_charges.csv', encoding='utf-8')))
tables = defaultdict(list)
for r in rows:
    tables[r['table']].append(r)

H_TABLES = ['Table S10', 'Table S13', 'Table S16', 'Table S19']        # H terminated
OH_TABLES = ['Table S12', 'Table S15', 'Table S18', 'Table S21']       # OH and H
ET_TABLES = ['Table S11', 'Table S14', 'Table S17', 'Table S20']       # ether and H
TYPE = {t: i for group in (H_TABLES, OH_TABLES, ET_TABLES) for i, t in enumerate(group)}


def col(t, el, pick=lambda atom: True):
    return [float(r[el]) for r in tables[t] if r[el] not in ('', '-') and pick(int(r['Atom number']))]


def rng(vals):
    return f'{min(vals):.3f} to {max(vals):.3f}'


obs = 0


def say(text):
    global obs
    obs += 1
    print(f'{obs}. {text}')


n_cells = sum(1 for r in rows for el in 'COH' if r[el] not in ('', '-'))
say(f'Tables S10-S21 print {n_cells} partial charges on {len(rows)} labelled atoms in 12 tables.')

# 2. ranges by atom type: each group sits inside one fixed interval, the same in every table
groups = [
    ('H-terminated tables, C', [(t, 'C', None) for t in H_TABLES]),
    ('H-terminated tables, H', [(t, 'H', None) for t in H_TABLES]),
    ('OH tables, O', [(t, 'O', None) for t in OH_TABLES]),
    ('OH tables, C of odd atoms (bonded to OH)', [(t, 'C', 1) for t in OH_TABLES]),
    ('OH tables, C of even atoms', [(t, 'C', 0) for t in OH_TABLES]),
    ('OH tables, H of odd atoms (OH hydrogen)', [(t, 'H', 1) for t in OH_TABLES]),
    ('OH tables, H of even atoms', [(t, 'H', 0) for t in OH_TABLES]),
    ('ether tables, O', [(t, 'O', None) for t in ET_TABLES]),
    ('ether tables, H', [(t, 'H', None) for t in ET_TABLES]),
    ('ether tables, C of atoms 1, 2 of each 3 (bonded to O)', [(t, 'C', 'pair') for t in ET_TABLES]),
    ('ether tables, C of every third atom', [(t, 'C', 'third') for t in ET_TABLES]),
]
lines = []
for name, parts in groups:
    allv, per = [], []
    for t, el, sel in parts:
        if sel is None:
            pick = lambda a: True
        elif sel == 'pair':
            pick = lambda a: a % 3 != 0
        elif sel == 'third':
            pick = lambda a: a % 3 == 0
        else:
            pick = (lambda s: (lambda a: a % 2 == s))(sel)
        v = col(t, el, pick)
        allv += v
        per.append(f'{t[6:]}: {rng(v)}')
    lines.append(f'   - {name}: {len(allv)} values, {rng(allv)} ({"; ".join(per)})')
say('Each kind of atom has its values in one narrow interval, the same across the four pore '
    'sizes:\n' + '\n'.join(lines))

# 3. C-H pairs in the H-terminated tables: no relation between the two charges of a pair
parts = []
for t in H_TABLES:
    c, h = np.array(col(t, 'C')), np.array(col(t, 'H'))
    r = np.corrcoef(c, h)[0, 1]
    s = c + h
    parts.append(f'{t}: n = {len(c)}, r(C, H) = {r:+.2f}, C+H per pair {s.min():+.3f} to {s.max():+.3f}, '
                 f'sum of the table {s.sum():+.3f} e')
say('H-terminated tables: correlation between the C and H charge of the same atom number, '
    'and the net charge of each C-H pair:\n   - ' + '\n   - '.join(parts))

# 4. net charge of the listed atoms in every table
parts = []
for t in sorted(tables, key=lambda s: int(s.split('S')[1])):
    tot = sum(col(t, 'C')) + sum(col(t, 'O')) + sum(col(t, 'H'))
    parts.append(f'{t[6:]} {tot:+.3f}')
say('Sum of all listed charges per table (e): ' + ', '.join(parts))

# 5. printed precision
dec = defaultdict(int)
for r in rows:
    for el in 'COH':
        x = r[el]
        if x in ('', '-'):
            continue
        dec[len(x.split('.')[1]) if '.' in x else 0] += 1
say('Printed decimals: ' + ', '.join(f'{k} decimals: {v}' for k, v in sorted(dec.items(), reverse=True))
    + '. Every value is consistent with a 3-decimal value whose trailing zeros are not printed '
      '(e.g. -0.110 printed as -0.11); replay.py checks all of them at 3 decimals.')
