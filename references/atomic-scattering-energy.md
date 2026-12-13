# Predicting a neighboring ion from the starting atom

Hold electron count fixed and increase nuclear charge from $Z$ to $Z+1$. An example is neutral neon and Na⁺, each with ten electrons. The target is the difference in their **total electronic binding energies**, the energy required to strip all electrons from one species minus the corresponding energy for the other. This compares two atoms; it assumes no physical nuclear reaction. The earlier [atomic map](periodic-atomic-energy-map.md) used density information from both endpoints. Here only the starting atom supplies inputs to the prediction.

## A scattering amplitude supplies a density moment

Let $S=\langle\sum_i1/r_i\rangle$. In atomic units $-\partial E/\partial Z=S$ for a nonrelativistic, fixed-electron-number Coulomb atom. For the spherically averaged electron-density scattering amplitude $f$, the sinc-transform area gives the same moment. With the authors' convention $g=2\sin\theta_B/\lambda$ in Å⁻¹, $Q=2\pi g$ and $a_0$ in Å,

$$S\ [a_0^{-1}]=4a_0\int_0^\infty f(g)\,dg.$$

This is the area under an **amplitude** as a function of momentum transfer. An energy scan of anomalous scattering factors or an uncorrected integral of detector intensity gives a different quantity.

