"""Cross-check atomic scattering, density moments and isoelectronic energies.

Run with paths to the Lobato coefficient and reference HDF5 files, original
NIST binding-energy CSV, project atomic-energy-map.csv, NIST SRD 141 archive
and destination CSV.
"""
import argparse
import csv
import math
import tarfile

import h5py
import numpy as np
from scipy.integrate import simpson

A0 = 0.52917721077817892  # angstrom, as in the form-factor fit
EV_PER_HARTREE = 27.211386245981


def binding_data(filename):
    result = {}
    with open(filename) as handle:
        records = csv.reader(handle)
        next(records)
        for record in records:
            if not record or not record[0].startswith('="'):
                continue
            z, charge, prefix, value, _, unc = [x.removeprefix('="').removesuffix('"')
                                                for x in record[:6]]
            if value:
                result[int(z), int(charge)] = (float(value), float(unc) if unc else None, prefix)
    return result


def scattering(fit, ref, z):
    b = fit["b"][:].astype(float)
    amp = 2*math.pi**2*A0*fit["a"][:].astype(float)/b
    if abs(sum(amp) - z) > 1e-4:
        raise ValueError(f"Incorrect zero-angle normalization at Z={z}")
    # Integrals over g of (1+b*g^2)^-2 and ^-3.
    weights = np.where(fit["type"][:] == b"DP", 3*math.pi/16, math.pi/4)
    full = 4*A0*sum(amp*weights/np.sqrt(b))
    g, fx = ref["g"][:], ref["fxg"][:]
    r, density = ref["r"][:], ref["pr"][:]
    real = 4*math.pi*A0*simpson(r*density, x=r)
    if abs(4*math.pi*simpson(r*r*density, x=r)/z-1) > 1e-4:
        raise ValueError(f"Incorrect radial normalization at Z={z}")

    def area_upto(k):
        # Report the integral of the authors' directly tabulated amplitude.
        if k > g[-1]:
            raise ValueError("Cutoff exceeds the reference grid")
        mask = g < k
        return 4*A0*simpson(np.r_[fx[mask], np.interp(k, g, fx)], x=np.r_[g[mask], k])

    # Young et al. APS experiment: 90-degree geometry, 11--22 keV window.
    g1 = math.sqrt(2)*11/12.39841984
    g2 = 2*g1
    return dict(S_fit=full, S_radial=real, S_grid_12=area_upto(12), S_grid_36=area_upto(36),
                pct_radial_in_12=100*area_upto(12)/real,
                pct_radial_in_36=100*area_upto(36)/real,
                pct_radial_in_APS_window=100*(area_upto(g2)-area_upto(g1))/real)


def run(args):
    bindings = binding_data(args.bindings)
    relativistic_moment = {}
    with tarfile.open(args.nist_archive, "r:gz") as archive:
        for member in archive:
            if member.isfile() and member.name.startswith("dftdata/RLDA/neutrals/"):
                z = int(member.name.rsplit("/", 1)[1][:2])
                lines = archive.extractfile(member).read().decode("ascii").splitlines()
                ven = next(float(line.split("=")[1]) for line in lines if line.lstrip().startswith("Eenuc"))
                relativistic_moment[z] = -ven / z
    rows = []
    with h5py.File(args.coefficients) as coef, h5py.File(args.reference) as refs, open(args.map) as source:
        for atom in csv.DictReader(source):
            z, sym = int(atom["Z"]), atom["symbol"]
            key = f"Z{z:03d}_{sym}"
            row = dict(Z=z, symbol=sym, **scattering(coef["adaptive_dirac_pade"][key], refs[key], z))
            row["S_NIST_LDA"] = float(atom["sum_inverse_r"])
            row["S_NIST_RLDA"] = relativistic_moment[z]
            if (z+1, 1) in bindings:
                bp, up, qp = bindings[z, 0]
                bt, ut, qt = bindings[z+1, 1]
                gain = (bt-bp)/EV_PER_HARTREE
                s = row["S_fit"]
                scaled = s+s*s/(4*(bp/EV_PER_HARTREE))
                count_only = (1+2*0.3766*math.sqrt(z-1))*(z+0.5)
                row.update(count_only_Ha=count_only, count_only_err_pct=100*(count_only/gain-1),
                           target=atom["next_ion"], parent_B_eV=bp, parent_qualifier=qp,
                           parent_unc_eV=up, target_B_eV=bt, target_qualifier=qt, target_unc_eV=ut,
                           gain_Ha=gain, scaled_Ha=scaled, frozen_err_pct=100*(s/gain-1),
                           scaled_err_pct=100*(scaled/gain-1),
                           uncertainty_scale_pct=100*(up+ut)/(bt-bp) if up is not None and ut is not None else None)
            rows.append(row)
    with open(args.output, "w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        for row in rows:
            writer.writerow({k:format(v,".12g") if isinstance(v, (float,np.floating)) else v
                             for k,v in row.items()})
    return rows


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ("coefficients","reference","bindings","map","nist_archive","output"):
        parser.add_argument(name)
    run(parser.parse_args())
