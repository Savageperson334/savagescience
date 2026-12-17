# Three ways to simplify the periodic table

The [first analysis](period-capacity-and-energy.md) counted available states and compared the eight main-group positions across periods. Here we ask what describes an exception, what predicts an entirely unseen row, and what changes when we hold electron count fixed across ions.

![Changes across periods and signed errors for predictions along isoelectronic sequences](figures/period-and-charge.svg)

## 1. Where the exceptional electrons go

For each of the 108 tabulated neutral-atom configurations, fill the nominal subshell sequence used in the first analysis, then subtract those occupancies from the expanded NIST ground-shell entry. Positive differences mark subshells gaining occupancy relative to the nominal sequence. This compares descriptions of ground states. Each element still has exactly Z electrons.

| Change needed to recover the NIST entry | Elements | Count |
|---|---|---:|
| None | All other covered elements | 88 |
| Outer s to d | Cr, Cu, Nb, Mo, Ru, Rh, Pd, Ag, Pt, Au | 10 |
| Inner f to d | La, Ce, Gd, Ac, Th, Pa, U, Np, Cm | 9 |
| d to p | Lr | 1 |

Each change involves one electron except Pd and Th, which require two. For example, Cr moves a nominal 4s electron into 3d, and Gd moves a nominal 4f electron into 5d. A single explanation on a diagram can cover both families: subshells compete in total energy, and the fixed filling sequence can give the wrong occupancy. The counts identify a shared correction direction. They supply no criterion for *when* to apply it. Configuration assignments can also carry uncertainty, particularly for heavy atoms. [NIST definitions](https://physics.nist.gov/PhysRefData/ASD/Html/iehelp.html)

## 2. Forecasting a whole row with zero target-row inputs

The earlier two-anchor comparison took each new row's alkali and noble-gas energies as known. Here we withhold all eight energies. For target period p = 4, 5, 6, extend a straight line through periods p−2 and p−1 in the coordinate 1/p. This empirical choice represents a decrease that slows as periods grow. With two previous values A and B the estimate is B + (p−2)/p × (B−A). Apply it either to each group or only to groups 1 and 18. In the latter case scale the single Li–Ne profile to the two predicted endpoints. The simplest baseline copies the preceding period group by group. All three methods see the same earlier rows.

| Method | P4 MAE | P5 MAE | P6 MAE | All 24 targets, eV |
|---|---:|---:|---:|---:|
| Copy preceding row | 0.852 | 0.813 | 0.699 | 0.788 |
| Extrapolate each group in 1/p | 1.050 | 0.508 | 0.285 | 0.614 |
| Extrapolate two endpoints in 1/p and reuse Li–Ne shape | 0.643 | 0.383 | 0.526 | 0.517 |

MAE is mean absolute error in eV, equally weighting all eight main-group elements per period. This is an exploratory chronological backtest with three target rows. The reciprocal-period rule was considered on a known table. External predictive accuracy remains open. The previously reported 0.445 eV used a different target set and known endpoints.

### Which part of the shape changes?

The entries below subtract the earlier group's first ionization energy from the later group's, in eV. The group-2 to group-13 step crosses intervening transition elements in the longer periods.

| Step | P2 | P3 | P4 | P5 | P6 |
|---|---:|---:|---:|---:|---:|
| Group 2 → 13 | −1.025 | −1.660 | −0.114 | +0.091 | +0.897 |
| Group 15 → 16 | −0.916 | −0.127 | −0.036 | +0.401 | +1.133 |
| Group 14 → 15 | +3.274 | +2.335 | +1.889 | +1.264 | −0.131 |

Both familiar early-period dips reverse between periods 4 and 5. By period 6 the lead-to-bismuth step dips instead. Stretching a fixed curve between ordered endpoints preserves the signs of all its steps, so no adjustment of those two endpoints alone can recover these reversals. The pattern supplies a specific reason to retain local group information.

## 3. A physical second direction: change nuclear charge while holding electron count fixed

For charge q in elementary-charge units, electron count is N = Z − q. Neutral Ne, Na⁺ and Mg²⁺ all have ten electrons. The energy to remove one more is 21.565, 47.286 and 80.144 eV respectively. One-electron binding energies scale approximately as Z² at fixed principal quantum number. As a deliberately simple extension to many electrons, try treating the square root of ionization energy as locally linear in nuclear charge along a fixed-N sequence. Shielding and changes of configuration can produce curvature. [NIST on isoelectronic sequences](https://physics.nist.gov/Pubs/AtSpec/node14.html)

Let I₁ and I₂ be the energies to remove an electron from the +1 and +2 members of that sequence. Predict the neutral member by stepping backward from the two ion values. The subscripts here denote the **initial charge of different elements**.

| Prediction for the neutral member | MAE, eV | Median absolute error, eV |
|---|---:|---:|
| Direct linear extrapolation, 2I₁ − I₂ | 6.760 | 6.839 |
| Square-root extrapolation, (2√I₁ − √I₂)² | 1.132 | 1.052 |

All 34 sequences with N = 1–34 are included, using H through Kr at charges 0 to +2. Each neutral energy is withheld from its own prediction. The extrapolated roots were positive throughout. Removing the H-like and He-like sequences still gives 5.482 versus 1.193 eV mean absolute error. For Ne the square-root model gives 23.047 eV, 1.482 eV high. Its largest absolute miss is 2.739 eV for the Sc-like sequence. Charge-state comparisons use independent inputs from the neutral-period comparison, so the errors answer different questions. The retained source qualifiers identify values based on theory or estimation, and the absolute errors describe agreement with tabulated central values. They do not represent experimental uncertainties.

## Design consequence

Keep the eight main-group positions as the neutral overview. Expand the filling sequence to inspect a d/f exception. Give a selected atom a second direction labeled **same electron count**: moving one step adds one proton and one unit of positive charge. The resulting energy change has an immediately checkable meaning. Position in the table, occupancy, and binding energy can then be read separately even where their usual patterns diverge.

## Reproduction and sources

Run `python analysis/period-and-charge.py` from the atomic-research directory with Python 3. The script reads the [neutral baseline](../data/element-baseline.csv) and the [ionic energy extract](../data/ionization-H-Kr.csv). The H–Kr slice spans two short periods and a full transition series. Heavier series remain outside this charge analysis.

The ionic file contains NIST ASD energies and reported uncertainties in eV, initial ion charge, isoelectronic symbol, and source delimiters, downloaded December 13, 2026. One row represents one starting ion. Parentheses flag theoretical or otherwise non-experimentally evaluated values and square brackets flag semiempirical estimates. [NIST ASD query](https://physics.nist.gov/cgi-bin/ASD/ie.pl?spectra=H-Kr+I-III&units=1&at_num_out=on&ion_charge_out=on&seq_out=on&e_out=0&unc_out=on&format=2) · [ASD documentation](https://physics.nist.gov/PhysRefData/ASD/Html/iehelp.html) · [ASD citation](https://doi.org/10.18434/T4W30F)
