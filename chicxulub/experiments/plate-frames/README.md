# Report 15 (GEX18): the southwest result survives two plate models

19 December 2026. AI-assisted, preliminary, not peer reviewed. [Reconstruction](frames.py) · [Crater-frame positions](crater-frame.json) · [Direction test](plate-frames.py) · [Results](plate-frames-results.json) · [Figure](plate-frames.png).

![Directions that fit, by site geometry](plate-frames.png)

Travel directions in which El Rosario's litter lights and the six inland sites all stay unlit (upper bar, "interior unburned") or all light (lower grey bar, "interior burned"), for the low and high estimates of heat behind the impact (Report 12). Rows: the geometry of Reports 08–14, then PALEOMAP and Seton 2012, each with the two sets of modern inland coordinates in the repository. Shaded columns: the three proposed travel directions, ±22.5°.

## The question

Reports 08–14 placed every site at its modern coordinates, with one hand correction: El Rosario moved back 300 km toward 125° to undo the opening of the Gulf of California. The plate models added in [#18](../../reference/paleocoordinates/README.md) allow a real test of that geometry.

The frame matters. The proposed travel directions are read from the crater's own structure, so they are fixed in the rock of the crater's block. A site's direction as seen from the crater changes only if the site moved *relative to that block*; a rotation of everything together changes nothing. In both models the crater sits on its own block (plate 205, Yucatán), separate from North America (plate 101). So the test reconstructs every site at 66 Ma with the crater's plate held fixed (`anchor_plate_id` = 205), which places them directly in the frame the travel directions use. The direction test itself is Report 14's, unchanged.

## Findings

1. **An unburned interior fits a southwest path in every geometry.** The arcs move by at most 6°: travel toward 207–237° (low estimate) or 193–221° (high) in PALEOMAP, against 212–239° and 199–223° in Reports 08–14. The share of the southwest sector that fits is 67–69% (low) and 42% (high) in PALEOMAP, against 62% and 47%.

2. **Northeast and northwest are unchanged.** No geometry gives either an unburned interior. Northwest still fits only if the interior burned; northeast still leaves El Rosario unlit. Tanis stays unlit on a southwest path everywhere.

3. **Seton 2012 has Yucatán fixed to North America at 66 Ma**, so every North American site keeps its modern position relative to the crater and the result is exactly Report 14's. Seton has no 66 Ma position for El Rosario (its Baja polygon starts at 10 Ma), so those rows keep the Reports' position.

4. **PALEOMAP moves the crater block about 80 km relative to North America and El Rosario 471 km relative to the crater block.** Seen from the crater, the inland sites turn 1.3–2.2° anticlockwise, and El Rosario comes 88 km closer and 4.2° further west than the Reports' hand correction put it. So PALEOMAP closes the Gulf more than the 300 km shift did, and in a slightly different direction (about 140° rather than 125°). The direction result barely notices.

5. **The two coordinate sets for the inland sites don't matter.** The wood-heat catalogue puts Clear Creek North 2.6° further west and Rock Creek East 1° further north than the Reports did. In PALEOMAP the catalogue Clear Creek North falls on a separate plate (133, Colorado Plateau) and moves 130 km. Neither changes an arc by more than 1°. The two coordinate sets should still be reconciled at the source.

## Method

- **Reconstruction ([frames.py](frames.py)):** pyGPlates 1.1.0, the pinned plate-model files of [reference/paleocoordinates](../../reference/paleocoordinates/README.md) (PALEOMAP m15g60 v2d3; Seton et al. 2012, release 2012.1), verified by that folder's `acquire.py`. Each modern point is assigned to its present-day plate polygon, checked valid at 66 Ma, and rotated to 66 Ma with the crater's plate as anchor. The crater's own position is checked to stay fixed (within 10 m).
- **Direction test ([plate-frames.py](plate-frames.py)):** Report 14's four fuel fits, heat estimates and pulse shapes, imported unchanged; bearings and distances from the modern crater in the crater-block frame; every whole degree.
- **Not changed:** the heat model, the fuel fits, the proposals, and what counts as burned. Only where the sites are.

## What this cannot show

- Two plate models are a sample of two, and they disagree on whether Yucatán moved relative to North America at all. Neither is a measurement of 66 Ma positions.
- The test checks site geometry only. The direction result still rests on Report 12's heat behind the impact and Report 14's fuel, which carry the larger uncertainties.
- El Rosario's position is either a hand correction or one model's Baja reconstruction. The GPT reference notes that the El Rosario town proxy is not the fossil locality.

## Checks

- The Reports 08–14 geometry reproduces Report 14's arcs and sector shares exactly (asserted).
- The crater stays fixed in its own frame in both models (asserted in `frames.py`).
- The positions and results were produced on the user's linked computer and in the cloud workspace with the same SHA-256.

## Next

- A plate model in which Baja's Late Cretaceous position comes from palaeomagnetic data, to pin El Rosario independently.
- The fossil locality's own coordinates in place of the town proxy.
- Reconcile the two sets of inland coordinates against the original publications.
