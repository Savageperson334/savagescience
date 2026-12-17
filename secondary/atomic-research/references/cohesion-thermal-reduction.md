# Cohesion to thermal response: a shared reduction

For a monatomic fixed-structure crystal with energy per atom U(v)=a v^(-n/3)-b v^(-m/3), n>m>0, at the zero-pressure minimum U=-E_coh, eliminate a,b using U'=0. Then K=v U''=nm E_coh/(9v). The pressure derivative of the static bulk modulus is K'=2+(n+m)/3 (from K=-v dP/dv). Thus the two exponents enter through product and sum, and can in principle be reconstructed from independent K,K',E_coh,v. This is a diagnostic for the two-power model, not a general equation of state. For 12-6, K=8 E_coh/v and K'=8.

For an fcc nearest-neighbor central pair model, coordination z=12, pair equilibrium distance r=a/sqrt(2), D=2 E_coh/z. The harmonic dynamical matrix trace averaged over the Brillouin zone gives mean squared frequency z k/(3M) when pair transverse stiffness vanishes at equilibrium. Using k=nm D/r² yields <omega²>=2nm E_coh/(3 M r²). Consequently high-T harmonic C_V/(3Nk_B)=1-hbar² nm E_coh/(18 M r² k_B² T²)+O(T^-4). Eliminating nm with K gives 1-hbar² K v/(2 M r² k_B² T²)+O(T^-4). This bridges static compression and thermal response without explicitly computing phonons. Assumptions: nearest-neighbor central forces, monatomic cubic crystal, zero pressure, classical equilibrium geometry, harmonic vibrations; longer-range forces and transverse stiffness invalidate the simple trace expression. Static K is not automatically the finite-temperature isothermal modulus.

Illustrative estimates using approximate, unverified low-temperature rare-gas values (not a validated dataset):
| Element | mass u | cohesion eV/atom | lattice a Å | approximate K GPa | predicted K GPa | predicted rms phonon temperature K |
|---|---:|---:|---:|---:|---:|---:|
| Ne |20.1797|0.020|4.46|1.1|1.156|51.89|
| Ar |39.948|0.080|5.31|2.7|2.739|61.95|
| Kr |83.798|0.116|5.65|3.5|3.297|48.41|
| Xe |131.293|0.164|6.13|3.6|3.650|42.38|

These numbers only check magnitude; no empirical accuracy claim until matched-temperature source data, zero-point corrections and uncertainties are assembled. Do not identify rms phonon temperature with Debye temperature; their ratio depends on the spectrum. Next: use measured phonon DOS moments, elastic constants, pressure derivative and calorimetry independently; compare full lattice sums and nearest-neighbor truncation. A failure of the thermal identity with successful bulk modulus would isolate missing shear/force-range information.

General central pair trace: mean omega² = (1/(3M)) sum_R [phi''(R)+2 phi'(R)/R]. For multiple shells, the equilibrium pressure condition sum_R R phi'(R)=0 does not eliminate the transverse term sum_R phi'(R)/R. This identifies the precise obstacle to a universal reduction.