# Joint atomic-to-solid closure

Use I and C6 from existing repository, fcc structure assumed. Shared x=2 kappa R estimated as mean of other three experimental x values (leave-one-element-out); no target geometry, cohesion or modulus supplied. This is a calibrated family model, not ab initio. R=x/(2 sqrt(2I)) in atomic units. Dispersion energy per atom -D/R^6 with D=14.45392 C6/2 (fcc lattice sum). Repulsion approximated by nearest-neighbor overlap F=(1+x+x²/3)e^-x. At equilibrium E_coh=D/R^6(1-6/L), L=-x F'/F. Q=6(H-7L)/(L-6), H=x² F''/F. K=Q E/(9v), v=R³/sqrt(2). Repulsion amplitude implicitly calibrated by shared x, not predicted independently. Ignore C8/C10, damping, many-body dispersion, quantum nuclear effects. Reference data from prior benchmark, not independently reverified. Results:

```json
[
  {
    "s": "Ne",
    "I": 21.564541,
    "C": 6.38,
    "a": 4.464,
    "E": 161.6,
    "K": 1.1,
    "x": 15.019241466851243,
    "xpred": 15.341037265740857,
    "ap": 4.559643741357625,
    "Ep": 110.05607277295306,
    "Kp": 0.7077096733165329,
    "Q": 69.04617792933209
  },
  {
    "s": "Ar",
    "I": 15.7596119,
    "C": 64.3,
    "a": 5.3,
    "E": 645.5,
    "K": 2.67,
    "x": 15.244119094836144,
    "xpred": 15.266078056412555,
    "ap": 5.307634583253447,
    "Ep": 443.8854051127179,
    "Kp": 1.7964659855151235,
    "Q": 68.54203074199964
  },
  {
    "s": "Kr",
    "I": 13.9996055,
    "C": 130,
    "a": 5.646,
    "E": 931.9,
    "K": 3.61,
    "x": 15.305674636396516,
    "xpred": 15.245559542559098,
    "ap": 5.6238245763176655,
    "Ep": 633.4174451906518,
    "Kp": 2.1506482669416536,
    "Q": 68.40383535896846
  },
  {
    "s": "Xe",
    "I": 12.1298437,
    "C": 286,
    "a": 6.132,
    "E": 1319,
    "K": 3.64,
    "x": 15.473318065989908,
    "xpred": 15.1896783993613,
    "ap": 6.019594992337841,
    "Ep": 923.5243392489056,
    "Kp": 2.5428589070106336,
    "Q": 68.02703206015202
  }
]
```

Next: derive amplitude from independently computed density overlap and exchange, use full lattice sum, validate new species or unlike pairs. No covalent or metallic extension tested.