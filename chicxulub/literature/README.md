# Literature candidate pool (unscreened)

19 December 2026. A parked first step toward a register of several hundred studies across the 40 facets of [facet-inventory.csv](../facet-inventory.csv). **These are search hits, not a curated register.** Nothing here has been judged for relevance except 37 trial records, and no DOI has been checked beyond Crossref returning it.

| File | Holds |
|---|---|
| [candidates.csv](candidates.csv) | 8,731 Crossref records with a DOI: title, year, venue, record type, citation count, which facet searches found each and at what rank |
| [queries.json](queries.json) | The 120 searches, three per facet |
| [screen-task.md](screen-task.md) | The written screening task: relevance, facets and evidence class per record |

## How it was made

- Three searches per facet (`queries.json`), each tied to the K–Pg event or the latest-Cretaceous Earth, run through Crossref's bibliographic search (top 100 hits each) on 19 December 2026. OpenAlex, the planned first source, refused every request because no API key is saved for this account.
- Records were pooled by DOI. `facets_found_by` lists `facet:rank` for every search that returned the record (rank 0 is the top hit); `best_search_rank` is the best of those.
- `in_screen_pool = yes` marks the 2,997 records kept for screening: record types that are studies (journal article, proceedings, preprint, book or chapter, dissertation, report) and a best rank under 40. Peer-review reports, figure "components", datasets and similar were left out of the pool, not deleted from the file.

## Status and caveats

- **Crossref's ranking is loose.** Top hits for "Late Cretaceous paleogeography" include regional studies far from the event. In the one trial part screened (37 records, columns `trial_*`), 16 were relevant, 4 borderline and 17 off topic.
- **Facet tags here are the searches that found a record**, not a judgement of what it covers.
- The full screen (2,960 records, about 400,000 tokens of reader sub-agents) was not run.

## Highlights from a cursory look

19 December 2026. A code filter found 1,034 candidates whose titles name the event (Chicxulub, K–Pg, K–T, Deccan, Tanis, impact winter and similar). About 350 of those titles were scanned by eye: the most cited, plus everything from 2021 on. Abstracts were then fetched for a shortlist. The eight below are not cited anywhere else in the repo, and they bear most directly on its open questions. **None has been read in full.** The notes come from titles and abstracts only, and Crossref held no abstract for Gulick, Melosh or Kinsland. Check every number against the paper before reusing it.

| Study | Bears on | Why it stands out |
|---|---|---|
| [Gulick et al. 2008](https://doi.org/10.1038/ngeo103) (not read in full) | Impact direction | The title says crustal structure before the impact shapes the crater's asymmetry. All three direction proposals are read from that asymmetry. |
| [Urrutia-Fucugauchi et al. 2022](https://doi.org/10.1007/s00024-022-03074-0) (not read in full) | Impact direction | Joint gravity and magnetic models. The gravity models favour a flat-topped central uplift, and the magnetic models peak to the northeast at 4–5 km depth. Overlapping regional anomalies limit how far the asymmetry constrains the trajectory. |
| [Melosh et al. 1990](https://doi.org/10.1038/343251a0) (not read in full) | Heat pulse, fire | The original proposal that re-entering ejecta ignited wildfires worldwide. It is the starting point for Reports 12–15, none of which cites it. |
| [Kinsland et al. 2021](https://doi.org/10.1016/j.epsl.2021.117063) (not read in full) | Range tsunami | Tsunami megaripples buried under Louisiana, imaged in petroleum-industry seismic data. A field check for the modelled tsunami. |
| [Pierazzo et al. 1998](https://doi.org/10.1029/98je02496) (not read in full) | Gases, climate | Hydrocode estimates: 350–3500 Gt CO2, 40–560 Gt S and 200–1400 Gt water vapour. CO2 rose by at most 40%, and sulfur was likely the main climate gas. |
| [Kaiho et al. 2016](https://doi.org/10.1038/srep28427) (not read in full) | Climate, fire | Soot from the oil-rich target drove cooling and drought that varied with latitude. An alternative to the dust-driven impact winter. |
| [Vellekoop et al. 2014](https://doi.org/10.1073/pnas.1319253111) (not read in full) | Climate | Proxy evidence of rapid, short-term cooling after the impact. The abstract gives no figure for the temperature drop. |
| [Nicholson et al. 2022](https://doi.org/10.1126/sciadv.abn3096) (not read in full) | Framing | The Nadir structure off West Africa is at least 8.5 km wide and possibly of K–Pg age. If it is confirmed as a crater, Chicxulub may not have been the only impact. |

All eight DOIs were checked against their Crossref records (title, first author, year), and none lists a retraction or correction. Other strong candidates, not checked against the repo's citations: Hildebrand et al. 1995 on the cenote ring ([doi:10.1038/376415a0](https://doi.org/10.1038/376415a0)), Pope et al. 1994 on impact winter ([doi:10.1016/0012-821x(94)90186-4](https://doi.org/10.1016/0012-821x%2894%2990186-4)), Denne et al. 2013 and Sanford et al. 2016 on the Gulf of Mexico deposit, and Schoene et al. 2019 on Deccan timing. Their DOIs are not yet checked.

## To resume

1. Screen the pool with the task in `screen-task.md` (`screen_id` is each record's item id in that job), or cut cost first with a keyword prefilter, marking rows as keyword-matched rather than screened.
2. Keep about 10 relevant studies per facet; check each DOI against Crossref (title, first author, year, retractions).
3. Fetch abstracts where available and record one quantitative anchor per study; mark the rest pending.
4. Read in full the studies that models use. First candidate: Belcher et al. 2005 ([doi:10.1144/0016-764904-104](https://doi.org/10.1144/0016-764904-104)), which has the per-site inland charcoal values behind the [direction summary](../DIRECTION-SYNTHESIS.md); an open author copy is in the Royal Holloway repository. Second: Gulick et al. 2008 ([doi:10.1038/ngeo103](https://doi.org/10.1038/ngeo103)), which tests whether the crater's asymmetry can be read as a direction at all. Together these two test the weakest links in the direction summary: the inland charcoal and the crater asymmetry.

GPT's separate quantitative register is [reference/quantitative/studies.csv](../reference/quantitative/studies.csv).
