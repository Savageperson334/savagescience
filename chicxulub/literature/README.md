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

## To resume

1. Screen the pool with the task in `screen-task.md` (`screen_id` is each record's item id in that job), or cut cost first with a keyword prefilter, marking rows as keyword-matched rather than screened.
2. Keep about 10 relevant studies per facet; check each DOI against Crossref (title, first author, year, retractions).
3. Fetch abstracts where available and record one quantitative anchor per study; mark the rest pending.
4. Read in full the studies that models use. First candidate: Belcher et al. 2005 ([doi:10.1144/0016-764904-104](https://doi.org/10.1144/0016-764904-104)), which has the per-site inland charcoal values behind the [direction summary](../DIRECTION-SYNTHESIS.md); an open author copy is in the Royal Holloway repository.

GPT's separate quantitative register is [reference/quantitative/studies.csv](../reference/quantitative/studies.csv).
