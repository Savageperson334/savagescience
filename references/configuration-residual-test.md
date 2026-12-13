# Configuration residual test

NIST SRD141 configurations https://www.nist.gov/pml/atomic-reference-data-electronic-structure-calculations/atomic-reference-data-electronic-8. Compare neutral Z to cation Z+1 (same electron count), H through Br. Manually transcribed principal shell counts; configuration changes at parent Ti,V,Fe,Co,Ni (V+ 3d4 vs Ti 3d2 4s2; Cr+ 3d5 vs V 3d3 4s2 actually different electron count? V has 23, Cr+ 23, yes). Ni to Cu+ changes 3d8 4s2 to 3d10. All others assumed unchanged after checking table. Compare high-Z shell A with actual parent principal-shell coefficient; neither is a rigorous finite-Z curvature. Trapezoid uses target moment, diagnostic only. Errors eV. [{"n":30,"shell":0.7854725306520474,"parent":0.7958972315252899,"trap":0.06698195182994966},{"n":5,"shell":10.342303563005066,"parent":11.665079271338486,"trap":3.7693506858621513},{"n":35,"shell":0.8129623887548731,"parent":0.8278550209747574,"trap":0.07654398116845826}]

[
  {
    "z": 1,
    "s": "H",
    "changed": false,
    "shell": 0.1478394601380006,
    "parent": 0.1478394601380006,
    "trap": 0.024401810395497027
  },
  {
    "z": 2,
    "s": "He",
    "changed": false,
    "shell": 0.13061465280000978,
    "parent": 0.13061465280000978,
    "trap": 0.014780317783635153
  },
  {
    "z": 3,
    "s": "Li",
    "changed": false,
    "shell": -0.013016112879302096,
    "parent": -0.013016112879302096,
    "trap": -0.012351701583152172
  },
  {
    "z": 4,
    "s": "Be",
    "changed": false,
    "shell": -0.04918458019499897,
    "parent": -0.04918458019499897,
    "trap": -0.013253305551258913
  },
  {
    "z": 5,
    "s": "B",
    "changed": false,
    "shell": -0.156019202769579,
    "parent": -0.156019202769579,
    "trap": -0.027060815877250403
  },
  {
    "z": 6,
    "s": "C",
    "changed": false,
    "shell": -0.22941919536594774,
    "parent": -0.22941919536594774,
    "trap": -0.033320342156980834
  },
  {
    "z": 7,
    "s": "N",
    "changed": false,
    "shell": -0.2939801515438725,
    "parent": -0.2939801515438725,
    "trap": -0.03764622326577625
  },
  {
    "z": 8,
    "s": "O",
    "changed": false,
    "shell": -0.35771407750948975,
    "parent": -0.35771407750948975,
    "trap": -0.04148489131120998
  },
  {
    "z": 9,
    "s": "F",
    "changed": false,
    "shell": -0.4230886758979591,
    "parent": -0.4230886758979591,
    "trap": -0.045157597113329
  },
  {
    "z": 10,
    "s": "Ne",
    "changed": false,
    "shell": -0.49084986522225527,
    "parent": -0.49084986522225527,
    "trap": -0.048758350568530597
  },
  {
    "z": 11,
    "s": "Na",
    "changed": false,
    "shell": -0.6909784510723556,
    "parent": -0.6909784510723556,
    "trap": -0.0806098153065382
  },
  {
    "z": 12,
    "s": "Mg",
    "changed": false,
    "shell": -0.6843338563180857,
    "parent": -0.6843338563180857,
    "trap": -0.06723296870231979
  },
  {
    "z": 13,
    "s": "Al",
    "changed": false,
    "shell": -0.7574693962692175,
    "parent": -0.7574693962692175,
    "trap": -0.07105296565508237
  },
  {
    "z": 14,
    "s": "Si",
    "changed": false,
    "shell": -0.7800219384084798,
    "parent": -0.7800219384084798,
    "trap": -0.06673093495757954
  },
  {
    "z": 15,
    "s": "P",
    "changed": false,
    "shell": -0.7909231228956148,
    "parent": -0.7909231228956148,
    "trap": -0.062178584367290464
  },
  {
    "z": 16,
    "s": "S",
    "changed": false,
    "shell": -0.8008713401549649,
    "parent": -0.8008713401549649,
    "trap": -0.058515534525446576
  },
  {
    "z": 17,
    "s": "Cl",
    "changed": false,
    "shell": -0.8129623887548731,
    "parent": -0.8129623887548731,
    "trap": -0.055802016474080195
  },
  {
    "z": 18,
    "s": "Ar",
    "changed": false,
    "shell": -0.8278550209747574,
    "parent": -0.8278550209747574,
    "trap": -0.05376150402720086
  },
  {
    "z": 19,
    "s": "K",
    "changed": false,
    "shell": -0.28285089875510633,
    "parent": -0.944238752921816,
    "trap": -0.07654398116845826
  },
  {
    "z": 20,
    "s": "Ca",
    "changed": false,
    "shell": -1.3747462809315192,
    "parent": -2.6975219892649385,
    "trap": 0.7988093166539622
  },
  {
    "z": 21,
    "s": "Sc",
    "changed": false,
    "shell": -2.7319048063375004,
    "parent": -4.0546805146709195,
    "trap": -0.09701957632637481
  },
  {
    "z": 22,
    "s": "Ti",
    "changed": true,
    "shell": -4.603516323249965,
    "parent": -5.926292031583385,
    "trap": 0.522910099795501
  },
  {
    "z": 23,
    "s": "V",
    "changed": true,
    "shell": -6.153748331806035,
    "parent": -7.476524040139455,
    "trap": -0.6389082042255043
  },
  {
    "z": 24,
    "s": "Cr",
    "changed": false,
    "shell": -1.7701917418561857,
    "parent": -2.431579596022509,
    "trap": -0.19968483768495932
  },
  {
    "z": 25,
    "s": "Mn",
    "changed": false,
    "shell": -6.533126879149492,
    "parent": -7.855902587482525,
    "trap": -2.874934904647422
  },
  {
    "z": 26,
    "s": "Fe",
    "changed": true,
    "shell": -10.342303563005066,
    "parent": -11.665079271338486,
    "trap": -3.7693506858621513
  },
  {
    "z": 27,
    "s": "Co",
    "changed": true,
    "shell": -11.638523443909241,
    "parent": -12.96129915224266,
    "trap": -4.727960970241925
  },
  {
    "z": 28,
    "s": "Ni",
    "changed": true,
    "shell": -12.898545841179969,
    "parent": -14.22132154951339,
    "trap": -5.654034709226369
  },
  {
    "z": 29,
    "s": "Cu",
    "changed": false,
    "shell": -2.8176020381825215,
    "parent": -2.8176020381825215,
    "trap": -0.183933091515967
  },
  {
    "z": 30,
    "s": "Zn",
    "changed": false,
    "shell": -2.374289566327371,
    "parent": -2.374289566327371,
    "trap": -0.13848424005456908
  },
  {
    "z": 31,
    "s": "Ga",
    "changed": false,
    "shell": -2.263791556489104,
    "parent": -2.263791556489104,
    "trap": -0.14035411126014138
  },
  {
    "z": 32,
    "s": "Ge",
    "changed": false,
    "shell": -2.128624275543056,
    "parent": -2.128624275543056,
    "trap": -0.12388539949305043
  },
  {
    "z": 33,
    "s": "As",
    "changed": false,
    "shell": -2.018121721404208,
    "parent": -2.018121721404208,
    "trap": -0.1094208199116905
  },
  {
    "z": 34,
    "s": "Se",
    "changed": false,
    "shell": -1.931979589142203,
    "parent": -1.931979589142203,
    "trap": -0.09811296519087859
  },
  {
    "z": 35,
    "s": "Br",
    "changed": false,
    "shell": -1.8649789798249379,
    "parent": -1.8649789798249379,
    "trap": -0.08936321205045093
  }
]

Association not causal; all changed cases are transition metals. Need matched fixed-configuration calculations and fractional Z grid. No independent SCF run.