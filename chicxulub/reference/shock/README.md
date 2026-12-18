# Shock-compression material reference

Independent benchmark for the first compression at a locally planar, normal impact interface. It is a step between the initial target geometry and a real multiphase hydrocode, not a reconstruction of Chicxulub's pressure field. No dependency on the Earth or target geometry code.

## Run

Python 3, standard library only.

    python shock.py --csv > cases.csv
    python -m unittest -v
    python shock.py > full_results.json

The JSON includes individual shock speeds, densities, energies and source checks. The committed CSV summarizes 210 branch-specific tests (including lower-speed laboratory-style comparisons). Each row represents a pair of reference curves, not an independent physical impact. Blank strict pressure means no supported pressure match, not zero pressure.

## Physical model

Use g/cm³, km/s, GPa and MJ/kg throughout (numerically compatible). For a single steady shock starting from stationary material, with initial pressure negligible:

- Empirical relation: Us = C0 + s up
- Momentum jump: P = rho0 Us up
- Mass jump: rho/rho0 = Us / (Us - up)
- Energy jump: delta e = P (1/rho0 - 1/rho) / 2 = up²/2

For impact speed v, the interface velocity u is found by equating the target pressure at up=u to the projectile pressure at up=v-u. The projectile's up here is the decrease in its velocity from its initial state. This is a two-shock, one-dimensional, semi-infinite problem, not a finite crater simulation. Pressure matching and the energy/mass jump do not determine temperature, entropy, melting or decomposed fraction.

Each fit has a working domain. The default solver intersects both domains and only solves inside their overlap. Some bounds are conservative analyst-chosen working limits, not experimentally established full validity limits; see materials.json. The explicit sensitivity mode extends a single line and marks any out-of-band result. Never interpret those cases as independently validated estimates or splice branch discontinuities together. The low/high water and calcite alternatives are deliberately separate. No angle correction is applied: 12, 18 and 20 km/s are ideal normal speeds, not the vertical components of a specified oblique impact.

A small optional Mie–Grüneisen pressure extension is available: P(rho,e)=PH(rho)+Gamma rho (e-eH(rho)). It inverts a single linear reference curve only within its compression-density domain. Gamma is constant here (or explicitly supplied); the reference values in the anhydrite paper are not a calibration of constant Gamma at all compressed densities. This is a mathematical EOS interface example, not a phase-aware EOS, temperature model, or release integrator. No tension or expansion is implemented.

## Sources and evidence

