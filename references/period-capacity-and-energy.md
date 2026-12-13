# How far can we simplify the periodic table?

![Nested square capacities and five scaled ionization-energy curves](figures/period-capacity-and-energy.svg)

## A square for counting

Draw a square one cell at a time in L-shaped rims. The first cell represents s. The next three cells represent p, the next five d, and the next seven f. Each cell stands for an orbital with two possible spin states. Squares with sides 1, 2, 3 and 4 therefore hold 2, 8, 18 and 32 electrons. The rim shapes and the assignment of positions within a rim are drawing choices. Only the counts carry physical meaning. [NIST on subshell capacities](https://physics.nist.gov/Pubs/AtSpec/node03.html)

For the seven known periods, let $p$ be the period and $k=1+\lfloor p/2\rfloor$. The side lengths are 1, 2, 2, 3, 3, 4, 4. For the subshell types active in each idealized period,

$$L_p=\sum_{\ell=0}^{k-1}2(2\ell+1)=2k^2.$$

The sum is exact state counting. The choice of which subshell types enter a given period comes from the filling sequence. This square can hold contributions from several principal shells. For example, period 4 uses 4s, 3d and 4p. Its 18 positions can be reconstructed as 2 + 10 + 6.

| Periods | Nominal order when walking through a period | Positions |
|---|---|---:|
| 1 | s | 2 |
| 2–3 | s, p | 8 |
| 4–5 | s, d, p | 18 |
| 6–7 | s, f, d, p | 32 |

A first design could show the s and p positions of adjacent periods aligned. Opening the space between them reveals the intervening d and f runs. A selected position would show the actual ground-state occupancy whenever it differs from the nominal path. A square helps with capacity and the ordered strip helps with element navigation.

## What the counting rule reconstructs

Starting at H, fill the runs in the table above, allocating one electron per step and carrying completed runs forward. For period $p$, use principal shell $p$ for s and p, $p-1$ for d and $p-2$ for f. Compare the predicted occupancy of every subshell with the neutral atom's NIST ground-shell entry. Expand bracketed cores recursively, including Cd and Hg, and read an omitted exponent as one. This comparison uses all 108 available entries. It scores the listed occupancies only. Some heavy-element entries rely on theory.

| Minimum electron transfers between subshells to recover source occupancy | Elements |
|---|---|
| 0 | 88 of 108 |
| 1 | Cr, Cu, Nb, Mo, Ru, Rh, Ag, La, Ce, Gd, Pt, Au, Ac, Pa, U, Np, Cm, Lr |
| 2 | Pd, Th |

The transfer count is half the sum of absolute occupancy differences across subshells. It measures the size of a correction to the description. A physical transition between configurations is a separate question. For example, nominal Pd is [Kr] 4d⁸ 5s². Moving two counts from 5s to 4d recovers the listed [Kr] 4d¹⁰. The rule gives a compact description across the dataset. Identifying which elements need correction still requires additional information.

## What transfers to first ionization energy?

Take the eight main-group positions in periods 2–6 in the order 1, 2, 13, 14, 15, 16, 17, 18. These are the complete eight-position rows available in this dataset. Define $a_p$ and $b_p$ as that row's group-1 and group-18 first ionization energies in eV. Express each interior value as a fraction of this span,

$$u_{p,g}=\frac{I_{p,g}-a_p}{b_p-a_p}.$$

To estimate six interior values in a new row, measure its two endpoints and choose a shape $u_g$. Then $\hat I_{p,g}=a_p+(b_p-a_p)u_g$. The 24 evaluation values below are the six interiors of each of periods 3–6. Each estimate uses only the current row's two endpoints and, for the empirical shapes, earlier-period data. The endpoints are excluded from scoring.

| Shape between the two endpoints | P3 | P4 | P5 | P6 | Mean absolute error, eV |
|---|---:|---:|---:|---:|---:|
| Straight line, six equally spaced interior positions | 1.513 | 0.740 | 0.465 | 0.421 | 0.785 |
| One fixed shape learned from Li through Ne | 0.481 | 0.251 | 0.348 | 0.702 | 0.445 |
| Shape of the immediately preceding period | 0.481 | 0.636 | 0.182 | 0.405 | 0.426 |

All columns report mean absolute error in eV. The scores use the tabulated central energies with equal element weights. One fixed shape lowers average error by about 43% relative to the straight line with the same two anchors. Updating the shape every period buys only 0.019 eV more on average. Period 6 shows the cost of the fixed shape. It performs worse than the straight line there. The group-15 to group-16 change goes from a drop of 0.916 eV for N → O to a rise of 1.133 eV for Bi → Po.

This is a retrospective compression experiment across four target rows. It requires two known energies per target row. It leaves the transition metals, inner transition series, and compound behavior as distinct prediction questions.

## Sources and related references

- [Input CSV at the analyzed revision](https://github.com/Savageperson334/savagescience/blob/bebaca2e89511c6a2aaa898608294ee7d8775758/data/element-baseline.csv) and [field definitions](../data/README.md).
- [NIST Atomic Spectra Database](https://physics.nist.gov/PhysRefData/ASD/ionEnergy.html) supplies first ionization energies and ground-shell entries.
- [Underlying physical rules](underpinnings-and-integration.md), [property equations](element-property-relationships.md), and [model test cases](model-test-cases.md).
