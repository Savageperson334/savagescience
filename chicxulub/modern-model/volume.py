"""Provisional modern Chicxulub scenarios, NOT a measured reconstruction.
Run: python volume.py --output directory [--dx 2 --dz 1]
Dependencies: numpy, scipy. Cartesian km, depth positive below flat sea datum.
"""
import argparse, json
from pathlib import Path
import numpy as np
from scipy.signal import fftconvolve

G = 6.67430e-11
# rho kg/m3, Vp m/s. Local peak-ring values are extrapolated only in scenarios.
MATERIALS = {
    'sediment': (2300., 3300.), 'suevite': (2215., 3300.),
    'melt': (2315., 4000.), 'damaged': (2415., 4100.),
    'crust': (2700., 6000.), 'mantle': (3300., 8000.)}
# All absolute horizons below are assumptions, not seismic picks.
# Melt thickness uses effective annuli from constraints.json, not observed sheets.

def grid(dx, dz):
    if dx <= 0 or dz <= 0 or not np.isclose(300/dx, round(300/dx)) or not np.isclose(50/dz, round(50/dz)):
        raise ValueError('positive grid steps must divide 300 and 50 km respectively')
    x = -150 + dx*(np.arange(round(300/dx))+.5)
    z = dz*(np.arange(round(50/dz))+.5)
    return x, z

def build(dx=2., dz=1., asym=True, density_shift=0., center_cover_km=.65, materials=None):
    # center_cover_km: extra central burial above 1 km; materials: optional override.
    materials=materials or MATERIALS
    x,z = grid(dx,dz)
    X,Y=np.meshgrid(x,x,indexing='xy'); r=np.hypot(X,Y)
    # A smooth radial scenario, not a fitted reconstruction. Ring azimuthal
    # variation uses a west-to-northeast gradient; unsurveyed sectors unknown.
    ring=np.exp(-((r-40)/9)**2)
    az=(X+Y)/np.maximum(r,1)/np.sqrt(2)
    cover=1.+center_cover_km*np.exp(-(r/32)**2)-.15*ring
    if asym: cover += .25*ring*az
    cover=np.where(r<95,cover,.5+.5*np.exp(-((r-95)/12)**2))
    breccia=np.where(r<95,.187,0.)
    mt=np.select([r<32.5,r<55,r<70,r<95],[2.5,.05,.4,.075],default=0.)
    top=cover+breccia; bottom=top+mt
    damaged=np.maximum(bottom,np.where(r<95, bottom+3*ring+1*np.exp(-(r/50)**2),bottom))
    # Moho perturbations: approximate 1.75 km uplift, 0.75 km depression.
    rm=np.hypot(X-(1.04 if asym else 0),Y-(10.01 if asym else 0))
    moho=30-1.75*np.exp(-(rm/19)**2)+.75*np.exp(-((rm-42)/12)**2)
    edges=[np.zeros_like(r),cover,top,bottom,damaged,moho,np.full_like(r,50.)]
    names=list(materials)
    rho=np.zeros((len(z),len(x),len(x)),np.float32); slow=np.zeros_like(rho)
    melt_volume=0.; fractions=[]
    for i,name in enumerate(names):
        f=np.clip(np.minimum(z[:,None,None]+dz/2,edges[i+1])-np.maximum(z[:,None,None]-dz/2,edges[i]),0,dz)/dz
        f=f.astype(np.float32); fractions.append(f)
        d,v=materials[name]
        if name=='damaged': d+=density_shift
        rho+=f*d; slow+=f/v
        if name=='melt': melt_volume=float(f.sum(dtype=np.float64)*dx*dx*dz)
    fractions=np.stack(fractions)
    # All 3D cells are assumed: observed constraints remain in source tables.
    return dict(x=x,z=z,rho=rho,slowness=slow,fractions=fractions,cover=cover,moho=moho,melt_volume=melt_volume)

def prism_kernel(x,y,z0,z1,half):
    # Exact rectangular prism downward attraction for unit density; station
    # strictly above all source faces, so z>0. Inputs in metres.
    out=np.zeros(np.broadcast_shapes(np.shape(x),np.shape(y)),dtype=float)
    for i,a in enumerate((x-half,x+half)):
        for j,b in enumerate((y-half,y+half)):
            for k,c in enumerate((z0,z1)):
                r=np.sqrt(a*a+b*b+c*c)
                # Stable log(r+b), log(r+a) even for negative a or b.
                lb=np.where(b>=0,np.log(r+b),np.log((a*a+c*c)/(r-b)))
                la=np.where(a>=0,np.log(r+a),np.log((b*b+c*c)/(r-a)))
                out+=(-1)**(i+j+k)*(a*lb+b*la-c*np.arctan2(a*b,c*r))
    return G*out

