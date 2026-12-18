# Mechanical reference: seismic arrivals and ocean excitation

2026-12-18. Run `python chicxulub/experiments/mechanical/model.py` from any directory.
Output: [results.json](results.json). Existing paleo-site positions are reused without fitting
new plate rotations. Three independent reference families are deliberately kept distinct:
modern ak135 travel times, Meschede et al.'s seismic simulation, and Range et al.'s tsunami simulation.
The new bottom-heave calculation is a synthetic coupling benchmark, not a forecast.

## 1. Travel time

Kennett et al. (1995), [ak135 model](https://rses.anu.edu.au/seismology/ak135/intro.html),
[summary tables](https://web.ua.es/urs/sismosurs/ondas/AK135tables.pdf), phase travel times at
0 km source depth, summary pp. 14–15 (26°, 28°) and p. 91 (180°).
Selected P values: 334.50, 352.50 s; selected S: 606.14, 637.69 s.
PKPdf (PKIKP) at 180°: 1212.53 s. These are model arrivals, not amplitudes or measurements of the impact.
Only interpolate between 26 and 28 degrees, not across phase branches. Surface waves use
an illustrative group speed interval of 3–4 km/s (not an ak135 surface dispersion solution).

Using the [existing approximate paleo map fit](../tsunami-travel-results.json):

| Site | P/PKPdf | S | Surface-wave travel interval |
|---|---:|---:|---:|
| Tanis (66 Ma map) | 5.77 min | 10.44 min | 12.64–16.86 min |
| Tanis (69 Ma map) | 5.76 min | 10.43 min | 12.63–16.84 min |
| Antipode | 20.21 min | not evaluated | 83.40–111.19 min |

The map labels reflect native map history; the positions use a coarse rigid continental
alignment, not independently verified site paleocoordinates. Similar arrival estimates are
partly a consequence of the rigid rotation. The map incorrectly puts the impact on land;
the results are not independent geography validation. A modern radial travel-time model
does not resolve ancient crust and regional structure, source duration, or waveform onset.
In particular, a first seismic arrival does not establish when sediment deformation occurred.

## 2. Motion intensity

Meschede, Myhrvold & Tromp (2011), [GJI 187, 529–537](https://tromp.princeton.edu/publications/antipodal-focusing-seismic-waves-due-large-meteorite-impacts-earth),
[author-hosted paper](https://ites.unistra.fr/websites/eost/ites/Pages_Perso/Zacharie_Duputel/Papiers/meschede_etal_2011_gji.pdf):
their 3D heterogeneous modern Earth proxy model gives approximately 4 m peak antipodal
displacement, versus 15 m in the simpler spherical model. Their source uses a 10 km,
2700 kg/m³, 20 km/s body and momentum near 3e19 N s; resolved periods are about 17 s and longer.
Peak displacement is not a permanent uplift, and the paper does not determine the full
vertical bottom-motion field of the 66 Ma ocean. Stress/velocity at depth must not be
substituted for surface PGA or PGV. No Tanis ground amplitude is assigned here.

For intuition only, if a single component has displacement amplitude 4 m at period T,
velocity amplitude is 2πA/T and acceleration amplitude is (2π/T)²A:

| T (s) | velocity (m/s) | acceleration (g) |
|---:|---:|---:|
| 20 | 1.257 | 0.0403 |
| 50 | 0.503 | 0.00644 |
| 100 | 0.251 | 0.00161 |
| 200 | 0.126 | 0.000403 |

These are kinematic sensitivity examples, **not** predicted felt motion or upper/lower
bounds. Recover actual velocity and acceleration from time histories with known bandwidth.

## 3. Can antipodal shaking excite an ocean wave?

Meschede et al., discussion §4(v), suggest a secondary tsunami from large-scale
oscillatory seabed movement over a roughly 500 by 500 km region. The existing direct
tsunami routing gives about 28.7–29.2 h to nearby ocean cells at the antipode, much later
than the illustrative 1.39–1.85 h surface-wave interval. These are different mechanisms.

We test a spatial Fourier component with wave number k=2π/λ in a constant-depth
inviscid linear ocean. The vertical bottom displacement is prescribed as b(t)=A sin²(πt/T)
for 0≤t≤T, initially and finally zero. The linear potential-flow free-surface equation is

    η'' + ω²η = sech(kH) b''
    ω² = g k tanh(kH)

where H is still-water depth. The equation follows by satisfying the linear bottom
vertical-velocity boundary condition and the linear kinematic and dynamic surface
conditions. After forcing ceases, free amplitude is sqrt(η(T)² + [η'(T)/ω]²).
The calculation uses a Green-function quadrature and an independent ODE integrator;
free-oscillator energy conservation, zero forcing, amplitude linearity and small
surface-amplitude/depth are checked.

The 27 cases combine depths 1, 3, 5 km, wavelengths 100, 250, 500 km, and pulse
durations 100, 200, 500 s, all with an **assumed vertical amplitude** of 4 m.
In the illustrative 3 km deep, 250 km wavelength case:

| Duration | Free surface amplitude |
|---:|---:|
| 100 s | 0.86 m |
| 200 s | 1.70 m |
| 500 s | 3.98 m |

The sweep spans approximately 0.25–6.43 m for this input grid. It is not a confidence interval.
We cannot infer the actual spectrum, direction, coherence, basin geometry, phase, or
bottom-heave vertical component from a single peak seismic displacement. These are
single-mode amplitudes following an idealized forcing, not coastal runup or observed
wave heights. The actual forcing may be much smaller or larger or cancel spatially.
This test demonstrates the need for a time-resolved seismic-to-ocean coupling interface.

## 4. Direct tsunami reference

Range et al. (2022), [AGU Advances](https://doi.org/10.1029/2021AV000627), §2.2 and §5.1:
fiducial 1 km constant-depth hydrocode produced a rim wave around 1.5 km high at
220 km distance and 600 s; height/depth ≈1.5, so it is outside linear theory.
The Half Crater case has 3.90e19 J (MOM) and 3.84e19 J (MOST) at four hours **post-handoff**,
a 1.55% difference relative to their mean. The two solvers share forcing and assumptions:
agreement is a method comparison, not independent evidence of the event.
Do not identify their energy budget with the Meschede seismic model.

The [replication dataset](https://doi.org/10.7910/DVN/GWOFIO) is CC0 per the local
[manifest](../../data-acquisition/original/range-manifest.json). Highest-value bounded
acquisitions (not downloaded here):
- MOST_max_output.nc, Dataverse file 5028698, 73,609,704 bytes: inspect variables,
  units, masks, scenario identity, and maximum amplitude/current definitions before use.
- tarball_pre_impact_bathymetry.tar, file 5245660, 61,617,152 bytes: higher-resolution
  0.1° and 0.2° native bathymetries and the original source geography.
- SI_Fig4_data.mat, file 5245654, 758 bytes: verify contents against paper/README;
  note the README names an SI_Fig3_data.mat energy file whereas the manifest says Fig4.
Avoid multi-GB timestep and hydrocode files without a specific target.

## Next discriminating work

Acquire the bounded published tsunami fields and grid metadata. Obtain seismic waveforms
(or digitize published traces with uncertainty), extract vertical bottom displacement
and spatial phase, and couple them to ocean response using the native paleobathymetry.
For Tanis, compare actual ground acceleration/velocity and local basin response
against deposit timing and mechanics; current travel times alone do not resolve the surge mechanism.
