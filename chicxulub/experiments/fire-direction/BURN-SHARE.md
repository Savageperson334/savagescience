# How much burned, and what charred El Rosario? (Report 09, GEX12)

17 December 2026. AI-assisted, preliminary, not peer reviewed. This combines two lines of work: the [fire and direction test](README.md) and the separate [El Rosario study](../el-rosario/README.md) with its [regional model](../el-rosario/REGIONAL.md).

[Script](burn-share.py) · [Results](burn-share-results.json)

## Findings

1. **The inland charcoal points to partial burning, not a continent-wide fire.** The boundary layer holds as much charcoal as 2–36 ordinary years. If the land normally burned every 70–130 years, as boreal forest has in recent history, that allows at most 2–51% of it to have burned. Everything could have burned only if fires normally came back within 2–36 years.
2. **How fast the layer settled does not change that total.** Report 08 said settling speed would decide the question. That was wrong. Speed decides whether charcoal arrived faster than usual. How much land burned depends on the total, and on how often the land normally burned.
3. **Corrected: falling debris could have charred the El Rosario trees on a southwest path.** This report first said the opposite, using a [2011 abstract](https://www.lpi.usra.edu/meetings/metsoc2011/pdf/5163.pdf) that gave under 20 kW/m² away from the path. The full 2013 paper gives 44. [Report 11](../heat-pulse/FULL-CURVES.md) has the details.
4. **On balance this leans toward southwest travel.** That path now explains both areas without another heat source. Northwest travel would put the inland sites under the fiercest heat, where dry litter caught fire in every lab trial. Partial burning fits that poorly. It does not rule it out.

![Burning implied by charcoal at inland sites](burn-share.png)

The shaded band covers the slowest and fastest combinations of inputs, not a confidence interval. All the charcoal is credited to the impact, so each edge is an upper bound for its inputs.

## Comparing the two El Rosario studies

| Question | This work (Report 08) | El Rosario study | Agreement |
|---|---|---|---|
| Distance from the crater, Baja California moved back 300 km | 2,517 km | 2,542 km | Yes; published value about 2,500 |
| Angle off a southwest path | 68° | 67° | Yes |
| Angle off a northwest path | 22° | 23° | Yes |
| Heating of dry wood, same inputs | GEX06 ground model | Wood model | Within 1 °C at every depth checked |
| Is the 2013 heat curve at ground level? | Said unclear | Yes, stated in the full paper | Corrected here |
| Curves for 60–90° off the path? | Said none found | They exist in Figure 4 | Now read, in [Report 11](../heat-pulse/FULL-CURVES.md) |

The two distances differ slightly because the studies moved Baja California back along slightly different bearings. The El Rosario study adds what this work lacked: charcoal temperatures, wave arrival times and wood moisture. Both use the same source paper for the site, so their agreement on geometry checks the arithmetic, not the geology.

## Where the numbers come from

| Input | Value | Source |
|---|---|---|
| Charcoal in the layer and in the rock around it | 1.75% and 16.3% | [Robertson et al. 2013](https://doi.org/10.1002/jgrg.20018) |
| Layer thickness | 1.5 to 2.35 cm | [Belcher et al. 2015](https://doi.org/10.1144/jgs2014-082); [Kaskes et al. 2025](https://doi.org/10.1029/2024GC012151), Raton Basin |
| Normal build-up | 14 to 142 years per cm | [Clyde et al. 2016](https://www.geo.vu.nl/~smit/georeis_USA_2025/files/clyde2016epslJohnson.pdf), Denver Basin: 142 at the boundary, about ten times faster long term |
| Settling time of the layer | about 1 hour for the lower part, under 20 years for the dust | Kaskes et al. 2025 |
| Recent time between boreal fires | 70 to 130 years | [Alaskan forest study](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12511247/) |

## Limits

- **No fire interval is known for these sites.** The boreal figure is only a comparison. Late Cretaceous forests were warmer and may have burned more often.
- The method assumes an impact fire leaves as much charcoal at a site as a normal fire. Very hot fires can destroy charcoal, which would hide some burning.
- Charcoal washed in later would sit above the layer. Belcher et al. report low charcoal in the lowest rocks above it as well.
- Build-up rates come from one basin and are applied to all six sites.
- The script's charring thresholds (25, 38 and 55 kW/m² for dry, damp and wet wood) assume the short pulse ahead of the asteroid. The longer 60–90° pulse chars wood at a lower peak, as Report 11 shows.
- The charcoal, thickness and fire-interval papers were read through abstracts, excerpts or automatic summaries.

## Next

1. ~~Extract the 60–90° curve.~~ Done in [Report 11](../heat-pulse/FULL-CURVES.md). It reversed finding 3.
2. Find an estimate of normal fire frequency in the latest Cretaceous of the western interior, for example from charcoal peaks in coal.
