# Can spectroscopy predict the electrical response of an HCl bond?

Apply a weak, static electric field along a ground-state HCl molecule, with its orientation fixed. How much more polarizable does it become when its bond length can relax? This isolates one coupling in the [equation register](../data/equation-register.csv) and provides an independent-input check of the [bond-displacement reduction](equation-anatomy.md).

## Prediction from mechanical and electrical spectroscopy

Let $k$ be the curvature of the zero-field potential and $g$ the equilibrium slope of the molecular dipole with bond length. Equilibration removes the bond displacement as an unknown. The remaining longitudinal response is

$$\Delta\alpha_\parallel = g^2/k, \qquad k = \frac{hc}{2 r_e^2} \frac{\tilde\omega_e^2}{B_e}.$$

Wavenumbers must be in inverse metres in the SI expression for $k$. For H-35Cl the ground-state constants are 2990.9463 and 10.593416 cm⁻¹ and the equilibrium distance is 1.274552 Å, giving 516.31 N/m. The tabulated distance and rotational constant share spectroscopic information. [NIST Chemistry WebBook](https://webbook.nist.gov/cgi/cbook.cgi?ID=C7647010&Mask=1000)

| Source of dipole slope | Absolute slope (D/Å) | Predicted longitudinal increment (Å³) |
|---|---:|---:|
| Toth, Hunt and Plyler, 1970 | 0.905 | 0.01586 |
| Smith, 1973 | 0.947 ± 0.023 | 0.01737 ± 0.00084 |

The quoted uncertainty propagates Smith's slope alone. The two analyses draw on spectroscopic evidence and illustrate sensitivity to the choice of dipole fit. Response values in Å³ denote polarizability volume, $\Delta\alpha/(4\pi\epsilon_0)$. One D/Å is approximately $3.33564\times10^{-20}$ C. [1970 line strengths and dipole function](https://doi.org/10.1016/0022-2852(70)90169-4) · [1973 matrix-element fit](https://doi.org/10.1016/0022-4073(73)90114-3)

## Check using electronic energies alone

Compute the all-electron MP2 energy in an axial field. Optimize the zero-field separation first. At each signed field compute the energy twice, fixing that separation and then allowing it to relax. Neither experimental geometry, frequency nor dipole slope enters. If $D(F)=E_{\rm fixed}(F)-E_{\rm relaxed}(F)$, the central estimate of the increment in atomic units is $[D(F)+D(-F)]/F^2$. The script separately estimates $k$ and $g$ by local finite differences to diagnose disagreement. [Reproducible calculation](../analysis/hcl_finite_field.py) · [PySCF MP2](https://pyscf.org/user/mp.html)

| MP2 basis | $k$ (N/m) | Absolute $g$ (D/Å) | Local $g^2/k$ (Å³) | Direct relaxation at 0.002 au (Å³) | Direct relaxation at 0.001 au (Å³) |
|---|---:|---:|---:|---:|---:|
| aug-cc-pVDZ | 529.38 | 0.9939 | 0.01866 | 0.01870 | 0.01867 |
| aug-cc-pVTZ | 539.61 | 1.0731 | 0.02134 | 0.02138 | 0.02135 |

Run with Python and PySCF 2.15.1, NumPy and SciPy. from the atomic-research directory run `python analysis/hcl_finite_field.py aug-cc-pVDZ` and `python analysis/hcl_finite_field.py aug-cc-pVTZ`. The two methods of extracting response from the same energy surface give an internal numerical check. The cross-check against spectroscopy uses different physical inputs. The larger basis gives a response about 23% above the Smith-based estimate. Its dipole slope is about 13% higher and its stiffness about 4.5% higher. Because the slope is squared, its error dominates. The basis-set shift exceeds the field-step shift. These calculations establish neither a converged ab initio value nor experimental validation.

## What to measure or eliminate next

For a randomly oriented sample the trace average of this axial stretch contribution is one third of the longitudinal increment, about 0.0053–0.0058 Å³ from spectroscopy. To test it independently at roughly 10% requires a combined uncertainty around 0.00055 Å³ in the isolated increment. A comparison of static dielectric and optical data also needs permanent-dipole reorientation, frequency dispersion and vibrational averaging accounted for. A tabulated total molecular polarizability alone cannot supply the increment. An independently measured HCl pair meeting those conditions was not established here. [Bishop and Cheung, vibrational contributions](https://doi.org/10.1063/1.555658)

For a test of dimensional reduction, take linear CO₂ next. Define the observable first as the static response along the molecular axis at fixed orientation. Among four vibrational normal coordinates only the antisymmetric stretch couples linearly to an axial field. The symmetric stretch preserves inversion and the two bends have transverse dipole derivatives. Compare the relaxed-minus-fixed energy curvature when all internal motions are available against the result when only the antisymmetric stretching coordinate is available. Rotations and translations must be removed in both calculations. The equality is a harmonic, zero-field prediction. A transverse field provides a second test because the appropriate bend now contributes. [MIT vibrational spectroscopy notes](https://web.mit.edu/5.33/www/lec/spec5.pdf)
