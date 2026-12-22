% replay.m - regenerate the partial atomic charges of Note S16 (Tables S10-S21) of
% Lee et al., ACS Nano 2022, and compare every printed cell with note_s16_partial_charges.csv.
% MATLAB: rng('default'). GNU Octave: loads MATLAB's default Mersenne Twister state
% (seed 5489) from mt19937_seed5489_state.txt.
if exist('OCTAVE_VERSION', 'builtin')
  rand('state', load('mt19937_seed5489_state.txt'));
else
  rng('default');
end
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

% --- compare with the transcription ------------------------------------------------
fid = fopen('note_s16_partial_charges.csv', 'r');
fgetl(fid);                                   % header: table,figure,si_page,Atom number,C,O,H
names = {'C', 'O', 'H'};
n = 0; ok = 0;
while true
  line = fgetl(fid);
  if ~ischar(line), break; end
  f = strsplit(line, ',', 'CollapseDelimiters', false);
  tab = strrep(f{1}, 'Table ', '');           % e.g. S12
  atom = str2double(f{4});
  for k = 1:3
    txt = f{4 + k};
    if isempty(txt) || strcmp(txt, '-'), continue; end
    v = eval([tab '_' names{k}]);
    g = round(1000 * v(atom)) / 1000;
    n = n + 1;
    if abs(g - str2double(txt)) < 1e-9
      ok = ok + 1;
    else
      fprintf('MISMATCH %s %s atom %d: published %s, generated %.6f\n', tab, names{k}, atom, txt, v(atom));
    end
  end
end
fclose(fid);
fprintf('%d of %d printed partial charges in Tables S10-S21 reproduced in MATLAB/Octave.\n', ok, n);
if ok ~= n, exit(1); end
