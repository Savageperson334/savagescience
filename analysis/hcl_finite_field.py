"""HCl longitudinal nuclear-relaxation polarizability in a static field.

Run with Python, NumPy, SciPy and PySCF. Optional argument: basis name.
All internal energies, distances and fields use Hartree atomic units.
"""
import sys
from functools import lru_cache

from pyscf import gto, lib, mp, scf
from pyscf.data.nist import BOHR
from scipy.constants import physical_constants
from scipy.optimize import minimize_scalar


def calculate(basis):
    @lru_cache(maxsize=None)
    def energy(distance, field):
        molecule = gto.M(atom=[("Cl", (0, 0, 0)), ("H", (0, 0, distance))],
                         basis=basis, unit="Bohr", verbose=0)
        mean_field = scf.RHF(molecule)
        hcore = mean_field.get_hcore() + field * molecule.intor("int1e_r")[2]
        mean_field.get_hcore = lambda *args: hcore
        mean_field.conv_tol = 1e-11
        mean_field.conv_tol_grad = 1e-8
        mean_field.kernel()
        if not mean_field.converged:
            raise RuntimeError("SCF failed to converge")
        correlated = mp.MP2(mean_field)
        correlated.kernel()
        # Cl is at the origin. Include the proton's interaction with the field.
        return correlated.e_tot - field * distance

    def equilibrium(field):
        fit = minimize_scalar(lambda distance: energy(distance, field),
                              bounds=(2.25, 2.55), method="bounded",
                              options={"xatol": 1e-8})
        if not fit.success or min(fit.x - 2.25, 2.55 - fit.x) < 1e-5:
            raise RuntimeError("No interior minimum")
        return fit.x

    distance0 = equilibrium(0.0)
    print(f"Basis {basis}, MP2 equilibrium {distance0 * BOHR:.7f} angstrom", flush=True)
    # Diagnose the direct relaxation prediction with local, independent derivatives.
    displacement = 0.005
    probe = 0.0005
    left, right = distance0 - displacement, distance0 + displacement
    stiffness = (energy(right, 0) + energy(left, 0)
                 - 2 * energy(distance0, 0)) / displacement**2
    coupling = -(energy(right, probe) - energy(right, -probe)
                 - energy(left, probe) + energy(left, -probe)) / (4 * displacement * probe)
    hartree = physical_constants["Hartree energy"][0]
    charge = physical_constants["elementary charge"][0]
    print(f"Stiffness {stiffness * hartree / (BOHR * 1e-10)**2:.2f} N/m, "
          f"absolute dipole slope {abs(coupling) * charge / 3.33564e-20:.4f} D/angstrom, "
          f"derivative prediction {coupling**2 / stiffness * BOHR**3:.7f} angstrom^3",
          flush=True)
    for field in (0.002, 0.001):
        stabilization = 0.0
        for signed_field in (-field, field):
            relaxed = equilibrium(signed_field)
            stabilization += energy(distance0, signed_field) - energy(relaxed, signed_field)
        volume = stabilization / field**2 * BOHR**3
        print(f"Field {field:.3f} au, longitudinal increment {volume:.7f} angstrom^3",
              flush=True)


if __name__ == "__main__":
    lib.num_threads(1)
    calculate(sys.argv[1] if len(sys.argv) > 1 else "aug-cc-pVDZ")
