# Does the sulfur formula change the answer? (Report 10, GEX13)

17 December 2026. AI-assisted, preliminary, not peer reviewed. This checks the main claim in the [sulfur isotope audit](README.md) and estimates its effect.

[Script](formula.py) · [Results](formula-results.json)

## Findings

1. **The audit read the formula correctly.** [Rodiouchkina et al. 2025](https://doi.org/10.1038/s41467-024-55145-6), equations 4–6, subtract the background from both measurements, then divide by the target's own isotope value. Standard mixing of two sources divides by the target value minus the background.
2. **For layers with a positive background, the printed formula counts too little impact sulfur.** It returns the true amount times two factors: the impact's share of the sulfur in the layer, and (target − background) ÷ target. Both are below 1. This was checked on 20,000 made-up mixtures.
3. **At the two Alberta sites, the standard formula gives 1.22 to 1.76 times as much.** The range covers two choices of background and four thicknesses.
4. **The paper's main conclusion would survive.** If the same factor held at every site, 67 Gt would become about 82–118 Gt. That is still below the older computer-model estimate of 325 ± 130 Gt.

| Background used | Coulee | Farm |
|---|---|---|
| Published Coulee curve (0.06% sulfur, 2‰) | 1.25–1.44 | 1.22–1.27 |
| Each site's own layers below the boundary | 1.46–1.76 | 1.38–1.44 |

## Limits

- **This is not a corrected estimate.** The authors' spreadsheet has not been checked. They may have used a different calculation from the one printed.
- Only two of the five sites have layer data here, and they are 2.5 km apart.
- The factor can go the other way. Where the background is negative, the two errors partly cancel and the printed formula can even count too much.
- Simple mixing ignores volcanic sulfur and microbes. Both matter at these sites, as the audit shows: some layers do not fit a three-source mix at all.
- The formula was read through an automatic transcription of the open-access copy.

## Next

1. Ask the authors how equation 6 was applied. This is the quickest way to settle it.
2. Until then, keep 67 Gt in the scenarios, with about 120 Gt as a test of whether it matters for the ocean chemistry.
