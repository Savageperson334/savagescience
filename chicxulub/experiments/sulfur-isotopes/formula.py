"""GEX13: how much could the printed sulfur formula change the 67 Gt estimate?
Run: python chicxulub/experiments/sulfur-isotopes/formula.py    (numpy)

Rodiouchkina et al. (2025), equations 4-6:  I_printed = (C-B) (D-Db) / Di
Two-source mixing (background plus impact): I = C (D-Db) / (Di-Db)
With f = I/C, their ratio is exactly I_printed / I = f (Di-Db) / Di.
Ratios for real layers come from sensitivity.csv, made by audit.py. C, B and I are
sulfur concentrations; D, Db and Di are delta-34S of the layer, background and impact.
"""
import csv
import json
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
DI = 18.5                              # per mil, target anhydrite in the 2025 paper
PUBLISHED_GT, HYDROCODE_GT = 67., (325., 130.)   # 2025 estimate; Artemieva et al. 2017 with its uncertainty


def main():
    rng = np.random.default_rng(1)
    I, B = rng.uniform(.005, 1, (2, 20000)); Db = rng.uniform(-20, 15, 20000)
    C = I+B; D = (B*Db+I*DI)/C; f = I/C
    printed, binary = (C-B)*(D-Db)/DI, C*(D-Db)/(DI-Db)
    assert np.allclose(binary, I) and np.allclose(printed, I*f*(DI-Db)/DI)
    with open(HERE/'sensitivity.csv') as fh:
        rows = [r for r in csv.DictReader(fh) if float(r['impact_delta_permille']) == DI]
    g = lambda r, k: float(r[k+'_uniform_equivalent_Gt'])
    groups = {}
    for r in rows:
        groups.setdefault((r['background'], r['site'], r['window']), []).append(g(r, 'binary_isotope')/g(r, 'printed_equations'))
    ratios = {' | '.join(k): round(float(np.mean(v)), 2) for k, v in groups.items()}
    assert all(max(v)-min(v) < .02 for v in groups.values())     # density cancels almost completely
    lo, hi = min(ratios.values()), max(ratios.values())
    low_hydrocode = HYDROCODE_GT[0]-HYDROCODE_GT[1]
    print(json.dumps(dict(
        corrected_over_printed=ratios, range=[lo, hi],
        published_Gt=PUBLISHED_GT, if_the_same_factor_held_everywhere_Gt=[round(PUBLISHED_GT*lo), round(PUBLISHED_GT*hi)],
        hydrocode_Gt=list(HYDROCODE_GT), still_below_the_hydrocode_range=bool(PUBLISHED_GT*hi < low_hydrocode),
        impact_share_at_which_the_formula_is_exact_for_background_minus_10_per_mil=round(DI/(DI+10), 2)), indent=1))


if __name__ == '__main__':
    main()
