# Chicxulub — active roadmap

Updated 2026-12-17. One living execution queue. Goal: reconstruct physically plausible, source-linked conditions at a paleolocation and time from impact through recovery, and compare predicted consequences to surviving geology. Do not treat a reduced experiment as the actual event.

## Current state

- **Reference:** [native data and scenarios](reference/README.md) are indexed; common age, coordinate, units and source compatibility remain unresolved.
- **First day:** the [Tanis/antipode timeline](experiments/first-day/README.md) contains 19 timing rows. Heat now has a [conditional value at Tanis](experiments/heat-pulse/DIRECTION.md), and [fire evidence](experiments/fire-direction/BURN-SHARE.md) is being tested against impact direction. Most other strengths are unknown; launch assumptions and the ground-motion source need checking.
- **Aftermath:** [ocean chemistry](experiments/ocean-chemistry/TRANSIENT.md) has equilibrium and transient models and a PyCO2SYS comparison. Deposition, buffering, climate and proxy age remain unresolved.
- **Crater:** the [modern model](modern-model/README.md) and original borehole data constrain a reduced structure; real regional seismic/gravity volumes remain missing.

## Next work

1. **Unify the reference.** Define scenario IDs, age/frame, site coordinates, variable definitions, units, provenance, uncertainty and missing values. Build a queryable layer from [physical references](physical-reference.csv), [scenarios](reference/scenario-register.csv) and [coupling interfaces](coupling-interfaces.csv); do not merge incompatible published collision budgets.
2. **Expand the first-day timeline from timing to intensity.** Prioritize published thermal flux, ground displacement/velocity, tsunami heights and air overpressure at Tanis and the antipode. Check Meschede and Tanis sources in the original papers; quantify launch-angle sensitivity. Deliver scenario-linked traces or bounded estimates, with unknowns explicit. [First-day tasks](experiments/first-day/README.md).
3. **Connect atmosphere and ocean aftermath.** Acquire aerosol forcing and isotope data under verified terms. Couple deposition, temperature, gas exchange and buffering; preserve elemental, carbon and alkalinity budgets. Compare to proxy age windows, not an arbitrary instantaneous pH. [Acquisition backlog](breadth-acquisition.csv).
4. **Constrain collision and evolution in parallel.** Acquire regional gravity/seismic inputs, refine observation operators, separate original target from impact damage and burial history, and compare held-out geological constraints. [Two-stage model](two-stage-reconstruction.md).
5. **Verify and record.** Run `python chicxulub/check.py`, retain original inputs and test independent limits, conservation, convergence and shared-source dependencies. Log failed tests as well as successful ones in [evidence convergence](EVIDENCE-CONVERGENCE.md).

Priorities 1–3 are immediate; 4 continues with evidence availability. Retain the [40-facet inventory](facet-inventory.csv) across ancient Earth, impact, first day, aftermath and surviving evidence. Do not acquire huge archives without a specific need; no integrated simulation claim until compatible models actually run.

[Technical anchors and interfaces](reference/physical-anchors.md) · [Detailed historical plans](archive/planning/README.md)
