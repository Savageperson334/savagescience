# Report 16 (GEX19): does the site register point to a direction?

20 December 2026. This is the first test of the [site register](../../reference/site-register/README.md) against impact direction. It uses the two types with something to test: shocked quartz and fire. Run with `python site_direction.py > site-direction-results.json` (NumPy only).

## Shocked quartz: a weak lean to the northeast, not significant

**One like-for-like quantity.** The test uses the mean size of shocked quartz grains measured by SEM in Morgan et al. (2006) Table 3. The land and ocean-drilling samples were measured the same way, which gives 13 sites with grains, or 10 localities once sites within 300 km are merged. The optical counts are left out, because they come from different sample masses and fractions. Distances and bearings are the register's 66 Ma crater-frame values.

**Model.** log₁₀(size) = a + b·log₁₀(distance) + c·cos(bearing − θ), with c ≥ 0, so θ is the direction in which grains are larger at a given distance. Ejecta models put more and coarser material downrange, so θ is read as the asteroid's travel direction.

| Test | n | Best θ | Downrange / uprange size | Variance explained by direction | Permutation p | ΔAIC |
|---|---:|---:|---:|---:|---:|---:|
| Sites, mean grain | 13 | 38° | 1.45 | 0.20 | 0.38 | +1.1 |
| Localities, mean grain | 10 | 44° | 1.45 | 0.19 | 0.53 | +1.8 |
| Sites, largest grain | 13 | 19° | 1.82 | 0.29 | 0.23 | −0.4 |
| Localities, largest grain | 10 | 18° | 1.63 | 0.23 | 0.46 | +1.4 |

Permutation p comes from 5,000 shuffles of bearings among sites, with distances kept. ΔAIC above zero means the direction term is not worth its two extra parameters.

![Shocked-quartz size against distance, and misfit against assumed direction](quartz-direction.png)

**a.** Mean SEM grain size against 66 Ma distance, log axes, by sector. The grey line is the distance-only fit. **b.** Misfit against assumed downrange direction, as n·ln(RSS) minus its minimum. Circles mark the three published travel directions. Where the fitted c would be negative, the direction adds nothing and the misfit equals the distance-only fit (the flat top).

- **Grains shrink with distance,** as expected: the size slope is −0.36 in log–log for the mean.
- **The four best fits point northeast (18–44°).** The site-mean leave-one-out fits range across north and include 104° and 352°. The directional term has weak support (permutation p = 0.23–0.53). AIC favors distance alone in three of four fits. The saved 0° and 359° endpoints straddle north. The four profiles include 72–154 of the 360 bearings at the chosen cutoff. See the [angular audit and reproducible calculation](../../REVIEW-2026-12-20.md#shocked-quartz-and-the-north-crossing).
- **On this data, southwest and northwest fit no better than no direction at all,** 2.9 units worse than northeast. That is a weak preference, not evidence against them.
- **The sites cannot separate distance from direction.** Northwest sites are all near (2,300–3,500 km) and northeast sites far (6,600–7,900 km). The southwest has only two, both very far (ODP 803, Woodside Creek), and the smallest grains come from one Pacific site (ODP 1209, 20 µm). A direction signal and a distance signal look alike here.
- **The number of grains examined differs** from 16 to 1,360 per site. That affects the largest grain more than the mean, which is why the mean is the main test.

## Fire: the register adds no new test yet

Of 50 fire records, only 11 are charcoal or charred wood. The other 39 are soot, PAH, cenospheres and fullerenes, which can come from the crater's own hydrocarbon-rich rock (Lyons et al. 2020), so they do not show local burning. Of those 11, 7 are usable: inside the 2,000–8,000 km range of the heat model, and recorded as found or below background. All 7 lie between 289° and 337°, northwest of the crater. They are the same sites as Reports 14–15, so the fire result there stands unchanged. At 16 sites Lyons et al. report "soot or charcoal" together. Separate charcoal measurements at the European sites (6,600–7,900 km, northeast) would add the first fire test outside the northwest sector.

## What this changes

[DIRECTION-SYNTHESIS.md](../../DIRECTION-SYNTHESIS.md) leaned southwest, on fire evidence from one sector. Shocked quartz, the one other measurable direction signal in the register, leans the other way, northeast, but too weakly to count. Neither is decisive. Both are limited by where the sites are, not by the models. What would help most:

1. Shocked-quartz sizes by SEM at sites southwest and southeast of the crater at 3,000–8,000 km, to break the link between distance and direction.
2. Charcoal, separate from soot, at the European and South Atlantic sites.
