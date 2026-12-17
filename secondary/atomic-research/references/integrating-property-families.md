# Which change are we making to the system?

The [property reference](element-property-relationships.md) and [underpinnings map](underpinnings-and-integration.md) cover a broader subject than the recent [charge tests](heavy-period-transfer.md). The next design should let the reader choose an element, change one physical condition, and see which observables move together. Each relationship needs a system, fixed conditions, independent inputs, and a way to check its accuracy.

## A map of the independent inputs

| Change | Hold fixed | Quantities connected | Simplest relation and its scope |
|---|---|---|---|
| Change neutron count | Element, electronic state | Isotope mass, sample molar mass, vibration | Mean mass is the isotope-fraction-weighted sum. At a fixed force constant, harmonic vibrational frequency scales as inverse square root of the mode mass. |
| Add or remove an electron | Nucleus, isolated ground states | Electron count, successive ionization energies, affinity | Ionization and affinity are adjacent differences of the same sequence of ground-state energies. |
| Excite or polarize the electrons | Species, electron count, initial state | Spectral lines, oscillator strengths, polarizability | Photon frequency gives the level spacing through ΔE=hν. Dynamic polarizability also needs transition strengths. Two atoms with similar level spacings can respond differently. |
| Bring two atoms together | Partners and their states | Dispersion, bond length, bond stiffness, vibrational frequency | At long range the leading dispersion energy is −C₆/R⁶. Near a stable minimum of the full potential U(R), its position gives equilibrium separation and its curvature gives the harmonic force constant. |
| Change packing or volume | Composition, specified phase and temperature | Density, pressure, compressibility | ρ=M/Vₘ. For Helmholtz free energy F of a fixed amount, P=−(∂F/∂V) at fixed T and K_T=V(∂²F/∂V²) at fixed T. |
| Heat the material | Composition and specified volume or pressure | Heat capacity, entropy, phase stability | C_V=−T(∂²F/∂T²) at fixed V. At fixed T and P, coexisting phases of a pure element have equal molar Gibbs free energies. |

The rows have progressively different input requirements. Counting electrons needs Z and charge. Predicting a spectrum needs the relevant states. Predicting a pair interaction adds a partner. Bulk density additionally needs the arrangement and conditions. In a visual table, those inputs can appear when the reader selects the corresponding question. Diamond and graphite are an immediate check on any diagram that assigns a unique ambient density to carbon.

## Example 1. Mass meets the bonding curve

For a diatomic harmonic stretch, angular frequency squared is U″(Rₑ)/μ, where μ is the reduced mass. An analogous normal mode in a monatomic crystal scales with the inverse square root of the isotope mass if the force constants are held fixed. This joins the isotope, bonding and spectroscopy rows with one equation. Applied to diamond, replacing carbon-12 by carbon-13 predicts a factor √(12/13) ≈ 0.9608 in the Raman wavenumber, a drop of about 52 cm⁻¹ from 1332 cm⁻¹. The experimental endpoint shift is about 50 cm⁻¹. The simple calculation uses integer mass numbers and a fixed lattice force constant. Mixed-isotope line shapes need additional physics. [Diamond isotope experiment](https://doi.org/10.1016/0925-9635(92)90197-V)

## Example 2. Electronic response meets pair attraction

For separated, isotropic ground-state atoms in the nonretarded regime, the leading dipole dispersion coefficient is an integral over both atoms' electronic responses. In atomic units,

$$C_6^{AB}=\frac{3}{\pi}\int_0^\infty \alpha_A(i\omega)\alpha_B(i\omega)\,d\omega.$$

Replace each response spectrum with one effective oscillator with energy E and static polarizability α. Integrating gives

$$C_6^{AB}\approx\frac32\alpha_A\alpha_B\frac{E_AE_B}{E_A+E_B}.$$

In an identical pair this simplifies to C₆ᴬᴬ ≈ ¾ α_A² E_A. Solve for E_A and substitute into the unlike-pair equation. This eliminates both effective energies and leaves a published combination rule expressed entirely in reusable atom-specific data:

$$C_6^{AB}\approx\frac{2 C_6^{AA} C_6^{BB}}{(\alpha_B/\alpha_A)C_6^{AA}+(\alpha_A/\alpha_B)C_6^{BB}}.$$

### How much information survives the reduction?

Fifteen atoms cover Li–Cs in group 1, Be–Ba in group 2, and He–Xe in group 18. There are 15 identical-atom coefficients and 105 distinct unlike-atom coefficients. Supply static polarizabilities and the 15 identical-pair coefficients as inputs. Reserve all 105 unlike pairs for scoring. Two simpler comparisons use a geometric mean of the identical-pair coefficients, or the single-oscillator equation with the independently tabulated first ionization energy substituted for each E. Each model uses the stated inputs. Differences in their accuracy reflect both input choice and functional form.

| Target pairs | Pairs | Ionization energy and α | Geometric mean | Effective oscillator and α |
|---|---:|---:|---:|---:|
| Two alkalis | 10 | 157.41% | 0.40% | 0.07% |
| Two alkaline earths | 10 | 90.78% | 2.13% | 0.59% |
| Two noble gases | 10 | 18.17% | 2.78% | 0.52% |
| Alkali and alkaline earth | 25 | 129.10% | 6.43% | 0.91% |
| Alkaline earth and noble gas | 25 | 52.26% | 38.82% | 4.43% |
| Alkali and noble gas | 25 | 103.63% | 74.31% | 7.42% |
| **All unlike pairs** | **105** | **93.22%** | **28.97%** | **3.15%** |

Scores are unweighted mean absolute percentage errors against the tabulated central coefficients. For Li–Xe the three estimates are 922.51, 630.28 and 407.60 atomic units, against 409 in the reference. Two numbers per atom (30 scalars) reproduce much of this 105-pair pattern. The hardest pairing combines an alkali and a noble gas. This is a reproduction of a known physical approximation. Identical- and unlike-pair reference coefficients come from the same underlying library of response spectra, so this evaluates compression against that library. It is not independent experimental validation. The leading long-range term alone cannot determine a chemical bond, equilibrium spacing or melting point.

[Reference coefficients, Tables B–G](https://www.dereviankogroup.com/dereviankogroup/resources/Publications/DerPorBab10_DynamicPolarizabilities_ADNDT.pdf) · [Published combination rule, Eq. 4](https://doi.org/10.1063/1.3213194) · [Static polarizabilities](https://doi.org/10.1080/00268976.2018.1535143) · [Input pair data](../data/atomic-pair-dispersion.csv) · [Reproduction script](../analysis/atomic-pair-dispersion.py). Run `python3 analysis/atomic-pair-dispersion.py` from the atomic-research directory.
