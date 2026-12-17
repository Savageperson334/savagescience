# SavageScience | Chicxulub

**Active research project: reconstruct the Chicxulub impact and its aftermath.**

What happened across the planet, where, and when? The aim is a defensible physical reconstruction of the Late Cretaceous Earth, the collision, the first minutes and days, the environmental consequences, and the geological evidence that survives today. This is an exploratory, AI-assisted research notebook, not a completed event simulation or a claim of discovery.

## Start here

| | |
|---|---|
| [Chicxulub project overview](chicxulub/README.md) | Scope, physical anchors and coupling architecture |
| [Current priorities](chicxulub/ROADMAP.md) | What we are working on next, with deliverables and validation gates |
| [Integrated physical reference](chicxulub/reference/README.md) | Source data, borehole properties, ancient geography and scenario inputs |
| [Earth reference model](chicxulub/reference/earth/README.md) | Ocean inventories, air and water columns, Earth interior and fluid benchmarks |\n| [Evidence convergence](chicxulub/EVIDENCE-CONVERGENCE.md) | Cross-domain comparisons, conflicting estimates and open tests |
| [Numerical experiments](chicxulub/experiments/README.md) | Reproducible reduced models and their limits |
| [Modern crater model](chicxulub/modern-model/README.md) | Geometry, density, gravity, borehole and seismic constraints |

## Research program

- **Ancient Earth:** paleogeography, ocean depth, land surfaces, atmospheric and oceanic initial conditions.
- **Collision:** impactor, target lithology, energy, momentum, crater collapse, ejecta and volatile source budgets.
- **First day:** seismic waves, airblast, tsunami, ejecta and radiative exposure; distinguish these mechanisms and their arrival times.
- **Aftermath:** atmospheric dust, sulfur and soot, climate, ocean chemistry and biological response.
- **Surviving evidence:** crater structure, stratigraphy, isotope records, event deposits and 66 million years of geological evolution.

We are building the inputs and numerical interfaces before attempting a global coupled simulation. Use scenario-specific source assumptions, explicit coordinates and times, conserved mass/energy budgets and independent observational comparisons wherever possible.

## Reproduce the bundled checks

```sh
git clone https://github.com/Savageperson334/savagescience.git
cd savagescience
python -m pip install numpy scipy h5py matplotlib
python chicxulub/check.py
```

Node.js must also be installed. The runner checks 18 bundled jobs against numerical assertions or committed results, using local inputs; passing these checks is not independent validation of the actual impact. Some separate reference and acquisition scripts have additional dependencies or data requirements.

## Secondary research

[Atomic physics, predictive chemistry and equation reduction](secondary/atomic-research/README.md) is preserved as a separate, paused research program, including its datasets, derivations, scripts and [element atlas](secondary/atomic-research/atlas/index.html). Its old paths and results are preserved in the [pre-reorganization snapshot](https://github.com/Savageperson334/savagescience/tree/5d1eb0d2dfaf41b11d2b13eb6d47089bfb3ecf11). The atomic work is not an active Chicxulub dependency.

**Research policy:** distinguish observations, published model outputs, derived calculations and conjectures; retain uncertainty, provenance, scenario definition and licensing. No repository-wide license has been specified; third-party datasets and software keep their original terms.
