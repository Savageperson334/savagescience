# Heat just behind the impact (Report 12, GEX15)

18 December 2026. AI-assisted, preliminary, not peer reviewed. Figures 1 to 3 of [Morgan et al. 2013](https://doi.org/10.1002/2013JG002428) were supplied as images by the project owner. Figure 3 gives how much debris falls at every angle off the asteroid's path, including behind the impact, where no heat curve is published.

[Script](uprange.py) · [Mass flux](morgan-mass-flux.csv) · [Results](uprange-results.json)

![Heat just behind the impact, and the directions that fit](uprange.png)


**Update, Report 14:** the 8 kW/m² ignition rule used here is replaced in [Report 14](../ignition/README.md) by a fuel fitted to measured ignition times. Dry litter then needs 15–42 kW/m², and an unburned interior fits a southwest path in both the low and high estimates.

## Findings

1. **"Behind the impact" does not mean "no heat" near the edge.** At about 2,300 km, debris falls only three times more thinly at 97.5° off the path than at 60–90°. Carried over to heat, that gives Colorado 11–30 kW/m² on a straight-southwest path. Grass can ignite at 8.
2. **An unburned interior now fits only a narrow range, under one assumption.** If heat falls in step with the debris, travel toward 191–219° (south-southwest) fits a burned El Rosario and unburned inland sites. Collins et al.'s southwest sector overlaps this for 38% of its width. If heat falls more slowly, no direction fits.
3. **Tanis on a southwest path gets 3–17 kW/m²,** not "too weak to ignite". On a northwest path it gets about 44–55.
4. **This puts my estimate at odds with the authors' own words.** The paper calls heat 90–180° off the path too low to ignite plants. That may hold for most of that range. Just past 90°, near the crater, their own debris chart suggests otherwise.

| Inland site | Degrees off a southwest path | Peak heat, low–high estimate (kW/m²) |
|---|---|---|
| Colorado (3 sites, about 2,290 km) | 99–100° | 11–30 |
| North Dakota (Mud Buttes, 3,038 km) | 113° | 3–17 |
| Saskatchewan (2 sites, about 3,450 km) | 113–114° | 2.5–14 |

## How the estimate works

1. Mass flux was read from Figure 3 at every 15° step, for three distances.
2. For each distance, the published heat peaks at 0–90° were matched to the mass flux there. Heat rises only with about the 0.27–0.37 power of mass flux, because thick debris shields the ground from the hottest layers above.
3. Past 90° no heat is published, so two estimates bracket it:
   - **High:** the same shallow power law continues.
   - **Low:** below the 60–90° level, heat falls in direct proportion to mass flux, as it should once the debris is too thin to shield.
4. Heat at each site is interpolated between distances, and every travel direction from 0° to 359° is tested. El Rosario must reach 8 kW/m²; for an unburned interior, all six inland sites must stay below it.

The power-law fits miss the published peaks by under 5%. Reading error on the log scale is about one pixel, or 3%.

## Limits

- **This is an extrapolation of a published model, not the model itself.** The authors ran the heat calculation and say uprange heat is too low. If their uprange numbers were available, they would replace these.
- Only peak heat is used. Behind the impact the pulse may be weaker but longer, and ignition depends on both.
- Velocity of the falling debris is assumed to depend on distance, not direction.
- Within 0–90° the model varies smoothly, so straight ahead it runs a little above the published 0–30° peak (59 against 56 kW/m² in Colorado on a northwest path).
- The first two supplied figures (shock pressure, speed, angle and mass flux over time) were not used. Without their captions, which direction each shows is not certain.

## What this means

The fire evidence no longer clearly favours a southwest path. Three readings remain:

- The path ran south-southwest and heat fell off steeply behind the impact, so the interior did not burn.
- The interior did burn in part, as Report 09's charcoal estimate allows. Then many directions fit, including northwest.
- Peak heat alone is too simple a test of ignition.

## Next

1. Compare charcoal at the Colorado sites with the northern ones. On a south-southwest path Colorado is close to the edge, so any difference matters.
   - **Status, 18 December:** no open source gives per-site values. [Belcher et al. 2003](https://doi.org/10.1130/G19989.1) report no or below-background charcoal at all six sites, Colorado to Saskatchewan, with no north–south difference stated. The only open per-site record is Figure 2A of [Belcher et al. 2009](https://pmc.ncbi.nlm.nih.gov/articles/PMC2657452/), at 480 pixels too small to separate the charcoal line from the PAH line.
   - With no difference reported, this test cannot narrow the direction further. Every direction where Colorado burns and the north does not is already excluded under both readings above.
   - Needed: Figure 2 of Belcher et al. 2003 or the site figures of [Belcher et al. 2005](https://doi.org/10.1144/0016-764904-104), which give charcoal by site.
2. Test litter ignition with the long, weak pulses expected behind the impact, using the [El Rosario study's](../el-rosario/README.md) fuel model.
