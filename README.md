# Reproducing data in "Enhanced Water Evaporation from Å-Scale Graphene Nanopores" with a random number generator

**Summary**

- All 448 partial atomic charges printed in Supporting Information Note S16 (Tables S10–S21, the
  charges of the pore-edge atoms of the twelve functionalized graphene nanopores used in the MD
  simulations) are reproduced exactly, to all three printed decimals.
- One program reproduces them: MATLAB's default random stream (Mersenne Twister, seed 5489, as in
  a fresh MATLAB session), drawn in order from draw 231 to draw 852. Every charge is
  `a + b × rand` with round constants that depend only on the kind of atom, for example
  `-0.09 - 0.06*rand` for a carbon bonded to hydrogen and `0.08 + 0.07*rand` for its hydrogen.
- The paper presents these charges as the output of a CHELPG / Hartree–Fock/6-31G* calculation
  in Gaussian09, used as input to its MD simulations (Methods, "Charge Calculations"; Note S16).
  It does not say that any charge was drawn at random.
- Each kind of atom has its charges in one narrow interval across the pore sizes (slightly wider in
  Table S21 for two kinds of atom), and the
  charges of bonded neighbours vary independently of each other (`checks.py`).

**Paper.** Wan-Chi Lee, Anshaj Ronghe, Luis Francisco Villalobos, Shiqi Huang, Mostapha
Dakhchoune, Mounir Mensi, Kuang-Jung Hsu, K. Ganapathy Ayappa, Kumar Varoon Agrawal. "Enhanced
Water Evaporation from Å-Scale Graphene Nanopores." *ACS Nano* 2022, 16(9), 15382–15396.
[doi:10.1021/acsnano.2c07193](https://doi.org/10.1021/acsnano.2c07193) ·
[Europe PMC](https://europepmc.org/article/PMC/PMC9527801).

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.

## How to reproduce

1. **Find the published values.** Open the article's Supporting Information PDF
   (`nn2c07193_si_001.pdf`, "Supporting Information" link on
   [the article page](https://doi.org/10.1021/acsnano.2c07193), also in the Europe PMC record
   [PMC9527801](https://europepmc.org/article/PMC/PMC9527801)). Note S16 "Charge Calculations"
   starts on page 44. The values are the columns `C`, `O` and `H` of Tables S10 to S21, on the
   odd pages 45 to 67 (Table S10 on page 45, Table S11 on page 47, and so on to Table S21 on
   page 67), every row (`Atom number` 1 to 10 in Table S10, up to 1 to 36 in Table S20). Cells
   printed as `-` are empty. `note_s16_partial_charges.csv` in this repository is a transcription
   of all twelve tables, one row per labelled atom, so you can check it against the PDF.
2. **Get the code.**
   ```
   git clone https://github.com/Metascience-Observatory-Reproductions/ACS-Nano-2022-PMC9527801-10.1021--acsnano.2c07193-graphene-nanopore-partial-charges.git
   cd ACS-Nano-2022-PMC9527801-10.1021--acsnano.2c07193-graphene-nanopore-partial-charges
   ```
3. **Install.** Python 3 and NumPy. The replay uses NumPy's legacy `RandomState`, whose stream has
   not changed between NumPy versions and is bit-identical to MATLAB's default `rand`. For the
   MATLAB version, use MATLAB or GNU Octave.
   ```
   pip install -r requirements.txt
   ```
4. **Run the replay.**
   ```
   python replay.py
   ```
   It prints:
   ```
   Table S10: 20 of 20 charges reproduced
   Table S11: 25 of 25 charges reproduced
   Table S12: 25 of 25 charges reproduced
   Table S13: 24 of 24 charges reproduced
   Table S14: 30 of 30 charges reproduced
   Table S15: 30 of 30 charges reproduced
   Table S16: 36 of 36 charges reproduced
   Table S17: 45 of 45 charges reproduced
   Table S18: 45 of 45 charges reproduced
   Table S19: 48 of 48 charges reproduced
   Table S20: 60 of 60 charges reproduced
   Table S21: 60 of 60 charges reproduced
   Stream positions used: 230-851 (448 draws of 852); generated cells with no printed value: 0

   448 of 448 printed partial charges in Tables S10-S21 reproduced by MATLAB rng('default') / NumPy RandomState(5489).
   ```
   Success is the last line `448 of 448 ...` and exit status 0. The script writes `compare.csv`
   with the published value, the generated value (unrounded), the difference and the stream
   position of every cell.
5. **Check it by hand, without this repository's code.** In a fresh MATLAB session (in GNU Octave,
   replace the first line with `rand('state', load('mt19937_seed5489_state.txt'));`, run in this
   folder):
   ```matlab
   rng('default');
   u = rand(852, 1);                                    % draws 1-852
   disp(round(1000*(-0.09 - 0.06*u(701:705)))' / 1000)  % Table S10, C, atoms 1-5
   disp(round(1000*( 0.08 + 0.07*u(711:715)))' / 1000)  % Table S10, H, atoms 1-5
   ```
   Output (GNU Octave 8.4):
   ```
     -0.124000  -0.141000  -0.111000  -0.117000  -0.093000
      0.1490   0.1180   0.1290   0.1500   0.1000
   ```
   Table S10 (page 45) prints, for atoms 1–5: C −0.124, −0.141, −0.111, −0.117, −0.093 and
   H 0.149, 0.118, 0.129, 0.15, 0.1.
6. **The other language.** `octave --no-gui replay.m` (or `replay` in MATLAB) runs the same program
   and compares every cell. Its last line is
   `448 of 448 printed partial charges in Tables S10-S21 reproduced in MATLAB/Octave.`

## The tables

Note S16 holds twelve pairs of a figure and a table: Figures S29–S40 label the pore-edge atoms of
each functionalized nanoporous graphene (FNPG), and Tables S10–S21 give "Partial atomic charges on
the labelled atoms of Figure S29" (and so on). The twelve FNPGs are the four pore sizes (type-0 to
type-3) with three edge terminations: H (Tables S10, S13, S16, S19), ether and H ("ET", Tables S11,
S14, S17, S20) and OH and H (Tables S12, S15, S18, S21).

What the paper says about the values:

- Methods, Charge Calculations: "Partial atomic charges of the relaxed FNPGs employed in the
  molecular topology used for MD simulations were obtained using charge calculations based on the
  CHELPG scheme78 at the level of the Hartree–Fock/6-31G* basis set using Gaussian09 software.79
  The partial atomic charges on the functional groups and the carbon atoms to which these
  functional groups are attached are given in Note S16. The partial atomic charges on the complete
  unit cell of the FNPGs employed in the molecular topology used for the MD simulations are
  available upon request."
- Methods, MD Simulations: "All-atom optimized potentials for liquid simulation80 parameters were
  used for the FNPGs along with the computed charges."
- Supporting Information, Note S16: "The partial atomic charges (e) on the functional groups and
  the carbon atoms to which these functional groups are attached, employed in the molecular
  topology used for the MD simulations are given in this section."
- The word "random" does not occur in the article, and nothing in the Methods, the Supporting
  Information notes and captions or the data availability statement says that any charge was
  drawn at random.

## Finding

The complete program, in MATLAB (the stream is MATLAB's default; the paper mentions MATLAB for
its Raman analysis). Run in a fresh MATLAB session, it makes every charge of Tables S10–S21; each
printed value is the variable rounded to 3 decimals, with trailing zeros not printed.

```matlab
% Partial atomic charges of Note S16, Tables S10-S21 (printed to 3 decimals)
rng('default')                       % MATLAB's startup stream: Mersenne Twister, seed 5489
rand(230,1);                         % draws 1-230: not found in the tables

% Table S12: OH and H terminated, type-0 FNPG (atoms 1-10)
S12_O = -0.68 - 0.12*rand(5,1);      % O of the 5 OH groups
rand(5,1);                           % 5 draws not found in the tables
S12_C = zeros(10,1);  S12_H = zeros(10,1);
S12_C(1:2:10) =  0.24 + 0.07*rand(5,1);   % odd atoms: C bonded to OH
S12_H(1:2:10) =  0.42 + 0.03*rand(5,1);   % odd atoms: H of OH
S12_H(2:2:10) =  0.09 + 0.05*rand(5,1);   % even atoms: H on C
rand(5,1);                           % 5 draws not found in the tables
S12_C(2:2:10) = -0.09 - 0.05*rand(5,1);   % even atoms: C bonded to H
rand(12,1);                          % 12 draws not found in the tables

% Table S15: OH and H terminated, type-1 FNPG (atoms 1-12)
S15_O = -0.68 - 0.12*rand(6,1);
S15_C = zeros(12,1);  S15_H = zeros(12,1);
S15_C(1:2:12) =  0.24 + 0.07*rand(6,1);
S15_H(1:2:12) =  0.42 + 0.03*rand(6,1);
S15_C(2:2:12) = -0.09 - 0.05*rand(6,1);
S15_H(2:2:12) =  0.09 + 0.05*rand(6,1);

% Table S18: OH and H terminated, type-2 FNPG (atoms 1-18)
S18_O = -0.68 - 0.12*rand(9,1);
S18_C = zeros(18,1);  S18_H = zeros(18,1);
S18_C(1:2:18) =  0.24 + 0.07*rand(9,1);
S18_H(1:2:18) =  0.42 + 0.03*rand(9,1);
S18_H(2:2:18) =  0.09 + 0.05*rand(9,1);
rand(18,1);                          % 18 draws not found in the tables
S18_C(2:2:18) = -0.09 - 0.05*rand(9,1);
rand(36,1);                          % 36 draws not found in the tables

% Table S21: OH and H terminated, type-3 FNPG (atoms 1-24)
S21_O = -0.68 - 0.12*rand(12,1);
S21_C = zeros(24,1);  S21_H = zeros(24,1);
S21_C(1:2:24) =  0.24 + 0.07*rand(12,1);
S21_H(1:2:24) =  0.42 + 0.04*rand(12,1);  % H of OH: 0.04 here, 0.03 in S12-S18
rand(12,1);                          % 12 draws not found in the tables
S21_C(2:2:24) = -0.09 - 0.06*rand(12,1);  % 0.06 here, 0.05 in S12-S18
S21_H(2:2:24) =  0.09 + 0.05*rand(12,1);
rand(15,1);                          % 15 draws not found in the tables

% Table S11: ET and H terminated, type-0 FNPG (atoms 1-15)
S11_O = -0.39 - 0.09*rand(5,1);      % ether O
rand(15,1);                          % 15 draws not found in the tables
S11_H = 0.08 + 0.06*rand(5,1);       % H on C
S11_C = 0.18 + 0.08*rand(15,1);      % whole C column; atoms 3, 6, 9 are replaced next
S11_C(3:3:15) = -0.09 - 0.05*rand(5,1);   % C bonded to H

% Table S14: ET and H terminated, type-1 FNPG (atoms 1-18)
S14_C = 0.18 + 0.08*rand(18,1);
S14_O = -0.39 - 0.09*rand(6,1);
S14_H = 0.08 + 0.06*rand(6,1);
S14_C(3:3:18) = -0.09 - 0.05*rand(6,1);

% Table S17: ET and H terminated, type-2 FNPG (atoms 1-27)
S17_C = 0.18 + 0.08*rand(27,1);
S17_O = -0.39 - 0.09*rand(9,1);
S17_H = 0.08 + 0.06*rand(9,1);
S17_C(3:3:27) = -0.09 - 0.05*rand(9,1);

% Table S20: ET and H terminated, type-3 FNPG (atoms 1-36)
S20_C = 0.18 + 0.08*rand(36,1);
S20_O = -0.39 - 0.09*rand(12,1);
S20_H = 0.08 + 0.06*rand(12,1);
S20_C(3:3:36) = -0.09 - 0.05*rand(12,1);

% Table S10: H terminated, type-0 FNPG (atoms 1-10)
S10_C = -0.09 - 0.06*rand(10,1);
S10_H =  0.08 + 0.07*rand(10,1);
rand(24,1);                          % 24 draws not found in the tables

% Table S13: H terminated, type-1 FNPG (atoms 1-12)
S13_H =  0.08 + 0.07*rand(12,1);
S13_C = -0.09 - 0.06*rand(12,1);

% Table S16: H terminated, type-2 FNPG (atoms 1-18)
S16_C = -0.09 - 0.06*rand(18,1);
S16_H =  0.08 + 0.07*rand(18,1);

% Table S19: H terminated, type-3 FNPG (atoms 1-24)
S19_H =  0.08 + 0.07*rand(24,1);
S19_C = -0.09 - 0.06*rand(24,1);
```

- **Ranges.** Every charge is one uniform draw mapped onto a fixed interval that depends only on
  the kind of atom: H-terminated tables, C in [−0.15, −0.09] and H in [0.08, 0.15]; OH tables,
  O in [−0.80, −0.68], C bonded to OH in [0.24, 0.31], OH hydrogen in [0.42, 0.45] (0.46 in
  Table S21), C bonded to H in [−0.14, −0.09] ([−0.15, −0.09] in Table S21), H on C in
  [0.09, 0.14]; ether tables, O in [−0.48, −0.39], C bonded to O in [0.18, 0.26], C bonded to H
  in [−0.14, −0.09], H in [0.08, 0.14].
- **Stream positions.** One stream, drawn in order: the OH tables first (S12, S15, S18, S21), then
  the ether tables (S11, S14, S17, S20), then the H-terminated tables (S10, S13, S16, S19). The
  448 printed values use 448 of draws 231–852 (0-based positions 230–851, as in `compare.csv`);
  the table under "Published vs generated values" lists every block.
- **Ether tables.** The C column is drawn whole, one draw per row, and every third row (the
  carbon bonded to hydrogen) is then replaced by a later draw. So the draws of rows 3, 6, 9, ...
  of the first C draw are not printed anywhere.
- **No derived columns.** No printed value is computed from another.
- The paper does not say that any charge was generated at random (see "The tables").
- To run and check it, see "How to reproduce".

## Published vs generated values

Table S16 (page 57), the table the automated screen flagged, in full. "Generated" is the output
of the program above rounded to 3 decimals; `compare.csv` has the unrounded values and the
difference for all 448 cells. All 36 pairs here are identical.

<table>
  <thead>
    <tr><th rowspan="2">Atom number</th><th colspan="2">C</th><th colspan="2">H</th></tr>
    <tr><th>published</th><th>generated</th><th>published</th><th>generated</th></tr>
  </thead>
  <tbody>
    <tr><td align="center">1</td><td align="right">−0.11</td><td align="right">−0.110</td><td align="right">0.123</td><td align="right">0.123</td></tr>
    <tr><td align="center">2</td><td align="right">−0.108</td><td align="right">−0.108</td><td align="right">0.132</td><td align="right">0.132</td></tr>
    <tr><td align="center">3</td><td align="right">−0.135</td><td align="right">−0.135</td><td align="right">0.087</td><td align="right">0.087</td></tr>
    <tr><td align="center">4</td><td align="right">−0.091</td><td align="right">−0.091</td><td align="right">0.089</td><td align="right">0.089</td></tr>
    <tr><td align="center">5</td><td align="right">−0.093</td><td align="right">−0.093</td><td align="right">0.118</td><td align="right">0.118</td></tr>
    <tr><td align="center">6</td><td align="right">−0.13</td><td align="right">−0.130</td><td align="right">0.114</td><td align="right">0.114</td></tr>
    <tr><td align="center">7</td><td align="right">−0.126</td><td align="right">−0.126</td><td align="right">0.142</td><td align="right">0.142</td></tr>
    <tr><td align="center">8</td><td align="right">−0.122</td><td align="right">−0.122</td><td align="right">0.136</td><td align="right">0.136</td></tr>
    <tr><td align="center">9</td><td align="right">−0.134</td><td align="right">−0.134</td><td align="right">0.131</td><td align="right">0.131</td></tr>
    <tr><td align="center">10</td><td align="right">−0.132</td><td align="right">−0.132</td><td align="right">0.084</td><td align="right">0.084</td></tr>
    <tr><td align="center">11</td><td align="right">−0.137</td><td align="right">−0.137</td><td align="right">0.085</td><td align="right">0.085</td></tr>
    <tr><td align="center">12</td><td align="right">−0.107</td><td align="right">−0.107</td><td align="right">0.086</td><td align="right">0.086</td></tr>
    <tr><td align="center">13</td><td align="right">−0.132</td><td align="right">−0.132</td><td align="right">0.136</td><td align="right">0.136</td></tr>
    <tr><td align="center">14</td><td align="right">−0.123</td><td align="right">−0.123</td><td align="right">0.146</td><td align="right">0.146</td></tr>
    <tr><td align="center">15</td><td align="right">−0.114</td><td align="right">−0.114</td><td align="right">0.128</td><td align="right">0.128</td></tr>
    <tr><td align="center">16</td><td align="right">−0.094</td><td align="right">−0.094</td><td align="right">0.089</td><td align="right">0.089</td></tr>
    <tr><td align="center">17</td><td align="right">−0.137</td><td align="right">−0.137</td><td align="right">0.131</td><td align="right">0.131</td></tr>
    <tr><td align="center">18</td><td align="right">−0.11</td><td align="right">−0.110</td><td align="right">0.088</td><td align="right">0.088</td></tr>
  </tbody>
</table>

Every block of the program, in stream order; `compare.csv` has every cell.


| table | figure | column (atoms) | recipe | draws (0-based) | cells |
|---|---|---|---|---|---|
| S12 | S31 | O (1-5) | −0.68 − 0.12 × u | 230-234 | 5 |
| S12 | S31 | C (odd) | +0.24 + 0.07 × u | 240-244 | 5 |
| S12 | S31 | H (odd) | +0.42 + 0.03 × u | 245-249 | 5 |
| S12 | S31 | H (even) | +0.09 + 0.05 × u | 250-254 | 5 |
| S12 | S31 | C (even) | −0.09 − 0.05 × u | 260-264 | 5 |
| S15 | S34 | O (1-6) | −0.68 − 0.12 × u | 277-282 | 6 |
| S15 | S34 | C (odd) | +0.24 + 0.07 × u | 283-288 | 6 |
| S15 | S34 | H (odd) | +0.42 + 0.03 × u | 289-294 | 6 |
| S15 | S34 | C (even) | −0.09 − 0.05 × u | 295-300 | 6 |
| S15 | S34 | H (even) | +0.09 + 0.05 × u | 301-306 | 6 |
| S18 | S37 | O (1-9) | −0.68 − 0.12 × u | 307-315 | 9 |
| S18 | S37 | C (odd) | +0.24 + 0.07 × u | 316-324 | 9 |
| S18 | S37 | H (odd) | +0.42 + 0.03 × u | 325-333 | 9 |
| S18 | S37 | H (even) | +0.09 + 0.05 × u | 334-342 | 9 |
| S18 | S37 | C (even) | −0.09 − 0.05 × u | 361-369 | 9 |
| S21 | S40 | O (1-12) | −0.68 − 0.12 × u | 406-417 | 12 |
| S21 | S40 | C (odd) | +0.24 + 0.07 × u | 418-429 | 12 |
| S21 | S40 | H (odd) | +0.42 + 0.04 × u | 430-441 | 12 |
| S21 | S40 | C (even) | −0.09 − 0.06 × u | 454-465 | 12 |
| S21 | S40 | H (even) | +0.09 + 0.05 × u | 466-477 | 12 |
| S11 | S30 | O (1-5) | −0.39 − 0.09 × u | 493-497 | 5 |
| S11 | S30 | H (1-5) | +0.08 + 0.06 × u | 513-517 | 5 |
| S11 | S30 | C (1, 2, 4, 5, ...) | +0.18 + 0.08 × u | 518-531 | 10 |
| S11 | S30 | C (3, 6, 9, ...) | −0.09 − 0.05 × u | 533-537 | 5 |
| S14 | S33 | C (1, 2, 4, 5, ...) | +0.18 + 0.08 × u | 538-554 | 12 |
| S14 | S33 | O (1-6) | −0.39 − 0.09 × u | 556-561 | 6 |
| S14 | S33 | H (1-6) | +0.08 + 0.06 × u | 562-567 | 6 |
| S14 | S33 | C (3, 6, 9, ...) | −0.09 − 0.05 × u | 568-573 | 6 |
| S17 | S36 | C (1, 2, 4, 5, ...) | +0.18 + 0.08 × u | 574-599 | 18 |
| S17 | S36 | O (1-9) | −0.39 − 0.09 × u | 601-609 | 9 |
| S17 | S36 | H (1-9) | +0.08 + 0.06 × u | 610-618 | 9 |
| S17 | S36 | C (3, 6, 9, ...) | −0.09 − 0.05 × u | 619-627 | 9 |
| S20 | S39 | C (1, 2, 4, 5, ...) | +0.18 + 0.08 × u | 628-662 | 24 |
| S20 | S39 | O (1-12) | −0.39 − 0.09 × u | 664-675 | 12 |
| S20 | S39 | H (1-12) | +0.08 + 0.06 × u | 676-687 | 12 |
| S20 | S39 | C (3, 6, 9, ...) | −0.09 − 0.05 × u | 688-699 | 12 |
| S10 | S29 | C (1-10) | −0.09 − 0.06 × u | 700-709 | 10 |
| S10 | S29 | H (1-10) | +0.08 + 0.07 × u | 710-719 | 10 |
| S13 | S32 | H (1-12) | +0.08 + 0.07 × u | 744-755 | 12 |
| S13 | S32 | C (1-12) | −0.09 − 0.06 × u | 756-767 | 12 |
| S16 | S35 | C (1-18) | −0.09 − 0.06 × u | 768-785 | 18 |
| S16 | S35 | H (1-18) | +0.08 + 0.07 × u | 786-803 | 18 |
| S19 | S38 | H (1-24) | +0.08 + 0.07 × u | 804-827 | 24 |
| S19 | S38 | C (1-24) | −0.09 − 0.06 × u | 828-851 | 24 |
| **total** | | | | 230-851 | **448** |

## Supporting observations

From `python checks.py`:

1. Tables S10–S21 print 448 partial charges on 224 labelled atoms.
2. Each kind of atom has its values in one narrow interval, the same across the four pore
   sizes. For example, the 64 carbon charges of the H-terminated tables run from −0.148 to
   −0.091 and their 64 hydrogen charges from 0.081 to 0.150; the 32 OH-hydrogen charges run
   from 0.420 to 0.458; the 64 ether-bonded carbon charges run from 0.181 to 0.259.
3. In the H-terminated tables, the C and H charges of the same atom number vary independently:
   the correlation is r = −0.51 (Table S10, n = 10), −0.12 (S13, n = 12), −0.22 (S16, n = 18) and
   −0.02 (S19, n = 24). The net charge of a C–H pair ranges from −0.056 to +0.053 e. In Table
   S16, row 3 is C −0.135 / H 0.087 and row 7 is C −0.126 / H 0.142.
4. The listed charges of a table add up to between −0.553 e (Table S18) and +0.359 e (Table
   S20); Table S16 sums to −0.090 e. The rest of each unit cell is "available upon request".
5. 406 values are printed with 3 decimals, 36 with 2 and 6 with 1. All 448 equal the generated
   value rounded to 3 decimals, with trailing zeros dropped (−0.110 printed as −0.11).

## Not explained

- **Draws 1–230** (0-based positions 0–229) come before the first printed value. We did not find
  what they were used for.
- **174 draws inside the used range are not printed.** 32 are the rows of the ether tables' first
  C draw that are replaced afterwards (5 + 6 + 9 + 12 in Tables S11, S14, S17, S20; see "Ether
  tables"). The other 142 are runs of 5, 5, 12, 18, 36, 12, 15, 15 and 24 draws at 0-based positions 235–239,
  255–259, 265–276, 343–360, 370–405, 442–453, 478–492, 498–512 and 720–743; the program above
  skips them with `rand(n,1);`. Some are as long as a column of a neighbouring table (for
  example a column that was drawn again); we did not find what they were used for.
- **Order of blocks.** The order of the blocks differs between tables (Table S11: O, H, C;
  Tables S14, S17, S20: C, O, H). The program follows the stream.
- **Table S21** uses slightly wider intervals for two columns (OH hydrogen `0.42 + 0.04*rand`,
  carbon bonded to H `-0.09 - 0.06*rand`) than Tables S12, S15 and S18 (`0.03` and `0.05`).
- The automated screen flagged no other table of the Supporting Information; this repository
  does not cover Tables S1–S9, S22 and S23.

## Open checks

- Whether the published fluxes, hydrogen-bond statistics, free energies and surface tensions
  (Figures 4–6, Tables S3–S9) were computed with these charges cannot be checked from the paper;
  the full topologies are "available upon request".
- The first author's doctoral thesis (EPFL) and the second author's thesis (Indian Institute of
  Science) may contain the same charge tables. We have not looked for them.
- The Methods says the charges are "in good agreement with the OPLSAA charges". We did not
  compare the tables with OPLS-AA values.

## Status

- Found with `rngdetect` version 0.6.1 (PMC Open Access supplementary-file screen, 2026-12-22).
- Reviewer verdict: *pending*.
- The authors and the journal have not been contacted.
- This repository documents a reproducible numerical match and does not establish how or why the
  values entered the paper.

## About this reproduction

> This repository documents one paper. A short script reproduces values that the paper
> presents as data or results exactly from a standard random-number generator with a
> well-known seed. The scripts are self-contained (NumPy, and MATLAB/GNU Octave or R where the
> authors probably used that language), so you do not need to trust any detection tool: run
> them and compare the output with the published values.
>
> The match was replayed independently and reviewed against the paper's text. The scripts and
> this write-up were prepared with AI assistance (Claude Opus 5.5); `replay.py` fails unless every
> cell it reports as reproduced equals the published value, and any published cell that does
> not reproduce is listed under "Not explained".
>
> **Reading it.** A reproduced column shows that the published numbers equal a generator's
> output. It does not show how they got there. There can be innocent explanations, such as a
> placeholder table left in by mistake, a disclosed simulation we missed, or undisclosed
> anonymisation. The sections above state what the paper says about the values and what is
> still unexplained.

<!-- rngdetect-kit:start -->
## Generator details

Every block the `rngdetect` screen matched in this paper, with the call that regenerates it.
`rngdetect_replay_kit/` replays each block in a fresh session and checks it cell by cell against the
published values (`published_values.csv` gives each value's sheet and cell). The kit is
written automatically from the screen's fits and covers only those blocks; the sections above
cover the rest of the reproduction.

| block | where | Python (NumPy) | MATLAB / R | stream positions | values reproduced |
|---|---|---|---|---|---|
| F1B1 | nn2c07193_si_001.pdf [page 57], Table S16, column C | `np.random.seed(5489)`, then `-0.09 + -0.06 * np.random.random_sample(786)` | `rng('default')`, then `-0.09 + -0.06 * rand(786, 1)` | 768–785 | 18 of 18 |
| F1B2 | nn2c07193_si_001.pdf [page 57], Table S16, column H | `np.random.seed(5489)`, then `0.08 + 0.07 * np.random.random_sample(804)` | `rng('default')`, then `0.08 + 0.07 * rand(804, 1)` | 786–803 | 18 of 18 |

- **Stream positions** are 0-based draws after seeding. A block starting at position *k* takes
  the values that follow the first *k* draws; the code draws through the block's last position
  and keeps the block's slice (see `replay.py`).
- **Consecutive blocks.** Blocks under one seed whose positions follow on from each other are
  consistent with one run of the generator drawing them in order.
- **MATLAB.** `rng(seed); rand` gives the same stream as NumPy's `RandomState(seed).random_sample`;
  `rng('default')` is seed 5489. `replay.m` runs in MATLAB and in GNU Octave (Octave loads the
  MT19937 state file).
<!-- rngdetect-kit:end -->

## Files

| file | contents |
|---|---|
| `README.md` | this write-up |
| `note_s16_partial_charges.csv` | transcription of Tables S10–S21 (table, figure, SI page, `Atom number`, `C`, `O`, `H`; `-` as printed) |
| `replay.py` | the program in NumPy; compares all 448 cells, writes `compare.csv`, exits non-zero on any mismatch |
| `replay.m` | the same program in MATLAB / GNU Octave, with the comparison |
| `mt19937_seed5489_state.txt` | MATLAB's default generator state, for Octave |
| `checks.py` | generator-free checks: ranges, C–H pair correlations, table sums, printed decimals |
| `compare.csv` | written by `replay.py`: every cell, its stream position and recipe, published, generated, diff |
| `requirements.txt` | `numpy` |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit: `published_values.csv` (each matched value with its sheet and cell), `replay.py`, `replay.m` (MATLAB/Octave), and the `compare.csv` they write |

## Run

```
pip install -r requirements.txt
python replay.py
python checks.py
octave --no-gui --quiet replay.m
cd rngdetect_replay_kit && python replay.py && octave --no-gui --quiet replay.m
```

**Funding stated** (Acknowledgments). "W.L. and K.V.A. acknowledge their host institute, EPFL, for the generous support. They are grateful to Swiss National Science Foundation (SNSF) AP Energy grant (PYAPP2 173645) for providing financial support for the project."
