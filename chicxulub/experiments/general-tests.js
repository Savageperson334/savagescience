// Reduced cross-domain experiments. Run: node general-tests.js
// See README.md for source definitions and assumptions.
const cases=[
  {
    "id": "A60_v12",
    "D": 17,
    "v": 12,
    "angle": 60,
    "rho": 2630
  },
  {
    "id": "A45_v12",
    "D": 18,
    "v": 12,
    "angle": 45,
    "rho": 2630
  },
  {
    "id": "A60_v20",
    "D": 13,
    "v": 20,
    "angle": 60,
    "rho": 2630
  },
  {
    "id": "A30_v20",
    "D": 16,
    "v": 20,
    "angle": 30,
    "rho": 2630
  },
  {
    "id": "A45_v20",
    "D": 14,
    "v": 20,
    "angle": 45,
    "rho": 2630
  },
  {
    "id": "A90_v12",
    "D": 16,
    "v": 12,
    "angle": 90,
    "rho": 2630
  },
  {
    "id": "A30_v12",
    "D": 21,
    "v": 12,
    "angle": 30,
    "rho": 2630
  },
  {
    "id": "A90_v20",
    "D": 12,
    "v": 20,
    "angle": 90,
    "rho": 2630
  }
];
function calculate(cases){
 const g=9.81,R=6371000,area=4*Math.PI*R**2,year=365.25*86400,sigma=5.670374419e-8;
 const impact=({id,D,v,angle,rho})=>{let m=Math.PI/6*(D*1000)**3*rho, E=.5*m*(v*1000)**2;return {id,D,v,angle,rho,mass_kg:m,energy_J:E,momentum_kg_m_s:m*v*1000}};
 const collisions=cases.map(impact).sort((a,b)=>a.angle-b.angle||a.v-b.v);
 const range=impact({id:"Range2022",D:14,v:12,angle:90,rho:2650});
 const reference=collisions.find(x=>x.id==="A60_v12");
 const melt=[9360,14500].map(V=>{const m=V*1e9*2600;return {volume_km3:V,mass_kg:m,enthalpy_J:m*1.5e6,fraction_reference_impact:m*1.5e6/reference.energy_J}});
 // Pure mineral stoichiometry: lower bounds conditional on source and 100% release.
 const S=32.065/(40.078+32.065+4*15.999),CO2=(12.011+2*15.999)/(40.078+12.011+3*15.999);
 const minerals=[["S_low",67,S,2960],["S_high",325,S,2960],["CO2",425,CO2,2710]].map(([id,gt,f,rho])=>({id,release_Gt:gt,element_or_species_mass_fraction:f,minimum_source_Gt:gt/f,minimum_source_km3:gt*1e3/f/rho,required_km3_at_25pct_yield:gt*1e3/f/rho/.25}));
 // Conditional source volume for illustration, not mapped lithology or excavation.
 const cylinder=Math.PI*45**2*3,anh=cylinder*.425,cal=cylinder*.575;
 const material={retained_melt:melt,minimum_mineral:mineralCopy(minerals),illustrative_target:{volume_km3:cylinder,anhydrite_km3:anh,calcite_km3:cal,sulfur_inventory_Gt:anh*2960*S/1000,CO2_inventory_Gt:cal*2710*CO2/1000,high_sulfur_required_fraction:minerals[1].minimum_source_km3/anh,CO2_required_fraction:minerals[2].minimum_source_km3/cal}};
 function mineralCopy(x){return x}
 const propagation=[1000,3000,10000,Math.PI*R/1000].map(d=>({distance_km:d,body_wave_reference_min:d/6/60,surface_wave_reference_min:d/3.5/60,air_300_m_s_hours:d*1000/300/3600,air_314_m_s_hours:d*1000/314/3600,ocean_100m_hours:d*1000/Math.sqrt(g*100)/3600,ocean_4000m_hours:d*1000/Math.sqrt(g*4000)/3600,ocean_11000m_hours:d*1000/Math.sqrt(g*11000)/3600}));
 // No-loss energy balance vs radiation-only slab. Fixed heat capacity, no conduction
 // into deeper ground, evaporation, convection, phase change, or incoming anomalies.
 function heat(F,t,C,dt){let T=293,n=Math.ceil(t/dt),h=t/n;const rate=T=>(F-.95*sigma*(T**4-293**4))/C;for(let i=0;i<n;i++){let k1=rate(T),k2=rate(T+h*k1/2),k3=rate(T+h*k2/2),k4=rate(T+h*k3);T+=h*(k1+2*k2+2*k3+k4)/6;}return T-293;}
 const thermal=[{id:"short",F:5000,t:180},{id:"long",F:10000,t:1200}].map(({id,F,t})=>{
 const dose=F*t;return {id,F_W_m2:F,duration_s:t,dose_J_m2:dose,global_uniform_hypothetical_J:dose*area,global_fraction_reference:dose*area/reference.energy_J,column_air_energy_equivalent_K:dose/(101325/g*1005),slabs:[{id:"soil_1cm",C:16000},{id:"soil_10cm",C:160000},{id:"water_1m",C:4180000}].map(({id,C})=>({id,C_J_m2_K:C,no_loss_K:dose/C,radiation_only_K:heat(F,t,C,1),step_difference_K:Math.abs(heat(F,t,C,1)-heat(F,t,C,.5))}))}});
 // Stokes-Cunningham still-air settling, idealized isothermal exponential atmosphere.
 // constant viscosity and spherical non-growing grains; no circulation/removal.
 const mu=1.8e-5,rhop=2600,H=8000,lambda0=66e-9;
 function fall(d_um,top,bottom,n,slip){let d=d_um*1e-6,dz=(top-bottom)/n,sum=0;for(let i=0;i<n;i++){let z=bottom+(i+.5)*dz,Kn=2*lambda0*Math.exp(z/H)/d,Cc=slip?1+Kn*(1.257+.4*Math.exp(-1.1/Kn)):1;let v=(rhop-1.225*Math.exp(-z/H))*g*d*d*Cc/(18*mu);sum+=dz/v;}return sum/year;}
 const dust=[.2,.4,.8,1,2.9,4,8,10].map(d=>({diameter_um:d,continuum_30km_to_ground_yr:fall(d,30000,0,1000,false),slip_30km_to_ground_yr:fall(d,30000,0,1000,true),slip_30km_to_10km_yr:fall(d,30000,10000,1000,true),slip_50km_to_ground_yr:fall(d,50000,0,1000,true),refinement_difference_yr:Math.abs(fall(d,30000,0,1000,true)-fall(d,30000,0,2000,true))}));
 let lo=.01,hi=8;for(let i=0;i<70;i++){let mid=(lo+hi)/2;if(fall(mid,30000,0,1000,true)>15)lo=mid;else hi=mid;}
 const checks={sphere_energy_ratio:impact({id:"test",D:2,v:1,angle:90,rho:1}).energy_J/impact({id:"test",D:1,v:1,angle:90,rho:1}).energy_J===8,heat_energy_bound:thermal.every(x=>x.slabs.every(s=>s.radiation_only_K<=s.no_loss_K+1e-7&&s.radiation_only_K>=0&&s.step_difference_K<1e-5)),settling_monotonic:dust.every((x,i)=>i===0||x.slip_30km_to_ground_yr<dust[i-1].slip_30km_to_ground_yr),settling_refinement:dust.every(x=>x.refinement_difference_yr<.001),slip_faster:dust.every(x=>x.slip_30km_to_ground_yr<x.continuum_30km_to_ground_yr),arrival_monotonic:propagation.every((x,i)=>i===0||x.air_300_m_s_hours>propagation[i-1].air_300_m_s_hours)};
 if(Object.values(checks).some(x=>!x))throw Error(JSON.stringify(checks));
 return {collisions,range:{...range,reported_initial_efficiency:.0019,implied_initial_wave_energy_J:range.energy_J*.0019,published_half_crater_4h_energies_J:[3.90e19,3.84e19],note:"4h post-handoff energies are separate half-crater runs; no direct decay fraction calculated"},reference_id:reference.id,material,propagation,thermal,dust,still_air_15yr_diameter_um:(lo+hi)/2,checks};
}
console.log(JSON.stringify(calculate(cases),null,2));
