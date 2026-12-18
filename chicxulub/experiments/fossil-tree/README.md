# Report 13 (GEX16): the El Rosario charcoal points to fires, not falling debris alone

18 December 2026. AI-assisted, preliminary, not peer reviewed. [Script](fossil-tree.py) · [Results](fossil-tree-results.json) · [Figure](fossil-tree.png). Run `python chicxulub/experiments/fossil-tree/fossil-tree.py` (NumPy; add `--figure fossil-tree.png` for the figure, which needs Matplotlib) and compare stdout with the results file.

![Debris heat, charcoal readings and the fire needed](fossil-tree.png)

**a.** Wood surface temperature under the side-on (60–90°) heat curve at 2,000–2,500 km, for dry, 30% and 100% moisture wood. Shaded band: the El Rosario charcoal temperatures, 395–1,022 °C; dashed line: their median, 716 °C. **b.** What the charcoal thermometer would read after each heating, against an activation energy that is not known (100–300 kJ/mol assumed). Filled circles: side-on curve; open squares: straight-ahead (0–30°) curve. Line style marks moisture as in a. **c.** Extra heat on the trunk surface, on top of the side-on curve with 30% moisture, needed for a reading of 716 °C, for fires of 2, 5 and 15 minutes. At 100 kJ/mol the 2- and 5-minute fires need more than 200 kW/m², the largest value tested.

## The question

