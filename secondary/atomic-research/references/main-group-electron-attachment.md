# Which neutral atoms hold an extra electron?

Across periods 2–6 of the main groups, six of the eight outer-shell configurations give the same binding verdict in every period. The other two, s² and p³, change with period. This suggests a simple drawing: repeat the eight configurations horizontally, stack the five periods vertically, and draw the electron affinity as height. Leave unbound cells open. A very shallow bound state and an unbound state are experimentally distinct outcomes.

## The shape in the data

Ground-state electron affinities of isolated neutral atoms, in eV, rounded to three decimals. A dash means the reference classifies the anion as unbound. Atomic configurations labeling the columns belong to the neutral atom.

| Period | s¹ | s² | p¹ | p² | p³ | p⁴ | p⁵ | p⁶ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 2 | Li 0.618 | Be — | B 0.280 | C 1.262 | N — | O 1.461 | F 3.401 | Ne — |
| 3 | Na 0.548 | Mg — | Al 0.433 | Si 1.390 | P 0.747 | S 2.077 | Cl 3.613 | Ar — |
| 4 | K 0.501 | Ca 0.025 | Ga 0.301 | Ge 1.233 | As 0.805 | Se 2.021 | Br 3.364 | Kr — |
| 5 | Rb 0.486 | Sr 0.052 | In 0.384 | Sn 1.112 | Sb 1.047 | Te 1.971 | I 3.059 | Xe — |
| 6 | Cs 0.472 | Ba 0.145 | Tl 0.320 | Pb 0.357 | Bi 0.942 | Po 1.483* | At 2.416 | Rn — |

*The frozen 2022 benchmark uses a calculation for Po. ISOLDE subsequently reported a photodetachment scan. The analysis also reruns with Po removed from energy training and scoring.*

The halogens form the highest ridge in all five rows. Chlorine reaches its peak. The neighboring noble-gas column drops to unbound in every row. The p² column illustrates what this simple classification hides: tin and lead both bind an electron, yet lead binds it with only about one third of tin's detachment energy.

## What survives a withheld period?

Each fold withholds one entire eight-element row. The other four supply binding labels and energies. The table pools the five folds. The energy task assumes the atom is known to bind and scores all 32 bound cases, even when a classifier misses one. No zero or invented negative energy is assigned to the eight unbound cases.

| Information used | Bound identified /32 | Unbound identified /8 | Balanced accuracy | Mean absolute energy error, eV |
|---|---:|---:|---:|---:|
| All training atoms pooled | 32 | 0 | 50.0% | 0.835 |
| Electron count in nominal receiving subshell | 29 | 7 | 89.1% | 0.229 |
| Neutral outer configuration | 32 | 5 | 81.2% | 0.219 |
| Configuration and nearest period | 32 | 6 | 87.5% | **0.173** |
| Configuration and nearest polarizability | 32 | 7 | **93.8%** | 0.202 |

Balanced accuracy is the mean of the bound and unbound success rates. The count-only rule merges the two empty receiving subshells and misses N, Ca, Sr and Ba. Keeping the orbital label recovers Ca, Sr and Ba but misses Be and Mg as well as N. In the s² family, polarizability rises from Be (37.74) and Mg (71.2) to Ca (160.8), Sr (197.2) and Ba (272), in atomic units. Each held-out member's nearest neighbor in log polarizability gives the correct binding verdict. This leaves one error across all forty: every available p³ neighbor of nitrogen binds an electron. A within-family vote cannot extrapolate a binding boundary absent from its training examples.

This is one extra correct call over the period-neighbor classification, Mg. It is a small sample drawn from known families. The data support displaying polarizability at the binding boundary, with period and configuration as the default coordinates. They give little reason to put polarizability on a permanent third axis for this property.

## Trying an equation collapse

Let A be electron affinity and I the first ionization energy of the neutral atom. Both are energy differences on the same charge sequence. If a shared energy scale controls both, the dimensionless ratio A/I might vary less within a configuration. For each bound test atom, use its known I multiplied by the training neighbors' mean A/I. Compare with predicting their mean A directly. The ratio is formed only from training affinities. The target ionization energy is independently tabulated.

| Estimator | P2 MAE | P3 | P4 | P5 | P6 (trained on P2–5) | All bound atoms |
|---|---:|---:|---:|---:|---:|---:|
| Mean A for configuration | 0.230 | 0.270 | 0.140 | 0.107 | 0.359 | 0.219 |
| Mean A for nearest period in configuration | 0.236 | 0.154 | 0.042 | 0.141 | 0.309 | **0.173** |
| Mean A for nearest polarizability in configuration | **0.211** | **0.107** | 0.082 | 0.298 | 0.302 | 0.202 |
| I times mean A/I for configuration | 0.634 | 0.257 | 0.185 | 0.200 | **0.181** | 0.271 |
| I times mean A/I for nearest period in configuration | 0.748 | 0.264 | 0.054 | 0.156 | 0.242 | 0.265 |

All errors are in eV. The rightmost column weights each bound atom equally. P6 is the one fold in this table that exclusively extrapolates forward in period. Scaling by ionization energy improves that fold substantially, while P2 exposes its largest failure. Across all five folds, the unscaled period neighbor wins among these models. Omitting Po from training and scoring leaves the same energy ranking for the three unscaled configuration-based estimators (period 0.158, polarizability 0.179, configuration 0.209 eV).

## Definitions, limits and reproduction

- s¹ and s² stand for ns¹ and ns². pᵏ stands for ns²npᵏ. The neutral configuration is available before the anion is observed. For the count-only test, ns² maps to the empty np subshell, np⁶ to the empty next s subshell, and other columns to the stated occupancy. This is a nominal filling rule restricted to this main-group slice.
- Each classifier takes a majority vote. Each energy estimate uses bound training examples only. Neighbor methods select within the same configuration, using absolute period difference or absolute log polarizability ratio. Equidistant neighbors share a vote or are averaged. An exactly tied vote predicts bound. The scores use recommended central values and do not propagate polarizability uncertainties. The values combine experiment and theory.
- Period 1 lacks the eight comparable configurations. Period 7, transition metals and f-block elements are outside this test. The six uniform columns are a description of the observed grid. The validation holds out periods within known families and does not test predictions for an entirely new family. There is no causal inference from the one-call advantage of polarizability over period.
- from the atomic-research directory run `python3 analysis/main-group-electron-attachment.py` (Python 3.10+). [Script](../analysis/main-group-electron-attachment.py) · [Attachment data with polarizability uncertainties](../data/main-group-electron-attachment.csv) · [NIST ionization energies in the element baseline](../data/element-baseline.csv) · [Earlier charge-extrapolation test](negative-ion-boundary.md).
- Electron affinities and sign labels come from Ning and Lu, Table 3 (2022). Polarizabilities are the Schwerdtfeger–Nagle recommended entries labeled 2019, with scalar static neutral-atom polarizabilities in atomic units. [Electron-affinity table](https://info.phys.tsinghua.edu.cn/henucl/ning/148.pdf) · [Polarizability reference](https://doi.org/10.1080/00268976.2018.1535143) · [Pinned machine-readable values](https://github.com/AtomPolarTable/dipole-polarizability/blob/a6ff76ebb45a212614da1a2b2e1c9656fce3194b/src/pydipole/data/database.csv) · [ISOLDE polonium experiment](https://isolde.web.cern.ch/sites/default/files/ISOLDE_Newsletter_2026_0.pdf#page=25).
