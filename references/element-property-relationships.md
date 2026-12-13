# Periodic-table value relationships

**Status:** Draft 0.1  
**Purpose:** Record which element and atom values are definitional, calculable, or model-dependent. This is a reference for building a simpler, more intuitive representation of periodicity.

## Reading the labels

- **D — Definition/accounting:** follows exactly from the definition once the inputs are known.
- **C — Calculable:** follows from an equation or a stated physical model.
- **E — Empirical/model-dependent:** measured, evaluated, or dependent on a model, convention, environment, or conditions.

A relation can be exact while its inputs are measured. Do not treat a model approximation as a universal law.

## 1. Identity, isotope, and charge

| Quantity | Relationship | Class | Notes |
|---|---|---:|---|
| Atomic number | (Z =) proton count | D | Defines the element. |
| Mass number | (A=Z+N) | D | Integer for a specified nuclide. |
| Neutron count | (N=A-Z) | D | Isotope-specific; not determined by element identity alone. |
| Electron count | (N_e=Z-q) | D | (q) is signed charge in units of the elementary charge; e.g. (q=+1) means one fewer electron. |
| Isotopic mixture mass | (\bar m=\sum_i x_i m_i) | C/E | (x_i) is the fraction of isotope (i); natural abundances can vary by source. |
| Standard atomic weight | Abundance-weighted atomic weight, or an interval where appropriate | E | Not the same as mass number; consult IUPAC/CIAAW data and its uncertainty/interval. |

## 2. Electron configuration and the table's blocks

| Quantity | Relationship | Class | Notes |
|---|---|---:|---|
| Orbitals in subshell (l) | (2l+1) | D | (l=0,1,2,3) correspond to s, p, d, f. |
| Electron capacity of subshell (l) | (2(2l+1)) | D | Includes two spin states per orbital: s=2, p=6, d=10, f=14. |
| Maximum capacity of shell (n) | (2n^2) | D | Capacity, not a prediction that shells fill one at a time. |
| Configuration electron total | Sum of subshell occupancies (=N_e) | D | The configuration must match the atom/ion charge state. |
| Period length | Number of electrons added over a period | D/E | Observed lengths are 2, 8, 8, 18, 18, 32, 32. These emerge from subshell filling order, not simply from (2n^2). |
| Block | Subshell being filled in the conventional classification | E | Useful shorthand; edge cases and group-3 conventions require an explicit policy. |
| Group/period from configuration | Pattern-based mapping | E | Highly useful for many elements, but not a single exception-free formula for every element. |

**Important separation:** subshell capacities and shell capacities are compact mathematical facts. The sequence in which subshells fill depends on their energies and electron interactions. The familiar table combines both.

## 3. Energies and spectra

| Quantity | Relationship | Class | Notes |
|---|---|---:|---|
| Photon energy | (E=h\nu=hc/\lambda) | C | Exact relation; units must be consistent. |
| Wavenumber | \(\tilde\nu=1/\lambda\) | C | For vacuum wavelength; spectral energy is (E=hc\tilde\nu). |
| Transition energy | \(\Delta E=E_f-E_i\) | C/E | Energy levels are experimentally evaluated or computed. Emission has (E_i>E_f), with photon energy (E_i-E_f). |
| First ionization energy | \(IE_1=E(X^+)-E(X)\) for ground-state total energies, with the free electron at zero reference | C/E | Positive minimum energy required to remove an electron. |
| Successive ionization energy | \(IE_k=E(X^{k+})-E(X^{(k-1)+})\) | C/E | Usually rises as charge increases; large jumps often indicate removal from a more tightly bound shell. |
| Electron affinity (released-energy convention) | \(EA=E(X)-E(X^-)\) | C/E | Positive when attachment releases energy. Some data sources instead report the energy change with the opposite sign; record convention. |
| Hydrogenic level energy | \(E_n\approx -13.6\,Z^2/n^2\ \mathrm{eV}\) | C | Ideal one-electron, infinitely heavy nucleus approximation. For neutral hydrogen (Z=1); not a general multi-electron-atom formula. |

## 4. Atomic-structure approximations and derived descriptors

