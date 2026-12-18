# The full heat curves reverse one conclusion (Report 11, GEX14)

17 December 2026. AI-assisted, preliminary, not peer reviewed. Figures 4 to 6 of [Morgan et al. 2013](https://doi.org/10.1002/2013JG002428) are now available, supplied as images by the project owner. They include the 60–90° curves that Reports 07 to 09 lacked.

[Script](full-curves.py) · [Curves](morgan-curves.csv) · [Results](full-curves-results.json)

![Heat by direction, and trunk temperatures](full-curves.png)

## Findings

1. **Heat to the side of the asteroid's path is nearly as strong as heat ahead of it.** At 2,000–2,500 km, the 60–90° curve peaks at 44 kW/m² against 56 straight ahead. It lasts longer and delivers more total heat (3.0 against 2.3 MJ/m²).
2. **Falling debris could have charred the El Rosario trees on a southwest path.** Report 09 said it probably could not. That was wrong: it relied on a 2011 abstract that gave under 20 kW/m² away from the path. The full paper replaces that figure.
3. ~~The southwest path now fits both areas without a gap.~~ Corrected in [Report 12](UPRANGE.md): just behind the impact, Colorado would still get 11–30 kW/m² on a straight-southwest path. An unburned interior fits only a more southerly path, and only if heat falls off steeply.
4. **Tanis on a northwest path gets about 55 kW/m².** The curves for nearer and farther sites agree at that angle (56 and 55), so the distance of Tanis no longer matters much.

| Trunk surface at 60–90° off the path | Dry | 30% moisture | 100% moisture |
|---|---|---|---|
| 2,000–2,500 km curve, highest temperature | 495 °C | 413 °C | 316 °C |
| Time to reach 300 °C | 41 s | 52 s | 74 s |
| 4,000–5,000 km curve, highest temperature | 384 °C | 314 °C | 229 °C |

El Rosario was about 2,500 km away, at the edge of the nearer curve's range. Wood starts to char at roughly 300 °C. Two millimetres in, only dry wood reaches that, which fits trunks charred on the outside.

## How sure is this?

| Change to the nearer 60–90° curve | Scale | Dry | 30% moisture | 100% moisture |
|---|---|---|---|---|
| Steeper 60° impact | 0.64 | 370 °C | 276 °C | 189 °C |
| Three particle sizes | 1.32 | 580 °C | 512 °C | 404 °C |
| Particle size and speed change with time | 1.63 | 647 °C | 588 °C | 493 °C |

- **A steep impact weakens the case.** [Collins et al. 2020](https://doi.org/10.1038/s41467-020-15269-x) favour 45–60°. At 60°, damp wood would fall just short of charring.
- These scales come from curves straight ahead of the asteroid. The paper's figures show no side-on curve for these cases, so applying them at 60–90° is an assumption.
- The model brings trunk surfaces to 316–495 °C. Charcoal at the site records 395–1,022 °C, so local flames may still have added heat. See the [El Rosario study](../el-rosario/README.md).
- **The edge at 90° is sharp and untested.** No curve is shown past 90°. Colorado is only 99° off a southwest path, so it may have had more heat than "behind the impact" suggests.

## Where the numbers come from

Nine curves are for a 45° impact: three distances by three angles. Eight of these were read, one value every 5 seconds. The far 0–30° curve was skipped because it crosses the figure's labels. Two 60° impact curves were read as well. The near 0–30° curve matches the one read earlier from the 2013 conference abstract: peak within 0.5 kW/m², total heat within 1%. Reading error is about 0.2 kW/m² and 1 second. The figures themselves are not stored here. The wood model is the one in [REGIONAL.md](../el-rosario/REGIONAL.md), which used the 0–30° curve as a stand-in.

## Next

1. ~~Find the paper's numbers for sites behind the impact.~~ Done in [Report 12](UPRANGE.md), from its mass flux chart.
2. Compare charcoal at the southern and northern inland sites. Travel toward 234–248° would heat Colorado but not Saskatchewan.
