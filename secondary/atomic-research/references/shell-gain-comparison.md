# A simpler formula beats uniform contraction

The leading result estimates the binding gain from one extra proton as $S+S^2/(4B)$, where $S$ is the starting atom's inverse-distance moment and $B$ its total binding. [binding-publication-audit.md](binding-publication-audit.md) already holds a better one-parent estimate, but the main README did not mention it:

$$\Delta B\approx S+A,\qquad A=\sum_n \frac{\text{occupancy}_n}{2n^2}.$$

$A$ comes from the electron count alone, by filling hydrogenic shells of $2n^2$ electrons. It is the leading coefficient of the nonrelativistic energy at large nuclear charge, $E=-AZ^2+\dots$, so the formula keeps the right curvature in that limit. Nothing is fitted.

| Estimate | Inputs from the starting atom | Median error, 26 better-resolved pairs | Median error, all 91 pairs |
|---|---|---:|---:|
| $S$ (frozen cloud) | $S$ | 4.563% | 1.565% |
| $S+S^2/(4B)$ (contraction) | $S$, $B$ | 0.385% | 0.278% |
| $S+A$ (shell count) | $S$ | **0.119%** | **0.135%** |

The shell count is closer in all 26 better-resolved pairs and in 58 of all 91. For the 26, its median error is 1.4 eV, against 4.4 eV for contraction.

## What this means

- **Contraction is a bound; the shell count is an estimate.** For the exact nonrelativistic parent, contraction gives a guaranteed lower limit. The shell count carries no such guarantee.
- **$B$ adds no predictive value here.** The shell count uses less information and does better. Any new two-scale model should be judged against $S+A$, not against the frozen cloud.
- **The physics is established.** Both the large-$Z$ expansion and the density moment as an energy slope are old results. The audit file lists prior work from 1962 onward.
- **Heavy atoms test little.** Beyond iron the reference uncertainty and relativity are comparable to the differences between the two formulas. Both miss some heavy pairs by more than 3%.

Run `python3 analysis/shell-vs-contraction.py` to reproduce the table from [the stored data](../data/atomic-scattering-energy.csv).
