# Chicxulub round 2: ejecta arrival, ground heating and the missing gravity high

16 December 2026. AI-assisted, preliminary, not peer reviewed. Follows [Report 01](REPORT-01.md). These are reduced calculations and nothing is fitted. The only field data used is the M0077A core density table. `python chicxulub/check.py` reruns everything in this report and in Report 01.

## Findings

1. **Ejecta adds a timing constraint at Tanis.** Millimetre-size spherules reach the top of the atmosphere 13–25 minutes after impact, but falling one by one they need another 34 minutes to 3 hours to reach the ground. A surge that buried falling spherules therefore came well after the first seismic waves, unless the spherules fell collectively.
2. **The 1 cm slab in GEX03 overstates deep heating and hides the surface peak.** With conduction, the ground a few centimetres down stays much cooler.
3. **The v0.2 crater model lacks a central gravity high mainly because of its melt density.** Two changes bring back a high of about the right size, but adding the crustal uplift that seismic data require then overshoots it. The fit is not unique.

## 1. Ejecta arrival at Tanis (GEX05)

[Script](ejecta-arrival.py) · [Results](ejecta-arrival-results.json)

The flight is an exact Kepler arc over 3,050 km. It was checked against a separate numerical orbit. [DePalma et al. 2019](https://doi.org/10.1073/pnas.1817407116) published times for the same distance, which the calculation was not tuned to:

| Launch angle | This calculation, min | Published, min |
|---:|---:|---:|
| 30° | 13.0 | 13 |
| 60° | 25.0 | 25 |
| 70° | 38.7 | about 38 |
| 79° | 113 | about 120 |

Those times end at the top of the atmosphere. The second stage lets one solid sphere (2,700 kg/m³) fall from 70 km at its local terminal speed:

| Diameter, mm | Fall, min | On the ground after a 45° launch, min |
|---:|---:|---:|
| 0.3 | 175 | 192 |
| 0.5 | 94 | 112 |
| 1.0 | 46 | 64 |
| 1.4 | 34 | 51 |
| 3.0 | 19 | 36 |

Most Tanis spherules are 0.3–1.4 mm. Compared with published seismic arrivals at 6, 10 and 13 minutes:

- The largest common size, 1.4 mm, lands 47–59 minutes after impact for launches at 30–60°. That is at least half an hour after the last of those seismic arrivals.
- A 1 mm grain lands at 59–71 minutes, at the start of the 1–2 hour window that LeVeque et al. infer.
- Single grains smaller than about 0.46–0.50 mm (45° and 60° launches) are still in the air at 2 hours. Finding 0.3 mm grains in a deposit laid down within 2 hours would need collective fall, a longer deposition time, or a different source for those grains.

**Limits.** [Goldin's simulations](https://repository.arizona.edu/handle/10150/195889) found that spherules sink through the lower atmosphere as plumes, faster than single grains, so these fall times are closer to upper limits. Hollow or lighter grains fall more slowly: at 2,000 kg/m³, a 1 mm grain takes 56 minutes. The atmosphere is modern. Modern rotation shortens the 30–60° flights by 0.3–1.3 minutes. DePalma et al. define arrival as reaching the top of the atmosphere above Tanis, so the fall time is additional ([Report 03](REPORT-03.md)).

**Test.** Grain size through the Tanis deposit should separate the two cases. Single-grain fall predicts coarse grains first and fine grains later. Collective fall predicts mixed sizes from the start.

## 2. Ground heating with conduction (GEX06)

[Script](soil-heating.py) · [Results](soil-heating-results.json)

The two pulses are the same as in GEX03, now applied to ground that conducts heat downward. The no-loss case matches the exact solution to 0.05%.

| Pulse | GEX03 1 cm slab | Surface at pulse end | Peak at 1 cm | Peak at 5 cm | Peak rise falls to 10 K at |
|---|---:|---:|---:|---:|---:|
| 5 kW/m², 3 min | +54 K | +31 to +104 K | +13 to +28 K | +3 to +4 K | 1.4–2.5 cm |
| 10 kW/m², 20 min | +360 K | +144 to +301 K | +106 to +189 K | +35 to +48 K | 12–17 cm |

Ranges span illustrative wet, intermediate and dry soils; they are not confidence intervals. For these pulses, burial by roughly 2 to 17 cm limits warming to 10 K. That bears on the survival of burrowing animals and buried seeds.

**Limits.** Boiling water, evaporation, plants, litter and fire are left out, so moist ground above about 100 °C is overestimated. The pulses are still prescribed. [Johnson et al. 2026](https://doi.org/10.1029/2026JG009837), which was not in the register, argues that fine dust raises the surface flux well above the earlier estimate of at least 5 kW/m². Its flux curve should replace these pulses.

## 3. Why v0.2 has no central gravity high

[Script](../modern-model/gravity-attribution.py) · [Results](../modern-model/gravity-attribution-results.json)

Gravity adds linearly, so the radial v0.2 profile splits exactly by material. Values are in mGal:

| Material | Centre, 0–10 km | Ring, 35–45 km | Centre minus ring |
|---|---:|---:|---:|
| Melt | −35.9 | −4.2 | −31.6 |
| Sediment cover | −17.8 | −8.7 | −9.1 |
| Suevite | −3.7 | −3.8 | 0.0 |
| Mantle | +2.1 | −2.1 | +4.2 |
| Damaged rock | −11.0 | −30.1 | +19.2 |
| **Total** | **−66.3** | **−48.9** | **−17.5** |

The observed contrast is about +11 mGal ([Rae et al. 2019](https://doi.org/10.1029/2019JE005929), as recorded in the repo). Two v0.2 assumptions cause most of the gap:

- **Melt density.** v0.2 applies the density of porous melt rock from the peak-ring core (2,315 kg/m³) to the whole 2.5 km central sheet, a contrast of −385 kg/m³. Earlier models used −100 to −150.
  The full core table shows why this matters ([script](../modern-model/mad-by-unit.py)). The 22 melt samples have a median density of 2,343 kg/m³, close to the v0.2 value, but also a median porosity of 21%. The same rock with 5% porosity would be about 2,596 kg/m³. The −125 contrast corresponds to about 6% porosity. So the question is whether the thick central sheet is as porous as the thin melt layer on the peak ring.
- **Central burial.** v0.2 uses 1.65 km of cover at the centre, while [two-stage-reconstruction.md](../two-stage-reconstruction.md) gives about 1 km.

| Change to v0.2 | Centre minus ring, mGal |
|---|---:|
| None | −17.5 |
| Cover of 1 km at the centre | −11.7 |
| Melt contrast of −125 kg/m³ | +3.9 |
| Both | +10.7 |
| Both, plus uplift (local density law) | +19.1 |
| Both, plus uplift (Brocher density law) | +30.4 |

The +10.7 result is not a validated model. It is one of nine cases, it leaves out an uplift that is independently supported, and its absolute values are still about 18 mGal lower than the observed profile. With the uplift included, matching the contrast needs lighter melt, less ring damage or a smaller uplift contrast. Gravity alone cannot choose between them. Density or porosity logs from the central wells could.

## Corrections made in this round

- The impact-age entries cited [10.1126/science.1233948](https://doi.org/10.1126/science.1233948), which is Pälike's commentary "Impact and Extinction". Renne et al. 2013 is [10.1126/science.1230492](https://doi.org/10.1126/science.1230492). The ages themselves were not changed or rechecked. The 40 DOIs checked, out of about 85 in the project, all resolve to real papers, and this was the only wrong match found.
- Report 01 gives 2.54–4.21 hours as reference ocean travel times to 3,000 km. Published estimates for a real tsunami path to Tanis are far longer: at least 18 hours (DePalma et al.) or much more than 10 hours (LeVeque et al.). The conclusion that a direct tsunami is too slow gets stronger.
- Status notes saying that the Python scripts and the Node command line had not been run are updated. They now have been, and they reproduce the committed numbers.

## Next

1. Read the DePalma supplement for grain size by height in the deposit.
2. Get the flux curve from Johnson et al. 2026 and rerun GEX06 with it. Partly done in [Report 06](heat-pulse/README.md), with the 2009 curves that paper builds on.
3. Find density or porosity measurements of the central melt sheet (wells C-1 and S-1) before changing the crater model again.
