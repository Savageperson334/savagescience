# Cross-scale reduction program

## Scope
Expand beyond isolated electronic energies. A reduction must specify its retained inputs, discarded information, regime, and independent test. Established identities are not discoveries.

## Nuclear layer
Use atomic masses to calculate B=(Z m_H+(A-Z)m_n-M)c² (neglect electronic binding differences in this preliminary estimate). Liquid drop: B=a_v A-a_s A^(2/3)-a_c Z(Z-1)/A^(1/3)-a_a(A-2Z)^2/A+pairing. Continuous beta-stability center Z*=(4a_a+a_c/A^(1/3)+Delta)/(8a_a/A+2a_c/A^(1/3)), Delta=(m_n-m_H)c². Pairing, shell effects and decay thresholds remain necessary. Illustrative coefficients 15.75,17.8,0.711,23.7,12 MeV; six rounded isotope masses, not a comprehensive validation. Next: AME2020 and held-out isotope chains, separation energies, shell residuals.

## Molecular layer
For a stable harmonic internal Hessian K, dipole Jacobian G, and mass matrix M, the vibrational response at imaginary angular frequency u is G(K+u²M)^(-1)G^T. Remove translations and rotations; fixed orientation, harmonic approximation. Static limit removes M; poles of real-frequency continuation encode vibrations. IR strengths, static relaxation and dispersion thus share the same modes. Test against independent IR and dielectric data, not two derivatives of the same calculation. See hcl-response-test.md and co2-mode-reduction.md.

## Statistical layer
Canonical partition function: F=-kT log Z. For a harmonic mode x=hbar omega/(kT), C/k=x² exp(x)/(exp(x)-1)². At high T, C/k=1-x²/12+x⁴/240+O(x⁶). A collection of modes can therefore be compressed into count and second/fourth frequency moments at high temperature. Low temperature needs the low-frequency spectrum; no universal finite-moment closure. Test against phonon DOS and measured heat capacities.

## Relativistic layer
Hydrogenic leading Dirac binding correction per electron in hartrees is alpha_fs² Z⁴/(2 n³) [1/(j+1/2)-3/(4n)]. For a full shell the summed bracket including n^-3 is (4n-2)/n³-1.5/n². Fill shells by capacity 2n²; average partial shells uniformly. This is a crude unscreened reference, not actual neutral-atom configuration. Against repository LDA-RLDA binding differences, median predicted/reference ratio for Z=10..54 is about 1.51. Ne 0.233 vs 0.103 Ha; Xe 267.21 vs 204.64; U 2398.54 vs 2342.71. Heavy-atom agreement may be cancellation, not validation. Next: screened moments, independent relativistic data, higher orders and finite nuclear size.

## Collective layer
For U=A/r^n-B/r^m, n>m>0, equilibrium eliminates both coefficients: k r_e²=nm D_e. For a uniformly dilated fixed crystal structure with the same two-power pair energy per atom, bulk modulus K=nm E_coh/(9 v_e), where v_e is equilibrium volume per atom and E_coh positive. No claim of applicability to general metals or covalent crystals. Test rare-gas solids first, then quantify failure for other bonding types. At high T harmonic heat capacity moments connect to the dynamical matrix, whose trace is a sum of local force constants.

## Symbolic search
Start with explicit registered identities and their domains. Search for shared intermediate symbols; eliminate only when units, held-fixed variables and model assumptions match. Record candidate expressions, input count, lost information, and independent tests. Do not equate a symbolic identity with a predictive closure.

## Status
Analytical expansion and preliminary numerical checks, not a unified model. No independent external datasets acquired in this pass.