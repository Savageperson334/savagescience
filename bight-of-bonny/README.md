# Bight of Bonny | The 26-second seismic signal

**What stays consistent when stations thousands of kilometres apart record the same interval?** We compared the timing and phase of ground motion across the Gulf of Guinea, the Atlantic and more distant stations. The project name follows the region associated with the signal in the literature. Our calculations have yet to locate its source.

[Evidence and next experiments](RESEARCH.md) · [Published frequencies](results/frequencies.csv) · [Reproduction code](run.py) · [All three projects](../README.md)

## Worldwide location tests

The [seven-continent study](seven-continents/README.md) screened 277 stations. A global timing search using 42 stations outside the original Cameroon and Greece arrays favoured a broad area in the Gulf. The [map](seven-continents/results/Guinea-world.png) shows why a shared signal can still give an unreliable direction. The [earlier estimates](seven-continents/previous/README.md) and the separate 2011 Namibia seabed pilot provide comparisons.

Run `python seven-continents/replay.py` from this directory to check the 2006 and 2011 tables offline.

## The strongest result

Both intervals show their highest mean phase consistency near **37.8 mHz**, corresponding to a period of about **26.5 seconds**. Each station pair can have a different phase offset. We ask whether its offset repeats across many windows.

| UTC interval, end excluded | Stations | Pairs | Highest bin in 5–200 mHz | Mean consistency |
|---|---:|---:|---:|---:|
| [11–17 April 2013](results/coverage-2013.csv) | 6 | 15 | 37.778 mHz | 0.1175 |
| [16–25 August 2023](results/coverage-2023.csv) | 12 | 66 | 37.778 mHz | 0.0738 |

![Phase consistency and same-time spectrograms from Algeria and Brazil](results/Station-comparison.png)

The two-hour transform has a bin spacing of 0.139 mHz. The shared bin supports the previously reported band. It cannot establish an exact, unchanging frequency. One- to four-hour windows put the maxima between 37.50 and 38.06 mHz. Leaving out each station in turn keeps the maxima in that range. The five-site August subset of Cameroon, St Helena, Uganda, Namibia and Zambia peaks at 37.64 mHz. Those five stations were absent from the April network.

The main calculation includes earthquakes. Ending the April run at 06:00 UTC on 16 April, before the [Khash earthquake](https://earthquake.usgs.gov/earthquakes/browse/m7-world.php?year=2013), retains the 37.778 mHz maximum. The records are short and selected. Shared stations, missing data and possible common disturbances limit inference. Ascension Island has only about 20% usable coverage in August.

## An exploratory timing result

In the 2021–23 event catalogues we found **11 of 30** distinct 16-second episode starts 44–54 hours after a 26-second start. One pair appeared in the reverse interval. The same interval emerged at three different grouping thresholds. A comparison of two August pairs with the waveforms gave **no clear evidence of a continuous sweep** through the predicted intermediate frequencies. See [timing controls and interpretation](RESEARCH.md#timing-experiment).

## Reproduce

From this directory, use Python 3.12 in a virtual environment. The first check uses only the standard library and committed tables.

```sh
python check.py
python -m pip install -r requirements.txt
python run.py
python check.py --rebuilt
```

The full run downloads the two catalogues and calibrated-record inputs into ignored `work/`, reuses cached files, and writes new results there. Allow about 0.5 GB of disk space. Use `python run.py catalogue` or `python run.py waveforms` for a partial run. The two paths are separate. The waveform test uses the two August dates fixed in [glide.py](glide.py). If an archive is unavailable, see [input details](RESEARCH.md#inputs-and-provenance) for the cache layout.

- [process.py](process.py) removes instrument response, aligns each vertical trace to UTC and leaves gaps missing.
- [phase.py](phase.py) writes the full pair spectra to `work/phase.csv` and `work/aug/phase.csv`. The [committed spectrum](results/network.csv) keeps both network means.
- [replay.py](replay.py) reconstructs the [event pairs](results/predictions.csv), [lag counts](results/lag12.csv) and [timing checks](results/checks.csv).
- [glide.py](glide.py) compares two proposed sweeps with the [measured local spectral contrast](results/glide.csv).
- [listen.py](listen.py) and [plot.py](plot.py) create a figure and stereo listening copies. Each 24-hour excerpt lasts 21.6 seconds at 4,000× speed. Algeria is on the left. Brazil or Zambia is on the right. The 30–49 mHz filter, independent gain and fades apply only to listening copies and the lower panels.

This is an AI-assisted exploratory study. The fixed-band result reproduces a known observation. The timing pattern and source models need independent tests.
