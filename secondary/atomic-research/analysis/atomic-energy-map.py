"""Build the H–U benchmark from the NIST SRD 141 dftdata.tar.gz archive.

Usage: python analysis/atomic-energy-map.py dftdata.tar.gz output.csv
Archive: https://www.nist.gov/document/dftdata-targz
Units: Hartree, bohr. Inputs are NIST calculations for the stated configurations.
"""
import argparse
import csv
import re
import tarfile
from statistics import median


def read_archive(path):
    records = {}
    with tarfile.open(path, "r:gz") as archive:
        for member in archive:
            match = re.fullmatch(r"(?:\./)?dftdata/(LDA|RLDA)/(neutrals|cations)/(\d+)([A-Z][a-z]?)", member.name)
            if not match:
                continue
            model, species, number, symbol = match.groups()
            terms = {}
            for line in archive.extractfile(member).read().decode("ascii").splitlines():
                if "=" in line:
                    name, value = line.split("=", 1)
                    terms[name.strip()] = float(value)
            records[model, species, int(number)] = symbol, terms
    return records


def analyze(records):
    rows = []
    for z in range(1, 93):
        symbol, atom = records["LDA", "neutrals", z]
        _, relativistic = records["RLDA", "neutrals", z]
        energy = atom["Etot"]
        # Three published nonrelativistic neutral-atom asymptotic coefficients.
        asymptotic = -0.768745*z**(7/3) + 0.5*z**2 - 0.269900*z**(5/3)
        moment = -atom["Eenuc"] / z
        row = dict(Z=z, symbol=symbol, lda_E=energy, lda_Ts=atom["Ekin"],
                   lda_Hartree=atom["Ecoul"], lda_Ven=atom["Eenuc"], lda_Exc=atom["Exc"],
                   rlda_E=relativistic["Etot"], asymptotic_E=asymptotic,
                   energy_error_pct=100*abs(asymptotic-energy)/abs(energy),
                   relativistic_shift_pct=100*(energy-relativistic["Etot"])/abs(energy),
                   sum_inverse_r=moment, harmonic_radius_bohr=z/moment)
        if z < 92:
            next_symbol, ion = records["LDA", "cations", z+1]
            next_moment = -ion["Eenuc"] / (z+1)
            secant = energy - ion["Etot"]
            mean = (moment + next_moment)/2
            row.update(next_ion=next_symbol+"+", ion_E=ion["Etot"], ion_Ven=ion["Eenuc"],
                       iso_energy_drop=secant, ion_sum_inverse_r=next_moment,
                       endpoint_mean_error_pct=100*abs(mean-secant)/abs(secant),
                       brackets=(moment <= secant <= next_moment))
        rows.append(row)
    return rows


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive")
    parser.add_argument("output")
    args = parser.parse_args()
    rows = analyze(read_archive(args.archive))
    edges = rows[:-1]
    with open(args.output, "w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        for row in rows:
            writer.writerow({key: format(value, ".12g") if isinstance(value, float) else value
                             for key, value in row.items()})
    print("Neutral rows:", len(rows))
    print("Neutral energies within 1% of LDA:", sum(row["energy_error_pct"] < 1 for row in rows))
    print("Median neutral energy error (%):", median(row["energy_error_pct"] for row in rows))
    print("Secants bracketed:", sum(row["brackets"] for row in edges), "of", len(edges))
    print("Median endpoint-mean error (%):", median(row["endpoint_mean_error_pct"] for row in edges))
    for row in sorted(edges, key=lambda r: r["endpoint_mean_error_pct"], reverse=True)[:5]:
        print(row["symbol"], row["next_ion"], row["endpoint_mean_error_pct"])


if __name__ == "__main__":
    main()