| Quantity | Relationship | Class | Notes |
|---|---|---:|---|
| Effective nuclear charge | \(Z_\mathrm{eff}=Z-S\) | C/E | (S), the shielding, depends on the chosen method or model. |
| Hydrogen-like orbital-size scaling | \(r\sim a_0 n^2/Z_\mathrm{eff}\) | C/E | Scaling intuition only; not a universal definition of atomic radius. |
| Mulliken electronegativity | \(\chi_\mathrm{M}\approx(IE+EA)/2\) | C/E | Use energies in the same units and a stated EA sign convention. |
| Pauling electronegativity difference | \(\chi_A-\chi_B\propto\sqrt{D_{AB}-\tfrac12(D_{AA}+D_{BB})}\) | C/E | Bond-energy-based relative scale; its calibration and units matter. |
| Chemical hardness (common approximation) | \(\eta\approx(IE-EA)/2\) | C/E | Conceptual-DFT descriptor; convention and sign handling matter. |
| Chemical potential (common approximation) | \(\mu\approx-(IE+EA)/2\) | C/E | Conceptual-DFT descriptor, not the same as an independently measured elemental constant. |

These descriptors are connected, but not interchangeable. In particular, electronegativity has multiple definitions; the Mulliken and Pauling scales use different underlying data.

## 5. Macroscopic properties

| Quantity | Relationship | Class | Notes |
|---|---|---:|---|
| Density | \(\rho=m/V\) | D/E | The equation is exact; the value depends on phase, structure, temperature, pressure, and sample. |
| Molar mass | \(M=N_A\bar m\) with consistent units | C/E | Depends on isotopic composition or the standard atomic-weight convention. |
| Molar volume | \(V_m=M/\rho\) | C/E | Inherits the conditions and uncertainties of (M) and density. |
| Melting/boiling point, conductivity, color, common oxidation states, reactivity | No single universal formula from (Z) alone | E | May be modeled or measured for a defined state, material, or chemical environment. |

## 6. What can and cannot be inferred from atomic number

A useful dependency sketch is:

[
Z \longrightarrow \{\text{proton count, neutral-electron count, sequence position}\}
]

[
\text{electron count + quantum rules + interactions}
\longrightarrow \text{ground-state configuration and energy levels}
\longrightarrow \{IE, EA, spectra, bonding tendencies\}
\]

[
\text{structure + environment + conditions}
\longrightarrow \{\text{radii, oxidation states, phase behavior, bulk properties}\}
]

The later steps are not all direct equations. For multi-electron atoms, accurate values require quantum calculations, measurement, or evaluated compilations. A short rule may capture a trend without calculating every element exactly.

## 7. Modeling rule for the simpler table

For every field in the working dataset, record:

1. **Name and symbol**
2. **Definition and units**
3. **D/C/E status**
4. **Source, version, and conditions**
5. **Equation or model, if derived**
6. **Uncertainty and convention**
7. **Known exceptions or missing values**

Then assess simplicity factor by factor: how compactly can the sequence across (Z) be encoded, and how many exceptions are needed to recover the data? Do not combine these into one overall score until the factor-specific behavior is understood.

## Sources

- NIST, [Periodic Table of the Elements](https://www.nist.gov/pml/periodic-table-elements) — evaluated atomic properties.
- NIST Atomic Spectra Database, [Electronic configurations](https://math.nist.gov/DFTdata/atomdata/configuration.html) and [ionization energies](https://physics.nist.gov/PhysRefData/ASD/ionEnergy.html).
- NIST, [2022 CODATA recommended fundamental constants](https://physics.nist.gov/cuu/Constants/index.html) — includes Rydberg energy and atomic constants.
- IUPAC Gold Book: [ionization energy](https://goldbook.iupac.org/terms/view/I03199), [electron affinity](https://goldbook.iupac.org/terms/view/E01977), and [electronegativity](https://goldbook.iupac.org/terms/view/E01990).
- IUPAC/CIAAW, [Standard Atomic Weights](https://ciaaw.org/atomic-weights.htm).

This is a working reference, not a complete database of all elemental properties.