# Solid cohesion curvature

Q=9 K v/E, with v=a³/atoms per conventional cubic cell and 1 eV/Å³=160.2176634 GPa. Q is the second derivative of U/E with respect to log linear dilation at zero pressure. Data: [CSV](../data/solid-cohesion-curvature.csv). Metal source Jacobson and Thompson, Computational Materials Science 205 (2022) 111206 Table 1 https://par.nsf.gov/servlets/purl/10378954 (energy column interpreted as J/mol, consistent with magnitude). Covalent and MgO source JPCM 33 095902 Table 1 https://doi.org/10.1088/1361-648X/abbe78 (experimental columns, per atom). Rare gases carried forward from prior benchmark; not independently reverified here. Cubic phases only, no hcp geometry assumed. Mixed temperature and zero-point conventions limit comparison. Q is a diagnostic, not an independent prediction when K is input.

- Ag: 32.17
- Al: 23.96
- Au: 41.46
- Ca: 20.97
- Cu: 24.88
- Ir: 40.62
- Ni: 24.80
- Ba: 24.69
- Cr: 28.05
- Fe: 25.11
- Li: 7.95
- K: 15.47
- Na: 14.05
- Nb: 25.83
- C: 19.14
- Si: 24.04
- Ge: 25.44
- SiC: 20.54
- GaAs: 29.05
- MgO: 16.82
- Ne: 68.59
- Ar: 69.75
- Kr: 78.97
- Xe: 72.07

For U=-E+E f(log(v/v0)/3), f''(0)=Q. A universal normalized energy curve would require common Q; observed spread rejects that assumption. Next compare family-specific normalized curves and held-out K prediction, pressure derivative and shear response. No novelty claim.