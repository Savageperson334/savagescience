"""Regional geometry, tsunami travel and transient wet-wood thermal sensitivity.

Run: python regional.py (numpy only). JSON on stdout, no changes to files.
This is an explicitly conditional screen, not a local reconstruction.
"""
import json
import math
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
R = 6371.0  # km
G = 9.81
SIGMA = 5.670374419e-8
AMBIENT = 20.0
CRATER = (21.3, -89.5)  # GEX07
TANIS = (45.9, -104)
PALEO_CRATER = (25.2, -71.6)  # rounded GEX07 66 Ma result
PALEO_TANIS = (51.9, -79)
ROSARIO = (30.06, -115.73)  # modern town, NOT exact fossil site
# Selected illustrative properties, not measured on fossil wood:
RHO_DRY, CP_DRY, K_WOOD = 500., 1500., .12
CP_WATER, LATENT_WATER, BOIL = 4180., 2.257e6, 100.
ABSORPTIVITY, EMISSIVITY, CONVECTION = .9, .9, 10.
CURVE = np.loadtxt(HERE/'proximal-curve.csv', delimiter=',', skiprows=1)


def vec(ll):
    a,b = np.radians(ll)
    return np.array([np.cos(a)*np.cos(b), np.cos(a)*np.sin(b), np.sin(a)])


def ll(v):
    return tuple(np.degrees([np.arcsin(np.clip(v[2], -1, 1)), np.arctan2(v[1],v[0])]))


def basis(a,b):
    x=vec(a); y=vec(b)-np.dot(vec(b), x)*x; y/=np.linalg.norm(y)
    return np.column_stack((x,y,np.cross(x,y)))


ROT=basis(PALEO_CRATER,PALEO_TANIS)@basis(CRATER,TANIS).T


def destination(origin, bearing, distance):
    lat,lon=np.radians(origin); b=np.radians(bearing); d=distance/R
    a=np.arcsin(np.sin(lat)*np.cos(d)+np.cos(lat)*np.sin(d)*np.cos(b))
    o=lon+np.arctan2(np.sin(b)*np.sin(d)*np.cos(lat),np.cos(d)-np.sin(lat)*np.sin(a))
    return tuple(np.degrees([a,o]))


def distance(a,b):
    return R*np.arccos(np.clip(vec(a)@vec(b),-1,1))


def bearing(a,b):
    p,l,q,m=np.radians([*a,*b])
    return np.degrees(np.arctan2(np.sin(m-l)*np.cos(q),np.cos(p)*np.sin(q)-np.sin(p)*np.cos(q)*np.cos(m-l)))%360


def off(a,b):
    return abs((a-b+180)%360-180)


def fmt(x):
    return [round(float(v),2) for v in x]


def paleo(ll0):
    return ll(ROT@vec(ll0))


def geometry():
    assert np.max(np.abs(ROT.T@ROT-np.eye(3))) < 1e-12
    assert np.linalg.det(ROT)>0.999999
    assert distance(paleo(CRATER),PALEO_CRATER)<.001
    tanis_residual=distance(paleo(TANIS),PALEO_TANIS)
    assert tanis_residual<20
    rows=[]
    for shift in [0,300,500]:
        town=destination(ROSARIO,135,shift)  # illustrative undo southeastward, not plate model
        az=bearing(CRATER,town)
        relative={}
        for name,travel in [('SW',225),('NW',315),('NE',45)]:
            offsets=[off(az,travel+x) for x in np.linspace(-22.5,22.5,91)]
            # Rotate local travel tangent along with crater so angular offset should be invariant.
            old_travel=destination(CRATER,travel,100)
            new_travel=bearing(PALEO_CRATER,paleo(old_travel))
            assert abs(off(az,travel)-off(bearing(PALEO_CRATER,paleo(town)),new_travel))<1e-8
            relative[name]={'centre_deg':round(off(az,travel),1),
                            'over_45deg_sector_min_max':fmt([min(offsets),max(offsets)])}
        rows.append({'illustrative_SE_restore_km':shift,'relative_frame_lat_lon':fmt(town),
                     'approx_GEX07_paleo_lat_lon':fmt(paleo(town)),
                     'distance_km':round(distance(CRATER,town)),
                     'bearing_modern_frame_deg':round(az,1),
                     'bearing_paleo_frame_deg':round(bearing(PALEO_CRATER,paleo(town)),1),
                     'off_downrange':relative})
    return {'rounded_Tanis_anchor_misfit_km':round(tanis_residual,2),'cases':rows}


