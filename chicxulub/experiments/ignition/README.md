# Report 14 (GEX17): when falling-debris heat lights dry litter

18 December 2026. AI-assisted, preliminary, not peer reviewed. [Script](ignition.py) · [Results](ignition-results.json) · [Figure](ignition.png). Run `python chicxulub/experiments/ignition/ignition.py` (NumPy; add `--figure ignition.png` for the figure, which needs Matplotlib) and compare stdout with the results file.

![Litter ignition by heat curve and travel direction](ignition.png)

**a.** Seconds to flame under steady heat for the four fitted fuels (solid: fitted to 35 s at 30 kW/m²; dashed: 50 s), with the NIST pine-needle measurements (triangle: "under 30 s" at 35 kW/m², not used in the fit). **b.** Each published heat curve (Morgan et al. 2013, 45° impact unless marked 60°): its peak (filled dot: litter lights in all four fits; open: in none) and the lowest peak at which its shape lights litter (bar, range over the fits). Dashed line: the 8 kW/m² rule of Reports 11–12. **c.** Travel directions in which El Rosario lights and the six inland sites either all stay unlit ("unburned") or all light ("burned"), for the low and high estimates of heat behind the impact from Report 12. Upper bar: new test, all four fits agreeing; lower grey bar: the old 8 kW/m² rule. The high estimate with the old rule allows no direction for an unburned interior. Shaded columns: the three proposed travel directions, ±22.5°.


**Update, Report 15:** the direction result holds with site positions from two plate models ([Report 15](../plate-frames/README.md)).

## The question

Reports 11 and 12 counted litter as lit wherever peak heat reached 8 kW/m², a figure quoted from Johnson et al. in Report 06. A peak says nothing about how long the heat lasts, and the strongest debris pulses last about a minute. Dry litter with no flame nearby needs much more. In NIST cone tests without a pilot flame, loblolly pine needles flamed after about 200 s at 15 kW/m², after 35–50 s at 30 kW/m², and in under 30 s at 35 kW/m² ([Pitts 2007, NIST TN 1481](https://nvlpubs.nist.gov/nistpubs/Legacy/TN/nbstechnicalnote1481.pdf), section 4.7.2). This report replaces the peak rule with a fuel model fitted to those times. It then checks the model against debris-style lab heating and reruns the direction test.

## Findings

1. **Dry litter needs a peak of 15–42 kW/m², not 8, and the figure depends on the pulse's length.** A long, weak pulse needs about 15 kW/m², the lowest steady heat that lights the fitted fuel (14.2–15.0). The short straight-ahead pulse near the crater needs 33–42 kW/m².

2. **The fitted fuel matches the lab test with debris-style heat.** Belcher et al. 2015 heated dry pine litter with a lamp copy of the strongest debris pulse, and it flamed after 44 and 47 s. The fit, which never saw those runs, predicts 42–51 s. Dry oak litter flamed sooner, after 34 and 35 s, which no fit reproduces: the fuel was fitted to pine needles.

3. **Every published curve within 4,500 km lights litter; the 7,500 km curves do not.** Flaming starts 39–155 s after the heat arrives. At 7,500 km, 30–90° off the path, the peaks are 7–10 kW/m², below the 15–16 their shapes need.

4. **A southwest path with an unburned interior now fits in both estimates of the heat behind the impact.** Report 12 found that pairing fit only directions toward 191–219° with the low estimate, and no direction at all with the high one. With the fitted fuel, an unburned interior fits travel toward 212–239° (low) or 199–223° (high). That covers 62% and 47% of the ±22.5° sector around the southwest proposal (Collins et al. 2020), against 38% and 0% before.

5. **The other two proposals are unchanged.** Travel toward the northeast leaves El Rosario unlit (4–22 kW/m²), against its charred trees. Travel toward the northwest lights every site, so it needs the interior to have burned.

6. **Tanis is not lit on a southwest path.** It gets 3–17 kW/m², short of what any fit needs. Colorado gets 11–30 kW/m²: unlit with the low estimate, lit with the high. Report 12 called that heat "enough to light grass"; for dry litter without a pilot flame, that holds only for the high estimate.

## Method

- **Fuel:** one thin element (a needle or leaf) heated through, absorbing 90% of the incoming heat and losing heat by radiation (emissivity 0.9) and convection. It flames when it reaches a set temperature. Heat capacity per area and that temperature are fitted to the NIST times at 15 kW/m² (200 s) and 30 kW/m² (35 s or 50 s), for convection coefficients of 10 and 25 W/m²/K. That gives four fits: 310–394 °C and 1,980–3,580 J/m²/K. The 35 kW/m² point checks them. The two fits tuned to 35 s at 30 kW/m² predict 28.5–28.7 s, inside "under 30 s"; the two tuned to 50 s predict about 41 s, too slow. All four are kept as a bracket.
- **Lab check:** the 0–30° curve at 2,000–2,500 km, which Belcher et al. reproduced with lamps, scaled to their 49 kW/m² lamp peak (as read in [REGIONAL.md](../el-rosario/REGIONAL.md)) and also left unscaled at 55.5 kW/m². Flaming times come from [el-rosario/inputs.json](../el-rosario/inputs.json), which takes them from [Belcher et al. 2015](https://doi.org/10.1144/jgs2014-082), Table 1.
- **Heat at each site:** the peak by distance and angle off the path from [Report 12](../heat-pulse/UPRANGE.md). Its pulse shape comes from the published curve for that angle band (0–30, 30–60, 60–90°) at the nearer of 2,250 and 4,500 km. Past 90° no curve is published, so the 60–90° shape is used.
- **Directions:** every whole degree. "Every fit" counts a site as lit only if all four fits light it; "any fit" (in the results file) if any one does. Site positions and the 300 km shift of El Rosario are those of Reports 08 and 12.

## What this cannot show

- The fuel was fitted to dead pine needles of one species. Grass was harder to light in the same tests: May tall fescue flamed only at 40 kW/m² and above, and not at 35.2. Live needles did not flame in Belcher et al. 2015. Damp or living fuel would need more heat than this, which would favour an unburned interior further.
- A single heated element ignores the litter bed's depth and packing, wind, and the self-heating that let needles at 15 kW/m² flame after a slow start.
- Behind the impact the pulse shape is assumed, and its peak carries Report 12's two estimates. The real pulse there may be longer and weaker.
- Flaming litter is not a fire that spreads. Report 13 showed that the El Rosario charcoal needed burning that lasted minutes.

## Checks

- Each fit reproduces its targets: 30 kW/m² within 0.2 s and 15 kW/m² within 0.5 s.
- Quartering the time step changes the flaming time by 0.05 s.
- Lighting never fails for a stronger copy of a pulse that lights at lower strength.
- The results file was produced on the user's linked computer and in the cloud workspace with the same SHA-256.

## Next

- A fit for grass and broadleaf litter, from cone tests on those fuels, since the Late Cretaceous interior was largely flowering plants and ferns.
- The 60–90° shape behind the impact needs a published curve; the authors' own uprange output would settle findings 4 and 6.
- Ignition gives where fires could start. Spread and burn-out from those starts would turn this into the burned share that the inland charcoal measures (Report 09).
