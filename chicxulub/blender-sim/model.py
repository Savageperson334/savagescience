"""Independent reduced model. SI physical units, degrees at the geographic interface."""
import math
import numpy as np

R = 6371000.0
MU = 3.986004418e14
AREA = 4*math.pi*R**2


def unit(lat, lon):
    a,b=np.deg2rad(lat),np.deg2rad(lon)
    return np.stack((np.cos(a)*np.cos(b),np.cos(a)*np.sin(b),np.sin(a)),axis=-1)


def grid(step):
    if not isinstance(step,int) or step<=0 or 180%step:
        raise ValueError("grid_step_deg must be a positive integer divisor of 180")
    ls=np.arange(-90+step,90,step)
    bs=np.arange(-180,180,step)
    lat=np.r_[-90,np.repeat(ls,len(bs)),90]
    lon=np.r_[0,np.tile(bs,len(ls)),0]
    # Spherical midpoint strips; polar caps each represented by one vertex.
    band=R**2*np.deg2rad(step)*(np.sin(np.deg2rad(ls+step/2))-np.sin(np.deg2rad(ls-step/2)))
    cap=2*math.pi*R**2*(1-math.sin(math.radians(90-step/2)))
    areas=np.r_[cap,np.repeat(band,len(bs)),cap]
    n=len(bs); faces=[]
    for j in range(n):
        k=(j+1)%n
        faces.append((0,1+k,1+j))
    for i in range(len(ls)-1):
        a=1+i*n;b=a+n
        for j in range(n):
            k=(j+1)%n
            faces.append((a+j,a+k,b+k,b+j))
    p=len(lat)-1;a=p-n
    for j in range(n):
        faces.append((a+j,a+(j+1)%n,p))
    assert math.isclose(float(areas.sum()),AREA,rel_tol=1e-12)
    return lat,lon,areas,faces


def distance_bearing(lat,lon,source):
    a,b=np.deg2rad(lat),np.deg2rad(lon)
    aa,bb=np.deg2rad(source)
    delta=b-bb
    dot=np.sin(a)*math.sin(aa)+np.cos(a)*math.cos(aa)*np.cos(delta)
    dist=R*np.arccos(np.clip(dot,-1,1))/1000
    bearing=np.arctan2(np.sin(delta)*np.cos(a),math.cos(aa)*np.sin(a)-math.sin(aa)*np.cos(a)*np.cos(delta))
    return dist,bearing


def fields(lat,lon,areas,source,cfg):
    h=cfg["heat"]
    if not (0<=h["surface_energy_fraction"]<=1 and 0<=h["global_background_weight"]<=1 and 0<=h["directional_amplitude"]<=1):
        raise ValueError("invalid fractional heat settings")
    if min(h["distance_scale_km"],h["pattern_speed_km_s"],h["duration_s"],h["display_scale_W_m2"])<=0:
        raise ValueError("positive heat scales required")
    dist,bearing=distance_bearing(lat,lon,source)
    local=np.exp(-dist/h["distance_scale_km"])
    # Avoid undefined bearing at source/antipode; angular window tends to zero there.
    direction=1+h["directional_amplitude"]*np.sin(dist*1000/R)*np.cos(bearing-math.radians(h["downrange_bearing_deg"]))
    weight=h["global_background_weight"]+(1-h["global_background_weight"])*local*direction
    normal=weight/np.sum(weight*areas)
    # Per-unit fraction fluence. Live Blender controls multiply by energy fraction.
    scale=normal*cfg["impact_energy_J"]
    return dict(distance_km=dist,full_budget_fluence_J_m2=scale,
        heat_fluence_J_m2=scale*h["surface_energy_fraction"],
        heat_arrival_s=h["delay_s"]+dist/h["pattern_speed_km_s"],
        surface_arrival_s=dist/cfg["fronts"]["surface_speed_km_s"],
        air_arrival_s=dist/cfg["fronts"]["air_speed_km_s"])


def flux(elapsed,arrival,duration,fluence):
    """Triangular heat pulse, integral = fluence, not a hydrodynamic prediction."""
    if duration<=0: raise ValueError("duration must be positive")
    u=(np.asarray(elapsed)-arrival)/duration
    return 2*np.asarray(fluence)/duration*np.maximum(0,1-np.abs(2*u-1))