Report 11 showed that falling debris could char the El Rosario trunks: the side-on heat curve takes a trunk surface to 316–495 °C. The charcoal itself says 395–1,022 °C, median 716 °C ([Santa Catharina et al. 2022](https://doi.org/10.1038/s41598-022-17292-y)). Those numbers come from a Raman calibration made in an oven: 5 °C per minute, then 90 minutes at the set temperature ([Theurer et al. 2022](https://doi.org/10.3389/feart.2022.827933)). Debris heat lasts minutes. Charcoal matures with both temperature and time, so a short heating reads lower than its own peak. This report asks what the thermometer would read after the modelled heating, and what extra heat a reading of 716 °C needs.

## Findings

1. **Debris heat alone gives charcoal readings of 172–431 °C.** The El Rosario fragments read 395–1,022 °C. Only dry wood, with an activation energy of at least 250 kJ/mol, reaches the bottom of that range. The trunk surface stays above 300 °C for under a minute and a half in every case.

2. **This does not depend on the unknown activation energy.** Any heating shorter than the 90-minute oven reads below its own peak, and the peaks are 304–530 °C. So the debris heat cannot give the median of 716 °C, whatever the kinetics, if a single heating process sets the Raman signal.

3. **A reading of 716 °C needs 85–175 kW/m² of extra heat on the trunk for 2–15 minutes.** At 100 kJ/mol a 2- or 5-minute fire needs more than 200 kW/m². The lowest reading, 395 °C, needs 10–42 kW/m². Held at a steady temperature instead, 716 °C needs 28–69 minutes at 750 °C, 5–40 minutes at 800 °C, or 0.3–15 minutes at 900 °C.

4. **Forest fires reach that heat, but a passing fire front does not hold it for minutes.** In boreal crown fires, radiant heat from the flames averaged about 200 kW/m² and peaked at 290 ([Butler et al. 2004](https://doi.org/10.1139/x04-060)). Convective heating in the same experiments reached 150 kW/m² for 5–10 seconds, with 40–80 kW/m² held for 20–40 seconds ([Butler 2010](https://research.fs.usda.gov/treesearch/39348)). The charcoal median therefore needs burning that stayed at the trunk for minutes. Burning litter or fallen wood around the base, or the trunk's own smouldering surface, are possibilities. This model cannot tell which.

5. **Report 11 still stands, with a narrower meaning.** Falling debris can explain charred outer wood on a southwest path. It cannot explain the charcoal temperatures, so those temperatures say little about how strong the debris heat was or which way the asteroid travelled. They fit the El Rosario study's own suggestion: debris heat lit litter, and local fire did the rest ([El Rosario README](../el-rosario/README.md), section 3, from the flaming litter in [Belcher et al. 2015](https://doi.org/10.1144/jgs2014-082)).

6. **The char layer's thickness would tell the two apart.** Debris heat alone takes wood to 300 °C only 0–2 mm deep. A char layer much thicker than that, measured inward from the original bark, would mean long burning.

| Heat curve | Wood | Surface peak | Minutes above 300 °C | Depth reaching 300 °C | Charcoal reading |
|---|---|---:|---:|---:|---:|
| Side-on (60–90°) | dry | 495 °C | 1.35 | 2.0 mm | 303–411 °C |
| | 30% moisture | 413 °C | 0.92 | 0.5 mm | 251–343 °C |
| | 100% moisture | 316 °C | 0.15 | surface only | 181–257 °C |
| Straight ahead (0–30°) | dry | 530 °C | 0.87 | 1.5 mm | 307–431 °C |
| | 30% moisture | 440 °C | 0.57 | 0.5 mm | 252–357 °C |
| | 100% moisture | 304 °C | 0.04 | surface only | 172–244 °C |

Charcoal readings span activation energies of 100–300 kJ/mol. Two millimetres into the wood the readings are 33–261 °C.

## Method

- **Heat curves:** Morgan et al. 2013 Figs 4–6, 45° impact, 2,000–2,500 km, as read for Report 11 ([morgan-curves.csv](../heat-pulse/morgan-curves.csv)). El Rosario lies 65–71° off a southwest path ([REGIONAL.md](../el-rosario/REGIONAL.md)), so the side-on curve applies; the straight-ahead curve is shown for comparison.
- **Wood:** the moist-wood model in [regional.py](../el-rosario/regional.py), with the same constants, rerun here to keep the temperature history. A 6 cm slab, five minutes of cooling after the pulse.
- **Thermometer:** charcoal maturity as one first-order process, the time integral of exp(−E/RT). The reading is the oven temperature that gives the same integral, with the calibration's 5 °C/min heating from an assumed 20 °C, then 90 minutes. E is not known for Raman ordering of charcoal; 100–300 kJ/mol is a sensitivity range, not a measurement.
- **Extra fire:** a constant extra heat on the surface, starting 60 s after the pulse, on the side-on curve with 30% moisture; 0–200 kW/m² in steps of 10, interpolated.

## What this cannot show

- Raman ordering may not follow one first-order process, so the size of the shortfall in finding 1 is uncertain. Belcher et al. 2018 ([DOI](https://doi.org/10.3389/feart.2018.00169)) found charcoal reflectance kept rising between 5 and 20 minutes at about 586 °C (see the [wood-heat reference](../../reference/wood-heat/README.md)), so time does matter.
- The calibration's own field fires gave Raman readings 9–40% away from the highest thermocouple temperatures, in both directions: 592 °C measured against 739 °C read, and 705 °C against 583 °C. One fire read higher than its thermocouple. Either the thermocouples missed the hottest char, or the reading carries an error of that size. So 716 °C is not a precise target.
- The wood is a passive solid. It does not pyrolyse, flame, glow or lose its surface. The extra heat stands in for a fire; it is not a fire model.
- The 50 fragments' individual values (supplementary Table S4) were not retrieved, so it is not known whether outer and inner fragments differ.

## Checks

- The rerun wood model matches [regional.py](../el-rosario/regional.py) peaks within 0.005 °C, which is that script's rounding.
- An oven history at 716 °C, fed back in, reads 716.0 °C at 100 and 300 kJ/mol.
- Every pulse reads below its own peak, as finding 2 requires.
- Halving the grid spacing changes the side-on, 30% moisture reading by 0.5 °C at 200 kJ/mol.
- The results file was produced on two machines, the user's linked computer and the cloud workspace, with the same SHA-256.

## Next

- Per-fragment Raman values (Santa Catharina et al. 2022, Table S4), to see whether outer and inner fragments differ.
- Char layer thickness on the El Rosario trunks, measured from the original bark.
- A laboratory test that links the two: wood heated with a debris-style pulse in a cone heater, then read with the same Raman calibration.
- An activation energy for Raman ordering of charcoal, from oven series at several times and temperatures.