For every neutral atom from H through U, we integrated the published Dirac–Padé fit analytically. As a check on the fit and its high-momentum extrapolation, we separately integrated the authors' unfitted radial density, $4\pi a_0\int r n(r)dr$, and integrated the tabulated form factors up to two finite cutoffs. The median fit-to-radial difference was 0.0143%, maximum 0.196% (Fr). These two routes use the same underlying Dirac–Fock calculation. The independent comparison is with NIST SRD 141's electron–nucleus energies: the median absolute difference relative to $-V_{en}/Z$ was 4.28% using nonrelativistic LDA and 0.216% using relativistic LDA. For U the three inverse-distance values are 786.76 (form-factor fit), 661.70 (LDA) and 785.43 (RLDA), in inverse bohr. The agreement depends materially on which physics is shared. [Lobato et al.](https://arxiv.org/abs/2608.14934) · [NIST SRD 141](https://doi.org/10.18434/T4ZP4F)

## From a local slope to a one-atom prediction

Let the parent total binding be $B=-E>0$, in hartree. In the nonrelativistic Coulomb ground state the virial theorem gives $T=B$ and $V=-2B$. Uniformly squeeze all electron coordinates by a factor $1/t$ in the parent wavefunction. The kinetic energy scales as $t^2$ and both Coulomb terms as $t$. With one more proton and the same electrons, the trial energy is

$$E_{\rm trial}(t)=Bt^2-(2B+S)t.$$

It reaches its minimum at $t=1+S/(2B)$. Relative to the parent, the gain in positive binding is

$$D_{\rm scale}=S+\frac{S^2}{4B}.$$

For a charge increment $d$, replace $S$ in this expression by $dS$, provided the optimal scale is positive. With an exact parent ground state, a point nucleus of infinite mass, and the nonrelativistic Coulomb Hamiltonian this is a **lower bound on the gain** by the variational principle. The hydrogenic one-electron sequence saturates it. The formula also explains the correction: keeping the cloud fixed gives $S$, and allowing one common size change recovers part of the electronic relaxation. Individual shells still have independent ways to relax. Substituting relativistic scattering fits and compiled physical bindings makes it an estimate. The numerical comparisons below do not inherit the strict inequality.

## Test against evaluated binding energies

We took the parent's $B$ from the NIST Atomic Spectra Database and its $S$ from the independent scattering fit. The target ion's binding enters only when scoring. The frozen prediction uses just $S$. A second comparator is Krug and von Lilienfeld's published charge-count formula, $(1+2\gamma\sqrt{N-1})(Z+1/2)$ for this one-proton step, with their $\gamma=0.3766$ unchanged. The methods have different information costs. All results below are absolute percentage errors in the **gain**, not in the ion's entire binding. [NIST ASD definitions](https://physics.nist.gov/PhysRefData/ASD/Html/iehelp.html) · [Count-based comparator](https://doi.org/10.1063/5.0225865)

| Parent selection | Steps | Frozen cloud, median | One common contraction, median | Counts alone, published model, median |
|---|---:|---:|---:|---:|
| Sum of published endpoint uncertainties below 0.1% of gain (H–P) | 15 | 7.40% | 0.429% | 4.34% |
| Same test with a 1% cutoff (H–Fe) | 26 | 4.56% | 0.385% | 4.93% |
| All available parent–target steps (H–Pa) | 91 | 1.56% | 0.278% | 4.22% |

The contraction reduced the absolute error in all 26 better-resolved cases and 80 of all 91. The largest error among those 26 was 0.709% (N → O⁺). The uncertainty filter uses the sum of published uncertainties as a conservative scale for a difference; covariances are unknown. The full-table central values mix different precision levels. For example, the Au step has an endpoint uncertainty scale of 13.8% of the gain, so its small point discrepancy says little about prediction accuracy. NIST's bracketed binding energies combine evaluated experimental or semiempirical and possibly theoretical ionization energies; parenthesized sums are entirely theoretical. This is a test against a separate evaluated compilation, with a theoretical scattering input. We did not fit any coefficient to the target energies.

| Pair | Frozen (eV) | One common contraction (eV) | NIST gain (eV) |
|---|---:|---:|---:|
| C → N⁺ | 399.72 | 438.50 | 441.42 |
| Ne → Na⁺ | 848.33 | 899.56 | 903.13 |
| Fe → Co⁺ | 3187.38 | 3260.75 | 3273 |

## How far can an experiment carry the integral?

| Neutral atom | Portion of the radial-reference moment captured by the form-factor grid to 12 Å⁻¹ | To 36 Å⁻¹ |
|---|---:|---:|
| He | 99.96% | 100.00% (rounded) |
| Ne | 97.42% | 99.87% |
| Ar | 91.78% | 99.40% |
| Fe | 86.52% | 98.47% |
| Au | 70.06% | 86.23% |
| U | 65.78% | 82.41% |

The values in this table are calculated **coverage fractions**, with $g$ in the convention above. A large high-angle correction limits any experimental application to the heavier atoms. A published Advanced Photon Source gas-target experiment compares He and Ne at four photon energies from 11 to 22 keV and a 90° scattering angle. The continuous interval between those endpoints contains only 10.68% of the He moment and 15.23% of the Ne moment in the reference calculation. The experiment samples four points in that interval and reports scattering ratios with elastic and inelastic channels. Those measurements cannot determine the whole integral independently. Young et al. also determined corrections to standard form-factor scattering in these gases. A stronger empirical target is the **light-atom integrated elastic amplitude**, using low-angle normalization, energy-dependent corrections, and a quantified high-angle remainder. [APS experiment and geometry](https://www.aps.anl.gov/files/download/APS-Science/1999/youngl1.pdf) · [Young et al., experimental and theoretical analysis](https://doi.org/10.1103/PhysRevA.63.052718)

## How much rearrangement does one scale capture?

Use the frozen-cloud shortfall as the denominator. For each parent, divide the predicted contraction correction by the difference between the NIST binding gain and the frozen prediction. The median of these per-step fractions is 92.57% for H–Fe (26 steps) and 93.11% for H–P (15 steps). These are descriptive scores against mixed-source estimates. The reference shortfall includes discrepancies between the input models as well as actual electronic relaxation.

The same energy-derived scale predicts a different observable. If every electron distance shrinks by the factor $1/t$, the form factor obeys $f_{\rm ion}(s)=f_{\rm parent}(s/t)$. For Ne → Na⁺ the energy calculation gives $t=1.120786$. Using Waasmaier–Kirfel's neutral Ne form factor as the parent curve and their separately tabulated Na⁺ form factor as the target, the following are in electrons. Here $s=\sin\theta_B/\lambda=g/2$ in Å⁻¹. The scale was held fixed.

| $s$ | Frozen Ne | Scaled Ne | Na⁺ reference | Relative error of scaled Ne |
|---:|---:|---:|---:|---:|
| 0.10 | 9.3522 | 9.4779 | 9.5463 | −0.72% |
| 0.25 | 6.9266 | 7.3996 | 7.6460 | −3.22% |
| 0.50 | 3.5342 | 4.0718 | 4.2904 | −5.09% |
| 1.00 | 1.6084 | 1.7716 | 1.7852 | −0.76% |
| 2.00 | 0.9291 | 1.0511 | 1.0318 | +1.87% |
| 3.00 | 0.4822 | 0.6014 | 0.5911 | +1.74% |

These calculated scattering references permit a test of shape across momentum transfer. The reversal in the sign of the residual shows why a good energy alone gives limited evidence for uniform contraction of the density. A follow-up could test whether a second independently determined scale improves the signed residual across multiple ions. [Waasmaier and Kirfel](https://journals.iucr.org/paper?buy=yes&cnor=sh0059) · [Coefficient rows Ne and Na1+ in DABAX](https://github.com/oasys-kit/DabaxFiles/blob/main/f0_WaasKirf.dat)

## Reproduction

[Script](../analysis/atomic-scattering-energy.py) · [92 neutral moments and 91 energy comparisons](../data/atomic-scattering-energy.csv). The CSV retains both parent and target binding energies, NIST qualifiers and uncertainties. There is no U → Np⁺ step in the selected set. HDF5 arrays and energies are used without refitting. Run with Python, NumPy, SciPy and h5py:

```sh
python analysis/atomic-scattering-energy.py coefficients.h5 reference_dirac_fock.h5 bindings.csv data/atomic-energy-map.csv dftdata.tar.gz result.csv
```

Inputs are the public [coefficient archive](https://raw.githubusercontent.com/NeuralSoftX/adaptive_dirac_pade_scattering_factor_2026/baaa4e60659ddd33e09a07846e32d575a34679e7/adaptive_dirac_pade_scattering_factor_2026/data/coefficients.h5), [reference grid and density archive](https://raw.githubusercontent.com/NeuralSoftX/adaptive_dirac_pade_scattering_factor_2026/baaa4e60659ddd33e09a07846e32d575a34679e7/adaptive_dirac_pade_scattering_factor_2026/data/reference/reference_dirac_fock.h5), [NIST ASD CSV request](https://physics.nist.gov/cgi-bin/ASD/ie.pl?spectra=H-U+I-II&units=1&format=2&order=0&at_num_out=on&ion_charge_out=on&e_out=1&unc_out=on), the [project atomic map](../data/atomic-energy-map.csv), and the [NIST SRD 141 archive](https://www.nist.gov/document/dftdata-targz). The analyzed ASD export has SHA-256 c42cda96fc0f8502c1154df0994e053b4b58102a093d79c2bf7332976a249887. Percentage discrepancies with the SRD 141 moments take SRD 141 as the denominator; fit-to-radial discrepancies use the radial result.
