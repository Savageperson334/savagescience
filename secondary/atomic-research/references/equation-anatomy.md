# Anatomy of an atom and a bond

The objective is to find the smallest set of physical inputs that preserves a specified prediction. A larger connected system of equations is a working intermediate. A reduction earns its place when we can name the input that disappeared, identify what information replaced it, and check an observable that was withheld. This first pass covers isolated nuclei, atoms and diatomic bonds. Its thermal boundary marks the entrance to many-body material physics.

## The connected system

The [34-relation register](../data/equation-register.csv) gives each relation its inputs, output, upstream equations, physical status and conditions. Upstream IDs show shared derivations, including quantities that may instead be supplied by experiment. They are not instructions to compute mutually dependent experimental inputs from one another.

| Relations | What enters | What is carried forward | What can be set aside for this question |
|---|---|---|---|
| 01–05, nuclear identity and energy balance | Proton and neutron counts, nuclear or neutral-atom masses | Charge, isotope mass, binding or decay energy differences | For ordinary electronic spectra, use the specified nuclide's mass and charge. A calculation of nuclear wavefunctions or weak decay rates is unnecessary. For a nuclear target, reopen this boundary. |
| 06–11, electromagnetic and quantum dynamics | Particle charges, masses, coordinates, statistics and boundary conditions | A dimensionless Coulomb Hamiltonian; electronic states and potential surfaces | Translation of an isolated system changes its center-of-mass motion. Internal spectra can be calculated in relative coordinates. Relativity and finite nuclear size enter as accuracy demands. |
| 12–19, electronic changes and response | Electronic energies and dipole matrix elements | Ionization, attachment, light absorption, polarizability, long-range attraction | A bound on dispersion can dispense with the full spectrum. A precise value generally cannot. |
| 20–23, geometry and electric response | One electronic potential surface near equilibrium, nuclear displacement and field | Force, curvature, dipole change, static relaxation polarizability | An equilibrated internal coordinate can be eliminated for a static response. Its inertia must return for a frequency-dependent response. |
| 24–30, internal nuclear motion | Masses, potential curvature and equilibrium geometry | Vibrational and rotational scales, isotope transfers | A measured rotational ratio can replace the isotope mass ratio across a family of spectroscopic predictions. |
| 31–32, statistical boundary | Many accessible energies, populations, volume, temperature, composition | Free energy and equilibrium derivatives | Defer bulk phase diagrams, transport and reaction kinetics until an observable needs a collective state or a timescale. Atomic binding data alone cannot close those equations. |

### How the branches meet

Take a single electronic potential surface for two specified nuclei, at separation R and in an electric field F. Compute it as U(R,F), or supply it from spectroscopy or electronic structure. Near equilibrium it enters one effective internal Hamiltonian:

$$
H_{\rm int}=-\frac{\hbar^2}{2\mu}\frac{d^2}{dR^2}
 +\frac{\hbar^2J(J+1)}{2\mu R^2}+ U(R,F).
$$

Here the radial operator acts on the reduced radial wavefunction. The scalar rotational form is for a simple diatomic state without electronic angular-momentum complications, at zero field; a nonzero field in the displayed expression is a body-fixed perturbation at a specified orientation, not a full treatment of rotational Stark mixing. Nuclear isotope mass enters through μ; electrical forces, geometry and bond stiffness enter through U. Eigenvalue differences generate spectral lines. At thermal equilibrium a sum over the appropriate states generates a free energy. A shared symbol is only a valid junction if the species, energy reference, boundary conditions and units agree.

There are different mathematical operations hiding under the word “simplify.” Atomic units remove dimensional constants from the Coulomb Hamiltonian but leave mass ratios, charges and the many-electron state to solve. Changing from all particle coordinates to relative coordinates removes center-of-mass motion from internal spectroscopy. Minimizing over an equilibrated coordinate actually removes an unknown. Compressing an entire excitation spectrum to its static polarizability and electron count retains only a [bound on dispersion](fundamental-forces-and-response.md). These operations make different promises about prediction.

## Reduction 1. Eliminate a bond displacement

For one stable internal stretch x and one weak field component F, expand the local energy at fixed molecular orientation:

$$U(x,F)=U_0+\tfrac12kx^2-gxF-D_0F-\tfrac12\alpha_{\rm cl}F^2.$$

The same coefficient g describes how a field exerts a force along the bond and how motion changes the dipole. Setting the force to zero gives x = gF/k. Put that back into the energy and read off the coefficient of −F²/2:

$$\alpha_{\rm relaxed}=\alpha_{\rm clamped}+\frac{g^2}{k}.$$

