# Combining charge, period and binding energy

Use electron count $N$ and initial ionic charge $q$ to locate an ion of element $Z=N+q$. Write $I(N,q)$ for the energy to remove one electron. Holding $N$ fixed walks through different elements with the same electron count. Holding $Z$ fixed walks through successive ions of one element.

## Eliminate a fitted quantity

The one-electron Coulomb model gives $I=R(Z/n)^2$ in the nonrelativistic, infinite nuclear mass approximation. For a many-electron sequence, try the approximate form $\sqrt I\simeq k_N(Z-S_N)$, where the energy scale and screening describe that sequence locally. Subtract its neutral member, $Z=N$. If screening and scale are constant over the short charge interval, the unknown screening term cancels:

$$\sqrt{I(N,q)}-\sqrt{I(N,0)}\simeq q k_N.$$

The neutral anchor incorporates the starting binding energy. Real screening and orbital occupancy can change with charge. The remaining question is whether many independent slopes $k_N$ are needed. Fit a shared slope $k_N \simeq a+b/p_N$, where $p_N$ is the **period of the neutral element with N electrons**. This is an empirical proxy for shell depth. For example, Mg²⁺ uses neon's period 2, while neutral Mg uses period 3. [NIST on hydrogenic scaling](https://physics.nist.gov/Pubs/AtSpec/node18.html) · [NIST on isoelectronic sequences](https://physics.nist.gov/Pubs/AtSpec/node14.html)

$$\widehat I(N,q)=\left[\sqrt{I(N,0)}+q\left(a+\frac{b}{p_N}\right)\right]^2.$$

The fit uses 34 neutral anchors (H through Se) from the H–Kr extract. Least squares on the differences $\sqrt{I(N,1)}-\sqrt{I(N,0)}$ against $1/p_N$ gives $a=0.62115$ and $b=3.03877$, both in square-root eV when charges are counted in elementary-charge units. These coefficients summarize the full sample. Scores below refit them with the indicated data withheld. Equal weighting treats this as a comparison of shapes across the table.

## Predicting the charge steps

| Training exclusions | Predicted initial charge | Shared period equation MAE (eV) | One common slope MAE (eV) |
|---|---:|---:|---:|
| Target sequence | +1 | 0.95 | 4.38 |
| Target sequence | +2 | 2.51 | 11.15 |
| All sequences in target neutral period | +1 | 1.07 | 6.07 |
| All sequences in target neutral period | +2 | 3.32 | 15.84 |

Both methods receive the target sequence's neutral energy. The baseline fits one slope across all training sequences. Every +2 energy is withheld from fitting, including the +2 values of the training sequences. In the target-sequence split the largest +2 absolute error is 9.54 eV for the nickel-like sequence (Zn²⁺). Holding out a period still leaves the shell classification available. These are retrospective errors for near-neutral species in periods 1–4. The comparison includes qualified NIST values and assesses agreement with tabulated central energies.

## Put the same equation back together along a different direction

For a neutral element of nuclear charge $Z$, removing $Q$ electrons costs the sum of successive removal energies. This is an exact energy difference if isolated ground states and a common free-electron reference are used. At step $q$, the system has $Z-q$ electrons. Substituting the fitted expression gives

$$W_Q(Z)=\sum_{q=0}^{Q-1}I(Z-q,q)\ \simeq\sum_{q=0}^{Q-1}\left[\sqrt{I(Z-q,0)}+q\left(a+\frac b{p_{Z-q}}\right)\right]^2.$$

For Mg, the terms borrow neutral anchors from Mg, Na and Ne, corresponding to 12, 11 and 10 electrons. With all three sequences excluded from slope fitting, the predicted energy to reach Mg³⁺ is 102.45 eV. Summing the tabulated ionization energies gives 102.83 eV. Across 32 elements (Li–Se) with all three contributing sequences excluded each time, the mean absolute error is 3.32 eV, versus 15.75 eV for one common slope. The q=0 term is supplied exactly. The prediction concerns the two ionic terms and their sum. Errors in individual steps may cancel.

The compression replaces up to 34 individual sequence slopes with two coefficients. It still needs 34 neutral binding energies, each carrying shell and element-specific information. A residual of several eV can matter chemically. The result measures how much of the *charge dependence* can be shared.

[Reproduction script](../analysis/combined-binding.py) · [Ionic dataset](../data/ionization-H-Kr.csv) · [Data provenance and earlier comparison](period-and-charge.md)
