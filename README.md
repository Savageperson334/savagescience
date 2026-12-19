# SavageScience

Three research projects share this repository. Each project has its own inputs, methods and limitations.

| Project | Research question | Status |
|---|---|---|
| [Chicxulub](chicxulub/README.md) | What happened across Earth during and after the impact? | Primary project |
| [Bight of Bonny](bight-of-bonny/README.md) | What can synchronized seismic recordings tell us about the Gulf of Guinea’s 26-second signal? | Exploratory analysis |
| [Atomic research](secondary/atomic-research/README.md) | Which physical relationships can simplify predictions across the periodic table? | Paused |

## Chicxulub

What happened across the planet, where, and when? The aim is a defensible physical reconstruction of the Late Cretaceous Earth, the collision, the first minutes and days, the environmental consequences, and the geological evidence that survives today. This is an exploratory, AI-assisted research notebook, not a completed event simulation or a claim of discovery.

### Start here

| | |
|---|---|
| [Chicxulub project overview](chicxulub/README.md) | Project navigation and reference links |
| [Current priorities](chicxulub/ROADMAP.md) | Single active execution queue |
| [Integrated physical reference](chicxulub/reference/README.md) | Source data, borehole properties, ancient geography and scenario inputs |
| [Earth reference model](chicxulub/reference/earth/README.md) | Ocean inventories, air and water columns, Earth interior and fluid benchmarks |
| [Evidence convergence](chicxulub/EVIDENCE-CONVERGENCE.md) | Cross-domain comparisons, conflicting estimates and open tests |
| [Numerical experiments](chicxulub/experiments/README.md) | Reproducible reduced models and their limits |
| [Modern crater model](chicxulub/modern-model/README.md) | Geometry, density, gravity, borehole and seismic constraints |

Research spans ancient Earth, collision, the first day, environmental aftermath and surviving evidence. Start with source-linked reference data and separate physical fields; only couple compatible scenarios with conserved budgets and validated interfaces.

### Reproduce the Chicxulub checks

```sh
git clone https://github.com/Savageperson334/savagescience.git
cd savagescience
python -m pip install -r chicxulub/requirements.txt
python chicxulub/check.py
```

Node.js must also be installed. The runner checks the bundled calculations against numerical assertions or committed results, using local inputs; passing these checks is not independent validation of the actual impact. The same checks run automatically on every pull request and every push to `main`. Some separate reference and acquisition scripts have additional dependencies or data requirements.

## Bight of Bonny

The [seismic study](bight-of-bonny/README.md) compares simultaneous station recordings from April 2013 and August 2023. It includes a [phase comparison](bight-of-bonny/results/Station-comparison.png), a catalogue timing experiment and a [plan for testing source locations](bight-of-bonny/RESEARCH.md). The scripts run separately from the Chicxulub checks.

## Atomic research

[Atomic physics, predictive chemistry and equation reduction](secondary/atomic-research/README.md) is preserved as a separate, paused research program, including its datasets, derivations, scripts and [element atlas](secondary/atomic-research/atlas/index.html). Its old paths and results are preserved in the [pre-reorganization snapshot](https://github.com/Savageperson334/savagescience/tree/5d1eb0d2dfaf41b11d2b13eb6d47089bfb3ecf11). The atomic work is not an active Chicxulub dependency.

**Research policy:** distinguish observations, published model outputs, derived calculations and conjectures; retain uncertainty, provenance, scenario definition and licensing. No repository-wide license has been specified; third-party datasets and software keep their original terms.
