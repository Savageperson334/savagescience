"""Transfer Dunham coefficients using a measured rotational ratio. Values in cm^-1."""
import csv
from math import sqrt
from pathlib import Path

path = Path(__file__).resolve().parents[1] / 'data' / 'isotope-rovibration.csv'
pairs = [('H2', 'HD'), ('H2', 'D2'), ('OH', 'DO'), ('HCl', 'DCl')]
powers = {'w_e': 1, 'w_ex_e': 2, 'alpha_e': 3, 'w_ey_e': 3}
with path.open() as source:
    states = {row['species']: row for row in csv.DictReader(source)}
for parent, child in pairs:
    src, dst = states[parent], states[child]
    scale = sqrt(float(dst['B_e']) / float(src['B_e']))
    for key, power in powers.items():
        if src[key] and dst[key]:
            predicted = float(src[key]) * scale**power
            observed = float(dst[key])
            print(f'{parent:>3} -> {child:<3} {key:>7}: predicted {predicted:10.5f} '
                  f'reference {observed:10.5f} error {100*(predicted/observed-1):+8.4f}%')
