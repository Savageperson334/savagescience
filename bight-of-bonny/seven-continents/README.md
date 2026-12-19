# Can more stations locate the 26-second signal?

[Project home](../README.md) · [Station inventory](results/inventory.csv) · [Timing results](results/blind.csv) · [Earlier location tests](previous/README.md)

**The timing data support a broad area in the Gulf of Guinea.** Using 42 stations outside the original Cameroon and Greece arrays, the full-period peak was at 3°N, 0°. The earlier candidate at 2°N, 1°E retained 99.99% of the maximum score. Neither point resolves an individual structure or its depth.

![Station coverage, Gulf timing map and held-out coherence for six regional groups](results/Guinea-world.png)

## Which observations held up?

| Test | Result | Interpretation |
|---|---|---|
| [Worldwide timing](results/blind.csv) | 861 pairs at 38 mHz, 1–12 August 2006. Six-day peaks at 3°N, 1°E and 3°N, 2°W | 337 grid nodes reached 95% of the peak. The outline measures similar fits, not confidence. |
| [New sites alone](results/blind.csv) | The 29 additional stations peaked at 5°N, 1°E for the full period but in the Pacific for the second half | The new stations alone did not locate the source consistently. |
| [Timing against Cameroon](results/locations.csv) | Using the Cameroon beam as a reference moved the full-period peak to 3°N, 4°E | The result depends on propagation assumptions and which stations are compared. |
| [Regional groups](results/regional.csv) | Greece, the eastern US and Türkiye exceeded their shuffled 99th percentiles on later dates | Greece pointed near the expected direction. The US and Türkiye differed by about 48° and 15°. |
| [Individual stations](results/station-check.csv) | 16 of 42 passed the adjusted shuffle screen at 38 mHz and one at the 44.5 mHz control | The South Pole result failed a separate circular shift check. Marginal matches need replication. |

The [geometry test](results/geometry.csv) measures how well an ideal plane wave at one fitted bearing can also fit the expected bearing when speed varies. For the first half the US array retained 75% of ideal power despite the two bearings being 48° apart. The Turkish array retained only 10%. Array geometry alone leaves much of the Turkish discrepancy unexplained. Calibrate paths on known events and repeat on new dates before combining bearings.

## Offline replay

From this directory, with Python 3.12 and the [project dependencies](../requirements.txt) installed, run

```sh
python replay.py
```

The command runs the 2006 and 2011 analyses in an ignored `work/` folder, compares seven tables to the committed snapshots and verifies the generated PNG. The input spectra and downsampled pilot traces are included. No archive connection is needed. The [earlier experiments](previous/README.md) are comparison snapshots outside this replay.

## Coverage and methods

The [inventory](results/inventory.csv) counts 277 distinct stations after screening. Of the 235 in regional groups, 27 provide the Cameroon reference and 202 form six receiving arrays. The remaining six New Madrid stations were checked individually. The 42 worldwide timing stations include three Chile Ridge stations that were also checked separately. A station passing the coverage screen does not imply a detection.

- **Preprocessing.** The [inputs](inputs/) pair station CSVs with selected complex Fourier bins in NPZ files. Each row of `z` corresponds to a station, then UTC window and frequency in `f` (mHz). [prepare.py](prepare.py) records the transformation from 1 Hz EarthScope LHZ data. It interpolates fractional start times onto UTC seconds and fills isolated missing seconds with two valid neighbours for US, NM, old and far. It applies a Hann taper to four-hour windows without overlap and corrects the instrument response. The analysis masks windows touching one hour before to three hours after M5.5+ events in the [USGS snapshot](inputs/quakes.csv). Four bands have half-width 0.5 mHz and bin spacing about 0.0694 mHz. Adjacent bins are correlated.
- **Array comparison.** [arrays.py](arrays.py) requires 80% coverage in each half and 75% of selected stations per window. The Cameroon reference uses 250° and 3.62 km/s derived from both halves of the earlier experiment. The date split therefore tests receiver settings only. Scan all bearings and speeds from 3.1 to 4.3 km/s on 1–6 August, then hold the settings fixed for 7–12 August. Compare the mean magnitude of complex coherence over frequency bins with 1,999 shuffles of whole windows and all nonzero circular shifts. The check_az field refits the second half as a diagnostic. The expected direction to 2°N, 1°E does not constrain the fit.
- **Individual channels.** [station.py](station.py) chooses a delay on the first six days and tests the fixed delay on the last six. The q column uses Benjamini–Hochberg adjustment across both bands and 42 stations after 9,999 window shuffles. Serial dependence and shared stations limit inference.
- **Timing.** [blind.py](blind.py) uses no Cameroon or Greek waveforms. It averages phase-normalized cross spectra over windows, then scores their band sums at predicted differential travel times. Require 15 valid windows per half per site, at least ten shared windows per pair and equal pair weights. The global grid uses a 6,371 km sphere, one-degree steps and five-second lag increments. The reference comparison in [locate.py](locate.py) uses the same receivers against the Cameroon beam. Both tables use part 0 for all dates and 1 and 2 for the first and second halves. The old group has 13 previously sampled receivers. The new group draws from far and YJ. The nominal group speed is 3.5 km/s with checks at 3.3 and 3.7 km/s.

## Namibia pilot, 1 August 2011

[WALPASS](https://www.fdsn.org/networks/detail/6A_2010/) recorded ground motion on land and at the seabed. The [pilot](walpass/pilot.py) uses WP01 on land plus WPO03 and WPO09 offshore, 00–04 UTC. The offshore sites include hydrophone and vertical seismic channels. We filtered the original 100 Hz data to 1 Hz and compared uncalibrated counts in twelve 20-minute windows.

[Vertical coherence](walpass/pilot.csv) between the seabed sites was 0.787 at 38 mHz against a 28–48 mHz median of 0.703. Hydrophone coherence was 0.235 against 0.222. Nearby frequencies were also coherent. This short recording establishes data availability and does not isolate a Gulf source. No pressure calibration or absolute amplitudes are inferred. The 2011 pilot contributes no measurements to the 2006 map.

## Data and credit

- [EarthScope](https://service.earthscope.org/) MiniSEED and StationXML for 1 August through 13 August 2006 UTC, end excluded. See [USGS ComCat](https://earthquake.usgs.gov/fdsnws/event/1/) for earthquake metadata. The maps use GMT SRTM15+ relief.
- [XB Cameroon Volcanic Line](https://www.fdsn.org/networks/detail/XB_2005/), [XS MEDUSA](https://www.fdsn.org/networks/detail/XS_2006/), [YL North Anatolian Fault](https://www.fdsn.org/networks/detail/YL_2005/), [XP Tien Shan II](https://www.fdsn.org/networks/detail/XP_2005/), [XF Rivera](https://www.fdsn.org/networks/detail/XF_2006/), [XY Coast Mountains](https://www.fdsn.org/networks/detail/XY_2005/) and [YJ Chile Ridge](https://www.fdsn.org/networks/detail/YJ_2004/).
- [US](https://www.fdsn.org/networks/detail/US/), [NM](https://www.fdsn.org/networks/detail/NM/), [G](https://www.fdsn.org/networks/detail/G/), [II](https://www.fdsn.org/networks/detail/II/) and [IU](https://www.fdsn.org/networks/detail/IU/).
- Heit, Yuan, Jokat, Weber and Geissler (2010), [WALPASS Network, Namibia, 2010/2012](https://doi.org/10.14470/1N134371), GFZ Data Services. See [channel metadata](walpass/metadata.txt). Third-party data retain their original terms.
