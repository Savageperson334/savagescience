# Chicxulub first-day timeline (Report 05)

17 December 2026, updated 19 December. AI-assisted, preliminary, not peer reviewed. This is a first version of item 2 in the [roadmap](../../ROADMAP.md): when each hazard reaches Tanis and the antipode, the point exactly opposite the impact.

[Script](timeline.py) · [Table](timeline.csv) · [Results](timeline-results.json)

![First-day timeline for Tanis and the antipode](first-day-timeline.png)

Solid marks are calculated or published times. Hatched or open marks depend on a condition. Arrows start when an effect begins and have no known end. An asterisk marks a strength that is conditional or not specific to the site.

## Findings

1. **We know when, but mostly not how strong.** All 20 rows have a time. Only one has a strength for its own site: ground motion at the antipode, from a published model. Heat at Tanis peaks at 3–17 kW/m² if the asteroid travelled southwest and 44–55 kW/m² if northwest ([Report 12](../heat-pulse/UPRANGE.md)). The lower northwest value is Report 12's fit across angles, the upper the published curve for Tanis's angle band. Heat at the antipode has a peak of 5.8–18.6 kW/m² from a [model of a generic distant site](../heat-pulse/README.md).
2. **At the antipode, shaking and heat arrive almost together.** The focused surface waves arrive 83–95 minutes after impact. Ejecta launched at 30–45° starts arriving at 93 minutes.
3. **Earth's rotation matters for the far side.** While ejecta is in flight, the ground below it turns. For a 30° launch this cuts the flight from 131 to 93 minutes, and for 40° from 504 to 145.
4. **At Tanis, the heat and the surface waves start within minutes of each other**, at about 13 minutes. The air pressure wave follows at about 2.7 hours.
5. **Whether litter at Tanis caught fire depends on the direction.** On a northwest or northeast path, dry litter flames 44–71 s after the heat arrives, 13.7–14.2 minutes after impact ([Report 14](../ignition/README.md)). On a southwest path it stays unlit. Tanis is the one site where the leading proposals predict opposite outcomes, so a charcoal record there would test them directly ([direction summary](../../DIRECTION-SYNTHESIS.md)).

## How the times were found

| Hazard | Method | Check |
|---|---|---|
| Seismic | Standard modern Earth model (iasp91); surface waves at an assumed 3.5–4.0 km/s | Tanis: 5.8, 10.5 and 12.7–14.5 min, against a published 6, 10 and 13; a second Earth model ([ak135](../mechanical/README.md)) gives 5.8 and 10.4 min, and 20.2 min at the antipode, as here |
| Ejecta | Ballistic flight from [GEX05](../REPORT-02.md), with rotation for the antipode | Tanis matches the published 13–25 min; the antipode solution matches a separate orbit integration |
| Spherules landing | Single-grain fall from 70 km | None; collective fall would be earlier |
| Air wave | 318.2 ± 6 m/s, [observed after the 2022 Tonga eruption](https://doi.org/10.1038/s41586-022-05012-5) | None for Chicxulub |
| Litter ignition | Report 14's fuel, fitted to measured ignition of pine needles, under Tanis's heat on each proposed path | Fuel predicts 42–51 s for the lab copy of the debris pulse, against 44 and 47 measured |
| Tsunami | Shortest water path, [GEX07](../REPORT-03.md) | Published minimum of 18 h to Tanis |

## Limits

- **Launch angle controls the antipode result.** Ejecta launched below 30° arrives sooner: 65 minutes at 20°, and about 41 minutes at the limit of a grazing launch. Launches steeper than 45° arrive later or escape.
- The antipode is a point on the 66 Ma map (25.2°S, 108.4°E), in or beside the ocean. Its position carries the uncertainty of that map.
- The air wave uses a modern far-field speed. A strong blast starts faster than sound, so the front could arrive earlier.
- The antipode ground motion (about 4 m and 0.2 m/s) is from [Meschede et al. 2011](https://doi.org/10.1111/j.1365-246X.2011.05170.x). It assumes one impact momentum, 3 × 10¹⁹ N s, and was read through an automatic summary of the paper.
- That paper says the shaking could excite local sea waves near the antipode. If so, they would arrive more than a day before the direct tsunami. This is a possibility, not a result.
- Modern rotation and a modern Earth model are used. Neither should change the order of events.

## What this means for the data query layer

Each row needs: site, hazard, event, start, end, how the time is known, strength, how the strength is known, method, comparison and sources. Keeping time and strength as separate claims matters most, because their evidence is so different.

## Next: fill the strength column

1. **Heat:** values by direction are in, from [Reports 06–12](../heat-pulse/UPRANGE.md). Next, the authors' own curves behind the impact, which would replace Report 12's two estimates for a southwest path.
2. **Tsunami height at the antipode:** read it from the published Range et al. simulation output.
3. **Ground motion at Tanis:** scale from Meschede et al. if their source files can be obtained.
4. **Air pressure:** find a published Chicxulub blast model. Do not scale up from Tonga.
