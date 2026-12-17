"""Compare two one-parent estimates of the binding gain for one extra proton.
Run: python3 analysis/shell-vs-contraction.py   (standard library only)

  contraction:  S + S^2/(4B)   needs the parent's S and total binding B
  shell count:  S + A          needs the parent's S; A comes from electron count
A = sum over hydrogenic shells of occupancy/(2 n^2), hartree: the leading
large-Z coefficient of the nonrelativistic energy, E = -A Z^2 + ... Neither is
fitted. Not a bound. See references/shell-gain-comparison.md.
"""
import csv
from pathlib import Path
from statistics import median

HARTREE_EV = 27.211386245981
DATA = Path(__file__).resolve().parents[1] / 'data' / 'atomic-scattering-energy.csv'


def shell_coefficient(electrons):
    total, n = 0., 1
    while electrons > 0:
        held = min(electrons, 2*n*n)
        total += held/(2*n*n)
        electrons -= held
        n += 1
    return total


def load():
    rows = []
    with DATA.open() as f:
        for r in csv.DictReader(f):
            if not r['gain_Ha']:
                continue
            s, gain = float(r['S_fit']), float(r['gain_Ha'])
            rows.append(dict(
                pair=f"{r['symbol']} -> {r['target']}", gain=gain,
                resolved=bool(r['uncertainty_scale_pct']) and float(r['uncertainty_scale_pct']) < 1,
                frozen=s, contraction=float(r['scaled_Ha']), shell=s+shell_coefficient(int(r['Z'])),
                counts=float(r['count_only_Ha'])))
    return rows


def main():
    rows = load()
    assert len(rows) == 91 and sum(r['resolved'] for r in rows) == 26
    assert shell_coefficient(2) == 1 and shell_coefficient(10) == 2   # closed shells add 1 each
    for label, subset in (('26 better-resolved', [r for r in rows if r['resolved']]), ('all 91', rows)):
        print(label)
        for m in ('frozen', 'contraction', 'shell', 'counts'):
            pct = [100*abs(r[m]/r['gain']-1) for r in subset]
            ev = [HARTREE_EV*abs(r[m]-r['gain']) for r in subset]
            print(f'  {m:12} median {median(pct):6.3f} %  {median(ev):7.2f} eV   worst {max(pct):6.3f} %')
        wins = sum(abs(r['shell']-r['gain']) < abs(r['contraction']-r['gain']) for r in subset)
        print(f'  shell count is closer than contraction in {wins} of {len(subset)}')


if __name__ == '__main__':
    main()
