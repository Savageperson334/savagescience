"""Audit published impact initial conditions; not a shock or crater solver.
Run: python chicxulub/collision-baseline.py
All angles are from horizontal. Source values are scenarios, not observations.
"""
from math import pi, sin, cos, radians, isclose
from dataclasses import dataclass
import csv
import sys

@dataclass(frozen=True)
class Case:
    id: str
    diameter_km: float
    density_kg_m3: float
    speed_km_s: float
    angle_deg: float
    source: str

CASES = [
    Case("R22", 14, 2650, 12, 90, "10.1029/2021AV000627"),
    Case("A17", 12.2, 2600, 18, 60, "10.1002/2017GL074879"),
    Case("C20-low", 17, 2630, 12, 60, "10.1038/s41467-020-15269-x"),
    Case("C20-high", 13, 2650, 20, 60, "10.1038/s41467-020-15269-x"),
]

def derive(c):
    d, v = c.diameter_km*1000, c.speed_km_s*1000
    assert d > 0 and v > 0 and c.density_kg_m3 > 0
    assert 0 < c.angle_deg <= 90
    m = pi/6 * d**3 * c.density_kg_m3
    E = 0.5*m*v**2
    p = m*v
    a = radians(c.angle_deg)
    pn, pt = p*sin(a), p*cos(a)
    assert isclose(pn**2+pt**2, p**2, rel_tol=1e-12)
    return dict(case=c.id, diameter_km=c.diameter_km,
                density_kg_m3=c.density_kg_m3, speed_km_s=c.speed_km_s,
                angle_deg=c.angle_deg, mass_kg=m, energy_J=E,
                momentum_kg_m_s=p, normal_momentum_kg_m_s=pn,
                tangential_momentum_kg_m_s=pt,
                diameter_crossing_s=d/v, source_doi=c.source)

def tests():
    ref = CASES[0]
    r = derive(ref)
    assert isclose(r["energy_J"], 2.7413286167812245e23, rel_tol=1e-12)
    assert abs(r["tangential_momentum_kg_m_s"]/r["momentum_kg_m_s"]) < 1e-12
    d2 = derive(Case("test", 2*ref.diameter_km, ref.density_kg_m3, ref.speed_km_s, 90, ""))
    v2 = derive(Case("test", ref.diameter_km, ref.density_kg_m3, 2*ref.speed_km_s, 90, ""))
    assert isclose(d2["energy_J"]/r["energy_J"], 8)
    assert isclose(v2["energy_J"]/r["energy_J"], 4)

if __name__ == "__main__":
    tests()
    rows = [derive(c) for c in CASES]
    writer = csv.DictWriter(sys.stdout, fieldnames=list(rows[0]))
    writer.writeheader()
    writer.writerows(rows)