def tsunami():
    # source paper: 25 km to contemporaneous coast, slope about 3.5-7 deg,
    # water depth 1500-3000 m. These are estimates of the deposit setting;
    # slide source location is not observed. Linear shoaling profile h=s*x.
    p=[2500/8/60,2500/6/60]
    scenarios=[]
    for length in [5,12.5,25,50]:
        for depth_at_25 in [1500,3000]:
            slope=depth_at_25/25000
            h=length*1000*slope
            travel=2*length*1000/math.sqrt(G*h)/60
            # Independent numerical integration: substitution x=L*u^2 removes x=0 singularity.
            u=(np.arange(1000)+.5)/1000
            exact_check=float(np.mean(2*length*1000*u/np.sqrt(G*slope*length*1000*u*u))/60)
            assert abs(travel-exact_check)<1e-10
            for delay in [0,2,5]:
                arrive=[x+delay+travel for x in p]
                scenarios.append({'offshore_source_distance_assumed_km':length,
                                  'depth_at_25km_assumed_m':depth_at_25,
                                  'source_depth_m':round(h),
                                  'trigger_delay_min':delay,
                                  'wave_travel_min':round(travel,3),
                                  'coast_arrival_min':fmt(arrive),
                                  'signed_window_after_10min_atmospheric_entry_s':fmt([(v-10)*60 for v in arrive])})
    return {'linear_slope_scenarios':scenarios,'direct_2500km_4km_uniform_water_hours':round(2500e3/math.sqrt(G*4000)/3600,2),
            'note':'Linear shallow-water phase speed, no tsunami amplitude, source efficiency, runup, breaking or offshore backwash; 10 min atmospheric arrival is not known surface-pulse start.'}


def flux(t, scale=1., extra=0., extra_start=60., extra_duration=120.):
    """Incident kW/m² history; extra is a hypothetical flame-equivalent flux,
    not solved fire spread or an inferred local heat flux."""
    return scale*float(np.interp(t,CURVE[:,0],CURVE[:,1],left=0.,right=0.)) + (
        extra if extra_start <= t < extra_start+extra_duration else 0.)


def solve(moisture, cutoff, scale=1., extra=0., extra_duration=120., dx=.0005, dt=.1,
          k=K_WOOD, eps=EMISSIVITY, h=CONVECTION, absorption=ABSORPTIVITY):
    # Nodal finite volumes with half cells at surface/back. 6 cm depth,
    # insulated back; output peak depth, not claimed char thickness.
    n=round(.06/dx)+1
    volumes=np.full(n,dx); volumes[[0,-1]]*=.5
    x=np.arange(n)*dx
    T=np.full(n,AMBIENT)
    water=np.full(n,RHO_DRY*moisture)  # kg liquid per m³ initial solid volume
    dry_C=RHO_DRY*CP_DRY
    Tpeak=T.copy()
    evap_energy=0.; incident=0.; loss=0.; max_closure=0.
    t=0.
    min_step=min(dt,.4*dx*dx*dry_C/k)
    while t<cutoff-1e-9:
        step=min(min_step,cutoff-t)
        q=flux(t+step/2,scale,extra,60.,extra_duration)*1000*absorption
        surface_loss=eps*SIGMA*((T[0]+273.15)**4-(AMBIENT+273.15)**4)+h*(T[0]-AMBIENT)
        interface=k*(T[:-1]-T[1:])/dx
        f=np.empty(n)
        f[0]=q-surface_loss-interface[0]
        f[1:-1]=interface[:-1]-interface[1:]
        f[-1]=interface[-1]
        dE=f*step/volumes
        C=dry_C+CP_WATER*water
        trial=T+dE/C
        boiling=(water>0)&(trial>BOIL)&(dE>0)
        newT=trial.copy()
        if np.any(boiling):
            ids=np.flatnonzero(boiling)
            available=dE[ids]-C[ids]*(BOIL-T[ids])
            boiled=np.minimum(water[ids],np.maximum(0.,available/LATENT_WATER))
            water[ids]-=boiled
            evap_energy+=float(np.sum(boiled*volumes[ids])*(LATENT_WATER+CP_WATER*(BOIL-AMBIENT)))
            rest=np.maximum(0.,available-boiled*LATENT_WATER)
            newT[ids]=BOIL+rest/(dry_C+CP_WATER*water[ids])
        T=newT
        Tpeak=np.maximum(Tpeak,T)
        incident+=q*step
        loss+=surface_loss*step
        t+=step
        if t>=cutoff-1e-8:
            stored=float(np.sum((dry_C+CP_WATER*water)*(T-AMBIENT)*volumes))
            max_closure=abs(incident-loss-stored-evap_energy)/max(incident,1.)
    assert np.all(water>=-1e-12)
    assert np.all(T[water>1e-9]<=BOIL+1e-6) if moisture else True
    assert max_closure<1e-9, max_closure
    depth={}
    for threshold in [100,200,300,395,716]:
        ids=np.flatnonzero(Tpeak>=threshold)
        depth[str(threshold)]=round(float(x[ids[-1]]*1000),2) if len(ids) else None
    return {'moisture_dry_basis':moisture,'quench_s_after_assumed_surface_pulse_start':cutoff,
            'scale':scale,'additional_flux_kW_m2':extra,'additional_duration_s':extra_duration if extra else 0,
            'peak_surface_C':round(float(Tpeak[0]),2),'peak_at_depth_C':{
                str(mm):round(float(np.interp(mm/1000,x,Tpeak)),2) for mm in [1,2,5,10,20]},
            'deepest_node_at_threshold_mm':depth,'absorbed_MJ_m2':round(incident/1e6,4),
            'evaporation_and_water_sensible_MJ_m2':round(evap_energy/1e6,4),
            'relative_energy_closure':max_closure}


