# From frequencies to a source model

[Project home](README.md) · [Input references](#inputs-and-provenance)

## Separate the observations

| Feature | Interpretation and open question |
|---|---|
| Roughly 36 mHz | The weaker line is called 27 or 28 seconds in different papers. Keep it separate from the stronger neighbour. |
| Roughly 38 mHz | Dominant repeatable phase difference in these records. Direction and travel time remain unresolved. |
| Roughly 62 mHz | A distinct peak in the literature. Published location estimates leave room for a different site. Our short runs show much weaker network consistency here. |
| Rising trace from 38 to at least 50 mHz | The lower trace can disappear into background noise. Its moving overtone near twice the frequency should be tracked jointly. |

The [frequency inventory](results/frequencies.csv) lists sources and a Vanuatu comparison. Similar frequencies in different places are a useful control. Agreement in period alone cannot establish a common origin.

## Phase experiment

Use vertical LHZ measurements at 1 sample/s. Remove a linear trend and deconvolve to velocity with a 2, 4, 220, 350 mHz prefilter. Ignore segments shorter than 1,800 samples, trim about 450 seconds at each edge and interpolate subsecond offsets onto integer UTC seconds within each segment. Taper effects can extend past that trim. Reject windows that touch a gap.

For non-overlapping two-hour Hann windows, normalize each complex Fourier coefficient to unit magnitude. At each frequency let u be the first station's unit phasor times the complex conjugate of the second. For n joint windows the pair statistic is

```text
PPC = ( |sum(u)|² − n ) / ( n (n − 1) )
```

Include pairs with at least 12 joint windows and average their scores equally. Random independent phases have expected score zero. Finite samples can give negative values. The score measures repeatability of phase differences. It gives neither the fraction of energy from a source nor the mean phase angle. The latter must be retained in a future localization experiment. A delay of one extra cycle leaves a phase angle unchanged.

## Timing experiment

Use the Poli v1 catalogue dates on their recorded clock. The common 2021–23 calendar years contain 884 rows at 26 s and 359 at 16 s, excluding 20 early 2024 entries from the longer file. Exact duplicates collapse to 800 and 320 two-hour slots. Group consecutive detections into episodes when the interval is at most the chosen gap. Positive lag means the 16 s start is later. Count all onset pairs over ±120 hours.

| Maximum gap | Starts at 26 s / 16 s | Pairs in busiest six adjacent bins | Mean at those bins after monthly shifts |
|---|---:|---:|---:|
| 12 h | 118 / 33 | 13 | 3.67 |
| 24 h | 96 / 30 | 11 | 2.36 |
| 48 h | 76 / 29 | 8 | 1.75 |

The six bin centres are 44, 46, 48, 50, 52 and 54 hours. Counting all active slots instead puts the maximum at +34 hours, because long bursts contribute repeatedly. The file name [lag12.csv](results/lag12.csv) uses a gap of 12 two-hour steps. Its per-bin bounds come from 10,000 monthly shifts.

For [checks.csv](results/checks.csv), hold 26 s starts fixed. Shift the 16 s starts together within each calendar month and year by random whole days, wrapping within that month. A second control uses shifts of up to seven days either way without wrapping. In 20,000 monthly trials, two reached 11 pairs anywhere in a six-bin scan using the 24 h gap. When comparing the best tail rank across three gaps and five widths, 10 monthly trials and 16 seven-day trials were at least as extreme as the data. These are exploratory simulations after inspecting the series. They do not account for every analysis choice, instrument availability, weather persistence or detector bias.

## Test the sweep

Deep-water group velocity g/(4πf) predicts arrival time linear in frequency for a single emission time and path. Using rounded centres of 38 and 62 mHz gives a model distance of about 5,850 km for a 50-hour separation. Different sites, storm durations or detection thresholds can change that estimate. The [prediction table](results/predictions.csv) interpolates between the endpoints and extrapolates at 36 mHz.

Two selected pairs start at 00:00 on 17 August and 18:00 on 21 August 2023. Their lags are 48 and 50 hours. For each predicted intermediate arrival, measure spectral contrast within ±1 mHz and ±3 hours. Subtract a broad Gaussian smooth of log power from a narrow one (1.50 and 0.20 mHz standard deviations). Use station medians with at least four stations and then time medians. The [glide table](results/glide.csv) reports hours from 16 August 00:00 and ranks the local maximum against sliding 13-centre windows. Off-grid predictions can have 12 centres. Neither pair is a held-out test. At 50 mHz the two ranks were about the 35th and 48th percentiles. An intermediate seismic ridge is unconvincing here. The corresponding ocean spectrum still needs testing.

## Competing explanations and next experiments

1. **Recover direction first.** Retain complex cross-spectra, group delays and uncertainty. Use local arrays for beamforming and a spherical travel-time model across continents. Compare 36, 38 and 62 mHz directions. Validate on a known earthquake and withhold stations before fitting. Try [Covseisnet](https://leonard-seydoux.github.io/covseisnet/) for covariance and source separation, then [TwistPy](https://twistpy.org/) for polarization once both horizontal components are available.
2. **Separate swell forcing from local amplification.** Compare independent directional swell spectra with seismic energy, including storms with only one peak. Estimate frequency response where forcing is measurable. Compare sites after accounting for propagation. A fixed response can be excited by moving swell frequencies.
3. **Test physical dimensions only after grouping sources.** A rigid quarter-wave water column at 1,500 m/s gives 9.75 km at 26 s. For a flexible fluid fracture in a long-wave approximation, L ≈ π[G* b T²/(8π²ρ)]^(1/3). Effective modulus 30 GPa, aperture 3 m and density 1,000 kg/m³ give 2.88 km. The assumed aperture drives that estimate. A 26 to 20 s change could be fitted by shortening the active length by 16% if everything else stayed fixed. The data do not require a moving boundary. Compare decay, mode spacing and radiation patterns with thin plates and seafloor topography.
4. **Test coupling.** Compare bicoherence at the moving fundamental and overtone with phase-randomized controls. Inspect echoes using cepstra, and estimate how many spatial components dominate the covariance. Compare independent time periods before treating a peak as a mode.
5. **Build a synchronized viewer.** Keep a UTC cursor across station waveforms, spectrograms and the map. Allow solo and stereo selection, mark gaps, and show raw versus travel-time-corrected views. Keep gain and speed controls separate from physical measurements.
6. **Replicate out of sample.** Freeze the 24 h gap and 44–54 h interval, select a new season, record detector uptime and test against storm-matched controls. Report all single-band episodes and misses.

## Inputs and provenance

- [Poli, Zenodo v1](https://doi.org/10.5281/zenodo.18467031) supplies the two timestamp files. Cache original bytes as `work/ts_period16.csv` and `work/ts_period26.csv`. The script checks the published MD5 values.
- [EarthScope waveforms](https://service.earthscope.org/fdsnws/dataselect/1/) and [StationXML](https://service.earthscope.org/fdsnws/station/1/) supply location 00, channel LHZ from [GEOSCOPE](https://www.fdsn.org/networks/detail/G/) and [GSN II](https://www.fdsn.org/networks/detail/II/) and [IU](https://www.fdsn.org/networks/detail/IU/). See [run.py](run.py) for exact dates and codes. Use `work/` for April and `work/aug/` for August, each with `stations.xml` and one `NET.STA.mseed` per site. Archive revisions can change results. Third-party inputs retain their original terms.
- [Xia et al. 2013](https://doi.org/10.1093/gji/ggt076) and [Xia & Chen 2020](https://doi.org/10.1029/2020GL088137) describe the fixed peaks and spatial uncertainty.
- [Bruland & Hadziioannou 2023, Fig. 4](https://doi.org/10.1038/s43247-023-00837-y) motivates the April selection. [Poli et al. 2026](https://doi.org/10.1038/s41467-026-71541-6) compare swell and seismic bursts. Their ocean modelling is separate from our timestamp experiment.
- [Lipovsky & Dunham 2015](https://doi.org/10.1002/2014JB011286) discuss fracture waves and attenuation. [Xia et al. 2024](https://doi.org/10.1093/gji/ggae090) explore a thin-plate alternative.
