# Does the frozen charge equation reach periods 5 and 6?

Yes, with a charge-dependent error. Across 50 previously withheld electron counts, the mean absolute error is 1.45 eV at charge +1 and 2.09 eV at +2. At +2 the model underestimates 44 of the 50 energies. The exercise tests transfer of a compact approximation. It does not establish priority for its mathematical form.

## What was frozen

The earlier [charge fit](combined-binding.md) used 34 light sequences with 1–34 electrons. For each sequence of N electrons, the input for this test is its neutral ionization energy I₀. At charge q the predicted energy needed to remove the next electron is

$$I_{\mathrm{pred}}(N,q)=\left[\sqrt{I_0(N)}+q\left(0.6211476684+\frac{3.0387679343}{p(N)}\right)\right]^2.$$

Energies are in eV. The period p belongs to the neutral atom with N electrons. The ion has nuclear charge Z=N+q. Thus the 46-electron series starts at Pd, then tests Ag⁺ and Cd²⁺. A +2 target is the ion's next removal energy (the element's third ionization energy). It is predicted directly, without seeing the +1 measurement.

The test contains all 18 period-5 neutral anchors (Rb–Xe) and all 32 period-6 anchors (Cs–Rn), including the lanthanides. Their 100 targets extend through Ra²⁺. The fit, controls and neutral anchors never use a target ion's measured +1 or +2 energy. Publication-era calibration of external models may overlap older spectroscopic data for some targets. This is a forward test across periods for the project model, not a blind experimental discovery.

## Errors on identical targets

Each cell gives mean absolute error in eV. Every sequence carries equal weight within a given charge. The two simple controls are calculated exclusively from the original 34 light sequences. The inverse-period control fits k/p through the origin (k=4.37482). The carry-forward control uses the mean observed period-4 square-root slope (1.40006) for all heavier sequences.

| Method | Period 5 +1 | Period 5 +2 | Period 6 +1 | Period 6 +2 | All +1 | All +2 |
|---|---:|---:|---:|---:|---:|---:|
| Frozen equation | 1.40 | 2.47 | 1.48 | 1.88 | 1.45 | 2.09 |
| Inverse period only | 3.89 | 9.29 | 3.43 | 8.79 | 3.60 | 8.97 |
| Carry forward period-4 slope | 0.97 | 2.73 | 1.80 | 4.00 | 1.50 | 3.54 |
| Published Thomas–Fermi scaling | 7.19 | 20.04 | 13.11 | 30.97 | 10.98 | 27.03 |

The full-coverage published comparison is Carcassés and González, Eqs. 2–3, applied with their printed constants and converted from hartrees. It takes only N and Z. Our method gets an extra measured input per sequence, I₀. The Thomas–Fermi model targets broad cation scaling and its leading expression vanishes at neutrality. Its score illustrates the practical value of including shell-sensitive information but cannot isolate the benefit of our particular formula. [Paper and equations](https://arxiv.org/pdf/0906.4065)

## A published comparison given the same neutral anchor

Gil and Gonzalez provide coefficients for 16 of the 18 period-5 sequences in Appendix E (omitting N=37 and 49). Their regularized perturbative model uses atomic structure calculations, an electron affinity and a covalent radius. Here it is evaluated directly from Eq. 1. We also supplied its predictions with the same observed neutral starting energy as ours by replacing its predicted neutral square root with the measured one. This second variant is our adjustment. Its charge increment is still entirely the published model's. The whole-period comparator above covers period 6, beyond the scope of this paper. [Equation 1 and Appendix E](https://arxiv.org/pdf/1405.6831)

| Model, same 16 sequences | +1 MAE, eV | +2 MAE, eV |
|---|---:|---:|
| Frozen equation | 1.465 | 2.653 |
| Gil–Gonzalez as published | 1.485 | 3.124 |
| Gil–Gonzalez with measured neutral anchor | 1.062 | 2.689 |
| Carry forward period-4 slope | 1.035 | 2.778 |

The anchored published model wins at +1. At +2 the two anchored estimates are separated by 0.036 eV in average absolute error. Data selection and reference-value uncertainty can matter at that scale. The case for the frozen model is the small number of inputs for the accuracy achieved.

## Where the shape breaks

Across the two periods the mean signed errors (predicted minus reference) were −0.82 eV at +1 and −1.94 eV at +2. The largest +1 discrepancy was for Po⁺, predicted at 14.64 eV against a bracketed NIST value of 19.3 eV. The largest +2 discrepancy was for Cd²⁺, predicted at 28.57 eV against 37.468 ± 0.006 eV. Pd, Ag⁺ and Cd²⁺ all have the same listed [Kr]4d¹⁰ ground configuration. The discrepancy persists even with ground-configuration occupancy held fixed. The next-largest +2 misses were the Rh-like Ag²⁺ (7.88 eV low) and Pt-like Hg²⁺ (6.94 eV low). This identifies a region for investigation without altering the frozen test.

The primary analysis uses all NIST central values with numeric entries. Source prefixes, suffixes, uncertainties and reference IDs are preserved. When both the target and the neutral anchor must be unqualified, the frozen model gives 1.39 eV at +1 (20 targets) and 2.11 eV at +2 (15 targets). This subset is uneven across the table. The averages are unweighted prediction errors, not experimental uncertainties.

## Reproduce

Run `python3 analysis/heavy-period-test.py` from the atomic-research directory for the summary, or add `--csv` for every prediction, reference value and qualifier. The script verifies that the frozen constants reproduce the original light-sequence fit and that all 100 target energies are present.

- [Analysis script](../analysis/heavy-period-test.py)
- [NIST heavy-sequence energies, including neutral anchors](../data/ionization-heavy-sequences.csv)
- [Original light-sequence training data](../data/ionization-H-Kr.csv)
- [Published period-5 coefficients](../data/gil-gonzalez-period-5.csv)
- [NIST ASD ionization energy query for Rb through Ra, spectra I–III](https://physics.nist.gov/cgi-bin/ASD/ie.pl?spectra=Rb-Ra%20I-III&units=1&format=2&order=0&at_num_out=on&ion_charge_out=on&sp_name_out=on&shells_out=on&e_out=0&unc_out=on&biblio=on). The extract retains the rows with 37–86 electrons from this query.
