# Periodic-model test cases

**Status:** Draft 0.1  
**Purpose:** A small, interpretable validation set for any proposed simpler, more dimensional representation. These cases are selected to reveal what a model captures, what it hides, and where it needs a second rule.

Do not score a model only on how smoothly it draws these elements. Score whether a user can recover the relevant relationships and whether the model signals uncertainty or exceptions.

| ID | Elements/data | Challenge | What the model should make easy to see |
|---|---|---|---|
| T01 | H, He | Hydrogen's dual relationships; helium has 1s² and is s-block by configuration, but sits with noble gases in the conventional chart | Atomic-number start, one-electron simplicity, and the difference between configuration resemblance and chemical grouping |
| T02 | Li–Ne and Na–Ar | Main-group recurrence across periods | Similar outer-shell patterns recur while shell depth increases; period widths and shell capacity are not conflated |
| T03 | Be–B and Mg–Al | Local ionization-energy reversals at s-to-p entry | A broad across-period trend can have a sharp local dip; the representation does not force a monotonic rule |
| T04 | N–O and P–S | Ionization-energy reversals within p-block filling | Half-filled subshell and electron-pairing effects can create local structure beyond a simple left-to-right gradient |
| T05 | Cr, Cu | 3d/4s configuration exceptions to naive Aufbau filling | The observed NIST ground configurations remain explicit; the model must not “correct” them to a simplified filling mnemonic |
| T06 | Nb, Mo, Ru, Rh, Pd, Ag | 4d/5s occupancy irregularities, including Pd with a filled d subshell and no 5s electron | Configuration progression is a patterned sequence with local rearrangements, not a rigid occupancy ladder |
| T07 | La–Lu | f-series insertion and end members La/Lu | The f-series is continuous as a display row while La and Lu have configurations that complicate any single block/column rule |
| T08 | Ac–Lr | Actinide configurations and heavy-element effects | Actinide behavior is not just a copy of lanthanoids; configuration evidence and group-placement convention stay distinct |
| T09 | Ar–K; Co–Ni; Te–I | Atomic-weight ordering differs from atomic-number ordering | Atomic number remains the identity/order axis; atomic weight must not be treated as a perfectly increasing proxy |
| T10 | Tc, Pm, Po, and superheavy elements | Radioactivity and missing CIAAW standard atomic weights | “No standard atomic weight” is distinct from “no isotope mass”; the model should preserve missingness instead of inventing a value |
| T11 | Rf–Hs; Mt–Og | NIST query qualifiers and coverage boundary | Preserve estimated/bracketed NIST values for Rf–Hs; mark Z=109–118 as absent from this specific neutral-atom query rather than silently extrapolating |
| T12 | H, Li, Na, K vs F, Cl, Br, I | Similarity depends on which property is compared | A single distance/grouping may work for one chemical behavior but fail for another; allow property-specific comparison |
| T13 | Neutral atom vs common ions/compounds, e.g. Na vs Na⁺, O vs oxide | Free-atom configuration versus chemical state | Separate neutral-atom baseline from ion, bonded atom, and bulk material; do not make a gas-phase fact stand in for compound behavior |
| T14 | All elements | Electron accounting | For neutral atoms, the occupancies in a complete configuration sum to Z; for charge q, electron count is Z−q |
| T15 | Period lengths 2, 8, 8, 18, 18, 32, 32 versus shell capacities 2n² | Capacity versus filling order | The model explains why these sequences are related but not identical; it must not infer period length directly from shell capacity |

## How to use the cases

1. Inspect each case in the raw data before fitting a geometric representation.
2. Write the simplest candidate rule that explains the relationship.
3. Record extra rules, exceptions, and missing source data.
4. Test whether a learner can answer the question from the representation without looking up a separate fact.
5. Keep separate scores for rule length, exception count, prediction error, and property/state sensitivity.

## Data source

The element fields and provenance are in [the baseline dataset](../data/element-baseline.csv) and its [data notes](../data/README.md). The listed test cases are a design and validation checklist; they do not imply that every case has already been quantitatively analyzed.
