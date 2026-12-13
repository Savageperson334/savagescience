# A shared equation map for isolated atoms

Locate an atom by $(Z,N,A)$: proton count, electron count and mass number. Neutral elements form the diagonal $N=Z$. Moving one step along it adds a proton and an electron together. Moving at fixed $N$ varies attraction to the nucleus while retaining the same number of interacting electrons. Moving at fixed $Z,N$ between isotopes changes nuclear mass and structure. These directions answer different questions. The equation register identifies the related formulas in rows 01–19 and 35 onward.

## What generates the properties?

Work in atomic units with a fixed point nucleus, intact electronic states and antisymmetric electronic wavefunctions. A scalar probe $u(\mathbf r)$ can represent a local external potential. A mathematical coupling $\lambda$ multiplies the electron repulsion. Its physical value is one.

$$H(Z,N;u,\lambda)=-\tfrac12\sum_i\nabla_i^2-Z\sum_i r_i^{-1}
+\lambda\sum_{i<j}r_{ij}^{-1}+\sum_i u(\mathbf r_i).$$

Solving for energies and states produces several branches. For the ground-state branch the same structure can be written as a minimum over densities:
$$E_0=\min_{n\to N}\left\{\mathcal F_\lambda[n]+\int [u(\mathbf r)-Z/r]n(\mathbf r)\,d^3 r\right\}.$$
The universal functional holds the electronic kinetic and interaction energies. Its exact evaluation is still a many-body problem. This representation identifies the independent nuclear inputs and shared physical information without promising an elementary closed-form solution. [Hohenberg and Kohn](https://doi.org/10.1103/PhysRev.136.B864)

| What changes or is probed | Shared equation or operation | Quantities obtained | What must be retained |
|---|---|---|---|
| Shape of a weak local probe | $\delta E_0/\delta u(\mathbf r)=n(\mathbf r)$ | Electron density, electron count, radial moments, elastic scattering form factor | Chosen ground state or ensemble, full spatial dependence for a full form factor |
| Nuclear charge at fixed electron count | $-\partial_Z E_0=\int n/r$ | Density weighted toward the nucleus, rate at which total binding changes | Same $N$ throughout the derivative |
| Electron repulsion and uniform dilation | At $u=0,\lambda=1$, $\partial_\lambda E_0=\langle V_{ee}\rangle$, $2T+V_{en}+V_{ee}=0$ | Physical kinetic and interaction energy partition | Stationary bound Coulomb state. Kohn–Sham kinetic energy and the Hartree term use different partitions |
| Electron number at fixed nucleus | $I=E_0(N-1)-E_0(N)$, $A_e=E_0(N)-E_0(N+1)$ | Removal, attachment and charge gap $I-A_e$ | Adjacent charge states, a bound anion for a bound-state affinity |
| Electronic state at fixed species | $h\nu=E_j-E_i$ and electric-dipole matrix elements | Spectral lines, optical strengths and radiative lifetimes | Excited states and transition matrix elements, with other decay channels as needed |
| Oscillating electric field | $\alpha(iu')=\sum_j f_j/(\Delta_j^2+u'^2)$ and the Casimir–Polder integral | Optical response, static deformability, dispersion attraction | Full dipole spectrum including continuum for exact scalar ground-state result; see [register rows 13–19](fundamental-forces-and-response.md) |
| Weak magnetic field | $\mu_z=-\partial E_{Jm}/\partial B$ for a resolved branch | Magnetic moments, Zeeman splitting | Angular momentum, spin and their couplings; resolve degeneracy. Includes magnetic coupling beyond the displayed scalar Hamiltonian |
| Nuclear isotope or spin | Finite-mass recoil, finite charge distribution, magnetic-dipole and electric-quadrupole hyperfine couplings | Isotope shifts and hyperfine splittings | Nuclear mass, spin, charge radius or moments as required by the observable |

Relativity becomes important for inner electrons as $Z\alpha_{\rm fs}$ grows. Spin–orbit coupling resolves levels; radiative corrections matter for precision spectra. These corrections have different sizes for different properties. The strong interaction and nuclear electromagnetic repulsion help determine isotope masses and charge distributions. Weak interactions permit beta decay when energetics and selection rules allow it; decay rates need nuclear matrix elements. Gravity can set the external pressure of stellar matter and has negligible direct influence on these ordinary isolated-atom electronic properties. Pauli exclusion enters through state antisymmetry. Bulk phases and transport add many atoms, temperature and environment. [CERN fundamental interactions](https://home.cern/science/physics/standard-model) · [NIST atomic spectra and sequences](https://physics.nist.gov/Pubs/AtSpec/node14.html)

## Reduction A. The energy of the neutral atom

For neutral atoms the first three terms of the established large-$Z$ nonrelativistic expansion give the total electronic ground-state energy in hartree,

$$E_3(Z)=-0.768745Z^{7/3}+\tfrac12Z^2-0.269900Z^{5/3}.$$

We compared the published coefficients directly with the nonrelativistic LDA totals in NIST SRD 141 for all 92 neutral atoms H–U. No coefficient was fitted to this table. The median absolute relative difference was 0.0727%, with 88 of 92 below 1%. The hydrogen discrepancy was 20.86%. The uranium discrepancy was 0.0429%, while switching NIST's own reference from LDA to relativistic LDA increased the magnitude of uranium's total binding by 9.13%. This is an illustration of observable and model dependence. The expansion describes a smooth total energy; small differences at the valence scale demand much greater absolute precision. [Energy expansion and coefficients](https://arxiv.org/pdf/0810.1992) · [NIST SRD 141](https://doi.org/10.18434/T4ZP4F)

## Reduction B. How far from the nucleus are the electrons?

Define $S(Z,N)=\langle\sum_i 1/r_i\rangle=\int n(\mathbf r)/r\,d^3r$. At fixed electron number, turning up the charge probes exactly this density moment. In hartree and bohr,
$$-\left.\frac{\partial E}{\partial Z}\right|_N=S,\qquad V_{en}=-ZS,\qquad r_{\rm harmonic}=N/S.$$
The last quantity is a harmonic-mean electron distance; inner electrons weigh heavily. A covalent radius requires a bonding convention. The point-nucleus nonrelativistic Coulomb virial relation now lets the two numbers $E,S$ generate three energy components: $T=-E$, $V_{en}=-ZS$, and $V_{ee}=2E+ZS$. These are identities for the true model eigenstate. The LDA columns for kinetic, Hartree and exchange-correlation energies in the CSV follow NIST's Kohn–Sham decomposition.

Across one whole step at fixed $N$, the positive drop in total energy is the integral of $S$ over nuclear charge. The variational minimum of energies linear in $Z$ is concave, giving the endpoint bounds (one-sided slopes at crossings):
$$S(Z,N)\ \leq\ E(Z,N)-E(Z+1,N)\ \leq\ S(Z+1,N).$$
The step connects a neutral atom to the next element's singly positive ion. It is a comparison of species. Nuclear transmutation is unnecessary. The bounds use a common variational ground-state model; the NIST calculations adopt specified configurations, so the numerical audit matters. The arithmetic mean of the two endpoint moments is a trapezoidal approximation to the integral.

| Step | Neutral $S$ | Energy drop | Ion $S$ |
|---|---:|---:|---:|
| C → N⁺, six electrons | 14.5859 | 16.0943 | 17.6003 |
| Ne → Na⁺, ten electrons | 30.9988 | 33.0169 | 35.0313 |
| Fe → Co⁺, 26 electrons | 115.5032 | 118.7721 | 121.7641 |

All 91 adjacent comparisons from H → He⁺ through Pa → U⁺ obey the bound in the NIST LDA archive. The endpoint mean estimates the energy drop with a median absolute relative difference of 0.00508%. The largest discrepancy is 0.158%, Ni → Cu⁺. Both endpoints supply density information. This tests consistency across quantities in one computational reference, and the small relative error refers to a large total-energy change. Charge integration and nearly quadratic isoelectronic energies have direct prior art. [Krug and von Lilienfeld, 2024](https://doi.org/10.1063/5.0225865)

## Where an independent observable joins

The nonresonant elastic electron-density form factor of a spherical or spherically averaged atom is $f(Q)=\int n(\mathbf r)\,\mathrm{sinc}(Qr)\,d^3r$, with $Q$ the angular scattering wave number, $\mathrm{sinc}(x)=\sin(x)/x$ and $f(0)=N$. Its curvature at zero gives the mean-square electron distance. Its area instead gives the inverse-distance moment:
$$ f(Q)=N-\tfrac16 Q^2\int r^2n\,d^3r+O(Q^4),\qquad
\frac{2}{\pi}\int_0^\infty f(Q)\,dQ=S=-\partial_Z E|_N.$$
The area identity follows by integrating the sinc kernel ($\int_0^\infty\sin t/t\,dt=\pi/2$; an exponential convergence factor can be used). It links total-energy changes to an integrated scattering amplitude. For an exact analytic check, a hydrogenic 1s density gives $f(Q)=[1+(Q/2Z)^2]^{-2}$ and $2\int f\,dQ/\pi=Z$, equal to $-\partial_Z(-Z^2/2)$. An independent multielectron check would need a separately determined form factor, conversion to the same $Q$ convention, and control of the high-$Q$ tail. Measured intensities scale with squared amplitudes. This benchmark used NIST energy components; it did not measure form factors. [NIST on coherent scattering and form factors](https://physics.nist.gov/PhysRefData/XrayMassCoef/chap2.html)

The [scattering and binding-energy test](atomic-scattering-energy.md) follows this connection across 92 elements and tests a one-parent prediction against 91 independently compiled binding-energy differences.

## Reproduction

The [92-row CSV](../data/atomic-energy-map.csv) includes the NIST nonrelativistic component energies, relativistic totals, inverse-distance moments, and all 91 neutral-to-cation comparisons. Energy values use hartree and distances use bohr. The [analysis script](../analysis/atomic-energy-map.py) takes the [original NIST archive](https://www.nist.gov/document/dftdata-targz) as its first argument and an output CSV path as its second. The archive SHA-256 used here is c41129c906ab30bbcb80cedbc0c14d29901ac47448debc48d2f2f5302bb230fc. The uranium row has no next-ion comparison because NIST's set ends there.