The mass of the nuclei drops out of this static, classical equilibrium calculation. For an undamped forced oscillation at angular frequency Ω, the corresponding stretch response is g²/(k−μΩ²). Its resonance moves with isotope mass. Far below resonance, neglecting μΩ² costs a relative correction of order μΩ²/k. That ratio states precisely when the discarded term needs to return. Anharmonicity, zero-point averaging, rotations, resonant damping and multiple coupled modes require separate treatment. For a set of internal coordinates at a stable minimum, the static correction generalizes to G K⁻¹ Gᵀ on the internal subspace. [Energy derivatives and mixed electrical/mechanical response](https://doi.org/10.1103/PhysRevB.55.10355) · [Molecular vibrational polarizabilities](https://pmc.ncbi.nlm.nih.gov/articles/PMC4632183/)

## Reduction 2. Transfer a spectrum using one scale

For two isotopic versions of a diatomic bond in the same electronic state, the leading Born–Oppenheimer model gives the same equilibrium bond length rₑ and stiffness k. In consistent wavenumber units,

$$\tilde\omega_e=\frac{1}{2\pi c}\sqrt{\frac{k}{\mu}},
\qquad B_e=\frac{h}{8\pi^2c\mu r_e^2},
\qquad \frac{\tilde\omega_e^2}{B_e}=\frac{2kr_e^2}{hc}.$$

The last expression is free of μ. Even independent knowledge of k and rₑ is unnecessary to transfer the harmonic constant between these isotopic versions if one vibrational and two rotational constants are available. Across different chemical bonds the combination krₑ² changes.

The larger equation is the Dunham expansion of a rovibrational term value in wavenumbers. Write x = v+½ and y = J(J+1). In the leading mass scaling the coefficient multiplying xᵏyˡ scales as μ⁻⁽ᵏ⁄²⁺ˡ⁾. Define s = √(B′ₑ/Bₑ). Then

$$ T(x,y)=\sum_{k,l}Y_{kl}x^k y^l,
\qquad T'(x,y)\simeq T(sx,s^2 y). $$

Take each term relative to a common potential minimum with the additive origin treated separately. The scaled arguments are evaluations of the expansion. They need not be allowed quantum numbers of the parent species. The individual predictions are Y′ₖₗ ≈ sᵏ⁺²ˡ Yₖₗ. One scale transfers many coefficients, even though they scale with different powers. The parent coefficients and the child's equilibrium rotational constant remain inputs. This is an established result of isotope spectroscopy. [NIST mass scaling](https://www.nist.gov/pml/diatomic-spectral-database/diatomic-spectral-database-1s-ground-state-molecules) · [Equilibrium constants and corrections](https://www.nist.gov/pml/diatomic-spectral-database/diatomic-spectral-database-equilibrium-internuclear-distances)

### Numerical check and failure case

Use every neutral deuterated entry with a matching hydrogen parent and the required constants in the [NIST CCCBDB experimental diatomics table](https://cccbdb.nist.gov/expdiatomicsx.asp). Its label “DO” denotes OD. All constants below refer to spectroscopic fits. These are harmonic constants, not the observed fundamental transition frequencies. Parent and target values may share experimental or fitting provenance; this is a retrospective consistency check.

| Isotope change | Predicted harmonic constant (cm⁻¹) | Tabulated (cm⁻¹) | Error in harmonic constant | Error in first anharmonic constant ωₑxₑ | Error in rotation–vibration coupling αₑ | Error in next anharmonic constant ωₑyₑ |
|---|---:|---:|---:|---:|---:|---:|
| H₂ → HD | 3812.20 | 3813.15 | −0.025% | −0.674% | +0.199% | −26.94% |
| H₂ → D₂ | 3113.00 | 3115.50 | −0.080% | −1.808% | +0.460% | −48.82% |
| OH → OD | 2720.88 | 2720.24 | +0.024% | +2.097% | +1.325% | No target value in table |
| HCl → DCl | 2145.06 | 2145.13 | −0.003% | −0.004% | +0.014% | +0.624% |

For H₂ → D₂ the model gives 0.288 cm⁻¹ versus 0.562 cm⁻¹ for the small ωₑyₑ term. That is a large fractional error in a small coefficient. The coefficient multiplies (v+½)³, so its effect on a predicted spectral interval depends on which levels are requested. The tabulation alone does not identify the cause of the discrepancy. No target vibrational coefficient was used to set s. There are no fitted parameters in this comparison.

[Input data](../data/isotope-rovibration.csv) · [Reproduction script](../analysis/isotope-rovibration.py). Run `python3 analysis/isotope-rovibration.py` from the atomic-research directory.

## Where to look for the next reduction (relations 33–34)

For each candidate, record the target and accuracy first, then the independent inputs before and after elimination. Look for a symmetry, a common energy derivative, a conserved sum, or a dimensionless ratio multiplying the term one would drop. Flag an uncomputed potential surface, fitted function or supplied observation as an input. A compressed formula can hide the entire cost in any one of them.

The first two reductions identify the **same unknown curvature k** in static electrical response and in isotope spectroscopy. Rotation and vibration determine krₑ², while electrical relaxation determines g²/k. Multiplying eliminates k and yields (g rₑ)². For an oriented diatomic in the two approximations above, this gives a candidate joint check:

$$\frac{hc}{2}\frac{\tilde\omega_e^2}{B_e}(\alpha_{\rm relaxed}-\alpha_{\rm clamped})=(g r_e)^2.$$

In SI use polarizability in C² m²/J, wavenumbers in m⁻¹, and g in coulombs for a coordinate measured in metres. Both sides then have units of dipole moment squared. An independent test needs an external dipole derivative and independently evaluated static relaxation contribution in the same component and convention. Inferring both from the same IR intensities would be circular. This combined identity has been derived here; the numerical checks above test only the rotational–vibrational branch.

[Underlying Coulomb Hamiltonian and separation of motions](https://pmc.ncbi.nlm.nih.gov/articles/PMC5760266/) · [CODATA atomic units](https://physics.nist.gov/cuu/pdf/RevModPhys.97.025002.pdf) · [Earlier research on interrelated property families](integrating-property-families.md)
