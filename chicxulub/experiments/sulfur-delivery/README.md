# Sulfur delivery: competing fast fallout and delayed aerosols

20 December 2026. Exploratory sensitivity experiments, not peer reviewed or an actual impact forecast. This extends the [transient ocean chemistry](../ocean-chemistry/TRANSIENT.md) study in a separate folder. It does not change the existing simulation or assign spatial concentrations.

## Why this matters

The mass of sulfur alone is insufficient to predict either acid rain or impact winter. SO3-rich material could rapidly form acid aerosols and be captured by returning coarse silicate grains; SO2 can instead oxidize and form longer-lived sulfate aerosols. These processes potentially compete for the same elemental sulfur budget.

See [source-anchors.csv](source-anchors.csv) for 14 structured numerical anchors; source summaries below also include qualitative results. Source anchors (different methods and definitions are **not** pooled):

- [Ohno et al. 2014](https://doi.org/10.1038/ngeo2095), abstract: hypervelocity impact experiments and a theoretical particle-coagulation model support fast acid formation and deposition in days. Full experimental table not acquired.
- [Tyrrell et al. 2015](https://doi.org/10.1073/pnas.1418604112), sulfur aerosol methods: box-model sensitivity includes 10 h and 0.5–10 y acid-addition e-folding times; much larger sulfur scenarios (480–1920 Gt S) than our lower estimate. The modeled very rapid deposition is not a field measurement.
- [Pope et al. 1997](https://doi.org/10.1029/97JE01743), section 6/Figure 5: alternative prolonged SO2-to-sulfate scenario; their computed aerosol sedimentation from 30 to 10 km takes approximately 0.7–1.3 y, with continued sulfate production for years. Our 1 y removal parameter is a sensitivity informed by this, not a reconstruction of that model.
- [Pierazzo et al. 2003](https://doi.org/10.1089/153110703321632453), abstract: 1D climate calculation suggests peak forcing may saturate over 30–300 Gt stratospheric S, with duration sensitive to loading. We do not calculate or scale their radiative forcing.
- [Tabor et al. 2020](https://doi.org/10.1029/2019GL085572), section 3.1: their SO2-only forcing omits initially emitted SO3 and additional impact-water injection, so the authors regard the duration as an upper estimate under their setup. It is not independent evidence of a slow sulfur partition.
- [Kaiho and Oshima 2017](https://doi.org/10.1038/s41598-017-14199-x), Methods: uses a 3% surviving sulfur fraction and discusses 1 and 100 micrometre acid/silicate particle sizes, referencing Ohno. The 97% fast case is a sensitivity inspired by this interpretation, not a measured or adopted fraction.
- [Rodiouchkina et al. 2025](https://doi.org/10.1038/s41467-024-55145-6): empirical 67 ±39 Gt elemental S (2 SD). [Artemieva and Morgan 2017](https://doi.org/10.1002/2017GL074879): numerical 325 ±130 Gt S and 425 ±160 Gt CO2. The initial pools here use these as separate alternative input scales with selectable effective delivery, not interchangeable measured airborne mass. 120 Gt is only an intermediate stress test suggested by the [formula audit](../sulfur-isotopes/FORMULA.md), not a corrected published estimate.
- [Henehan et al. 2019](https://doi.org/10.1073/pnas.1905989116), Fig. 1: approximately 0.25 pH-unit decrease at a marine boundary section with age resolution on the order of centuries. This is not an instantaneous global peak.

## 1. Competing deposition pathways

Let initial elemental S be split into fast acid-bearing aerosol F and slowly oxidizing gas G; A is slow sulfate aerosol. All stocks in fractions of initial S. With e-folds tf, to, tr:

    dF/dt = -F/tf
    dG/dt = -G/to
    dA/dt = G/to - A/tr
    dD/dt = F/tf + A/tr

D includes every delivery route; F+G+A+D=1. Fast fraction f sets F(0); G(0)=1-f and A(0)=D(0)=0. Thus sulfate that remains airborne cannot simultaneously acidify the sea. These are analytic 1st-order survival kernels, not a microphysical aerosol model; total sulfur is conserved in elemental equivalent units.

Source input variants: 10 hours fast, 1 year oxidation and 1 year slow removal; 3 days fast, 3 years oxidation and 1 year slow removal. The oxidation lifetimes are illustrative. Equal first-order oxidation/removal time constants use the exact limiting expression. We distinguish airborne elemental S as gas vs acid-bearing aerosol without assigning an optical depth or a particle size distribution.

The inherited carbonate model retains a 50 or 100 m uniformly mixed upper ocean, 3700 m total water-equivalent depth, 25 C, S=35, initial alkalinity 2300 µmol/kg, 900 ppm CO2, 10 y surface replacement, 2.5 m/day gas transfer, and 425 Gt CO2 pulse. Coupling: the ocean receives two strong-acid equivalents per effectively delivered S mole, concentrated globally over the existing ocean box area. Effective ocean delivery/neutralization fraction is 0.7 or 1.0, not a measured distribution; the rest goes in the separate “other delivered S equivalent” account. No independent neutralization chemistry, land runoff, weather, sediment dissolution, biological recovery or temperature feedback. All cases are counterfactual scenarios, not probability draws.

### Results: maximum sampled global-box pH decrease

144 cases, varying S, depth, partition, retention times and effective ocean acid delivery. Representative results for 0.7 ocean-effective fraction and 10 h/1 y/1 y pathway:

| S (Gt) | surface depth (m) | all slow | 50% fast | 75% fast | all fast |
|---:|---:|---:|---:|---:|---:|
|67|50|0.071|0.207|0.325|0.448|
|67|100|0.060|0.099|0.152|0.209|
|120|50|0.109|0.397|0.611|0.794|
|120|100|0.091|0.185|0.291|0.402|
|325|50|0.249|0.996|1.271|1.475|
|325|100|0.205|0.559|0.816|1.009|

The same 67 Gt can therefore have very different modeled acute effects: at 50 m, the tested 50% fast fraction misses a decline of 0.25 while 75% reaches it. At 100 m, even all fast fails in this effective-delivery case. With 120 Gt and 100 m, the 75% case crosses the threshold. These are tested fractions, not fitted threshold values or exclusions of actual global sulfur masses.

At 67 Gt and 50 m, 97% fast gives a minimum around day 2.1; all slow gives a minimum at about 1.74 y. Both give only ~0.024 decline at year 100. Therefore matching the magnitude of the proxy at a brief peak does not demonstrate that the proxy, which integrates a geological time window, could record that peak. Our existing model lacks long-lived biological and carbon-cycle changes. Very large pH drops are especially uncertain in this unbuffered simplified box.

## 2. Can falling grains capture that much sulfur?

A complementary **geometric encounter budget**, not the Ohno microphysics calculation. Assume uniformly distributed sulfur, fraction q already acid-bearing, fraction c of Earth swept by dust; all dust spheres cross the acid layer once. Collision/sticking efficiency E is unknown and varied. For dust radius r, aerosol radius a, dust density rho and column dust mass Mc:

    cross section per dust mass = pi*(r+a)^2 / (4*pi*r^3*rho/3)
    tau = E * Mc * cross section per dust mass
    globally captured fraction = q*c*(1-exp(-tau))

For a required capture fraction p, solve for column mass; p>=q*c has no finite solution. This captures why spatial co-location and the acid-ready fraction matter. A localized fall through only half of Earth's *uniformly distributed* sulfur cannot capture 75% even with arbitrarily much dust. Nonuniform co-located plumes invalidate that particular coverage bound; the general concept requires overlap integrated through time.

Illustrative 100 µm diameter dust, 1 µm acid droplet diameter, 2500 kg/m3 dust density, all sulfur already acid-bearing and globally swept:

| Capture fraction | E=1 dust Gt | E=0.1 dust Gt | E=0.01 dust Gt |
|---:|---:|---:|---:|
|50%|58|578|5776|
|75%|116|1155|11553|
|97%|292|2922|29222|

[Senel et al. 2023](https://doi.org/10.1038/s41561-023-01290-4) uses a total ~2000 Gt silicate emission parameter and Tanis fine sediment grains ~0.8–8 µm. We do **not** assign 2000 Gt to coarse, fast, co-located grains: its size distribution and residence time are different. The numerical comparison is a scale diagnostic only. Grain loading capacities, dynamic plume overlap, differential settling, evaporation, turbulent collisions, charge, coagulation, and buffering by Ca-bearing particles are all absent, so capture is not equivalent to ocean acid delivery. The model sweeps 20–250 µm dust diameters, 1–100% efficiencies, 25–100% coverage and 50–100% acid-ready material. It is not a spatial deposition map.

## Reproduce

From this directory (NumPy/SciPy, original adjacent ocean-chemistry files):

    python model.py > results.json
    python model.py --full > full-results.json
    python scavenging.py > scavenging-results.json
    python scavenging.py --full > full-scavenging.json

Committed result files include all peak summaries and a compact subset of time histories/geometry cases; full outputs include all time checkpoints and geometry combinations. The scripts verify flux quadrature against analytic cumulative deposition, mass and alkalinity balances, zero forcing, single-exponential equivalence to the previous model, peak sampling refinement and inversion of the capture budget. No full repository CI run or independent reproduction of the cited papers is claimed.

## What to obtain next

1. Ohno's actual impact-vapour SO3/SO2 ratios by shot, gas yields and pressure, and particle scavenging efficiency/size/time assumptions; test with independently measured aerosol physics.
2. Time-resolved modeled sulfate mass, vertical distribution, size and deposition rates; condition acid delivery and optical forcing on the same conserved sulfur partition, rather than independently selecting large acid and long-lived sulfate budgets.
3. Regional sulfur/particle size/deposition observations, including land/ocean redistribution and age uncertainty. Retain sulfate species and grain sizes; don't mistake a sedimentary global-equivalent estimate for a local deposition mass.
4. Re-run the ocean chemistry with a spatial mixed-layer map, buffering and coupled climate/biological effects before comparing against Henehan's proxy observation operator.
