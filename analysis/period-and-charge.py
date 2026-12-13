"""Reproduce the comparisons in references/period-and-charge.md (Python 3)."""
import csv
import math
import re
from collections import defaultdict
from pathlib import Path
from statistics import mean, median

DATA = Path(__file__).resolve().parents[1] / 'data'


def read(name):
    with (DATA / name).open(encoding='utf-8', newline='') as stream:
        return list(csv.DictReader(stream))


atoms = read('element-baseline.csv')
groups = [1, 2, 13, 14, 15, 16, 17, 18]
profiles = {}
for period in range(2, 7):
    members = {int(a['group_iupac_display']): float(a['nist_first_ionization_energy_eV_value'])
               for a in atoms if int(a['period']) == period and a['group_iupac_display']}
    profiles[period] = [members[g] for g in groups]

# The two preceding rows give a local secant as a function of 1 / period.
shape = [(v-profiles[2][0]) / (profiles[2][-1]-profiles[2][0]) for v in profiles[2]]
print('Target period | previous group | reciprocal group | reciprocal anchors with fixed shape (MAE, all 8)')
for p in range(4, 7):
    recent, older = profiles[p-1], profiles[p-2]
    step = (1/p - 1/(p-1)) / (1/(p-1) - 1/(p-2))
    forecast = [b + step*(b-a) for a, b in zip(older, recent)]
    anchored = [forecast[0] + (forecast[-1]-forecast[0])*u for u in shape]
    print(p, *[round(mean(abs(x-y) for x, y in zip(guess, profiles[p])), 3)
               for guess in (recent, forecast, anchored)])
print('Period | group 13 minus 2 | group 16 minus 15 | group 15 minus 14 (eV)')
for p, v in profiles.items():
    print(p, *[round(d, 3) for d in (v[2]-v[1], v[5]-v[4], v[4]-v[3])])

# Construct nominal configurations by retaining all previously filled states.
slots = []
for p in range(1, 8):
    order = ('s', 'sp', 'sp', 'sdp', 'sdp', 'sfdp', 'sfdp')[p-1]
    for l in order:
        n = p - max(0, 'spdf'.index(l)-1)
        slots.extend([f'{n}{l}'] * (4*'spdf'.index(l)+2))
observed, nominal, classes = {}, defaultdict(int), defaultdict(list)
for atom, slot in zip(atoms, slots):
    nominal[slot] += 1
    shell = atom['nist_ground_state_shells']
    if not shell:
        continue
    core = re.match(r'\[(\w+)\]', shell)
    actual = observed[core[1]].copy() if core else {}
    tail = shell[core.end():] if core else shell
    for token in re.split(r'(?=\d[spdf])', tail):
        if token:
            match = re.fullmatch(r'(\d[spdf])(?:\^(\d+))?', token)
            actual[match[1]] = int(match[2] or 1)
    assert sum(actual.values()) == int(atom['Z'])
    observed[atom['symbol']] = actual
    excess, deficit = [], []
    for key in sorted(nominal.keys() | actual.keys()):
        diff = actual.get(key, 0) - nominal.get(key, 0)
        (excess if diff > 0 else deficit).extend([key[-1]] * abs(diff))
    if deficit:
        classes[''.join(deficit)+' -> '+''.join(excess)].append(atom['symbol'])
print('Transfers from nominal to NIST occupancy', dict(classes))

ions = {(int(r['Z']), int(r['initial_charge'])): float(r['energy_eV'])
        for r in read('ionization-H-Kr.csv')}
print('Predict neutral from two ions with the same electron count')
for transform in ('linear', 'square root'):
    errors = []
    for n in range(1, 35):
        actual, single, double = [ions[n+q, q] for q in range(3)]
        estimate = 2*single-double
        if transform == 'square root':
            root = 2*math.sqrt(single)-math.sqrt(double)
            assert root > 0
            estimate = root**2
        errors.append((estimate-actual, n))
    print(transform, 'MAE', mean(abs(e) for e,n in errors), 'median absolute error',
          median(abs(e) for e,n in errors), 'largest', max(errors, key=lambda pair: abs(pair[0])))
