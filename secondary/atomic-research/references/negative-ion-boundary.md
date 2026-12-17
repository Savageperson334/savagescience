# Where the charge model crosses into negative ions

Can energies from neutral and positive ions predict which isolated atoms bind one additional electron? This check uses all 18 elements from hydrogen through argon. Electron affinity (EA) is positive when the ground-state anion is bound against loss of an electron to the neutral ground state.

## Projection and checks

For an element with atomic number Z, its anion has N = Z+1 electrons. Write y(q) for the square root of the energy to detach an electron from the species with **that fixed electron count** and initial charge q. For example the input sequence for fluorine affinity is neutral Ne, Na⁺ and Mg²⁺. Three estimates for y(−1) are:

1. **Shared period slope.** Use y(0) − (0.6211476684 + 3.0387679343/p), with p taken from the neutral atom of electron count N. Both constants are frozen from the [positive-ion analysis](combined-binding.md).
2. **Local slope.** Use 2y(0) − y(1).
3. **Local curvature.** Use 3y(0) − 3y(1) + y(2), the quadratic continuation of the three square roots.

All 54 extrapolated roots are positive in this slice. Square each to obtain eV. No electron affinity enters any fit. Energies and uncertainties of the input ions come from the [NIST ASD extract](../data/ionization-H-Kr.csv). The benchmark is the recommended ground-state column of [Table 3, Electron Affinities of Atoms and Structures of Atomic Negative Ions](https://info.phys.tsinghua.edu.cn/henucl/ning/148.pdf). Reference values below are rounded for display. “Unbound” denotes the table's <0 classification. These cases contribute to the binding classification count only. Metastable excited anions are outside the comparison.

| Atom | Reference EA (eV) | Shared slope | Local slope | Local curvature |
|---|---:|---:|---:|---:|
| H | 0.7542 | 1.6865 | 1.4884 | 1.4156 |
| He | Unbound | 0.0329 | 0.1418 | 0.1040 |
| Li | 0.6180 | 0.8332 | 1.1906 | 1.0684 |
| Be | Unbound | 0.5477 | 0.6779 | 0.5129 |
| B | 0.2797 | 1.4765 | 1.6143 | 1.3378 |
| C | 1.2621 | 2.7950 | 2.8846 | 2.4870 |
| N | Unbound | 2.4017 | 2.1518 | 1.6740 |
| O | 1.4611 | 4.1353 | 3.7943 | 3.1839 |
| F | 3.4012 | 6.2662 | 5.8130 | 5.0808 |
| Ne | Unbound | 0.4005 | 0.4308 | 0.2519 |
| Na | 0.5479 | 1.2794 | 1.4189 | 1.1349 |
| Mg | Unbound | 0.6602 | 0.7228 | 0.4991 |
| Al | 0.4328 | 1.4909 | 1.5975 | 1.2785 |
| Si | 1.3895 | 2.5736 | 2.7083 | 2.3436 |
| P | 0.7466 | 2.5110 | 2.4257 | 1.9564 |
| S | 2.0771 | 3.8690 | 3.7859 | 3.2465 |
| Cl | 3.6127 | 5.4558 | 5.3642 | 4.7264 |
| Ar | Unbound | 0.4936 | 0.5203 | 0.7908 |

For the 12 bound cases, mean absolute errors are 1.482, 1.459 and 1.056 eV in column order. Every method overbinds every bound case and predicts binding for all six unbound references. Even the curvature model reverses the F–Cl ordering. The shared slope also gives 2.40 eV for N⁻, a large false positive.

## What the failure isolates

At a large distance, an escaping electron sees a residual charge q+1, where q is the initial charge. Neutral atoms and cations leave a positively charged core. Anions leave a neutral atom. The attractive monopole term therefore vanishes exactly at q = −1. Polarization of the neutral atom can contribute attraction, and short-range interaction and electronic configuration affect the binding threshold. The charge model includes a smooth empirical slope through this change of regime. The benchmark shows it needs a separate account of the threshold. It does not determine which correction is sufficient.

A focused next comparison would use two targets: whether the electron binds and, conditional on binding, its detachment energy. Test the accepting subshell's occupancy first and then assess whether neutral-atom polarizability improves results on an entirely withheld period. Keep negative findings and unbound references visible.
