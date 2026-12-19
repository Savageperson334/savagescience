# Quantitative evidence intake — first pass

Target: 50 quantitative research sources that can constrain simulations, not 50 citations. This is a deliberately partial register; it is not a complete audit of every repository source. The 28 records include five numerical/geometry fields already present in the Blender package, one impact-energy parameter source, one acquired raw core table, two newly transcribed quantitative tables, 18 published numerical summaries (including the existing sulfur-profile audit), and one provisional transcription. Some source records are model releases, not papers. The 26 provisional dependency groups are **not** a count of genuinely independent observations. For example, IODP lithostratigraphy and Gulick's interpretation use the same core; Lyons also samples that core but includes distal sites. Rodiouchkina includes four previously published profiles. Other overlaps may exist.

The source register records an evidence class, rough dependency family, acquisition stage, locator and limitation. Summary means a numerical anchor, not a downloaded full table or validated local input. No summary automatically becomes an active simulation parameter.

## Rebuild and inspect

```sh
python build_evidence.py > evidence.json
blender -b --python blender_quartz.py -- --output quartz.blend
```

The first command validates the CSVs and writes the machine-readable export. The optional second command writes a **separate** Blender scene in impact-relative apparent coordinates: marker radius encodes log grain count per gram and color encodes mean grain size. Inspect the object's custom properties for actual values. No continents are drawn because the original apparent geometry includes assumptions about ballistic flight and rotation. Do not overlay it on PALEOMAP/Seton without a validated transform. It does not modify the main impact simulation.

## New quantitative constraints

- [Morgan et al. 2006](https://doi.org/10.1016/j.epsl.2006.09.009), Table 4b, 11 SEM geographic aggregates. Reconstructed apparent positions incorporate a 45-degree ballistic flight assumption; they are not exact site coordinates. Grain-per-area estimates assume density (the USA/Canada boundary claystone was not sampled by SEM). Counts and variance are kept as reported, not converted to error bars. Mean grain size and log concentration vs distance have descriptive Pearson correlations of about -0.90 and -0.89. Mean number of planar deformation features vs distance gives r=0.37 using all groups; r=0.77 omitting the anomalous site 1258A as in the source comparison. This sensitivity argues against treating the shock degree trend as a unique trajectory solution.
- [Lyons et al. 2020](https://doi.org/10.1073/pnas.2004596117), results section on PAH alkylation. Five interval summaries at M0077, 1262 and 738. Negative pyrene APDI at the two former K-Pg intervals supports fossil carbon, not solely charcoal from forests. The inferred target black-carbon yield is 750–2500 Tg. APDI is a source proxy, not a thermometer or fractional mixing model; uncertainty not stated for one interval.
- [Rodiouchkina et al. 2025](https://doi.org/10.1038/s41467-024-55145-6), five global-equivalent sulfur estimates with stated 2SD, structured from the existing sulfur research. These numbers are not local deposits and must not be summed. The reported combined estimate 67 ± 39 Gt S is not a direct global mass measurement.
- [Kring & Durda 2002](https://doi.org/10.1029/2001JE001532) Table 1 is a useful next intake of shocked quartz maxima, but includes older papers. Do not mix maxima with Morgan's SEM means or count all source rows as independent.

## Next acquisitions

1. Full Lyons supplement (datasets linked in the paper), derive site-specific PAH distributions with sample-level coordinates/depths.
2. Morgan 2006 Tables 2–3 for sample-level sizes and counts, compare methods and aliquots. Acquire primary data underlying Kring Table 1 before pooling.
3. Senel grain-size data plus dust/sulfur/soot model time series (https://doi.org/10.17605/OSF.IO/2CDQG); the repository has metadata and summary, not the raw files.
4. Recover quantitative charcoal profiles from Belcher 2003/2005/2009 with reuse documented; further distinct reflectance/Raman calibration; additional El Rosario-like sites.
5. Convert global iridium and ejecta-thickness studies into local inventories with sediment context; drill site phase and age metadata separate from heat.

Do not fit a unique global thermal map until the forcing and proxies are linked with calibrated physics and source-specific timing.