def gravity(m,dx,dz,height_m=100.):
    if height_m<=0: raise ValueError('station must be above flat datum')
    n=len(m['x']); offsets=np.arange(-n+1,n)*dx*1000
    xx,yy=np.meshgrid(offsets,offsets)
    # Contrast against a specified flat reference sediment/crust/mantle column.
    z=m['z']; fsed=np.clip((.5-(z-dz/2))/dz,0,1); fmant=np.clip(((z+dz/2)-30)/dz,0,1)
    ref=2300*fsed+3300*fmant+2700*(1-fsed-fmant)
    g=np.zeros((n,n))
    for k,depth in enumerate(z):
        ker=prism_kernel(xx,yy,(depth-dz/2)*1000+height_m,(depth+dz/2)*1000+height_m,dx*500)
        g+=fftconvolve(m['rho'][k]-ref[k],ker,mode='same')*1e5
    return g

def tests():
    # Far-field prism tends to point mass; symmetry and density sign.
    p=float(prism_kernel(np.array(0.),np.array(0.),9900.,10100.,100.))
    point=G*200**3/10000**2
    assert abs(p/point-1)<1e-5, (p,point)
    assert np.isclose(prism_kernel(1000.,2000.,100.,900.,500.),prism_kernel(-1000.,-2000.,100.,900.,500.))
    assert prism_kernel(0.,0.,100.,900.,500.)>0
    m=build(5,2)
    assert np.max(np.abs(m['fractions'].sum(axis=0)-1))<2e-6
    assert np.all(m['slowness']>0)
    # 1 km each of 2 and 4 km/s gives two-way 1.5 s.
    assert np.isclose(2*1000*np.sum([1/2000,1/4000]),1.5)

def run(dx,dz,out):
    out.mkdir(parents=True,exist_ok=True); report={}
    for name,asym,shift in [('radial',False,0.),('asymmetric',True,0.),('denser_damage',True,100.)]:
        m=build(dx,dz,asym,shift); g=gravity(m,dx,dz)
        t=2*dz*1000*m['slowness'].sum(axis=0,dtype=np.float64)
        report[name]=dict(cells=int(m['rho'].size),melt_volume_km3=m['melt_volume'],gravity_min_mgal=float(g.min()),gravity_max_mgal=float(g.max()),two_way_50km_min_s=float(t.min()),two_way_50km_max_s=float(t.max()))
        np.savez_compressed(out/(name+'.npz'),x_km=m['x'],depth_km=m['z'],density_kg_m3=m['rho'],Vp_m_s=1/m['slowness'],material_fraction=m['fractions'],material_names=np.array(list(MATERIALS)),cover_depth_km=m['cover'],moho_depth_km=m['moho'],gravity_contrast_mgal=g,two_way_50km_s=t,observed_mask=np.zeros_like(m['rho'],dtype=bool))
        if name=='radial': g0,t0=g,t
        else: report[name].update(gravity_difference_rms_mgal=float(np.sqrt(np.mean((g-g0)**2))),time_difference_rms_s=float(np.sqrt(np.mean((t-t0)**2))))
    report['metadata']=dict(dx_km=dx,dz_km=dz,station_height_m=100,epoch_Ma=0,scenario_only=True,frame='local planar east/north, positive down; flat sea datum',origin_lat_lon=[21.29,-89.53],gravity_reference='flat 0.5 km sediment, 30 km Moho; no terrain correction',material_properties=MATERIALS,source='constraints.json for local material ranges and annular melt thickness; other fields assumed')
    (out/'summary.json').write_text(json.dumps(report,indent=2)+'\n'); print(json.dumps(report,indent=2))

if __name__=='__main__':
    p=argparse.ArgumentParser(); p.add_argument('--dx',type=float,default=2); p.add_argument('--dz',type=float,default=1); p.add_argument('--output',type=Path,required=True); a=p.parse_args()
    tests(); run(a.dx,a.dz,a.output)
