# Which CO₂ vibrations matter to a static electric field?

Take a single ground-state CO₂ molecule. Fix the line through the oxygen atoms in space, apply a uniform field and let the nuclei move. The target is the extra polarizability due to internal relaxation, above the electronic response at fixed geometry. This extends the [HCl test](hcl-response-test.md) from one vibrational coordinate to four.

## Prediction before calculation

In a field along O–C–O, the two oxygens are equivalent at zero field. A symmetric stretch preserves inversion symmetry, so its linear dipole derivative vanishes. The antisymmetric stretch has an axial dipole derivative, and each bend has a dipole derivative perpendicular to the molecule. An axial field therefore selects one stretch. A transverse field selects the bend in the plane of the field and molecular axis. [MIT vibrational spectroscopy notes](https://web.mit.edu/5.33/www/lec/spec5.pdf)

For displacement vector $q$, force-constant matrix $K$, scalar field strength $F$ and projected dipole derivative $g$, the quadratic energy terms involving nuclear motion are $q^T K q/2 - Fg^Tq$. At a stable minimum the linear displacement is $q=F K^{-1}g$. The resulting longitudinal increment for that field direction is $g^T K^{-1}g$. A coordinate with zero direct dipole derivative can still contribute through coupling in $K$ in an arbitrary coordinate system. Here the symmetry-adapted coordinates diagonalize $K$ at zero field.

Cylindrical symmetry leaves two distinct coefficients for all field directions. If $\theta$ is the angle to the molecular axis, the scalar response projected along the applied field is

$$\Delta\alpha(\theta)=\Delta\alpha_\parallel\cos^2\theta+\Delta\alpha_\perp\sin^2\theta.$$

At 45° this predicts the arithmetic mean of the axial and transverse responses. We compare it to a separate four-coordinate calculation with a tilted field.

## Numerical experiment

The model is all-electron restricted Hartree–Fock with the 6-31+G(d) basis, using PySCF 2.15.1. Define the oxygen positions as $(0,0,\pm(r_0+s))$ and the carbon position as $(b_x,b_y,a)$ in bohr. This removes translation and rotation and retains both stretch coordinates and both bend components around the linear equilibrium. The coordinates coincide with the indicated symmetry types to first order. At finite amplitude their definitions specify the constraints exactly. For example, in the bend-only run the O–O distance stays fixed and the carbon moves transversely. The energy includes both electronic and nuclear field couplings.

For each field, the code independently relaxes the allowed coordinates in the reduced model, then releases all four and perturbs all four before optimizing the full model. A central finite-difference gradient below $3\times10^{-8}$ hartree/bohr in every free coordinate ends each run. At equilibrium the C–O distance is 1.143539 Å. The four zero-field diagonal curvatures in this coordinate convention are 2.76448, 2.18106, 0.187675 and 0.187675 hartree/bohr². All are positive.

Inversion gives equal clamped energies at opposite fields and equal relaxed minima at opposite fields. Thus $2[E_{\rm clamped}(F)-E_{\rm relaxed}(F)]/F^2$ estimates the extra polarizability. Multiply the atomic-unit result by the cube of the Bohr radius in Å to obtain polarizability volume in Å³. At finite field the estimate contains nonlinear response terms. Its leading correction scales as $F^2$ for this centrosymmetric molecule.

## Results

At the weakest applied field (0.002 atomic units), both routes to the same observable give the following polarizability volumes.

| Field direction | Coordinates retained | All four (Å³) | Restricted (Å³) | Difference (Å³) |
|---|---|---:|---:|---:|
| Axial | Antisymmetric stretch | 0.671503 | 0.671432 | 0.0000710 |
| Transverse | Bend along the field | 0.492978 | 0.492970 | 0.0000079 |
| 45° | Antisymmetric stretch and in-plane bend | 0.582229 | 0.582221 | 0.0000079 |

The axial difference drops from 0.001136 to 0.0002841 to 0.0000710 Å³ over two field halvings. The extra symmetric displacement is 0.0004216, 0.0001054 and 0.00002635 bohr. The selected stretch displacement falls by a factor of two per step, whereas the symmetric displacement falls by four. An even-in-field displacement proportional to the squared field produces an energy gain proportional to the fourth power of the field. After division by field squared, the apparent polarizability difference vanishes quadratically. The transverse and tilted differences show the same scaling.

Using only the full axial and transverse runs at the weakest field predicts 0.582240 Å³ at 45°. The full tilted calculation gives 0.582229 Å³. Removing the leading field-squared correction with the two weakest fields gives 0.671486 Å³ axially and 0.492950 Å³ transversely. Their mean and the independently computed tilted limit both round to 0.582218 Å³.

**Scope.** For this fixed-orientation, static, linear response, four vibrational coordinates reduce to one at either principal direction, and two response coefficients suffice for arbitrary angles. The molecule still possesses all four vibrational degrees of freedom. The symmetric stretch re-enters at higher order. Rotation, zero-point motion and thermal averaging are outside the calculation. Agreement between two calculations on a common Hartree–Fock surface tests the reduction. The absolute values have method and basis error. The symmetry rule is established molecular physics.

[Results for every field, including optimized displacements](../data/co2-mode-reduction.csv) · [Calculation script](../analysis/co2_mode_reduction.py)

Run from the atomic-research directory with Python, NumPy, SciPy and PySCF installed:

```sh
python analysis/co2_mode_reduction.py axial
python analysis/co2_mode_reduction.py transverse
python analysis/co2_mode_reduction.py tilted
```
