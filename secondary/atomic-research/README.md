# Atomic and physical reduction — secondary research

**Status: secondary / paused as of 2026-12-17.** The active project is [Chicxulub](../../chicxulub/). The research record below is preserved for later work; its roadmap is not the current SavageScience priority.

**An exploratory research project in equation integration, physical reduction, and predictive chemistry.**

The central objective is to build a sufficiently broad, interconnected representation of physics and chemistry that redundant equations, dependent quantities, and unnecessary degrees of freedom become apparent. Can a smaller set of physical inputs and mathematical relationships reconstruct a larger range of observations without sacrificing the accuracy needed for the question?

The periodic table is an initial testing ground, not the final subject of the project. The atlas is a research aid, not the primary deliverable. This is not a proposed replacement for quantum mechanics or a claim of unification of the fundamental forces.

## Research direction

- Develop an anatomical map of physical equations: identify their inputs, independent variables, shared terms, dimensions, assumptions, derivatives, and domains of validity.
- Connect equations across nuclear structure, electronic structure, spectroscopy, molecular bonding, response, and thermodynamics. Include fundamental interactions where they materially constrain the system.
- Separate necessary microscopic information from emergent detail that can be integrated out, averaged, or safely omitted for a particular observable. Do not discard effects solely because they are inconvenient.
- Search for exact substitutions, identities, symmetry reductions, scale invariances, bounds, and physically motivated approximations before relying on empirical fits.
- Test whether the same reduced representation predicts multiple kinds of observables. A compact formula is valuable only when its input cost, error, and domain are understood.

A useful result is not necessarily a new fundamental law. A demonstrably cheaper prediction, a new cross-observable relationship, or a clear boundary on an existing approximation can also be a contribution.

## Physical architecture

The current atomic starting point is the fixed-nucleus, nonrelativistic Coulomb Hamiltonian, in atomic units:

$$
H(Z,N)=-\frac12\sum_i\nabla_i^2-Z\sum_i\frac1{r_i}+\sum_{i<j}\frac1{r_{ij}}.
$$

The independent species coordinates are nuclear charge $Z$, electron count $N$, and isotope identity (including mass number $A$). Ionic charge is derived: $q=Z-N$. Additional inputs depend on the question: nuclear geometry, electronic state, external fields, temperature, pressure, and environment.

The organizing idea is to reuse energy surfaces and response functions instead of treating every tabulated property as an unrelated fact.

| Physical operation | Quantities connected |
| --- | --- |
| Change nuclear charge at fixed electron count | Total binding, inverse-distance density moment, scattering amplitude |
| Change electron count at fixed nuclear charge | Ionization energies, electron affinity, charge gap |
| Probe density or electromagnetic response | Elastic form factors, polarizability, optical transitions, dispersion |
| Change nuclear geometry | Forces, bond lengths, stiffness, vibrational frequencies |
| Change isotope | Mass, recoil, isotope shifts, rovibrational spectra |
| Change temperature or volume | Free energy, entropy, pressure, compressibility, phase stability |

Static ground-state energy alone does not specify all frequency-dependent, excited-state, or magnetic observables without additional state or response information. Relativity, nuclear size, spin, and correlation must be retained when significant. The strong and weak interactions determine nuclear structure and decay; electromagnetism dominates ordinary chemical structure. Gravity primarily matters here through the macroscopic environment. These are scale-dependent distinctions, not a unification of interactions.

Start with the [equation anatomy](references/equation-anatomy.md), [equation register](data/equation-register.csv), [fundamental forces and response](references/fundamental-forces-and-response.md), and [integrated property families](references/integrating-property-families.md).

## Leading result: atomic scattering and binding energy

For a fixed-electron-number Coulomb atom define the positive total binding energy $B=-E$ and the inverse-distance moment

$$
S=\left\langle\sum_i r_i^{-1}\right\rangle=-\left.\frac{\partial E}{\partial Z}\right|_N.
$$

The same moment is obtainable from the integral of the spherically averaged elastic electron-density scattering **amplitude** $f(Q)$:

$$
S=\frac{2}{\pi}\int_0^\infty f(Q)\,dQ.
$$

Here $Q$ is the angular scattering wave number in inverse bohr; other scattering conventions require the appropriate conversion. Raw scattering intensity is not the amplitude.

Consider increasing nuclear charge by $d$ at fixed $N$ and uniformly scaling the parent electron cloud. Minimizing the trial energy over the scale gives

$$
t=1+\frac{dS}{2B},\qquad
\Delta B_{\mathrm{scale}}=dS+\frac{d^2 S^2}{4B}.
$$

The expression is a variational lower bound on the binding gain for the exact nonrelativistic point-nucleus Coulomb parent ground state, provided the optimum scale is positive. It is exact for a hydrogenic one-electron sequence. Using compiled physical bindings and relativistic scattering fits instead makes it an approximation, not a guaranteed numerical bound.

For the one-proton step ($d=1$), the repository reports:

| Benchmark | Frozen cloud | Uniform contraction | Published counts-only comparator |
| --- | ---: | ---: | ---: |
| 26 better-resolved H–Fe parent–ion pairs | 4.56% | **0.385%** | 4.93% |
| All 91 available parent–ion pairs | 1.56% | **0.278%** | 4.22% |

> **Better baseline:** adding a shell count from the electron number, $S+A$, gives **0.119%** and **0.135%** on the same two sets, without needing $B$. Contraction remains useful as a lower bound. See the [comparison](references/shell-gain-comparison.md).

Values are median absolute percentage errors in the **binding gain**, not the full binding energy. The 26-pair subset has a summed endpoint uncertainty scale below 1% of the gain. The contraction recovers a median 92.57% of the frozen-model shortfall in that subset and uses no coefficients fitted to target energies. The counts-only comparator has different information requirements.

| Isoelectronic comparison | Prediction (eV) | Evaluated reference (eV) |
| --- | ---: | ---: |
| C → N⁺ | 438.50 | 441.42 |
| Ne → Na⁺ | 899.56 | 903.13 |
| Fe → Co⁺ | 3260.75 | 3273 |

This compares separate species; no physical nuclear reaction is implied.

The same energy-derived contraction predicts a scattering curve for Na⁺ from Ne without a further fitted scale. The curve retains systematic residuals, including a change in residual sign across momentum transfer. Good total-energy predictions therefore do not establish uniform density contraction as an exact description.

**Status:** A promising cross-observable reduction. The numerical inputs include theoretical scattering calculations and evaluated binding energies, not a wholly independent experimental measurement of the full scattering integral. Relativistic effects, reference uncertainties, high-momentum extrapolation, and prior art in charge perturbation/quantum alchemy remain important. Novelty has not been established.

[Full derivation, numerical results, limitations and reproduction instructions](references/atomic-scattering-energy.md) · [Atomic energy map](references/periodic-atomic-energy-map.md) · [Data](data/atomic-scattering-energy.csv) · [Script](analysis/atomic-scattering-energy.py)

## Other investigations

| Investigation | Result / lesson | Status |
| --- | --- | --- |
| [Periodic atomic energy map](references/periodic-atomic-energy-map.md) | A two-endpoint density-moment estimate gives 0.00508% median relative error for binding gains in the common NIST LDA reference. Both endpoints are inputs. | Consistency and reduction benchmark, not a one-parent prediction |
| [Charge and period](references/combined-binding.md), [heavy-period transfer](references/heavy-period-transfer.md) | Replaces separate charge slopes with two fitted coefficients plus neutral anchors. On 50 withheld period-5/6 sequences, MAE is 1.45 eV at +1 and 2.09 eV at +2. | Empirical compression; errors can be large on chemical scales |
| [Main-group electron attachment](references/main-group-electron-attachment.md) | Configuration and nearest polarizability classify 39 of 40 held-out-period cases. The simple affinity/ionization ratio does not improve all-fold energy prediction. | Small-sample pattern and useful negative result |
| [Dispersion and property families](references/integrating-property-families.md) | Static response and identical-pair dispersion coefficients can be reused to estimate unlike pairs. | Established approximation and integration benchmark |
| [HCl field response](references/hcl-response-test.md), [CO₂ mode reduction](references/co2-mode-reduction.md) | Mixed derivatives connect force and dipole response; symmetry eliminates irrelevant modes in the static linear-response limit. | Established physics tested numerically |
| [Isotope rovibration](analysis/isotope-rovibration.py) | Reduced mass and bond stiffness connect isotopes with spectra. | Established physical benchmark |

