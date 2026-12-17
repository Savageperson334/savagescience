"""Query illustrative pre-impact columns; calculate mass inventories and export 3D cell averages."""
import argparse
import json
import math
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
CFG = json.loads((HERE / "inputs.json").read_text())
MAT = CFG["materials"]
G = CFG["gravity_m_s2"]
P0 = CFG["sea_level_air_pressure_Pa"]


def geometry(x, y, scenario):
    x,y = np.broadcast_arrays(np.asarray(x,float),np.asarray(y,float))
    c = CFG["scenarios"][scenario]
    if not (np.isfinite(x).all() and np.isfinite(y).all()):
        raise ValueError("Nonfinite coordinate")
    if max(np.abs(x).max(),np.abs(y).max()) > CFG["domain_half_width_km"]:
        raise ValueError("Outside local domain")
    w,s = np.full(x.shape,c["center_water_km"]),np.full(x.shape,c["center_sediment_km"])
    if c["geometry"] == "directional":
        a = math.radians(c["axis_azimuth_deg"])
        f = np.clip((x*math.sin(a)+y*math.cos(a))/c["axis_distance_km"],-1,1)
        for field, name in [(w,"water"),(s,"sediment")]:
            field += np.maximum(f,0)*(c["deep_"+name+"_km"]-c["center_"+name+"_km"])
            field += np.maximum(-f,0)*(c["shallow_"+name+"_km"]-c["center_"+name+"_km"])
    elif c["geometry"] == "radial":
        w = np.interp(np.hypot(x,y),c["radii_km"],c["water_km"])
    return w,s


def sediment_mix(recipe,layer,porosity,gypsum_share):
    if not 0 <= porosity <= .3 or not 0 <= gypsum_share <= 1:
        raise ValueError("Porosity or gypsum fraction outside scenarios")
    mix = dict(CFG["composition"][recipe][layer])
    assert math.isclose(sum(mix.values()),1.)
    a = mix.get("anhydrite",0)
    mix["anhydrite"] = a*(1-gypsum_share)
    mix["gypsum"] = a*gypsum_share
    return {**{k:v*(1-porosity) for k,v in mix.items()},"seawater":porosity}


def layers(x,y,scenario,recipe,porosity=0.,gypsum_share=0.):
    w,s = geometry(x,y,scenario)
    c = CFG["crust"]
    bounds = [0.,w,w+s/2,w+s,w+c["middle_top_km_below_seafloor"],
              w+c["lower_top_km_below_seafloor"],w+c["moho_km_below_seafloor"],
              CFG["domain_bottom_km"]]
    mixes = [{"seawater":1},sediment_mix(recipe,"upper",porosity,gypsum_share),
             sediment_mix(recipe,"lower",porosity,gypsum_share),{"upper_crust":1},
             {"middle_crust":1},{"lower_crust":1},{"mantle":1}]
    return list(zip(bounds[:-1],bounds[1:],mixes))


def density(mix):
    return sum(MAT[k]["density_kg_m3"]*v for k,v in mix.items())


def column(x,y,scenario,recipe,porosity=0.,gypsum_share=0.):
    p=P0
    out=[]
    for a,b,mix in layers(x,y,scenario,recipe,porosity,gypsum_share):
        a,b=float(a),float(b)
        if b<=a:
            continue
        rho=density(mix)
        out.append(dict(top_km=a,bottom_km=b,volume_fractions=mix,
                        density_kg_m3=rho,top_total_overburden_Pa=p))
        p+=rho*G*(b-a)*1000
        out[-1]["bottom_total_overburden_Pa"]=p
    return out


