"""Compare full and restricted CO2 relaxation at fixed orientation, in atomic units.

Usage: python co2_mode_reduction.py axial  (or transverse, or tilted)
Requires NumPy, SciPy and PySCF. Set OPENBLAS_NUM_THREADS=1 for small jobs.
"""
import argparse
from functools import lru_cache

import numpy as np
from pyscf import gto, lib, scf
from pyscf.data.nist import BOHR
from scipy.optimize import brentq


def calculate(direction):
    directions = {"axial": (0., 0., 1.), "transverse": (1., 0., 0.),
                  "tilted": (2**-0.5, 0., 2**-0.5)}
    axis = np.array(directions[direction])
    active = {"axial": [1], "transverse": [2], "tilted": [1, 2]}[direction]
    derivative_step = 1e-4

    @lru_cache(maxsize=3000)
    def energy(half_span, axial, bend_x, bend_y, field):
        # O--O defines the z axis. The O midpoint fixes the origin.
        carbon = np.array([bend_x, bend_y, axial])
        atoms = [("O", (0., 0., -half_span)), ("C", carbon), ("O", (0., 0., half_span))]
        mol = gto.M(atom=atoms, unit="Bohr", basis="6-31+g*", verbose=0)
        model = scf.RHF(mol)
        if field:
            field_operator = np.tensordot(axis, mol.intor_symmetric("int1e_r", comp=3), axes=1)
            hcore = model.get_hcore() + field * field_operator
            model.get_hcore = lambda *args: hcore
        model.conv_tol = 1e-12
        model.conv_tol_grad = 1e-8
        electronic_and_repulsion = model.kernel()
        if not model.converged:
            raise RuntimeError("SCF did not converge")
        # The oxygen contributions to the nuclear field energy cancel.
        return electronic_and_repulsion - 6 * field * np.dot(carbon, axis)

    def radial_derivative(span):
        step = derivative_step
        return (energy(span + step, 0, 0, 0, 0) - energy(span - step, 0, 0, 0, 0)) / (2 * step)

    r0 = brentq(radial_derivative, 2.05, 2.30, xtol=1e-10)
    origin = np.array([r0, 0., 0., 0.])
    steps = np.eye(4)
    center = energy(*origin, 0)
    h = 0.003
    # Symmetry diagonalizes the zero-field Hessian in these coordinates.
    stiffness = np.array([(energy(*(origin+h*v), 0) + energy(*(origin-h*v), 0)
                           - 2*center)/h**2 for v in steps])
    if np.any(stiffness <= 0):
        raise RuntimeError("Unstable reference geometry")

    def relax(field, indices, initial):
        coordinates = initial.copy()
        for _ in range(25):
            gradient = []
            for index in indices:
                delta = derivative_step * steps[index]
                gradient.append((energy(*(coordinates + delta), field)
                                 - energy(*(coordinates - delta), field)) / (2 * derivative_step))
            if max(abs(value) for value in gradient) < 3e-8:
                return coordinates, energy(*coordinates, field)
            coordinates[indices] -= np.array(gradient) / stiffness[indices]
        raise RuntimeError("Geometry did not converge")

    print(f"{direction}, r0={r0 * BOHR:.7f} Angstrom; k (Hartree/bohr^2)={stiffness}",
          flush=True)
    print("field_au,full_A3,reduced_A3,full_minus_reduced_A3,s_bohr,a_bohr,bx_bohr,by_bohr",
          flush=True)
    for field in (0.008, 0.004, 0.002):
        clamped = energy(*origin, field)
        reduced_coords, reduced = relax(field, active, origin)
        # Perturb every coordinate to allow departures from the restricted solution.
        seed = reduced_coords + np.array([1e-4, -1e-4, 1e-4, -1e-4])
        full_coords, full = relax(field, [0, 1, 2, 3], seed)
        # Inversion of centrosymmetric CO2 gives identical minimum energies at +/-F.
        scale = 2 * BOHR**3 / field**2
        values = [field, (clamped-full)*scale, (clamped-reduced)*scale,
                  (reduced-full)*scale, *(full_coords-origin)]
        print(",".join(f"{value:.9f}" for value in values), flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("direction", choices=("axial", "transverse", "tilted"))
    lib.num_threads(1)
    calculate(parser.parse_args().direction)