- [Meteorite shock experiments (1997), Table 1 and Fig. 2](https://web.gps.caltech.edu/~asimow/TJA_LindhurstLabWebsite/ListPublications/Papers_pdf/Seismo_1935.pdf): Murchison CM2 (density 2.244 g/cm³, substantial porosity) and Bruderheim L6 (3.337 g/cm³). Six single-wave shot states are retained as checks, at reported shot-specific initial densities. Low-pressure multiwave observations are excluded from single-wave fit domains. Murchison laboratory sample reaches about 85 GPa; Bruderheim about 124 GPa. These are analogs, not measurements of the impactor.
- [Calcite laser shock experiments (2022)](https://doi.org/10.1016/j.icarus.2022.114901): natural calcite initial density 2.71; section 3 reports a change in fit between earlier sub-100 GPa data and the new 200–960 GPa range. Leave 100–200 GPa unsupported. Test checks conservation against shot 42169 (reported 256 GPa). The paper distinguishes behavior under compression from products on release.
- [Forsterite laser shock experiments (2016)](https://pmc.ncbi.nlm.nih.gov/articles/PMC4972465/): three fitted particle-velocity intervals, using 3.226 g/cm³ crystal density; high branch capped at highest tabulated particle velocity 13.35 km/s. These dense single-crystal Mg2SiO4 data cover much higher pressures than the meteorite fits but omit the impactor's actual composition and porosity. This is a separate silicate endmember, not a replacement carbonaceous projectile model. No extrapolation sensitivity rows generated for these branches.
- [Yang and Ahrens (1998), Tables 1, 3 and 4](https://doi.org/10.1016/S0012-821X(98)00006-5): distinct crystal and ~30% porous anhydrite parameters. The dense high-pressure phase has a different reference density (3.68 g/cm³), so its fit cannot simply be plugged into a single ambient-crystal Rankine–Hugoniot jump. Retain only the low-phase fit with conservative 10–30 GPa working range; [Prescher et al. (2011)](https://www.clemensprescher.com/wp-content/uploads/2017/01/Prescher-et-al.-2011-Shock-experiments-on-anhydrite-and-new-constraints-on-the-impact-induced-SOx-release-at-the-K-Pg-boundary.pdf) discuss the transition near 33 GPa. Porous anhydrite is a dry porous sample, not saturated evaporite sediment. Its fitted shock states span approximately 13–76 GPa.
- [Gupta et al. (2001), reanalysis](https://doi.org/10.1016/S0012-821X(01)00327-2): revised entropy and vaporization criteria for dense anhydrite using improved modeling of the same porous experiments. Do not count these publications as independent experiments. The values in materials.json retain study identity rather than averaging.
- [Shin et al., Tables 1–2](https://calhoun.nps.edu/server/api/core/bitstreams/ea93469a-9cd5-496e-ab78-af03059c16e4/content): water shock reference states at 20 °C and 1 bar and Fusheng two-line fit. Initial density is reciprocal of 1.0018 cm³/g. Table 1 checks reconstruct reported pressures; fit deviations are not measurement uncertainty. Fit branch ends at 7.5 km/s particle velocity; no ambient fresh-water high-pressure extension established here. This is not salt water.
- [Grady, Equation of state of dolomite from shock (Fig. 1)](https://artefacts-discovery.researcher.life/full_text/DA-2/e1/e1d54a77eb4d3688afbb87e931d59674/full_text/f64e03f5b65e5ec88300fe39f7432d34.pdf): 5.29 + 1.16 up fit; selected 2.84 g/cm³ density and 15–45 GPa working band from the earlier dolomite rock experiment. The compiled experimental data extend further; this is a deliberately limited initial proxy.

## Reproduced results

210 cases; 15 have both fits inside working ranges. Recomputed pressures for six meteorite shots differ from the reported values by less than 0.01 GPa using reported shot velocities and densities; the water fit differs from the tabulated pressures by up to 1.19 GPa. These are consistency checks, not independent experiments or uncertainty bounds.

Dense forsterite into calcite, using only fits in their working ranges:

| Normal speed (km/s) | Pressure (GPa) | Calcite density (g/cm³) | Calcite energy increase (MJ/kg) |
|---:|---:|---:|---:|
| 12 | 219.5 | 5.98 | 22.1 |
| 18 | 429.7 | 6.90 | 48.2 |
| 20 | 517.1 | 7.17 | 59.3 |

The 18 km/s Murchison–high-calcite extrapolation gives 337 GPa, but the projectile is outside its measured domain; dense-forsterite result above is inside both selected fit domains, but its composition is not representative of the whole projectile. Neither is a Chicxulub pressure prediction. The two results illustrate the sensitivity of contact pressure to material choice.

The sulfur implication: reported modeled release/vaporization onset is 81 ± 6.5 GPa for dense vs 26.9 ± 1.1 GPa for porous anhydrite in 1998; revised dense onset is 32.5 ± 2.5 GPa in 2001. Corresponding complete criteria are 155 ± 13, 67 ± 6, and 122 ± 13 GPa, respectively. These are study-dependent criteria, not a sulfur production function. A temperature and entropy consistent release path, reaction kinetics, residual/recombined sulfur and transport to altitude must be modeled before translating target inventory into atmospheric injection.

## Next integration

1. Obtain high-pressure, ambient-start H2O, anhydrite, gypsum, carbonate and silicate EOS tables (including release and phase boundaries); source a realistic porous carbonaceous impactor EOS.
2. Implement a conservative 1D finite-volume shock/release benchmark with explicit material interface fluxes and appropriate multiphase EOS; validate against separate plate impact data, reflection/transmission and rarefaction tests. No averaging pure mineral Hugoniots into a sediment EOS.
3. Import target column geometry in meters and densities in SI; map all pure phases and pore fluid explicitly. Verify mass, momentum, energy and interface convergence before scaling to 2D axisymmetry or oblique 3D.
4. Couple a calibrated sulfur release/recombination closure only once shock and release paths are validated.

Missing now: gypsum, deeper crust/mantle EOS, pore collapse and saturating pore fluid, temperature, strength, multiple shocks, rarefactions, impactor size and geometry, gravity, attenuation, chemical kinetics and any global consequences. This module is a material benchmark, not a hydrocode.
