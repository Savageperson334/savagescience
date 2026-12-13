# Atomic predictors of cohesive curvature

Exploratory log-linear regression of Q=9Kv/E using neutral atomic descriptors. Join elemental solids only (exclude compounds), using repository element-baseline, atomic-energy-map and main-group-electron-attachment. Noble gas polarizabilities appended as approximate values Ne 2.6611, Ar 11.083, Kr 16.78, Xe 27.32 au; not independently verified. Leave-one-element-out (LOO) and leave-one-bonding-family-out (family) refit coefficients each fold. Intercept-only is geometric mean baseline. No target bulk modulus or cohesive energy as features. MAPE is on Q and equivalently on K if E and v are supplied. Small exploratory sample, feature selection not nested, no external test, source data conventions mixed.

|Features (log)|N|LOO MAPE %|Family holdout MAPE %|
|---|---:|---:|---:|
|constant|21|49.36|54.35|
|I|21|31.40|32.53|
|Z|21|38.71|55.75|
|rad|21|38.68|55.52|
|I+rad|21|17.33|27.48|
|I+Z|21|17.74|28.04|
|I+group|21|31.67|41.94|
|I+period|21|17.85|27.53|
|constant|13|69.57|86.33|
|I|13|41.33|52.37|
|alpha|13|52.13|71.79|
|I+alpha|13|33.98|47.57|

Input rows:

```json
[
  {
    "s": "Ag",
    "g": "transition",
    "q": 32.166092618448616,
    "I": 7.576234,
    "Z": 47,
    "period": 5,
    "group": 11,
    "rad": 0.178471959511,
    "alpha": null
  },
  {
    "s": "Al",
    "g": "metal",
    "q": 23.962347198739067,
    "I": 5.985769,
    "Z": 13,
    "period": 3,
    "group": 13,
    "rad": 0.292789872503,
    "alpha": 57.8
  },
  {
    "s": "Au",
    "g": "transition",
    "q": 41.45580001923319,
    "I": 9.225554,
    "Z": 79,
    "period": 6,
    "group": 11,
    "rad": 0.14666558271,
    "alpha": null
  },
  {
    "s": "Ca",
    "g": "alkaline earth",
    "q": 20.96803471195146,
    "I": 6.113154921,
    "Z": 20,
    "period": 4,
    "group": 2,
    "rad": 0.249771582483,
    "alpha": 160.8
  },
  {
    "s": "Cu",
    "g": "transition",
    "q": 24.875731667813504,
    "I": 7.72638,
    "Z": 29,
    "period": 4,
    "group": 11,
    "rad": 0.214358754601,
    "alpha": null
  },
  {
    "s": "Ir",
    "g": "transition",
    "q": 40.622985775000956,
    "I": 8.96702,
    "Z": 77,
    "period": 6,
    "group": 9,
    "rad": 0.148155210085,
    "alpha": null
  },
  {
    "s": "Ni",
    "g": "transition",
    "q": 24.800343852404023,
    "I": 7.639878,
    "Z": 28,
    "period": 4,
    "group": 10,
    "rad": 0.218016018112,
    "alpha": null
  },
  {
    "s": "Ba",
    "g": "alkaline earth",
    "q": 24.690740962563687,
    "I": 5.2116646,
    "Z": 56,
    "period": 6,
    "group": 2,
    "rad": 0.167980324288,
    "alpha": 272
  },
  {
    "s": "Cr",
    "g": "transition",
    "q": 28.046509518944067,
    "I": 6.76651,
    "Z": 24,
    "period": 4,
    "group": 6,
    "rad": 0.232416863244,
    "alpha": null
  },
  {
    "s": "Fe",
    "g": "transition",
    "q": 25.11337157411133,
    "I": 7.9024681,
    "Z": 26,
    "period": 4,
    "group": 8,
    "rad": 0.225102042186,
    "alpha": null
  },
  {
    "s": "Li",
    "g": "alkali",
    "q": 7.9470218660467085,
    "I": 5.391714996,
    "Z": 3,
    "period": 2,
    "group": 1,
    "rad": 0.532196687359,
    "alpha": 164.1125
  },
  {
    "s": "K",
    "g": "alkali",
    "q": 15.466177273882952,
    "I": 4.34066373,
    "Z": 19,
    "period": 4,
    "group": 1,
    "rad": 0.254027833844,
    "alpha": 289.7
  },
  {
    "s": "Na",
    "g": "alkali",
    "q": 14.05375837613836,
    "I": 5.13907696,
    "Z": 11,
    "period": 3,
    "group": 1,
    "rad": 0.311417140191,
    "alpha": 162.7
  },
  {
    "s": "Nb",
    "g": "transition",
    "q": 25.833325212441906,
    "I": 6.75885,
    "Z": 41,
    "period": 5,
    "group": 5,
    "rad": 0.188062997482,
    "alpha": null
  },
  {
    "s": "C",
    "g": "covalent",
    "q": 19.13913842875305,
    "I": 11.260288,
    "Z": 6,
    "period": 2,
    "group": 14,
    "rad": 0.411356116338,
    "alpha": 11.3
  },
  {
    "s": "Si",
    "g": "covalent",
    "q": 24.03786108519732,
    "I": 8.15168,
    "Z": 14,
    "period": 3,
    "group": 14,
    "rad": 0.284924854885,
    "alpha": 37.3
  },
  {
    "s": "Ge",
    "g": "covalent",
    "q": 25.43671088152944,
    "I": 7.899435,
    "Z": 32,
    "period": 4,
    "group": 14,
    "rad": 0.206210918862,
    "alpha": 40
  },
  {
    "s": "Ne",
    "g": "dispersion",
    "q": 68.5850841191781,
    "I": 21.564541,
    "Z": 10,
    "period": 2,
    "group": 18,
    "rad": 0.322592918261,
    "alpha": 2.6611
  },
  {
    "s": "Ar",
    "g": "dispersion",
    "q": 69.75067466493267,
    "I": 15.7596119,
    "Z": 18,
    "period": 3,
    "group": 18,
    "rad": 0.258552175392,
    "alpha": 11.083
  },
  {
    "s": "Kr",
    "g": "dispersion",
    "q": 78.97075693171817,
    "I": 13.9996055,
    "Z": 36,
    "period": 4,
    "group": 18,
    "rad": 0.197024391663,
    "alpha": 16.78
  },
  {
    "s": "Xe",
    "g": "dispersion",
    "q": 72.07237204249289,
    "I": 12.1298437,
    "Z": 54,
    "period": 5,
    "group": 18,
    "rad": 0.169938394277,
    "alpha": 27.32
  }
]
```

These tests are exploratory; no universal atomic closure established. Next use independently sourced polarizabilities, valence density decay, crystal coordination and bonding topology; compare against family baseline and validate on new materials.