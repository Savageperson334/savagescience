# What generates the quantities on the table?

The [property map](integrating-property-families.md) describes changes we can make to an atom or material. One level deeper, the question is which interactions select its possible states and which observables are different readings of those states.

## Start with the system and its scale

| Question | Physical inputs or principle | What it connects |
|---|---|---|
| Which nuclei can exist? | Residual strong interaction among nucleons, electrical repulsion among protons, quantum states and nuclear masses | Isotope binding, stability against particle emission, and the available nuclear species |
| Can a nucleus change the element's identity? | The weak interaction allows beta decay when the energy balance and quantum selection rules permit it | Nuclear mass differences, daughter element, emitted particles |
| How does a given element behave chemically? | Quantum kinetic energy and electromagnetic interactions of electrons and nuclei, with antisymmetric electronic states | Electron density, shell structure, binding, spectra, forces and bonding |
| What phase or bulk response occurs? | The allowed microscopic states, their thermal weights, composition, temperature and mechanical constraints | Equilibrium pressure, heat capacity, compressibility and phase boundaries |
| When does gravity enter? | Usually through the macroscopic environment, such as pressure inside a planet | Changes of material structure with depth; direct gravity between an electron and a nucleus is negligible in ordinary chemistry |

Electromagnetism and the weak interaction have a common electroweak theory. For ordinary chemical energies the electromagnetic and weak contributions play sharply different roles. A nuclear species can usually enter a chemical calculation through its charge and mass, with spin, size and other nuclear properties added when the observable requires them. [CERN on the fundamental interactions](https://home.web.cern.ch/science/physics/standard-model) · [CERN on electroweak theory](https://cms.cern/news/what-is-the-electroweak-force/) · [Overview of the four forces](https://science.nasa.gov/universe/overview/forces/)

For electrons and specified point nuclei, the nonrelativistic Coulomb Hamiltonian has an especially compact form:

$$H=\sum_i \frac{\mathbf p_i^2}{2m_i}+\sum_{i<j}\frac{q_i q_j}{4\pi\epsilon_0 r_{ij}}.$$

The first term is quantum kinetic energy. The second sums electron–nucleus attraction, electron–electron repulsion and nucleus–nucleus repulsion. Electron spin and antisymmetry constrain the allowed states. The Pauli principle is a constraint on quantum states. This model assumes intact nuclei and omits relativistic and radiative corrections. Solving it is already a many-particle problem.

## Three ways to reduce the description

1. **Represent a ground state by a density.** For fixed nuclei, electron number and interaction, the Hohenberg–Kohn result allows the electronic ground-state energy to be obtained by minimizing a functional of the electron density in three-dimensional space. The full many-electron wavefunction depends on 3N spatial coordinates plus spins. The difficulty moves into the functional. A three-dimensional density is still a field with internal structure. [Original theorem](https://doi.org/10.1103/PhysRev.136.B864)
2. **Take different derivatives of the same energy.** For a molecule of fixed orientation, let E(R,F) be its electronic-ground-state energy including nuclear repulsion, R an internal displacement and F one component of an electric field. Force along R is −∂E/∂R and dipole along F is −∂E/∂F. Wherever this surface is twice continuously differentiable, ∂(force)/∂F = ∂(dipole)/∂R. One measured coupling describes both how the field pushes the nuclei and how moving them changes the dipole. A nonzero dipole derivative along a normal mode makes its fundamental electric-dipole infrared active in the harmonic approximation. In ordinary carbon dioxide the symmetric stretch preserves zero dipole while bending and asymmetric stretching produce infrared bands near 667 and 2349 cm⁻¹. [Mixed response derivatives](https://doi.org/10.1103/PhysRevB.55.10355) · [NIST CO₂ mode data](https://webbook.nist.gov/cgi/cbook.cgi?ID=B4000020&Mask=800)
3. **Constrain one observable using a sum over the same states that generate another.** The example below connects electron count, optical transitions, electric deformability and the mutual attraction of neutral atoms.

## An optical sum rule sets a ceiling on attraction

Use atomic units, fixed nuclei, a nonrelativistic electronic Hamiltonian with a local potential, and an isotropic ground-state atom. Index its dipole-allowed excitations by j, with excitation energy Δⱼ and dimensionless oscillator strength fⱼ. Sums include an integral over continuum states. The Thomas–Reiche–Kuhn sum rule and the spectral representation of the dipole response give

$$\sum_j f_j=N_e,\qquad \alpha(0)=\sum_j\frac{f_j}{\Delta_j^2},\qquad
\alpha(iu)=\sum_j\frac{f_j}{\Delta_j^2+u^2}.$$

Electron count sets the total optical strength. Static polarizability weights low-energy transitions much more heavily. The long-range dipole dispersion coefficient for two identical atoms is a third reading of the same spectrum:

$$C_6^{AA}=\frac{3}{\pi}\int_0^\infty \alpha(iu)^2\,du.$$

One can eliminate the detailed line list to obtain an upper bound. Take weights fⱼ/Nₑ and xⱼ=1/Δⱼ². Their weighted mean is α(0)/Nₑ. Since x/(1+u²x) is concave for x≥0, Jensen's inequality gives α(iu) ≤ α(0)/(1+u²α(0)/Nₑ). Squaring and integrating yields

$$C_6^{AA}\leq \frac{3}{4}\sqrt{N_e\,\alpha(0)^3}.$$

Equality requires all dipole oscillator strength to have the same excitation energy. In a real multielectron atom the strength can be distributed across widely separated energies. The formula gives a ceiling from two inputs, with zero fitted coefficients. It concerns the leading nonretarded dispersion potential −C₆/R⁶ between separated, identical ground-state atoms. The bound is rigorous within the stated model. Comparison with compiled values for real atoms also includes uncertainty and relativistic effects. [Dipole sum rule](https://doi.org/10.1063/1.4705279) · [Sum-rule dispersion bounds](https://dspace.library.uu.nl/bitstream/1874/22353/1/lekkerkerker_79_sum_rule_expressions_bounds.pdf) · [Reference spectra and coefficients](https://www.dereviankogroup.com/dereviankogroup/resources/Publications/DerPorBab10_DynamicPolarizabilities_ADNDT.pdf)

## Check on the project's data

For all 15 neutral species in the previous dispersion check, the reference identical-pair coefficient falls below the computed ceiling. The table gives the reference as a percentage of that ceiling. Row positions order each family from lightest to heaviest; read each column downward.

| Alkali metals | Alkaline earths | Noble gases |
|---|---|---|
| Li 50.9% | Be 61.5% | He 84.6% |
| Na 30.1% | Mg 40.2% | Ne 62.0% |
| K 24.2% | Ca 31.0% | Ar 54.8% |
| Rb 18.0% | Sr 24.2% | Kr 42.0% |
| Cs 15.3% | Ba 20.5% | Xe 36.3% |

The fall down each of these three sampled families shows how much detail the two inputs leave undetermined. This fraction measures saturation of the bound. It does not identify which transitions carry the missing information or establish a universal trend for all elements. The [earlier unlike-pair test](integrating-property-families.md) supplied a separate identical-pair coefficient for each atom to retain more information about its spectrum.

Run `python3 analysis/dispersion-strength-bound.py` from the atomic-research directory to print the inputs, reference values, ceilings and fractions for each atom. [Reproduction script](../analysis/dispersion-strength-bound.py) · [Dispersion data](../data/atomic-pair-dispersion.csv)
