// Ocean–atmosphere equilibrium screening. Run: node carbonate-box.js
function run(){
 const T=298.15,S=35,rho=1025,area=3.55e14,airMass=5.135e18,airMolar=.02897,atmMol=airMass/airMolar,MS=.032065,MCO2=.0440095,GT=1e12;
 const pK1=3633.86/T-61.2172+9.67770*Math.log(T)-.011555*S+.0001152*S*S;
 const pK2=471.78/T+25.9290-3.16967*Math.log(T)-.01781*S+.0001122*S*S;
 const K1=10**(-pK1),K2=10**(-pK2),Kb=2.5e-9,Kw=6e-14,B=415.7e-6;
 const K0=Math.exp(-58.0931+90.5069*(100/T)+22.294*Math.log(T/100)+S*(.027766-.025888*T/100+.0050578*(T/100)**2));
 function species(pH){let h=10**(-pH),den=h*h+K1*h+K1*K2;return {a0:h*h/den,a1:K1*h/den,a2:K1*K2/den,other:B*Kb/(Kb+h)+Kw/h-h};}
 function alk(pH,dic){let q=species(pH);return dic*(q.a1+2*q.a2)+q.other}
 function root(fn){let a=5,b=10,fa=fn(a),fb=fn(b);if(fa*fb>0)throw Error("no bracket");for(let i=0;i<80;i++){let mid=(a+b)/2,f=fn(mid);if(f*fa>0){a=mid;fa=f}else b=mid}return (a+b)/2}
 const A0=2300e-6,p0=900e-6;
 const ph0=root(pH=>alk(pH,K0*p0/species(pH).a0)-A0),dic0=K0*p0/species(ph0).a0;
 function box(depth,sulfur,frac,co2,ta0=A0){
   const M=area*depth*rho,initPH=root(pH=>alk(pH,K0*p0/species(pH).a0)-ta0),initDIC=K0*p0/species(initPH).a0;
   const total=atmMol*p0+M*initDIC+co2*GT/MCO2,acid=2*sulfur*GT/MS*frac,TA=ta0-acid/M;
   function at(pH){let q=species(pH),dic=total/(M+atmMol*q.a0/K0),p=dic*q.a0/K0;return {dic,p,ta:alk(pH,dic),co3:dic*q.a2}}
   let ph=root(pH=>at(pH).ta-TA),end=at(ph),goal=at(initPH-.25),required=ta0-goal.ta,requiredGT=required*M*MS/(2*GT);
   return {depth_m:depth,S_Gt:sulfur,net_acid_fraction:frac,CO2_Gt:co2,initial_TA_umol_kg:ta0*1e6,initial_pH:initPH,initial_DIC_umol_kg:initDIC*1e6,delta_TA_umol_kg:-acid/M*1e6,final_pH:ph,delta_pH:ph-initPH,final_pCO2_ppm:end.p*1e6,delta_DIC_umol_kg:(end.dic-initDIC)*1e6,carbonate_remaining_fraction:end.co3/(initDIC*species(initPH).a2),required_effective_S_Gt_for_minus_025:requiredGT,required_fraction_for_minus_025:sulfur?requiredGT/sulfur:null,carbon_closure_relative:Math.abs(M*end.dic+atmMol*end.p-total)/total,alkalinity_residual_mol_kg:Math.abs(end.ta-TA)}
 }
 let scenarios=[];for(let d of [50,100,250,750])for(let s of [0,67,325])for(let f of s?[0.25,.5,1]:[0])for(let c of [0,425])scenarios.push(box(d,s,f,c));
 let sensitivity=[];for(let a of [1800,2300,2800])for(let d of [50,100,750])for(let s of [67,325])sensitivity.push(box(d,s,1,425,a*1e-6));
 let control=box(100,0,0,0),checks={zero_perturbation:Math.abs(control.delta_pH)<1e-10&&Math.abs(control.final_pCO2_ppm-900)<1e-7,carbon_closure:Math.max(...scenarios.map(x=>x.carbon_closure_relative))<1e-12,alkalinity_closure:Math.max(...scenarios.map(x=>x.alkalinity_residual_mol_kg))<1e-12,acid_lowers_pH:scenarios.filter(x=>x.S_Gt>0).every(x=>x.delta_pH<0),carbon_lowers_pH:scenarios.filter(x=>x.CO2_Gt===425).every(x=>x.delta_pH<scenarios.find(y=>y.depth_m===x.depth_m&&y.S_Gt===x.S_Gt&&y.net_acid_fraction===x.net_acid_fraction&&y.CO2_Gt===0).delta_pH)};
 if(Object.values(checks).some(x=>!x))throw Error(JSON.stringify(checks));
 return {assumptions:{T_K:T,salinity:S,water_density:rho,ocean_area_m2:area,air_mass_kg:airMass,initial_TA_umol_kg:A0*1e6,initial_pCO2_ppm:p0*1e6,initial_pH:ph0,initial_DIC_umol_kg:dic0*1e6,K0,K1,K2,Kb,Kw,total_borate_mol_kg:B},atmosphere_only:{direct_CO2_425Gt_ppm:425*GT/MCO2/atmMol*1e6,CO2_Gt_for_700ppm:700e-6*atmMol*MCO2/GT},scenarios,sensitivity,checks}
}
console.log(JSON.stringify(run(),null,2));