def inventory(scenario,recipe,radius,step,porosity=0.,gypsum_share=0.):
    if not 0<step<=radius<=150:
        raise ValueError("Invalid inventory radius or cell size")
    n=math.ceil(2*radius/step)
    dx=2*radius/n
    c=-radius+(np.arange(n)+.5)*dx
    x,y=np.meshgrid(c,c)
    wet=x*x+y*y<=radius*radius
    # Centre-in-circle mask, midpoint area integration, no correction factor.
    w,s=geometry(x,y,scenario)
    factor=dx*dx*1e9
    totals={}
    for label in ("upper","lower"):
        mix=sediment_mix(recipe,label,porosity,gypsum_share)
        volume=float(s[wet].sum()/2*factor)
        for k,v in mix.items():
            totals[k]=totals.get(k,0)+volume*v
    masses={k:v*MAT[k]["density_kg_m3"] for k,v in totals.items()}
    sulfur=sum(m*MAT[k].get("S_mass_fraction",0) for k,m in masses.items())
    carbon=sum(m*MAT[k].get("CO2_equivalent_mass_fraction",0) for k,m in masses.items())
    return dict(radius_km=radius,cell_km=dx,area_km2=float(wet.sum()*dx**2),
                free_water_volume_km3=float(w[wet].sum()*factor/1e9),
                sediment_bulk_volume_km3=sum(totals.values())/1e9,
                sediment_material_mass_kg=masses, sulfur_inventory_Gt=sulfur/1e12,
                carbonate_CO2_equivalent_Gt=carbon/1e12,
                fraction_of_inventory_for_67_Gt=67e12/sulfur,
                fraction_of_inventory_for_325_Gt=325e12/sulfur)


def export(path,scenario,recipe,porosity,gypsum_share):
    """2 km horizontal, 0.5 km vertical voxel grid. Exact vertical overlap; xy midpoint."""
    edge=np.linspace(-160,160,161)
    xy=(edge[:-1]+edge[1:])/2
    x,y=np.meshgrid(xy,xy)
    z=np.linspace(0,50,101)
    keys=list(MAT)
    f=np.zeros((len(keys),len(z)-1,*x.shape),dtype=np.float32)
    for a,b,mix in layers(x,y,scenario,recipe,porosity,gypsum_share):
        overlap=np.maximum(0,np.minimum(z[1:,None,None],b)-np.maximum(z[:-1,None,None],a))/.5
        for k,v in mix.items():
            f[keys.index(k)]+=overlap*v
    if not np.allclose(f.sum(axis=0),1,atol=2e-7):
        raise ValueError("Cell volume closure failed")
    rho=np.einsum("i,izyx->zyx",[MAT[k]["density_kg_m3"] for k in keys],f)
    np.savez_compressed(path,x_km=xy,y_km=xy,z_km=(z[1:]+z[:-1])/2,
                        material_names=keys,volume_fraction=f,density_kg_m3=rho,
                        scenario=scenario,composition=recipe,porosity=porosity,gypsum_share=gypsum_share)
    return dict(shape=list(f.shape),max_fraction_error=float(abs(f.sum(axis=0)-1).max()))


def report():
    q=100/math.sqrt(2)
    samples={}
    for scenario in CFG["scenarios"]:
        samples[scenario]={name:[float(a) for a in geometry(x,y,scenario)]
                           for name,(x,y) in {"center":(0,0),"NE100":(q,q),"NW100":(-q,q),"SW100":(-q,-q)}.items()}
    cases=[]
    for scenario in CFG["scenarios"]:
        for recipe in CFG["composition"]:
            for r in (45,90):
                for porosity,gypsum in [(0,0),(.1,0),(.1,.5)]:
                    cases.append(dict(scenario=scenario,recipe=recipe,porosity=porosity,gypsum_share=gypsum,
                                      **inventory(scenario,recipe,r,1,porosity,gypsum)))
    return dict(column_depths_water_sediment_km=samples,inventory_cases=cases,
                example_center_column=column(0,0,"NE_basin","artemieva_layered",.1),
                circle_resolution=[inventory("flat_center","ward_uniform",45,step)["area_km2"] for step in (4,2,1,.5)])


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--scenario",choices=CFG["scenarios"],default="NE_basin")
    p.add_argument("--recipe",choices=CFG["composition"],default="artemieva_layered")
    p.add_argument("--porosity",type=float,default=0)
    p.add_argument("--gypsum-share",type=float,default=0)
    p.add_argument("--column",nargs=2,type=float,metavar=("EAST_KM","NORTH_KM"))
    p.add_argument("--export",type=Path)
    args=p.parse_args()
    if args.column is not None:
        result=column(*args.column,args.scenario,args.recipe,args.porosity,args.gypsum_share)
    elif args.export:
        result=export(args.export,args.scenario,args.recipe,args.porosity,args.gypsum_share)
    else:
        result=report()
    print(json.dumps(result,indent=2,allow_nan=False))
