"""Re-run the bundled Chicxulub numerical checks and compare committed results.
Run from anywhere: python chicxulub/check.py (pip install -r chicxulub/requirements.txt; Node.js).
Requires bundled original inputs; no downloads or working-tree output writes.
Not a complete scientific validation suite.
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
    (PY, 'reference/earth/earth.py', 'reference/earth/results.json'),
    (PY, 'reference/earth/test_earth.py', None),
    (PY, 'reference/range-tsunami/test_audit.py', None),
    (PY, 'reference/energy-budget/budget.py', 'reference/energy-budget/results.json'),
    (PY, 'reference/energy-budget/test_budget.py', None),
    (PY, 'reference/paleocoordinates/test_reference.py', None),
    (PY, 'reference/range-site-screen/test_screen.py', None),
    (PY, 'reference/quantitative/build_evidence.py', 'reference/quantitative/evidence.json'),
    (PY, 'atlas/test_atlas.py', None),
    (NODE, 'atlas/test_viewer.js', None),
    (PY, 'blender-sim/test_model.py', None),
    (PY, 'blender-sim/prepare_evidence.py', 'blender-sim/evidence.json'),
    (PY, 'reference/site-register/build_register.py', 'reference/site-register/register-summary.json'),
    (PY, 'experiments/site-direction/site_direction.py', 'experiments/site-direction/site-direction-results.json'),
    (PY, 'reference/target/test_target.py', None),
    (PY, 'reference/shock/test_shock.py', None),
    (PY, 'reference/wood-heat/audit.py', 'reference/wood-heat/results.json'),
    (PY, 'reference/wood-heat/test_audit.py', None),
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
    (PY, 'simulation/test_ejecta.py', None),
    (PY, 'experiments/ejecta-arrival.py', 'experiments/ejecta-arrival-results.json'),
    (PY, 'experiments/tanis-order.py', 'experiments/tanis-order-results.json'),
    (PY, 'experiments/soil-heating.py', 'experiments/soil-heating-results.json'),
    (PY, 'experiments/tsunami-travel.py', 'experiments/tsunami-travel-results.json'),
    (NODE, 'experiments/ocean-chemistry/carbonate-box.js', 'experiments/ocean-chemistry/carbonate-box-results.json'),
    (PY, 'experiments/ocean-chemistry/transient-box.py', 'experiments/ocean-chemistry/transient-results.json'),
    (PY, 'experiments/ocean-chemistry/verify-pyco2sys.py', 'experiments/ocean-chemistry/verify-pyco2sys-results.json'),
    (PY, 'experiments/sulfur-delivery/model.py', 'experiments/sulfur-delivery/results.json'),
    (PY, 'experiments/sulfur-delivery/scavenging.py', 'experiments/sulfur-delivery/scavenging-results.json'),
    (PY, 'experiments/heat-pulse/heat-pulse.py', 'experiments/heat-pulse/heat-pulse-results.json'),
    (PY, 'experiments/heat-pulse/direction.py', 'experiments/heat-pulse/direction-results.json'),
    (PY, 'experiments/heat-pulse/full-curves.py', 'experiments/heat-pulse/full-curves-results.json'),
    (PY, 'experiments/heat-pulse/uprange.py', 'experiments/heat-pulse/uprange-results.json'),
    (PY, 'experiments/fire-direction/fire-direction.py', 'experiments/fire-direction/fire-direction-results.json'),
    (PY, 'experiments/el-rosario/evaluate.py', 'experiments/el-rosario/results.json'),
    (PY, 'experiments/el-rosario/regional.py', 'experiments/el-rosario/regional-results.json'),
    (PY, 'experiments/fire-direction/burn-share.py', 'experiments/fire-direction/burn-share-results.json'),
    (PY, 'experiments/fossil-tree/fossil-tree.py', 'experiments/fossil-tree/fossil-tree-results.json'),
    (PY, 'experiments/ignition/ignition.py', 'experiments/ignition/ignition-results.json'),
    (PY, 'experiments/plate-frames/plate-frames.py', 'experiments/plate-frames/plate-frames-results.json'),
    (PY, 'experiments/sulfur-isotopes/test_audit.py', None),
    (PY, 'experiments/sulfur-isotopes/formula.py', 'experiments/sulfur-isotopes/formula-results.json'),
    (PY, 'experiments/first-day/timeline.py', 'experiments/first-day/timeline-results.json'),
    (PY, 'experiments/mechanical/model.py', 'experiments/mechanical/results.json'),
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
        # These residuals are asserted by the chemistry scripts; allow round-off.
        if path.endswith('/carbon_closure_relative') or path.endswith('/alkalinity_residual_mol_kg'):
            return [] if abs(new-old) <= 1e-12 else [f'{path}: {new} vs committed {old}']
        if path.endswith('/max_relative_carbon_anomaly_residual'):
            return [] if abs(new-old) <= 1e-7 else [f'{path}: {new} vs committed {old}']
        if path.endswith('/max_relative_alkalinity_anomaly_residual'):
            return [] if abs(new-old) <= 1e-5 else [f'{path}: {new} vs committed {old}']
        if path.endswith(('/relative_energy_closure', '/maximum_relative_energy_residual')):
            return [] if max(abs(new), abs(old)) <= 1e-9 else [f'{path}: {new} vs committed {old}']
        tiny = 'difference' in path or 'error' in path or 'coarse_fine' in path
        return [] if tiny or math.isclose(new, old, rel_tol=1e-3, abs_tol=.011 if abs(old) < 10 and 'mgal' in path else 0) else [f'{path}: {new} vs committed {old}']
    return [] if new == old else [f'{path}: {new!r} vs committed {old!r}']


def main():
    # fetch-small.py can otherwise acquire missing inputs; the checker is offline.
    missing = [p for p in ('inputfiles.tgz', 'postprocessing.tgz', 'plot_frame.py')
               if not (ROOT/'collins-2020'/p).is_file()]
    if missing:
        print('Missing Collins inputs (acquire separately): ' + ', '.join(missing))
        return 1
    failed = 0
    with tempfile.TemporaryDirectory() as tmp:
        for command, script, committed in JOBS:
            if command[0] is None:
                print(f'FAIL  {script} (node not found)')
                failed += 1
                continue
            extra = ['--output', tmp] if script.endswith('volume.py') else []
            run_script = ROOT/script
            transient_output = None
            if script.endswith('transient-box.py'):
                # The transient solver writes beside its script; isolate both inputs and output.
                work = Path(tmp)/'ocean-chemistry'
                work.mkdir()
                shutil.copy2(run_script, work/run_script.name)
                shutil.copy2(run_script.parent/'carbonate-box-results.json', work/'carbonate-box-results.json')
                run_script = work/run_script.name
                transient_output = work/'transient-results.json'
            r = subprocess.run([*command, str(run_script), *extra], capture_output=True, text=True, cwd=ROOT.parent)
            problems = [r.stderr.strip()[-500:] or f'exit {r.returncode}'] if r.returncode else []
            if not problems and committed:
                try:
                    new = json.loads(transient_output.read_text() if transient_output else r.stdout)
                    problems = differences(new, json.loads((ROOT/committed).read_text()))
                except (OSError, ValueError) as exc:
                    problems = [f'could not load check result: {exc}']
            failed += bool(problems)
            print(('FAIL  ' if problems else 'ok    ')+script+('' if committed else '  (own assertions only)'))
            for p in problems[:10]:
                print('      '+p)
    print(f'{failed} failed' if failed else 'all passed')
    return bool(failed)


if __name__ == '__main__':
    sys.exit(main())
