# Heat at Tanis depends on the asteroid's direction (Report 07, GEX10)

17 December 2026. AI-assisted, preliminary, not peer reviewed. [Report 06](README.md) used one heat curve for any distant site. This asks what changes when direction from the crater is included.

[Script](direction.py) · [Curves](direction-curves.csv) · [Results](direction-results.json)

![Heat pulses by direction, and proposed travel directions](heat-direction.png)

## Findings

1. **Tanis has no single heat value yet.** It lies at a bearing of 338° from the crater (north-northwest). Whether that is ahead of the asteroid or behind it depends on a direction that is still debated.

| Asteroid travelled toward | Proposed by | Tanis is | Published heat there |
|---|---|---|---|
| Southwest | [Collins et al. 2020](https://doi.org/10.1038/s41467-020-15269-x) | 113° off, behind | 3–17 kW/m² peak, estimated in [Report 12](UPRANGE.md) |
| Northeast | Hildebrand et al. 1998, as described by Collins et al. | 67° off, to the side | 23–44 kW/m² peak, from the [full curves](FULL-CURVES.md) |
| Northwest | [Schultz & D'Hondt 1996](https://digitalcommons.uri.edu/gsofacpubs/1183/) | 23° off, ahead | About 55 kW/m² peak, from curves for nearer and farther sites |

2. **The best-supported direction gives weaker heat at Tanis:** 3–17 kW/m², against about 55 for northwest travel ([Report 12](UPRANGE.md)). Collins et al. prefer travel toward the southwest. Over that whole 45° compass sector, Tanis stays behind the impact (90–135° off). Their conclusion holds only if the crater's lopsided shape was caused by the impact direction.
3. **A fierce pulse is not a deep one.** The pulse ahead of the asteroid peaks at 56 kW/m² but lasts about a minute, and carries less total heat than the 2009 no-dust curve (2.3 against 5.8 MJ/m²).

| | Near, ahead | Far, 30–60° to the side |
|---|---|---|
| Distance (km) | 2,000–2,500 | 7,000–8,000 |
| Peak heat (kW/m²) | 56 | 10 |
| Total heat (MJ/m²) | 2.3 | 3.0 |
| Minutes above 8 kW/m² | 1.1 | 2.8 |
| Surface warming, wet to dry soil (°C) | 128–407 | 60–189 |
| Depth where warming stays under 10 °C (cm) | 4–5 | 5–7 |

## Where the numbers come from

The pulses were read from Figure 1 of [Morgan et al. 2013, EPSC abstract 586](https://meetingorganizer.copernicus.org/EPSC2013/EPSC2013-586-1.pdf), for a 45° impact. The same abstract supplies the statement about sites behind the impact, which it defines as 90–180° from the travel direction. The [full paper](https://doi.org/10.1002/2013JG002428) was not read for this report. The ground model holds the supplied energy, and a finer grid gives the same surface peaks to the nearest degree.

## Limits

- **No curve was made for Tanis**, at about 3,050 km. Ahead of the impact, the 2,000–2,500 km and 4,000–5,000 km curves both peak near 55 kW/m², so its distance matters little. See [Report 11](FULL-CURVES.md).
- Schultz & D'Hondt proposed a 20–30° impact, but the curves are for 45°. Collins et al. rule out angles under 30°.
- Sources give compass points, not degrees. Each was treated as the middle of a 45° sector. For travel toward the northwest, that puts Tanis 0–45° off.
- The curves are heat at the ground, with absorption by the lower air already included. The [El Rosario study](../el-rosario/REGIONAL.md) confirmed this in the full paper. An earlier version of this report said it was unclear.
- These curves leave out the fine dust studied by [Johnson et al. 2026](https://doi.org/10.1029/2026JG009837).
- The antipode keeps the generic value from Report 06. These curves stop at 8,000 km.

## Next

1. ~~Extract the 60–90° curve and the 4,000–5,000 km curves.~~ Done in [Report 11](FULL-CURVES.md).
2. Compare with charcoal records on either side of the crater. If heat was one-sided, fires should be too. This would test the impact direction with evidence from outside the crater. Started in [Report 08](../fire-direction/README.md).
