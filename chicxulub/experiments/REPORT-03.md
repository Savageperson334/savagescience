# Chicxulub round 3: first results from the downloaded data

16 December 2026. AI-assisted, preliminary, not peer reviewed. Follows [Report 02](REPORT-02.md). This round uses the ancient elevation maps, the Range et al. energy file and the Tabor control climate from [data-acquisition](../data-acquisition/ACQUISITION-REPORT-01.md).

## Findings

1. **The repo probably already has a map of the right age.** The file labelled 65 Ma records that it was made from Scotese's 66 Ma Cretaceous–Paleogene boundary map.
2. **A direct tsunami could not have made the Tanis deposit.** The map shows land between the Gulf and Tanis. Even with a 200 m deep seaway added, the wave needs about 16 hours, against an inferred 1–2 hours.
3. **The first wave reaches 82% of the ocean within 24 hours** and the point opposite the crater in about 29 hours.
4. **The published tsunami loses 70% of its energy between hours 1 and 2.**

## 1. The map's real age

The archive names its files 65 Ma and 70 Ma, so the project treated them as bracketing the impact. Each file's history records the original map it was resampled from: `Map16_PALEOMAP_KT_Boundary_66Ma` and `Map17_PALEOMAP_Late_Cretaceous_69Ma`. The [integrated reference](../reference/README.md) found the same conflict in the labels. Map 16 is named for the boundary itself, so it is used here directly, with no interpolation. The age still needs confirming with the authors, and the map is a reconstruction, not an observation. The results barely depend on this choice, because the 69 Ma map gives nearly the same times.

## 2. Tsunami arrival (GEX07)

[Script](tsunami-travel.py) · [Results](tsunami-travel-results.json)

![First tsunami arrival on the 66 Ma map](figures/tsunami-arrival-66Ma.png)

Colour shows hours from impact to first arrival. Grey is land or water with no sea connection on the 1° map.

**Method.** The archive has no plate rotations, so modern North America was rotated until its continental margin matched the ancient map. That puts Chicxulub at 25.2°N, 71.6°W and Tanis at 51.9°N, 79.0°W. Leaving out the Gulf or the northeast margin moves either site by less than 1°. The wave starts 220 km out at 10 minutes, as published for [Range et al. 2022](https://doi.org/10.1029/2021AV000627), then travels at the square root of gravity times depth. On a uniform test ocean the grid times are 1.2% too long in the median and 4% at worst.

| Time | Ocean area reached | [Published simulation](https://news.umich.edu/dinosaur-killing-asteroid-triggered-global-tsunami-that-scoured-seafloor-thousands-of-miles-from-impact-site) |
|---:|---:|---|
| 4 h | 2% | Through the Central American Seaway into the Pacific |
| 24 h | 82% | Most of the Atlantic and Pacific crossed; entering the Indian Ocean from both sides |
| 48 h | 99.6% | Most coastlines reached |

The calculation agrees: the wave is in the Central American Seaway at about 2 hours and reaches the western and eastern Indian Ocean at about 24 and 27 hours. This is a check on timing, not independent evidence, because Range et al. also used a Scotese map.

**Tanis.** On this map the nearest Gulf water is 2,057 km from Tanis and is reached at 3.0 hours. The table adds a straight channel that the map does not show, so these are lower limits:

| Assumed seaway depth | Arrival at Tanis |
|---:|---:|
| 50 m | 29 h |
| 100 m | 21 h |
| 200 m | 16 h |

[DePalma et al. 2019](https://doi.org/10.1073/pnas.1817407116) give a minimum of 18 hours. Using the 69 Ma map changes these times by less than half an hour.

**Limits.** The map is 1° and idealised. It puts land 980 m high at the impact site, where the geological evidence is for shallow water, so it must not be used for target depth or local flooding. Only first arrival is calculated, not wave height.

## 3. How fast the tsunami lost energy

Range et al.'s file gives hourly energy for their main run, starting at one hour:

| Hour | Energy, J | Share of impact energy | Times the 2004 Indian Ocean tsunami at the same hour |
|---:|---:|---:|---:|
| 1 | 3.29 × 10²⁰ | 0.120% | 25,200 |
| 2 | 9.96 × 10¹⁹ | 0.036% | 8,500 |
| 4 | 3.71 × 10¹⁹ | 0.014% | 4,100 |
| 7 | 2.09 × 10¹⁹ | 0.008% | 2,900 |

Report 01 estimated 5.21 × 10²⁰ J at generation from the published 0.19% efficiency. The hour-1 value is 63% of that, which fits the same decay. The file's 4-hour value is 5% below the 3.90 × 10¹⁹ J quoted in the paper; the reason is not known.

## 4. Other files checked

- **Control climate (Tabor et al.).** Global mean near-surface air is 20.3 °C. Rain and evaporation balance to within 0.01%, so the file reads correctly. The 293 K starting temperature in the heating tests is a fair global average.
- **Core mineralogy.** All 183 samples come from the mostly granitic Unit 4. They cannot show whether sulfate rock was lost from the layers above.

## Correction to Report 02

Report 02 asked how DePalma et al. define ejecta arrival. The paper's main text defines it as reaching the top of the atmosphere above Tanis, as Report 02 assumed. The fall through the air is therefore extra time. The paper also says most spherules landed within 1–2 hours, which fits single grains of about 0.5 mm and larger.

## Next

1. Get Range et al.'s merged 1/10° sea-floor map (62 MB, public domain) for coastal arrivals.
2. Find a published 66 Ma shoreline for the Western Interior Seaway. Its depth and extent decide how a local surge at Tanis could work.
3. Compare Tanis spherule sizes with the fall times in Report 02. Done in [Report 04](REPORT-04.md); the Senel workbook named here earlier holds fine dust, not spherules.