def ballistic(source,bearing_deg,speed_km_s,elevation_deg,launch_height_m,dt,sample,limit):
    """Velocity Verlet in vacuum, spherical nonrotating Earth, terminate at sphere crossing."""
    if min(dt,sample,limit,launch_height_m,speed_km_s)<=0 or not 0<elevation_deg<=90:
        raise ValueError("invalid launch or integrator parameters")
    a,b=np.deg2rad(source)
    up=unit(*source)
    east=np.array([-math.sin(b),math.cos(b),0])
    north=np.array([-math.sin(a)*math.cos(b),-math.sin(a)*math.sin(b),math.cos(a)])
    az,elev=np.deg2rad([bearing_deg,elevation_deg])
    v=1000*speed_km_s*(math.sin(elev)*up+math.cos(elev)*(math.cos(az)*north+math.sin(az)*east))
    p=(R+launch_height_m)*up
    def acc(x):return -MU*x/np.linalg.norm(x)**3
    def energy(x,v):return .5*np.dot(v,v)-MU/np.linalg.norm(x)
    en=energy(p,v);err=0.;t=0.;traj=[(t,p.copy())];next_sample=sample;status="time_limit"
    while t<limit:
        step=min(dt,limit-t,next_sample-t)
        a0=acc(p);q=p+v*step+.5*a0*step**2
        w=v+.5*(a0+acc(q))*step
        err=max(err,abs(energy(q,w)-en)/max(abs(en),MU/R))
        if np.linalg.norm(q)<=R:
            # Intersect straight final step with reference sphere.
            d=q-p;roots=np.roots([np.dot(d,d),2*np.dot(p,d),np.dot(p,p)-R*R])
            frac=min(float(x.real) for x in roots if abs(x.imag)<1e-8 and 0<=x.real<=1+1e-8)
            q=p+frac*d;t+=frac*step
            traj.append((t,q.copy()));status="returned";break
        p,v=q,w;t+=step
        if t>=next_sample-1e-8:
            traj.append((t,p.copy()));next_sample+=sample
        if t>=limit and traj[-1][0]!=t:traj.append((t,p.copy()))
    return dict(bearing_deg=bearing_deg,speed_km_s=speed_km_s,status=status,
                energy_relative_drift=err,trajectory=traj,initial_specific_energy_J_kg=en)


# --- Evidence layer: the reports' results, read from evidence.json (prepare_evidence.py) ---

def latlon(v):
    v=np.asarray(v)
    return np.degrees(np.arcsin(np.clip(v[...,2],-1,1))),np.degrees(np.arctan2(v[...,1],v[...,0]))


def to_crater_frame(lat,lon,matrix):
    """Scene (absolute 66 Ma) coordinates into the crater block's present-day frame."""
    return latlon(unit(lat,lon)@np.asarray(matrix))


def to_scene(lat,lon,matrix):
    """Crater-frame coordinates onto the scene's 66 Ma globe."""
    return latlon(unit(lat,lon)@np.asarray(matrix).T)


def destination(start,bearing_deg,km):
    """Points along a great circle from start (degrees), km may be an array."""
    a,b=np.deg2rad(start);c=np.deg2rad(bearing_deg);d=np.asarray(km,dtype=float)*1000/R
    la=np.arcsin(np.sin(a)*np.cos(d)+np.cos(a)*np.sin(d)*np.cos(c))
    lo=b+np.arctan2(np.sin(c)*np.sin(d)*np.cos(a),np.cos(d)-np.sin(a)*np.sin(la))
    return np.degrees(la),(np.degrees(lo)+180)%360-180


def log_table(xs,ys,z,x,y):
    """Bilinear interpolation of log z on a regular table; x and y are clipped to its edges."""
    xs,ys,lz=np.asarray(xs,float),np.asarray(ys,float),np.log(np.asarray(z,float))
    x,y=np.clip(x,xs[0],xs[-1]),np.clip(y,ys[0],ys[-1])
    i=np.clip(np.searchsorted(xs,x)-1,0,len(xs)-2);j=np.clip(np.searchsorted(ys,y)-1,0,len(ys)-2)
    tx=(x-xs[i])/(xs[i+1]-xs[i]);ty=(y-ys[j])/(ys[j+1]-ys[j])
    return np.exp((1-tx)*(1-ty)*lz[i,j]+tx*(1-ty)*lz[i+1,j]+(1-tx)*ty*lz[i,j+1]+tx*ty*lz[i+1,j+1])


def evidence_fields(lat,lon,ev,plate_model):
    """Peak heat (kW/m2) for each proposed path and estimate, where the reports give one.
    heat_known is 0 outside the published distances; there the peaks are set to 0 and mean unknown."""
    lc,oc=to_crater_frame(lat,lon,ev['frame'][plate_model]['matrix'])
    dist,bearing=distance_bearing(lc,oc,ev['paths']['crater_modern'])
    b=np.degrees(bearing)%360;h=ev['heat']
    known=(dist>=h['valid_km'][0])&(dist<=h['valid_km'][1])
    out=dict(crater_frame_distance_km=dist,crater_frame_bearing_deg=b,heat_known=known.astype(float))
    for name,p in ev['paths']['proposals'].items():
        off=np.abs((b-p['bearing_deg']+180)%360-180)
        for case in ('low','high'):
            out[f'peak_kW_m2_{name}_{case}']=np.where(known,log_table(h['km'],h['degrees_off_path'],h[case],dist,off),0.)
    o=ev['onset'];out['heat_onset_s']=60*np.interp(dist,o['km'],o['launch_30_deg'])
    return out