The [negative-ion boundary](references/negative-ion-boundary.md) and [model test cases](references/model-test-cases.md) document further limits and tests. A failed reduction is useful information about which degrees of freedom must remain.

## Research roadmap

1. **Extend the scattering/contraction experiment.** Test multiple isoelectronic pairs using separately tabulated density or form-factor curves. Investigate distinct core and outer-electron scales; compare against uniform contraction at equal information cost. A second scale should earn its place by predicting held-out energies and signed scattering residuals, not by merely improving a fitted curve.
2. **Map charge-response curvature.** Where the exact model is twice differentiable, uniform contraction implies $\chi_Z=-\partial_Z^2E\ge S^2/(2B)$. Investigate the proposed dimensionless measure $\eta=2B\chi_Z/S^2$ (hydrogenic value 1). It measures excess curvature over the one-scale bound, not an independently proven measure of correlation. Obtain curvature with controlled finite differences, check crossings, and compare with shell structure. This is a proposed experiment, not a completed result.
3. **Broaden beyond ionization.** Connect electronic response, optical spectra, dispersion, molecular potential surfaces, vibrational and isotope effects. Expand the equation map to nuclear energetics and bulk thermodynamics while tracking which variables become necessary at each scale.
4. **Make reductions explicit.** Record independent inputs, eliminated quantities, assumptions, derivation, input cost, baseline, uncertainty, validation range, failure modes and prior art for each candidate. Develop a residual atlas and a research ledger that distinguishes exact identities, established approximations, tested hypotheses, negative results and open conjectures.
5. **Improve reproducibility.** Pin external inputs and dependencies; distinguish independently sourced measurements from values generated by shared calculations. Add automated tests for analytic limits, unit conventions, data leakage, and benchmark regeneration. Where feasible, test models on new systems or observables without recalibration.

## Repository guide

| Directory | Purpose |
| --- | --- |
| [references/](references/) | Derivations, physical dependencies, benchmarks, interpretation, references and limitations |
| [analysis/](analysis/) | Python scripts for numerical experiments |
| [data/](data/) | Element baseline, equation register, and experimental/computational result tables |
| [atlas/](atlas/) | Interactive periodic and isotope visualization; a supporting research interface |

The [data documentation](data/README.md) explains the baseline of 118 elements and the NIST/CIAAW source definitions. Not all quantities are available for every element. Missing values, evaluated estimates and theoretical references must retain their provenance and qualifiers.

### Reproduction

Clone the repository and enter this project directory. For example:

```sh
git clone https://github.com/Savageperson334/savagescience.git
cd savagescience/secondary/atomic-research
python3 analysis/main-group-electron-attachment.py
```

Some experiments require NumPy, SciPy, h5py, PySCF or separate reference datasets. See each investigation's reproduction section for inputs and commands; there is not yet a unified environment or automated full-suite verification.

The atlas can be opened via [atlas/index.html](atlas/index.html) when served by a local static web server.

## Scientific standards

- Distinguish exact mathematics, established physics, empirical modeling, numerical consistency checks, and independently validated predictions.
- Keep units, state definitions, source provenance, and uncertainty attached to each quantity.
- Compare methods at similar information cost, use held-out data where possible, and report signed residuals as well as aggregate errors.
- Do not interpret a good prediction of a large total energy as proof of accuracy for a small chemical energy difference.
- Check prior literature before claiming novelty. Treat promising relationships as candidates until they withstand independent reproduction and appropriate benchmarks.

**Project status:** exploratory research, as of 2026-12-13. No new fundamental law or confirmed scientific discovery is claimed. No repository-wide license has yet been specified; external data and software retain their respective terms.
