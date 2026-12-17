# Heat pulse and ground warming (Report 06, GEX09)

17 December 2026. AI-assisted, preliminary, not peer reviewed. This runs published heat curves through the [ground-heating model](../REPORT-02.md), in place of the made-up constant pulses used before.

[Script](heat-pulse.py) · [Curves](flux-curves.csv) · [Results](heat-pulse-results.json)

![Heat pulse and warming underground](heat-pulse.png)

Left: heat reaching the ground at a generic distant site. Right: the highest warming at each depth in the intermediate soil over 24 hours.

## Findings

Ranges span wet to dry soil. They are not confidence intervals.

| | No dust | Half reflected | Fully reflected (upper limit) |
|---|---|---|---|
| Peak heat (kW/m²) | 5.8 | 10.3 | 18.6 |
| Total heat (MJ/m²) | 5.8 | 11.9 | 34.0 |
| Minutes above 8 kW/m² (grass, lichen, pine needles) | 0 | 7.7 | 32.4 |
| Minutes above 12.5 kW/m² (dry wood needs more than 20) | 0 | 0 | 17.8 |
| Surface warming (°C) | 55–162 | 96–251 | 202–376 |
| Warming 10 cm down (°C) | 8–11 | 15–21 | 29–46 |
| Depth where warming stays under 30 °C (cm) | 2–4 | 5–8 | 10–14 |
| Depth where warming stays under 10 °C (cm) | 8–11 | 13–17 | 20–31 |

1. **Dust decides whether plants could catch fire.** Without it, the pulse never reaches the level for grass and needles. Fully reflected, it stays above that level for half an hour.
2. **Dry wood is a near miss even at the upper limit:** 17.8 minutes above 12.5 kW/m², against the 20 or more cited. This is too close to call.
3. **Shallow burial helps a lot, but the dust case needs more of it.** Report 02 found 2–17 cm was enough to hold warming to 10 °C. With the upper-limit curve it takes 20–31 cm.

## Where the curves come from

The curves were read from Figure 3 of [Goldin & Melosh 2009, LPSC abstract 2342](https://www.lpi.usra.edu/meetings/lpsc2009/pdf/2342.pdf). It shows heat at the ground when the top of the model atmosphere reflects 0, 50 or 100% of upward radiation. The authors use full reflection as the upper limit for a layer of hot dust.

[Johnson et al. 2026](https://doi.org/10.1029/2026JG009837) uses the same pair, no reflection and full reflection, credited to the 2009 journal paper by the same authors. **Its own figure was not read.** I could not open it.

| Check | Result |
|---|---|
| Peak of about 6 kW/m² without dust | 5.8 |
| Only a few minutes above 5 kW/m² without dust | 6.4 |
| About 25 minutes above the solar maximum without dust | 22.3 |
| More than 20 minutes above 10 kW/m² with full reflection | 26.4 |
| [EGU 2010 abstract](https://meetingorganizer.copernicus.org/EGU2010/EGU2010-6365.pdf) puts the journal paper's maximum at 19 kW/m² | 18.6 |
| Johnson et al. give 17 times a lethal human dose with dust | 22.6 times by total energy; **not reproduced**, and how they define dose is unknown |

The model holds the supplied energy to within 0.4%, and a finer grid gives the same surface peaks to the nearest degree. If every reading were off by 0.2 kW/m², surface warming in the intermediate soil would change by about 4 °C.

## Limits

- **One ejecta scenario.** It assumes 0.5 g/cm² of 0.25 mm spherules entering at 8 km/s and 45°, with the peak inflow at 10 minutes. It is not a model of Tanis or the antipode.
- **Direction matters.** [Morgan et al. 2013](https://doi.org/10.1002/2013JG002428) finds enough heat for fires several thousand km downrange, but too little at most uprange sites (abstract only, not read in full). Either site could therefore have had much less than these curves. [Report 07](DIRECTION.md) works this through for Tanis.
- Full reflection is a limit, not a prediction. Real dust also absorbs and emits.
- The curves stop at 67 minutes. The fully reflected one is still at 1.8 kW/m² then, so its total is slightly low.
- The ground model has no boiling water, evaporation, plants or fire. Moist ground above 100 °C would be cooler than shown.
- Soil types are illustrative. Ignition levels are those quoted by Johnson et al.

## Next

1. Read the curve in Johnson et al. 2026 directly and compare it with this one.
2. Find heat by distance and direction in Morgan et al. 2013, then replace the generic value for Tanis. Started in [Report 07](DIRECTION.md): the answer depends on which way the asteroid was travelling.
3. Add water to the soil model, since it matters most in the hottest cases.
