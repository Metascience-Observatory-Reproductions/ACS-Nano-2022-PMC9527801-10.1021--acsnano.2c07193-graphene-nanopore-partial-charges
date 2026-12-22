"""Regenerate the partial atomic charges of Supporting Information Note S16 (Tables S10-S21)
of Lee et al., ACS Nano 2022, 16, 15382, and compare every printed cell.

One program: MATLAB's default stream (Mersenne Twister, seed 5489), which is bit-identical to
NumPy's legacy np.random.RandomState(5489).random_sample(). Every value is a + b * u for one
uniform draw u, printed to 3 decimals (trailing zeros dropped).

Reads note_s16_partial_charges.csv (the transcription), writes compare.csv, prints a summary
and exits non-zero unless every printed charge is reproduced at its printed precision.
"""

import csv
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent

rs = np.random.RandomState(5489)      # MATLAB: rng('default')
pos = 0                               # 0-based index of the next draw
GEN = {}                              # (table, element, atom number) -> (value, stream position, a, b)


def draw(n):
    global pos
    u = rs.random_sample(n)
    p = list(range(pos, pos + n))
    pos += n
    return u, p


def put(table, element, atoms, a, b, n_draws=None):
    """Draw len(atoms) values (or n_draws, of which the listed atoms take theirs), value = a + b*u."""
    n = len(atoms) if n_draws is None else n_draws
    u, p = draw(n)
    for k, atom in enumerate(atoms):
        j = k if n_draws is None else atom - 1   # full-column draw: row j takes draw j
        GEN[(table, element, atom)] = (a + b * u[j], p[j], a, b)


def skip(n):
    draw(n)


def odd(n):  return list(range(1, n + 1, 2))
def even(n): return list(range(2, n + 1, 2))
def every(n): return list(range(1, n + 1))


skip(230)                                             # draws 0-229: not found in the tables
# Table S12: OH and H terminated, type-0 (5 OH groups, 10 C, 10 H)
put('Table S12', 'O', every(5), -0.68, -0.12)
skip(5)
put('Table S12', 'C', odd(10), 0.24, 0.07)            # C bonded to OH
put('Table S12', 'H', odd(10), 0.42, 0.03)            # H of OH
put('Table S12', 'H', even(10), 0.09, 0.05)           # H on C
skip(5)
put('Table S12', 'C', even(10), -0.09, -0.05)         # C bonded to H
skip(12)
# Table S15: OH and H terminated, type-1 (6 OH)
put('Table S15', 'O', every(6), -0.68, -0.12)
put('Table S15', 'C', odd(12), 0.24, 0.07)
put('Table S15', 'H', odd(12), 0.42, 0.03)
put('Table S15', 'C', even(12), -0.09, -0.05)
put('Table S15', 'H', even(12), 0.09, 0.05)
# Table S18: OH and H terminated, type-2 (9 OH)
put('Table S18', 'O', every(9), -0.68, -0.12)
put('Table S18', 'C', odd(18), 0.24, 0.07)
put('Table S18', 'H', odd(18), 0.42, 0.03)
put('Table S18', 'H', even(18), 0.09, 0.05)
skip(18)
put('Table S18', 'C', even(18), -0.09, -0.05)
skip(36)
# Table S21: OH and H terminated, type-3 (12 OH)
put('Table S21', 'O', every(12), -0.68, -0.12)
put('Table S21', 'C', odd(24), 0.24, 0.07)
put('Table S21', 'H', odd(24), 0.42, 0.04)
skip(12)
put('Table S21', 'C', even(24), -0.09, -0.06)
put('Table S21', 'H', even(24), 0.09, 0.05)
skip(15)
# Ether tables: the C column is drawn whole (0.18 + 0.08u, one draw per row); every third
# row (the C bonded to H) is then replaced by a later draw.
for table, n_o, extra_before in [('Table S11', 5, True), ('Table S14', 6, False),
                                 ('Table S17', 9, False), ('Table S20', 12, False)]:
    n_c = 3 * n_o
    pair_rows = [r for r in every(n_c) if r % 3 != 0]
    third_rows = [r for r in every(n_c) if r % 3 == 0]
    if extra_before:   # Table S11 draws in the order O, (15), H, C column, third rows
        put(table, 'O', every(n_o), -0.39, -0.09)
        skip(15)
        put(table, 'H', every(n_o), 0.08, 0.06)
        put(table, 'C', pair_rows, 0.18, 0.08, n_draws=n_c)
        put(table, 'C', third_rows, -0.09, -0.05)
    else:
        put(table, 'C', pair_rows, 0.18, 0.08, n_draws=n_c)
        put(table, 'O', every(n_o), -0.39, -0.09)
        put(table, 'H', every(n_o), 0.08, 0.06)
        put(table, 'C', third_rows, -0.09, -0.05)
# H-terminated tables
put('Table S10', 'C', every(10), -0.09, -0.06)
put('Table S10', 'H', every(10), 0.08, 0.07)
skip(24)
put('Table S13', 'H', every(12), 0.08, 0.07)
put('Table S13', 'C', every(12), -0.09, -0.06)
put('Table S16', 'C', every(18), -0.09, -0.06)
put('Table S16', 'H', every(18), 0.08, 0.07)
put('Table S19', 'H', every(24), 0.08, 0.07)
put('Table S19', 'C', every(24), -0.09, -0.06)
LAST = pos

# --- compare with the published values ----------------------------------------------
rows = list(csv.DictReader(open(HERE / 'note_s16_partial_charges.csv', encoding='utf-8')))
out, ok, n, per_table = [], 0, 0, {}
seen = set()
for r in rows:
    for el in ('C', 'O', 'H'):
        txt = r[el]
        if txt in ('', '-'):
            continue
        key = (r['table'], el, int(r['Atom number']))
        g, p, a, b = GEN[key]
        seen.add(key)
        pub = float(txt)
        good = round(g, 3) == pub      # printed to 3 decimals, trailing zeros dropped
        n += 1
        ok += good
        t = per_table.setdefault(r['table'], [0, 0])
        t[0] += good
        t[1] += 1
        d = pub - g
        out.append({'table': r['table'], 'figure': r['figure'], 'si_page': r['si_page'],
                    'atom_number': r['Atom number'], 'element': el, 'stream_position': p,
                    'map': f'{a:+.2f} {"+" if b > 0 else "-"} {abs(b):.2f}*u',
                    'published': txt, 'generated': repr(float(g)),
                    'diff': '0' if d == 0 else f'{d:.2e}'})
with open(HERE / 'compare.csv', 'w', newline='', encoding='utf-8') as f:
    w = csv.DictWriter(f, list(out[0]))
    w.writeheader()
    w.writerows(out)

unused_in_gen = set(GEN) - seen
for tab in sorted(per_table, key=lambda s: int(s.split('S')[1])):
    k, m = per_table[tab]
    print(f'{tab}: {k} of {m} charges reproduced')
used = sorted(v[1] for v in GEN.values())
print(f'Stream positions used: {used[0]}-{used[-1]} ({len(used)} draws of {LAST}); '
      f'generated cells with no printed value: {len(unused_in_gen)}')
print(f'\n{ok} of {n} printed partial charges in Tables S10-S21 reproduced '
      f'by MATLAB rng(\'default\') / NumPy RandomState(5489).')
sys.exit(0 if ok == n and not unused_in_gen else 1)
