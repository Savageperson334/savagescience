# K–Pg site register

19 December 2026. A first pass at many sites with like-for-like data points, so the models can be tested against more than the seven sites of the direction test. What each field means is set out in [MEASUREMENTS.md](MEASUREMENTS.md).

**103 sites, 302 observations.** 92 sites have coordinates and a 66 Ma position.

| Type | Sites | Observations | What is recorded |
|---|---:|---:|---|
| Ejecta layer | 85 | 95 | components (spherules, shocked quartz, Ni-spinel, accretionary clasts); thickness or spherule size at 14 sites, both at two |
| Shocked quartz | 59 | 95 | presence at 52 sites (Schulte et al. 2010); grain size and counts at 15 sites (Morgan et al. 2006), plus one largest grain by another method (DSDP 576); none found at Poty Quarry |
| Fire | 30 | 50 | charcoal, soot, PAH, cenospheres, fullerenes, charred wood; charcoal below background at 6 inland sites |
| Tsunami and surge | 8 | 8 | event-bed thickness or kind |
| Iridium | 54 | 54 | peak concentration |

![Register sites around the crater by type](site-register-map.png)

**a–d.** Sites placed at 66 Ma in the crater block's own frame (pyGPlates, PALEOMAP), the frame of the direction tests: bearing clockwise from north, distance from the crater out to 16,000 km. Filled points: the type is reported at the site. Open circles: shocked quartz searched for and none found (b), or charcoal measured below background (c), even where soot or PAH is reported at the same site. Dotted lines: the 193–239° travel directions that fit an unburned interior (Reports 14–15). The 11 sites without coordinates are not shown.

## Files

| File | Holds |
|---|---|
| [sites.csv](sites.csv) | One row per site: name, region, setting, how the boundary is identified, coordinates and their source and quality, the published paleodistance, and the modern and 66 Ma crater-frame distance and bearing. |
| [observations.csv](observations.csv) | One row per observation, as defined in MEASUREMENTS.md, with source, locator and how it was transcribed. |
| [sources.csv](sources.csv) | The sources and their DOIs. |
| [morgan2006/](morgan2006) | Morgan et al. (2006) Tables 1–3 from PANGAEA (CC-BY 3.0), unchanged except column names. |
| [build_register.py](build_register.py) | Builds the three CSVs and prints [register-summary.json](register-summary.json). Standard library only. |
| [site_frames.py](site_frames.py) | Places each site at 66 Ma; writes [site-frames.json](site-frames.json). Needs pyGPlates and the plate files of [../paleocoordinates](../paleocoordinates). |

Rebuild: `python build_register.py > register-summary.json`. After adding coordinates, run `python site_frames.py <plate-cache> > site-frames.json` and build again; the builder refuses a site with coordinates but no 66 Ma position.

## Sources and how they were read

