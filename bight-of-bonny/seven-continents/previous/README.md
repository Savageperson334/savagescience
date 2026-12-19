# Earlier location estimates

These are saved comparisons from separate experiments. The [worldwide replay](../README.md) uses different window lengths and station selections. The location estimates share records and cannot be counted as independent discoveries.

## August 2006

![Two array bearings and a separate timing estimate](Guinea-bearings.png)

Two-hour phase measurements from 27 Cameroon and 38 Greek stations give directions of 250° and 217.5° clockwise from north. Their great circles intersect at 0.29°N, 2.07°W. Direction was scanned in 0.5° increments on a sphere of radius 6,371 km. This is an apparent crossing under a plane-wave approximation.

- [Crossings](crossings.csv) include six-day splits, single omissions and alternating subsets. A false forward flag means at least one fitted ray points away from that intersection.
- [Eight frequency bins](frequency-fixes.csv) span up to 458 km between combined-period estimates. Adjacent bins share tapered windows. Their spread cannot establish separate physical emitters.
- [Cameroon-only fits](extended.csv) used spherical wavefronts. Omitting CM04 changed the best fit from the Cameroon coast to a competing offshore point.
- [Timing comparison](distance.csv) used 12 distant receivers, overlapping six-hour windows and 0.25° grid spacing. The 36.5–39.5 mHz peak at 3.5 km/s was 1.75°N, 0.25°E, about 305 km from the bearing intersection. The five ratios compare the coastal fit, its offshore alternative, the 2023 reference, the 35.7 mHz Cameroon fit and 5°N, 5°E. Part 0 covers August 1–12, part 1 August 1–6 and part 2 August 7–12.

## August 2023

![Illustrative deep and shallow sites compared using swell pressure and timing](Gulf-of-Guinea.png)

[Frequency checks](Frequency-check.csv) compare 20 stations across August 19–24 and 25–30. Each interval used six-hour Hann windows stepped hourly. For each pair, average normalized cross spectra and evaluate the correlation envelope at relative surface travel times for 3.5 km/s. The three one-mHz slices around 38 mHz failed to separate the locations consistently. The fractions in the CSV refer to maxima for those scans.

The map uses a separate continuous-envelope timing calculation. Its 95% lines are score contours. The site at 5°N, 5°E was chosen after looking at the bathymetry as an illustration. The seabed pressure factor 1/cosh(kh) assumes direct linear swell forcing, with wavenumber k from the finite-depth dispersion relation and water depth h. It cannot determine seismic source depth or exclude other mechanisms.
