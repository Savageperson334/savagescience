# Element baseline dataset

**Version:** Draft 0.1  
**Rows:** 118, one per element, ordered by atomic number  
**Generated:** 2026-12-13

This is a consistent starting dataset for examining how elemental values relate. It preserves the source's displayed values and uncertainty notation, while adding parsed numeric columns where they can be extracted safely.

## Sources and scope

- **Atomic identity and standard atomic weights:** CIAAW, [Abridged Standard Atomic Weights 2024](https://ciaaw.org/abridged-atomic-weights.htm). The current page says its values are based on the Atomic Weights 2021 report, with 2024 revisions for Gd, Lu, and Zr.
- **Neutral-atom configurations and first ionization energies:** [NIST Atomic Spectra Database (ASD)](https://physics.nist.gov/asd), version 5.12, bulk neutral-atom query for H–Og I. The output returns 108 rows (H through Hs) with cited reference codes and ionization-energy uncertainties.
- **Period, group, and display block:** derived from the conventional long-form 18-column table with period spans 2, 8, 8, 18, 18, 32, 32. These are layout classifications, not independent measurements. The display block follows the electron-configuration block convention, so helium is s-block despite its group-18 position.

Accessed 2026-12-13. The two source datasets do not necessarily share the same update schedule.

## Column guide

| Columns | Meaning |
|---|---|
| `Z`, `symbol`, `element_name` | Element identity. Names use CIAAW spellings. |
| `period` | Conventional long-form period, 1–7. |
| `group_iupac_display` | Conventional IUPAC group number, 1–18. Blank for the lanthanoid and actinoid rows because their group-3 membership/placement is not settled by the row layout. H is assigned to 1 and He to 18 in this layout. |
| `display_block` | Conventional electron-configuration block (s/p/d/f); helium is s-block despite being placed in group 18. For the lanthanoid and actinoid rows, f denotes their conventional displayed series. Use NIST configuration fields to inspect the actual listed ground state. |
| `nist_ground_state_shells` | NIST ASD “Ground Shells” field, including the noble-gas core and occupied subshells. |
| `nist_ground_state_configuration` | NIST ASD “Ground Configuration” field. This is a spectroscopic configuration field and can include term notation. |
| `nist_ground_state_term` | NIST ASD spectroscopic ground-state term as displayed. |
| `nist_first_ionization_energy_eV_display` | NIST ASD first ionization energy with its original qualifier notation retained. |
| `nist_first_ionization_energy_eV_value` | Numeric part parsed from the displayed value. Use alongside, never instead of, the display and qualifier fields. |
| `nist_first_ionization_energy_qualifier` | `parentheses` or `square_brackets` when present in the NIST display; blank otherwise. The notation is preserved without interpreting it here. |
| `nist_first_ionization_energy_uncertainty_eV` | NIST ASD uncertainty, in eV. Blank when no NIST row was returned. |
| `ciaaw_abridged_standard_atomic_weight_2024_display` | CIAAW value exactly as reported, including ± notation or em dash. |
| `ciaaw_relative_atomic_mass_value` | Numeric central value parsed from a CIAAW value reported with ±. Dimensionless relative-atomic-mass value; numerically equivalent to the value in u for atomic mass. |
| `ciaaw_reported_uncertainty` | Numeric value following ± in the CIAAW display. This is the reported allowance/uncertainty, not a universal uncertainty for every sample. |
| `ciaaw_interval_low`, `ciaaw_interval_high` | Bounds parsed only if CIAAW reports an explicit interval. |
| `ciaaw_value_type` | Parsing status: `reported_plus_minus`, `reported_interval`, `reported_single_value`, or `no_standard_atomic_weight`. |
| `ciaaw_note_codes` | CIAAW note letters. See definitions below. |
| `nist_asd_reference_codes` | Bibliographic codes supplied with the NIST ASD row. |
| `record_status` | Distinguishes rows present in the chosen NIST query from rows not returned. |

## Important interpretation rules

- An empty NIST field means **no row was returned by this selected neutral-atom query**. It does not prove that no theoretical or other-source estimate exists. Z=109–118 are not returned in this query.
- CIAAW's em dash means no standard atomic weight is assigned in this table; it does not mean the element has no atomic mass.
- CIAAW note codes: **g** flags geological materials with isotopic compositions outside normal-material limits; **m** warns of modified isotopic compositions in commercial materials; **r** means normal-terrestrial isotopic variation prevents a more precise standard atomic weight.
- CIAAW values may reflect normal terrestrial isotopic variability as well as measurement capability. Do not treat the reported ± as a universal sample-level error bar.
- Group and block fields encode a chosen display convention. They must remain separable from the observed electron configuration and chemical behavior.
- NIST value qualifiers are preserved as source notation. Do not strip them when comparing or fitting trends.

## Reproduction

The NIST query is the neutral sequence `H-Og I`, with columns for atomic number, element name, symbol, ground shells, ground configuration, ground level, ionization energy, uncertainty, and references. CIAAW's current abridged table supplies the mass-weight data. See the linked source pages for current versions and full methodological notes.