| Source | Gives | How it was read |
|---|---|---|
| [Schulte et al. 2010](https://doi.org/10.1126/science.1177265), supporting Table S1 | 58 rows (some grouping several sites): distance, ejecta components, peak iridium, setting | By an automatic reader of the open supporting PDF, twice with different questions. Both readings give the same distance and iridium for every row. The components were read once. **Check against the PDF before relying on a single row.** |
| [Morgan et al. 2006](https://doi.org/10.1016/j.epsl.2006.09.009) via [PANGAEA](https://doi.org/10.1594/PANGAEA.723777) | shocked-quartz counts and sizes, sample by sample | Copied from PANGAEA's tables; each file's data rows match PANGAEA's byte for byte (SHA-256). |
| [Smit 1999](https://doi.org/10.1146/annurev.earth.27.1.75) | ejecta thickness and spherule size at 13 sites, from the text | Automatic reader of an author copy; page numbers approximate. |
| [Lyons et al. 2020](https://doi.org/10.1073/pnas.2004596117), Figure 1 | burn markers at 25 sites | Automatic reader of the PubMed Central page; the figure's own references are not opened here. |
| [Renne et al. 2018](https://doi.org/10.1130/G40224.1), [Scasso et al. 2005](https://doi.org/10.1016/j.cretres.2004.12.003), [NTRS 19940007619](https://ntrs.nasa.gov/citations/19940007619) | Gorgonilla spherule bed; Neuquén Basin tsunami bed; largest shocked grain at DSDP 576 | Added 20 December 2026 from an automatic reading of Renne et al. and from the two abstracts (`transcription: abstract`). |
| Repo catalogues ([wood-heat](../wood-heat/README.md), [fire-direction](../../experiments/fire-direction/sites.csv)) | the direction test's fire sites, El Rosario, Tanis | As recorded there, with their own sources. |

Coordinates come from, in order: the repo atlas (20 sites); PANGAEA event records for drill holes (26); OpenStreetMap's gazetteer at place-name level (44, of which 7 may be the wrong place and are marked `uncertain`); Morgan et al. for the LL44 core and the Raton Basin sample. 11 sites have none yet, including the Neuquén Basin section, which its abstract does not locate. Gazetteer searches failed or found the wrong place for Aïn Settara, Dogie Creek, Guayal, Long Canyon, Meghalaya, Nye Kløv and the Red Deer River; DSDP Site 524 has no PANGAEA event record.

## Things the register already shows

- **Published distances do not agree with each other.** Schulte et al.'s distances equal Morgan et al.'s "today" column. Morgan et al. give separate, smaller 66 Ma ranges, and those mostly agree with the plate model here (Stevns Klint: 7,500–8,000 km against 7,262; Walvis Ridge: 9,000–9,500 against 9,141; Demerara Rise: 3,500–4,000 against 3,912). The Raton Basin is the exception: Morgan's 1,000–1,500 km against about 2,300 here. Distances are therefore taken from the plate model, and the published ones are kept beside them.
- **Morgan et al.'s PANGAEA coordinates have errors.** "Clear Creek East" is placed in Alabama although it is a Raton Basin site, Rock Creek East is at 118.98° W instead of about 106.9° W, and Woodside Creek at 144.6° E instead of about 174.1° E. Their values are used; their coordinates are not.
- **Coverage is lopsided.** Most sites lie northwest (Western Interior) or northeast (Europe) of the crater. Only 13 of the 92 placed sites lie in the southwest quarter (180–270°), the sector the direction tests favour, which is exactly where more sites would help.
- **Absence is rare.** Only 8 observations record a search that found nothing (shocked quartz at Poty Quarry, charcoal at 6 inland sites, and one sample set at Woodside Creek). Absences are what test a direction, and most compilations do not list them.

- **Gorgonilla Island shows how much the 66 Ma frame matters.** Renne et al. (2018) place it 2,000–3,000 km southwest of the crater at the time. The plate model puts it at 2,835 km but 151° (south-southeast), because it moves the island with today's plate. Gorgonilla is part of the Caribbean plateau, formed at the Galapagos hotspot, so the paper's placement is probably the better one. Its ~2 cm spherule bed is similar to the ~2 cm layer at Western Interior sites a similar distance northwest.
- **Methods must match.** The largest shocked grain reported at DSDP 576 is 160 µm. Morgan et al.'s electron-microscope maximum at nearby ODP 1209 is 40 µm. Sizes from different methods are kept in the register but not mixed in tests.

## Gaps and next steps

- **Tsunami and surge records cover eight sites, five with thickness measurements.** The best source, the 120 sections in [Range et al. 2022](https://doi.org/10.1029/2021AV000627) Tables S5–S6, is in supporting files that were not reachable from here.
- **Ejecta thickness is recorded at 12 sites.** Claeys et al. (2002, GSA Special Paper 356) compiled ejecta at about 345 sites, but it is not open.
- **Fire values are presence only.** Soot amounts (for example Wolbach et al. 1988) are not yet entered.
- **Model predictions per type** (thickness, quartz size, heat, wave height at each site and each direction) are the next step. They will turn this register into a test.
