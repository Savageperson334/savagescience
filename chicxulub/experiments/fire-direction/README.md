# Can fire evidence show which way the asteroid came? (Report 08, GEX11)

17 December 2026. AI-assisted, preliminary, not peer reviewed. [Report 07](../heat-pulse/DIRECTION.md) found that heat from falling debris should be one-sided. This checks whether the evidence for fires is one-sided too.

[Script](fire-direction.py) · [Sites](sites.csv) · [Results](fire-direction-results.json)

![Travel directions that fit the fire evidence](fire-direction.png)

## Findings

1. **Travel toward the northeast fits the fire evidence worst.** It puts El Rosario, in Baja California, 109–112° off the path and so behind the impact, where falling debris should be too weak to light plants. Yet tree trunks there were charred on the outside.
2. **Southwest or northwest depends on one disputed question: did inland North America burn?**

| Asteroid travelled toward | El Rosario is | Inland sites are | Fits if inland did not burn | Fits if inland burned |
|---|---|---|---|---|
| Southwest ([Collins et al. 2020](https://doi.org/10.1038/s41467-020-15269-x)) | 68–71° off | 99–114° off | **Yes** | No |
| Northwest ([Schultz & D'Hondt 1996](https://digitalcommons.uri.edu/gsofacpubs/1183/)) | 19–22° off | 9–24° off | No | **Yes** |
| Northeast (Hildebrand et al. 1998) | 109–112° off | 66–81° off | No | No |

3. **The two readings allow separate ranges.** If the inland sites did not burn, the asteroid travelled toward 204–233° (south-southwest to southwest). If all of them did, 249° round through north to 25°. In between, the southern sites would burn and the northern ones would not.
4. **Superseded by [Report 12](../heat-pulse/UPRANGE.md):** heat just behind the impact is not negligible, which narrows the southwest fit to 191–219°, and only under a steep fall-off. Earlier text: **The southwest fit no longer has a gap.** An earlier version noted that the heat curve for El Rosario's angle had not been read. [Report 11](../heat-pulse/FULL-CURVES.md) now has it: a peak of 44 kW/m², enough to char trunks.

## The dispute about the inland sites

Six sites from Colorado to Saskatchewan have little charcoal in the boundary layer.

- **Did not burn:** [Belcher et al. 2003](https://doi.org/10.1130/G19989.1) and [2009](https://doi.org/10.1073/pnas.0813117106) found charcoal below normal levels and plenty of uncharred plant matter.
- **May have burned:** [Robertson et al. 2013](https://doi.org/10.1002/jgrg.20018) and [Morgan et al. 2013](https://doi.org/10.1002/2013JG002428) say the layer settled so fast that its charcoal is diluted. Corrected for that, Robertson et al. see an excess. Morgan et al. see nothing unusually low.

A rough check shows how both can look right. Robertson et al. give 1.75% charcoal in the layer against 16.3% in the rock around it. For a 1.5 cm layer, that is the charcoal of 3–32 ordinary years, at assumed normal rates of 0.5–0.05 mm a year. That is a great deal if it fell in days, but little if it took decades. Either way the total is the same, and [Report 09](BURN-SHARE.md) uses it to estimate how much land burned: probably only part.

## How the test works

One rule from [Morgan et al. 2013](https://doi.org/10.1002/2013JG002428) was applied at every whole degree of travel direction. Within 90° of the path, debris heat can light dry litter: the [published curves](../heat-pulse/FULL-CURVES.md) peak at 23–56 kW/m² out to 4,000–5,000 km. Behind that, the authors say it cannot. Distances match published ones: 2,281–3,461 km for the inland sites against 2,300–3,580, and 2,517 km for El Rosario against 2,500, once the opening of the Gulf of California is undone.

## Limits

- **This does not settle the direction.** It rests on two areas, only 30–45° apart as seen from the crater.
- **The fireball could have lit El Rosario directly.** Published estimates of its reach run from about 1,250 to 3,000 km. If it did, the site says nothing about direction, and finding 1 falls. See the separate [El Rosario study](../el-rosario/README.md) for that site's timing and temperatures.
- **The 90° edge is approximate and matters.** No curve is shown past 90°, and Colorado is only 99° off a southwest path. The zones are for a 45° impact. Wet or living plants are harder to light.
- Site coordinates are modern and approximate, and travel directions are compass points, not degrees.
- Soot and chemical burn markers at marine sites worldwide ([compiled by Lyons et al. 2020](https://doi.org/10.1073/pnas.2004596117)) were left out. They can travel far, and some come from rock burned at the crater.
- The 2003, 2013 and 2015 papers were read only as abstracts, excerpts or automatic summaries. The El Rosario paper was read through an automatic summary of its full text.

## Next

1. ~~Find how fast the boundary layer formed.~~ Done in [Report 09](BURN-SHARE.md): speed does not settle it. The usual time between fires matters more.
2. Expand geographic coverage with the [wood-heat catalogue](../../reference/wood-heat/README.md). In particular, El Mimbral and Mussel Creek are transported charcoal/wood prospects; obtain original source-area and burial-time constraints before including them in a direction fit. The catalogue also tracks Tanis, inland profile overlaps, and distant leads. Its modern coordinates are not paleocoordinates, and its 20 records are not 20 independent observations. Further south/east land sites remain a priority.
