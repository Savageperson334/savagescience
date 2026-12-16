# Chicxulub round 4: spherule size and layer order at Tanis

16 December 2026. AI-assisted, preliminary, not peer reviewed. Follows [Report 02](REPORT-02.md), which proposed this test.

## Finding

**Spherules falling one by one do not explain the order of the Tanis layers.** If the published descriptions hold for the lower layer, most of the small spherules must have reached the ground faster than single grains can fall. Collective fall, where dense clouds of spherules sink together, is the leading explanation.

## The test (GEX08)

[Script](tanis-order.py) · [Results](tanis-order-results.json)

[DePalma et al. 2019](https://doi.org/10.1073/pnas.1817407116) describe two surge layers and report that:

- most spherules are 0.3–1.4 mm and occur throughout the deposit, so also in the lower layer (unit 1)
- fewer than 15 isolated spherules of about 3 mm sit in small pits at the contact between units 1 and 2, where they fell onto a soft surface

A grain cannot be buried before it lands, whatever moved it afterwards. So if a given size is in unit 1, the contact above is younger than that size's earliest landing. The 3 mm grains fall faster, so to land that late they must have flown for longer, which means a steeper launch. Ordinary ejecta launches at 30–60°.

| Size present in unit 1 | Earliest landing, min | Launch angle needed for a 3 mm grain at the contact |
|---:|---:|---:|
| 1.4 mm | 47 | 63° |
| 1.0 mm | 59 | 71° |
| 0.5 mm | 107 | 78° |
| 0.3 mm | 188 | More than 80° |

Two problems follow:

1. Every case needs a launch steeper than 60°. Normal ejecta of 3 mm would have landed 32–44 minutes after impact, before any of the smaller sizes.
2. Single 0.3 mm grains land after 188 minutes, outside the published limit of 2 hours for the surges.

Lighter grains (2,000 kg/m³) make both problems worse.

## Possible explanations

- **Collective fall.** Small spherules sink in dense clouds and arrive early. Rare 3 mm grains arrive separately, between surges. [Goldin's simulations](https://repository.arizona.edu/handle/10150/195889) support this kind of fall.
- **Steep, late ejecta.** DePalma et al. expect shocked quartz launched at 70–79° to arrive from 38 minutes to about 2 hours. The 3 mm grains could belong to that group. This does not solve the 0.3 mm problem.
- **A longer deposit.** If the layers took more than 3 hours to form, single-grain fall becomes possible again for the small sizes.

## The pits

A 3 mm grain lands at about 15 m/s. A simple drag estimate says a 3 cm pit needs very soft mud, with a resistance near 1,500 Pa, and an 8 cm pit needs mud that is almost fluid. That agrees with the published reading of a fresh, wet surface. The result depends strongly on the assumed drag, so treat it as an order of magnitude.

## Limits

- The paper's main text gives one size range for the whole deposit, not sizes for each layer. The test depends on small spherules really being present in unit 1.
- The descriptions were read through an automatic summary of the paper's full text, so check them against the paper before reuse.
- The fall model assumes solid spheres and a modern atmosphere. Grains changed to clay may not keep their original size.

## Correction

Report 03 suggested testing this with the Senel et al. grain-size workbook. That was wrong: it holds laser measurements of micrometre dust from the top of the deposit, not spherules. It is still useful for the dust-settling work (GEX02).

## Next

1. Get spherule sizes by layer from the DePalma et al. supplement (Figs. S14 and S15 cover amber and gills). The smallest size in unit 1 decides the test.
2. Estimate how fast a dense spherule cloud falls, to see whether it can deliver 0.3 mm grains in time.
