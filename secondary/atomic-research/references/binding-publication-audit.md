# Publication audit

Prior art: Scherr et al. 1962 doi:10.1103/PhysRev.127.830; Gorunganthu and Bonham 1982 doi:10.1103/PhysRevA.26.1; Anno and Teruya 1986 doi:10.1063/1.450694; Gázquez and Vela 1988 doi:10.1103/PhysRevA.38.3264; APDFT doi:10.1103/PhysRevResearch.2.023220; Krug and von Lilienfeld 2024 doi:10.1063/5.0225865. Quadratic large-Z expansion and density derivative are established; novelty of combining scattering moment with shell coefficient not established. Independent arithmetic reimplementation on existing CSV: [{"n":26,"shell":0.11918597862874414,"frozen":4.56348420551,"scaled":0.384984196233},{"n":92,"shell":0.14072241353992876,"frozen":1.5532523793,"scaled":0.2721700196305}]. Independent reference energies from Thakkar and Koga 1994 doi:10.1103/PhysRevA.50.854, helium sequence; parent S=3.37484232657 from existing scattering dataset, mixed model. Screened comparator uses exact first-order helium large-Z coefficient 5/8, no density input. Krug comparator uses gamma=.3766. Scaled comparator uses exact parent binding plus scattering S, not a rigorous bound with mixed inputs.

[
  {
    "d": 1,
    "g": 4.376189035635187,
    "shell": 4.3748423265700005,
    "scaled": 4.355441657836574,
    "frozen": 3.37484232657,
    "screened": 4.375,
    "krug": 4.383
  },
  {
    "d": 2,
    "g": 10.751841861389465,
    "shell": 10.749684653140001,
    "scaled": 10.672081978206297,
    "frozen": 6.74968465314,
    "screened": 10.75,
    "krug": 10.519200000000001
  },
  {
    "d": 3,
    "g": 19.12724720320867,
    "shell": 19.124526979709998,
    "scaled": 18.94992096110917,
    "frozen": 10.12452697971,
    "screened": 19.125,
    "krug": 18.408600000000003
  },
  {
    "d": 4,
    "g": 29.502522224864418,
    "shell": 29.499369306280002,
    "scaled": 29.188958606545192,
    "frozen": 13.49936930628,
    "screened": 29.5,
    "krug": 28.0512
  },
  {
    "d": 5,
    "g": 41.87772077173858,
    "shell": 41.87421163285,
    "scaled": 41.38919491451436,
    "frozen": 16.87421163285,
    "screened": 41.875,
    "krug": 39.447
  },
  {
    "d": 6,
    "g": 56.252870745723804,
    "shell": 56.249053959419996,
    "scaled": 55.550629885016676,
    "frozen": 20.24905395942,
    "screened": 56.25,
    "krug": 52.596000000000004
  },
  {
    "d": 7,
    "g": 72.62798798692538,
    "shell": 72.62389628599,
    "scaled": 71.67326351805215,
    "frozen": 23.62389628599,
    "screened": 72.625,
    "krug": 67.49820000000001
  },
  {
    "d": 8,
    "g": 91.00308213800344,
    "shell": 90.99873861256,
    "scaled": 89.75709581362077,
    "frozen": 26.99873861256,
    "screened": 91,
    "krug": 84.15360000000001
  }
]

Rigorous nonrelativistic bounds: dS+d²S²/(4B) <= gain <= A_N(Z+d)²-B, using optimized uniform dilation of exact parent and nonnegative electron repulsion respectively. Sharper upper bound via scaled Hamiltonian: E(Z+d)/(Z+d)² >= E(Z)/Z² - (1/Z-1/(Z+d)) times target scaled repulsion is not useful without target; instead concavity in coupling gives tangent upper bound on E, not lower. Endpoint moment bracket dS0 <= gain <= dS1. Shell approximation not proven bound. Taylor error <= d²/2 sup |B''-2A_N| if smooth; no independent uniform curvature bound established. Independent electronic structure reproduction and broad multi-charge benchmark still pending.