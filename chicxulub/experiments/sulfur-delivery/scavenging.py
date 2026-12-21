"""Idealised geometric capture budget for falling dust and acid aerosol.
No drag, chemistry, aggregation, loading limit or spatial flow.
Run: python scavenging.py > scavenging-results.json
"""
import json
import math
from itertools import product
AREA=4*math.pi*(6371e3)**2
RHO=2500.  # assumed silicate kg/m3
GT=1e12

def required_dust(target, coverage, efficiency, dust_diameter_um,
                  acid_diameter_um=1., acid_ready_fraction=1.):
    """Under initially uniform S, fraction captured = ready*coverage*(1-exp(-tau)).
    All falling grains cross the acid layer once; column mass per covered area.
    Returns None when target is not attainable even at infinite mass.
    """
    if not 0<efficiency<=1 or not 0<coverage<=1 or not 0<acid_ready_fraction<=1:
        raise ValueError("Invalid efficiency/coverage/ready fraction")
    if not 0<=target<=1 or min(dust_diameter_um,acid_diameter_um)<=0:
        raise ValueError("Invalid target/diameter")
    overlap=coverage*acid_ready_fraction
    if target>=overlap:
        return None
    r=dust_diameter_um*0.5e-6
    a=acid_diameter_um*0.5e-6
    sigma_per_kg=math.pi*(r+a)**2/(4/3*math.pi*r**3*RHO)
    tau=-math.log1p(-target/overlap)
    column=tau/(efficiency*sigma_per_kg)
    dust_gt=column*coverage*AREA/GT
    return {"dust_Gt":dust_gt,"column_kg_m2":column,"capture_optical_depth":tau,
            "cross_section_m2_kg":sigma_per_kg}

def captured(dust_gt,coverage,efficiency,dust_diameter_um,
             acid_diameter_um=1.,acid_ready_fraction=1.):
    r=dust_diameter_um*.5e-6
    a=acid_diameter_um*.5e-6
    cross=math.pi*(r+a)**2/(4/3*math.pi*r**3*RHO)
    tau=efficiency*cross*dust_gt*GT/(coverage*AREA)
    return -acid_ready_fraction*coverage*math.expm1(-tau)

def run():
    results=[]
    for f,c,e,d,ready in product([.25,.5,.75,.97],[.25,.5,1.],[.01,.1,1.],[20.,100.,250.],[.5,1.]):
        required=required_dust(f,c,e,d,acid_ready_fraction=ready)
        if required is not None:
            assert math.isclose(captured(required["dust_Gt"],c,e,d,acid_ready_fraction=ready),f,abs_tol=1e-12)
        results.append(dict(fast_target=f,coverage=c,collision_efficiency=e,
                            dust_diameter_um=d,acid_ready_fraction=ready,required=required))
    assert captured(0,1,1,100)==0
    assert required_dust(.75,.5,1,100) is None
    return {"status":"One-pass geometric coverage budget, not aerosol microphysics or deposition data.",
            "earth_area_m2":AREA,"silicate_density_assumed_kg_m3":RHO,"acid_diameter_assumed_um":1,
            "rows":results}
if __name__=="__main__":
    import sys
    result=run()
    if "--full" not in sys.argv:
        rows=result.pop("rows")
        result["case_count"]=len(rows)
        result["selected_rows"]=[r for r in rows if r["dust_diameter_um"]==100 and
              r["acid_ready_fraction"]==1 and r["coverage"] in (.5,1)]
    print(json.dumps(result,separators=(",",":"),allow_nan=False))
