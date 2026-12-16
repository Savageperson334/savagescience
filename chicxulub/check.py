"""Re-run every Chicxulub calculation and compare with the committed results.
Run from anywhere: python chicxulub/check.py   (numpy, scipy, h5py; node for the .js files)
Covers scripts whose inputs are in the repo; fetches nothing, changes no files.
"""
import json
import math
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent
PY, NODE = [sys.executable, '-B'], [shutil.which('node')]
JOBS = [  # command, script, committed results (None: rely on the script's own assertions)
    (PY, 'collision-baseline.py', None),
    (PY, 'collins-2020/fetch-small.py', None),
    (PY, 'modern-model/model.py', None),
    (PY, 'modern-model/audit-mad.py', None),
    (PY, 'modern-model/mad-by-unit.py', 'modern-model/mad-by-unit-results.json'),
    (PY, 'modern-model/volume.py', None),
    (PY, 'modern-model/gravity-components.py', None),
    (PY, 'modern-model/gravity-attribution.py', 'modern-model/gravity-attribution-results.json'),
    (NODE, 'modern-model/regional-crust.js', 'modern-model/regional-crust-results.json'),
    (NODE, 'experiments/general-tests.js', 'experiments/general-results.json'),
    (PY, 'experiments/ejecta-arrival.py', 'experiments/ejecta-arrival-results.json'),
    (PY, 'experiments/tanis-order.py', 'experiments/tanis-order-results.json'),
    (PY, 'experiments/soil-heating.py', 'experiments/soil-heating-results.json'),
    (PY, 'experiments/tsunami-travel.py', 'experiments/tsunami-travel-results.json'),
]


def differences(new, old, path=''):
    if path.startswith('/checks'):       # round-off sized numbers, asserted by the script
        return []
    if isinstance(new, dict) and isinstance(old, dict):
        if set(new) != set(old):
            return [f'{path}: keys differ {sorted(set(new) ^ set(old))}']
        return [d for k in new for d in differences(new[k], old[k], f'{path}/{k}')]
    if isinstance(new, list) and isinstance(old, list):
        if len(new) != len(old):
            return [f'{path}: lengths {len(new)} and {len(old)}']
        return [d for i, (a, b) in enumerate(zip(new, old)) for d in differences(a, b, f'{path}/{i}')]
    number = lambda x: isinstance(x, (int, float)) and not isinstance(x, bool)
    if number(new) and number(old):
        tiny = 'difference' in path or 'error' in path or 'coarse_fine' in path
        return [] if tiny or math.isclose(new, old, rel_tol=1e-3, abs_tol=.011 if abs(old) < 10 and 'mgal' in path else 0) else [f'{path}: {new} vs committed {old}']
    return [] if new == old else [f'{path}: {new!r} vs committed {old!r}']


def main():
    failed = 0
    with tempfile.TemporaryDirectory() as tmp:
        for command, script, committed in JOBS:
            if command[0] is None:
                print(f'SKIP  {script} (node not found)')
                continue
            extra = ['--output', tmp] if script.endswith('volume.py') else []
            r = subprocess.run([*command, str(ROOT/script), *extra], capture_output=True, text=True, cwd=ROOT.parent)
            problems = [r.stderr.strip()[-500:] or f'exit {r.returncode}'] if r.returncode else []
            if not problems and committed:
                problems = differences(json.loads(r.stdout), json.loads((ROOT/committed).read_text()))
            failed += bool(problems)
            print(('FAIL  ' if problems else 'ok    ')+script+('' if committed else '  (own assertions only)'))
            for p in problems[:10]:
                print('      '+p)
    print(f'{failed} failed' if failed else 'all passed')
    return bool(failed)


if __name__ == '__main__':
    sys.exit(main())
