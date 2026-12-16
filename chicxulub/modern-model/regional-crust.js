// Run: node regional-crust.js
// Reduced sensitivity only; no actual seismic grids ingested.
function calculate(){
 const G=6.67430e-11, zknots=[3,8,15,34.5], vknots=[5.8,6,6.3,6.65];
 function vp(z){if(z<3||z>34.5)throw Error("outside modeled crystalline crust"); for(let i=1;i<zknots.length;i++)if(z<=zknots[i])return vknots[i-1]+(vknots[i]-vknots[i-1])*(z-zknots[i-1])/(zknots[i]-zknots[i-1]);}
 const laws={local:v=>3326-3478/v,brocher:v=>1000*(1.6612*v-.4721*v**2+.0671*v**3-.0043*v**4+.000106*v**5)};
 // Isolated uplifted crust cylinder, not complete crater. Constant 10.5 km
 // source-depth shift within the cylinder; unchanged surroundings. No
 // mass compensation, so only a component sensitivity, not a deformation solver.
 const top=4.5,bottom=15,rad=18.75,shift=10.5;
 function integrate(law,nz,nr,nt,R){let g=0,mass=0;const dz=(bottom-top)/nz,dr=rad/nr,dt=2*Math.PI/nt;
 for(let i=0;i<nz;i++){let z=top+(i+.5)*dz,contrast=law(vp(z+shift))-law(vp(z));let zm=(z+.1)*1000;mass+=contrast*Math.PI*rad**2*dz*1e9;
 if(R===0){g+=2*Math.PI*G*contrast*dz*1000*(1-zm/Math.hypot(rad*1000,zm))*1e5;continue}
 for(let j=0;j<nr;j++){let r=(j+.5)*dr;for(let k=0;k<nt;k++){let theta=(k+.5)*dt,dist2=((r-R)**2+2*r*R*(1-Math.cos(theta)))*1e6+zm*zm;g+=G*contrast*zm/(dist2**1.5)*r*dr*dt*dz*1e9*1e5;}}
 }return {g,mass};}
 let profiles=[3,4.5,8,10,15,20,25,30,34.5].map(z=>({depth_km:z,vp_km_s:vp(z),local_density_kg_m3:laws.local(vp(z)),brocher_density_kg_m3:laws.brocher(vp(z))}));
 let cases={};for(let [key,law] of Object.entries(laws)){let a=integrate(law,84,100,180,0),b=integrate(law,84,100,180,35),c=integrate(law,42,50,90,0),d=integrate(law,42,50,90,35);cases[key]={contrast_at_top_kg_m3:law(vp(15))-law(vp(4.5)),center_mgal:a.g,at_35km_mgal:b.g,central_relative_high_mgal:a.g-b.g,net_component_mass_kg:a.mass,coarse_fine_max_mgal:Math.max(Math.abs(a.g-c.g),Math.abs(b.g-d.g))};if(cases[key].coarse_fine_max_mgal>.02)throw Error("convergence");}
 return {profile:profiles,cases,assumptions:{zknots,vknots,top,bottom,rad,shift,station_height_km:.1,reference:"local modern undisturbed crystalline crust scenario; not measured density or exact preimpact profile",geometry:"uniform shift inside cylinder, no mass compensation; component only"}};
}
console.log(JSON.stringify(calculate(),null,2));