def main():
    geom=geometry(); waves=tsunami()
    cases={}
    # Reference pulse, short quench, and secondary imposed heat sensitivities.
    for m in [0.,.30,1.0]:
        for cutoff in [30.,90.,240.]:
            cases[f'm{m:g}_q{cutoff:g}']=solve(m,cutoff)
        for extra in [40.,80.]:
            cases[f'm{m:g}_extra{extra:g}']=solve(m,240.,extra=extra)
    # Less favorable unknown azimuth: scale sensitivity only, not a directional model.
    for scale in [.25,.5]:
        cases[f'm0.3_scale{scale:g}']=solve(.3,240.,scale=scale)
    # Coupling: a few chosen geometry cases, endpoints of P-speed range and
    # two explicitly hypothetical times for onset of the surface pulse.
    # Only the available pre-coast-arrival heating window is coupled.
    coupled=[]
    for length,depth,delay in [(5,3000,0),(25,3000,0),(25,1500,0),(25,1500,2)]:
        # Recompute from unrounded inputs, not the reporting table.
        travel=2*length*1000/math.sqrt(G*depth*length/25)/60
        for surface_onset in [10.,12.]:
            for p_speed in [8.,6.]:
                arrival=2500/p_speed/60+delay+travel
                window=max(0.,(arrival-surface_onset)*60)
                output=solve(.3,window)
                coupled.append({'source_distance_km':length,'depth_at_25km_m':depth,
                    'slide_delay_min':delay,'P_speed_km_s':p_speed,
                    'assumed_surface_pulse_onset_min':surface_onset,
                    'coast_arrival_min':round(arrival,3),
                    'available_window_s':round(window,2),
                    'peak_surface_C':output['peak_surface_C'],
                    'deepest_node_at_300_C_mm':output['deepest_node_at_threshold_mm']['300'],
                    'absorbed_MJ_m2':output['absorbed_MJ_m2']})
    # Numerical refinement and no forcing check.
    base=cases['m0.3_q240']
    fine=solve(.3,240.,dx=.00025,dt=.025)
    dry_base=cases['m0_q240']
    dry_fine=solve(0.,240.,dx=.00025,dt=.025)
    zero=solve(.3,30.,scale=0.)
    assert zero['peak_surface_C']==AMBIENT and zero['absorbed_MJ_m2']==0
    assert max(abs(base['peak_surface_C']-fine['peak_surface_C']),
               abs(dry_base['peak_surface_C']-dry_fine['peak_surface_C']))<15
    assert all(x['peak_surface_C']==AMBIENT for x in coupled if x['available_window_s']==0)
    assert cases['m0_q240']['peak_surface_C']>=cases['m0.3_q240']['peak_surface_C']>=cases['m1_q240']['peak_surface_C']
    print(json.dumps({'status':'conditional sensitivity, not reconstructed conditions',
        'geometry':geom,'tsunami':waves,'thermal_model':{
            'parameters':{'rho_dry_kg_m3':RHO_DRY,'cp_dry_J_kg_K':CP_DRY,'k_W_m_K':K_WOOD,
                'absorptivity':ABSORPTIVITY,'emissivity':EMISSIVITY,'h_W_m2_K':CONVECTION,'ambient_C':AMBIENT,
                'moisture_latent_J_kg':LATENT_WATER,'cell_spacing_mm':.5,'step_max_s':.1},
            'proximal_reference_peak_kW_m2':float(max(CURVE[:,1])),
            'proximal_reference_dose_MJ_m2':round(float(np.trapezoid(CURVE[:,1],CURVE[:,0]))/1000,4),
            'cases':cases,'coupled_pre_inundation_cases':coupled,'checks':{
                'wet_surface_grid_refinement_difference_C':abs(base['peak_surface_C']-fine['peak_surface_C']),
                'dry_surface_grid_refinement_difference_C':abs(dry_base['peak_surface_C']-dry_fine['peak_surface_C']),
                'maximum_relative_energy_residual':max(x['relative_energy_closure'] for x in cases.values()),
                'zero_forcing':'pass','rotation_invariance':'pass','linear_slope_quadrature':'pass'}}},indent=2))


if __name__=='__main__':
    main()
