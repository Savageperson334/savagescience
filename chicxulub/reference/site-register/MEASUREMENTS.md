# What a site measures

19 December 2026. This defines the data points in the [site register](README.md), so that every row means one thing and can be compared with a model.

## The unit: one observation

An **observation** is one measured or reported quantity, at one site, from one source. Each has:

| Field | Meaning |
|---|---|
| `site_id` | The place, in [sites.csv](sites.csv). A site is one outcrop, borehole or drill hole. |
| `type` | One of the five types below. |
| `quantity` | What exactly was measured, e.g. `max_grain_um`. |
| `value`, `low`, `high`, `units` | The number and its reported range. Blank where the source gives only presence or absence. |
| `status` | `present`, `absent`, `below_background` or `qualitative`. Absence is data: a site that was searched and had nothing is as useful as one that had something. |
| `source_id`, `locator` | The paper or data set, and where in it (table, page, figure). |
| `transcription` | How it reached the register: `direct_table` (copied from a machine-readable table and checked byte for byte), `automatic_reader` (read out of a PDF by an automatic reader; needs checking against the paper), `repo` (from an earlier repo catalogue with its own sources), or `abstract` (a value stated in a paper's abstract or a conference abstract; the paper itself not read). |
| `shared_group` | Set when the source gives one value for several sites together. Such rows are not independent. |

Every site also carries its **distance and bearing from the crater**. Three are kept apart, because they answer different questions:

- the **published paleodistance**, as the source gives it;
- the **modern** great-circle distance, from the site's present coordinates;
- the **crater-frame** distance and bearing at 66 Ma (pyGPlates, PALEOMAP), the frame the direction tests use (Reports 07–15).

## The five types

**1. Ejecta layer (`ejecta`).** The impact layer itself: spherules or microkrystites, shocked minerals, Ni-rich spinel, accretionary clasts. Quantities: `components` (which of SP, SQ, NI, AC are reported), `thickness_cm`, `spherule_size_mm`. Only the impact layer counts. A thick sandstone or debris flow above it belongs to type 4, and the boundary clay as a whole is not the ejecta layer.
*Model prediction:* thickness and spherule size fall with distance. Ejecta models give more and coarser material downrange of an oblique impact.

**2. Shocked quartz (`shocked_quartz`).** Quartz with planar deformation features, counted in a stated grain-size fraction and sample mass. Quantities: `max_grain_um`, `mean_grain_um`, `count_per_50g` (optical, > 60 µm or < 100 µm fraction, as stated), `pdf_sets_3_percent`. Counts from different methods are not compared directly.
*Model prediction:* size and abundance fall with distance. An oblique impact sends more downrange, which is what Morgan et al. (2006) tested.

**3. Fire (`fire`).** Evidence of burning at the boundary: charcoal, soot or elemental carbon, pyrolytic PAH, cenospheres, fullerenes, charred wood. Quantities name the marker (`charcoal`, `soot`, `pah`, `charred_wood`, ...). `below_background` means the marker was measured and was not above the level below the boundary.
*Model prediction:* the heat model (Reports 11–15) gives a peak heat at each site for each impact direction; fire is expected where that heat passes the ignition screen. Soot can also come from the crater's own target rock (Lyons et al. 2020), so soot alone does not mean local fire.

**4. Tsunami and surge (`tsunami`).** High-energy beds at the boundary: graded sandstones, rip-up clasts, debris and mass flows, seiches, erosion surfaces and gaps. Quantities: `deposit_thickness_cm`, `deposit_kind`.
*Model prediction:* the wave model (Range et al. 2022, in `../range-tsunami`) gives wave height and seabed current at each site.

**5. Iridium (`iridium`).** Peak iridium at the boundary, `max_ppb`. Not one of the four chosen types, but it comes free with the compilations and fixes the age: a site with an iridium spike has the boundary in it.

## Age check

An observation belongs to the impact only if the site's boundary is identified. The `age_control` column in sites.csv records how: `iridium`, `ejecta` (spherules or shocked minerals), `biostratigraphy`, `radiometric`, or `as_reported` where the source states it without detail. Sites with `as_reported` should be checked before they carry weight.

## What this does not yet define

- Uncertainties are as reported. Where a source gives none, `low` and `high` are blank, not zero.
- Thickness at distal sites is often reconstructed rather than measured (Smit 1999); the `locator` says which.
- A model comparison needs each prediction written in the same units. That is the next step, per type.
