'use strict';
const $=id=>document.getElementById(id);
const repo='https://github.com/Savageperson334/savagescience/blob/main/secondary/atomic-research/';
const state={s:'He',mode:'light',wave:587.7,q:0,r:30,field:0.0005,partner:'Xe',isotope:0};
const partners=Object.keys(ATOMS).filter(s=>PAIRS[s+'-'+s]!==undefined);
const auEV=27.211386246, modes=['light','charge','field','pair'];
const href=(url,txt)=>'<a href="'+url+'" target="_blank" rel="noopener">'+txt+'</a>';
const fmt=(v,n=3)=>Number(v).toLocaleString('en-US',{maximumFractionDigits:n});
const clamp=(v,l,h)=>Math.min(h,Math.max(l,v));
const chargeText=q=>q===0?'Neutral':q===-1?'−1':'+'+q;
const option=(k,v,selected)=>'<option value="'+k+'"'+(selected?' selected':'')+'>'+v+'</option>';
const view=()=>ATOMS[state.s];
function setSpecies(s,scroll=false){
  state.s=s;state.q=0;state.isotope=0;$('picker').value=s;
  const lines=ATOMS[s].lines||[];
  if(lines.length){const peak=lines.reduce((a,b)=>a[1]>b[1]?a:b);state.wave=Math.round(peak[0]*1.00028*10)/10;}
  render();if(scroll)document.querySelector('nav').scrollIntoView({block:'start'});
}
function chartText(ctx,t,x,y,color='#bbcccf',align='left',size=12){
  ctx.fillStyle=color;ctx.textAlign=align;ctx.font=size+'px ui-monospace,monospace';ctx.fillText(t,x,y);
}
function stroke(ctx,x1,y1,x2,y2,color,width=1){ctx.strokeStyle=color;ctx.lineWidth=width;ctx.beginPath();ctx.moveTo(x1,y1);ctx.lineTo(x2,y2);ctx.stroke();}
function spectralColor(w){const stops=[[380,[143,104,255]],[445,[76,110,255]],[480,[60,198,255]],[510,[71,241,161]],[555,[192,238,76]],[583,[255,225,67]],[612,[255,145,57]],[661,[255,76,81]],[750,[190,64,84]]];
  const i=stops.findIndex(t=>t[0]>=w);if(i<=0)return i===0?'rgb(143,104,255)':'rgb(190,64,84)';
  const [lo,a]=stops[i-1],[hi,b]=stops[i];return 'rgb('+a.map((v,j)=>Math.round(v+(b[j]-v)*(w-lo)/(hi-lo))).join(',')+')';
}
function readouts(values){$('readings').innerHTML=values.map(([k,v])=>'<div><small>'+k+'</small><b>'+v+'</b></div>').join('');}
function slider(label,min,max,step,value,display){return '<div class="control"><label for="tune">'+label+'</label><input id="tune" type="range" min="'+min+'" max="'+max+'" step="'+step+'" value="'+value+'"><output for="tune" id="out">'+display+'</output></div>';}
function setScreen(title,kind,fixed,method){
  $('title').textContent=title;$('kind').textContent=kind;$('fixed').textContent=fixed;$('method').innerHTML=method;
}
function source(text,url){return '<p>'+href(url,text)+'</p>';}
function measureRef(){return source('NIST Atomic Spectra Database','https://physics.nist.gov/PhysRefData/ASD/ionEnergy.html');}
function modeChange(mode){state.mode=mode;render();}
function supportedPrompt(list,content){
  $('controls').innerHTML='<div class="control">'+list.map(s=>'<button class="smallbtn" data-s="'+s+'">Use '+s+'</button>').join('')+'</div>';
  $('controls').querySelectorAll('button').forEach(b=>b.onclick=()=>setSpecies(b.dataset.s));
  readouts([['Element',view().name],['Protons',view().z],['Period',view().p]]);$('insight').textContent=content;draw();
}
function chargeLevels(a){
  const levels=Object.entries(a.i).map(([q,text])=>({q:Number(q),text,num:Number(text.replace(/[^0-9.eE+-]/g,''))}));
  if(typeof a.ea==='number')levels.unshift({q:-1,text:String(a.ea),num:a.ea});
  return levels.sort((v,w)=>v.q-w.q);
}
function render(){
  const a=view();$('bridge').innerHTML='';
  for(const [id,t] of Object.entries({z:a.z,name:a.name,symbol:state.s,block:a.b+' block'}))$(id).textContent=t;
  document.querySelectorAll('#modes button').forEach(b=>b.setAttribute('aria-pressed',b.dataset.mode===state.mode));
  document.querySelectorAll('.el').forEach(b=>b.setAttribute('aria-pressed',b.dataset.s===state.s));
  if(state.mode==='light'){
    setScreen('Spectral fingerprint','Visible light',a.name+' · neutral atom · '+a.z+' electrons','<div class="eq">ν = c / λ　 ·　 E = hν</div><p>Markers show tabulated neutral-atom emission lines. Their relative intensities come from the source and depend on how the atoms were excited. Air wavelengths are converted to approximate vacuum wavelengths using n ≈ 1.00028. Line positions are rounded in the controls.</p>'+source('NIST Handbook of Basic Atomic Spectroscopic Data',a.spectralURL||'https://physics.nist.gov/PhysRefData/Handbook/index.html'));
    const lines=a.lines||[];
    $('controls').innerHTML=slider('Wavelength',380,751,0.1,state.wave,'')+(lines.length?'<div class="control"><label for="lines">Jump to line</label><select id="lines">'+option('','Choose wavelength',true)+lines.map((l,i)=>option(i,fmt(l[0]*1.00028,2)+' nm',false)).join('')+'</select></div>':'');
    if(lines.length)$('lines').onchange=e=>{if(e.target.value==='')return;state.wave=Math.round(lines[e.target.value][0]*1.00028*10)/10;$('tune').value=state.wave;refresh();};
    $('tune').oninput=e=>{state.wave=+e.target.value;if($('lines'))$('lines').value='';refresh();};
  }else if(state.mode==='nucleus'){
    const list=ISOTOPES[a.z]||[];
    setScreen('Isotope binding','Nuclear mass balance',a.name+' · '+a.z+' protons · '+a.z+' electrons in the neutral atom','<div class="eq">N = A − Z　 ·　 B ≈ [Zm(H) + Nmₙ − m(atom)]c²</div><p>Atomic masses retain their NIST uncertainty notation; # marks an estimated value. The mass balance uses neutral hydrogen and isotope masses and omits the electronic binding correction. Binding per nucleon describes net nuclear binding; radioactive stability also depends on available decay channels.</p>'+source('NIST isotopic masses','https://physics.nist.gov/PhysRefData/Compositions/index.html'));
    if(!list.length){supportedPrompt(['H','C','Xe'],'This isotope list does not include a mass for this element.');return;}
    state.isotope=Math.min(state.isotope,list.length-1);
    $('controls').innerHTML='<div class="control"><label for="isotope">Mass number</label><select id="isotope">'+list.map(([n],i)=>option(i,state.s+'–'+n,i===state.isotope)).join('')+'</select></div>';
    $('isotope').onchange=e=>{state.isotope=+e.target.value;refresh();};
  }else if(state.mode==='charge'){
    setScreen('Electron removal','Gas-phase ground state',a.name+' nucleus · '+a.z+' protons','<div class="eq">Nₑ = Z − q　 ·　 I(q) = E(q+1) − E(q)</div><p>The selected charge is the starting ion. Each entry gives the energy to remove its next electron. The −1 entry, when available, is the electron affinity of the neutral atom. Brackets and parentheses preserve NIST qualifiers.</p>'+measureRef()+source('Electron-affinity reference',repo+'references/main-group-electron-attachment.md'));
    const levels=chargeLevels(a);
    if(!levels.length){supportedPrompt(['H','C','Xe'],'No removal energy is included for this element in the atlas dataset.');return;}
    if(!levels.some(l=>l.q===state.q))state.q=levels[0].q;
    $('controls').innerHTML='<div class="control"><label for="charge">Starting charge</label><select id="charge">'+levels.map(l=>option(l.q,chargeText(l.q),l.q===state.q)).join('')+'</select></div>';
    $('charge').onchange=e=>{state.q=+e.target.value;refresh();};
  }else if(state.mode==='field'){
    setScreen('Electric response','Weak-field model',a.name+' · neutral ground state · scalar polarizability','<div class="eq">p = αF　 ·　 ΔE = −½αF²</div><p>Atomic units. This uses the static scalar (orientation-averaged) polarizability and the leading weak-field energy shift. Multiplying the energy in hartree by 27.211386 gives eV. One atomic unit of dipole moment equals about 2.542 debye.</p>'+source('Recommended polarizabilities', 'https://doi.org/10.1080/00268976.2018.1535143'));
    if(!a.alpha){supportedPrompt(['He','Na','Xe'],'A static polarizability is needed to calculate this response. Choose a reference element above.');return;}
    $('controls').innerHTML=slider('Field strength',0,0.001,0.00001,state.field,'');$('tune').oninput=e=>{state.field=+e.target.value;refresh();};
  }else{
    setScreen('Pair attraction','Long-range model',a.name+' and the selected partner · neutral ground states','<div class="eq">U(R) ≈ −C₆ / R⁶</div><p>R is measured in Bohr radii, C₆ in atomic units. The graph uses the leading nonretarded dipole dispersion term. Short-range repulsion and chemical bonding lie outside this model.</p>'+source('Pair coefficients and combination rule',repo+'references/integrating-property-families.md')+source('Electron-count bound for identical pairs',repo+'references/fundamental-forces-and-response.md'));
    if(!partners.includes(state.s)){supportedPrompt(['He','Li','Xe'],'This view has pair coefficients for 15 atoms. Select one of them to vary the separation.');return;}
    $('controls').innerHTML='<div class="control"><label for="partner">Partner atom</label><select id="partner">'+partners.map(s=>option(s,ATOMS[s].name+' ('+s+')',s===state.partner)).join('')+'</select></div>'+slider('Separation',20,60,0.2,state.r,'');
    $('partner').onchange=e=>{state.partner=e.target.value;refresh();};$('tune').oninput=e=>{state.r=+e.target.value;refresh();};
  }
  refresh();
}
function c6(){return PAIRS[state.s+'-'+state.partner]??PAIRS[state.partner+'-'+state.s];}
function refresh(){
  const a=view();let note='';
  if(state.mode==='light'){
    const w=state.wave, lines=a.lines||[];$('out').textContent=fmt(w,1)+' nm';
    const nearest=lines.length?lines.reduce((v,l)=>Math.abs(l[0]*1.00028-w)<Math.abs(v[0]*1.00028-w)?l:v):null;
    readouts([['Frequency',fmt(299792.458/w,1)+' THz'],['Photon energy',fmt(1239.841984/w,3)+' eV'],['Nearest line',nearest?fmt(nearest[0]*1.00028,2)+' nm':'Unavailable']]);
    note=nearest?'The colored lines mark emitted wavelengths. The white cursor shows the photon you selected.':'No visible-line list is included for this element. The cursor still converts wavelength into frequency and photon energy.';
  }else if(state.mode==='nucleus'){
    const [massNumber,massText]=ISOTOPES[a.z][state.isotope], neutrons=massNumber-a.z;
    const binding=(a.z*1.00782503223+neutrons*1.008664916-parseFloat(massText))*931.49410242/massNumber;
    readouts([['Neutrons',neutrons],['Atomic mass',fmt(parseFloat(massText),6)+' u'],['Binding / nucleon','≈ '+fmt(Math.max(0,binding),3)+' MeV']]);
    note='The isotope '+state.s+'–'+massNumber+' has '+a.z+' protons and '+neutrons+' neutrons. Its tabulated relative atomic mass is '+massText+'.';
    if(state.s==='C'){const ratio=Math.sqrt(12/parseFloat(massText));note+=' At fixed diamond lattice stiffness, its harmonic vibration is predicted at '+fmt(1332*ratio,1)+' cm⁻¹ relative to 1332 cm⁻¹ for carbon-12.';}
  }else if(state.mode==='charge'){
    const l=chargeLevels(a).find(l=>l.q===state.q);readouts([['Electrons before',a.z-state.q],['Removal energy',l.text+' eV'],['Electrons after',a.z-state.q-1]]);
    note='Removing one electron leaves the nuclear charge unchanged.'+(a.ea==='unbound'?' The reference classifies the ground-state anion as unbound.':'');
  }else if(state.mode==='field'){
    $('out').textContent=fmt(state.field,5)+' a.u.';readouts([['Polarizability',fmt(a.alpha,3)+' a.u.'],['Induced dipole',fmt(a.alpha*state.field*2.541746,5)+' D'],['Energy shift',fmt(-0.5*a.alpha*state.field**2*auEV*1e6,2)+' µeV']]);
    note='Double the field and the induced dipole doubles. The magnitude of the binding-energy shift quadruples.';
  }else{
    $('out').textContent=fmt(state.r,1)+' a₀';const c=c6();readouts([['Atom pair',state.s+' · '+state.partner],['C₆ coefficient',fmt(c)+' a.u.'],['Potential energy',fmt(-c/state.r**6*auEV*1e6,3)+' µeV']]);
    note='Doubling the separation weakens this attraction by a factor of 64.';if(state.s===state.partner)note+=' This coefficient is '+fmt(100*c/(0.75*Math.sqrt(a.z*a.alpha**3)),1)+'% of the electron-count upper bound.';
    $('fixed').textContent=a.name+' + '+ATOMS[state.partner].name+' · neutral ground states';
  }
  $('insight').textContent=note;
  let bridge='';
  if(state.mode==='light'&&a.i[0]){
    const ie=chargeLevels(a).find(l=>l.q===0).num;
    bridge='This photon carries '+fmt(100*(1239.841984/state.wave)/ie,1)+'% of the neutral atom’s first ionization energy. <button data-dest="charge">Compare charge states</button>';
  }else if(state.mode==='field'&&partners.includes(state.s)){
    bridge='Electron count and polarizability set a ceiling of '+fmt(.75*Math.sqrt(a.z*a.alpha**3),2)+' a.u. on C₆ for two '+a.name.toLowerCase()+' atoms. <button data-dest="pair">Compare identical atoms</button>';
  }else if(state.mode==='pair'){
    const sa=state.s,sb=state.partner,aa=ATOMS[sa].alpha,ab=ATOMS[sb].alpha,ca=PAIRS[sa+'-'+sa],cb=PAIRS[sb+'-'+sb];
    if(sa!==sb){const pred=2*ca*cb/(ab/aa*ca+aa/ab*cb);bridge='Combining the two polarizabilities with the identical-pair coefficients predicts C₆ = '+fmt(pred,2)+' a.u. The reference value is '+fmt(c6())+' a.u. <button data-dest="field">Explore polarizability</button>';}
  }
  $('bridge').innerHTML=bridge;
  const link=$('bridge').querySelector('button');if(link)link.onclick=()=>{if(link.dataset.dest==='pair')state.partner=state.s;modeChange(link.dataset.dest);};
  draw();
}
function draw(){
  const can=$('plot'),w=can.clientWidth,h=can.clientHeight;if(!w||!h)return;
  const scale=Math.min(window.devicePixelRatio||1,3);can.width=Math.round(w*scale);can.height=Math.round(h*scale);
  const ctx=can.getContext('2d');ctx.scale(scale,scale);ctx.fillStyle='#10272f';ctx.fillRect(0,0,w,h);
  const left=26,right=w-24,top=32,base=h-29,wide=right-left,high=base-top;
  for(let i=0;i<=8;i++)stroke(ctx,left+wide*i/8,top,left+wide*i/8,base,'#25404a');
  for(let i=0;i<=4;i++)stroke(ctx,left,top+high*i/4,right,top+high*i/4,'#25404a');
  const a=view(), name=state.s;
  const marker=(x,y)=>{ctx.fillStyle='#baf1d0';ctx.beginPath();ctx.arc(x,y,4.8,0,Math.PI*2);ctx.fill();};
  if(state.mode==='light'){
    const X=v=>left+(v-380)/371*wide,lines=a.lines||[];
    chartText(ctx,name+' I  /  EMISSION',left,18,'#c1d4db');chartText(ctx,'λ · nm',right,18,'#c1d4db','right');
    const peak=Math.max(1,...lines.map(l=>l[1]));
    lines.forEach(([wa,int])=>{const v=wa*1.00028,x=X(v),col=spectralColor(v),y=base-high*(0.1+0.87*Math.sqrt(int/peak));ctx.shadowColor=col;ctx.shadowBlur=8;stroke(ctx,x,base,x,y,col,2);ctx.shadowBlur=0;});
    const grad=ctx.createLinearGradient(left,0,right,0);for(let i=0;i<=24;i++)grad.addColorStop(i/24,spectralColor(380+i*370/24));ctx.fillStyle=grad;ctx.fillRect(left,base,wide,3);
    const x=X(state.wave);ctx.setLineDash([3,4]);stroke(ctx,x,top,x,base,'#f6ffff');ctx.setLineDash([]);ctx.fillStyle='white';ctx.beginPath();ctx.moveTo(x-4,top-3);ctx.lineTo(x+4,top-3);ctx.lineTo(x,top+3);ctx.fill();
    for(const v of [400,500,600,700])chartText(ctx,String(v),X(v),h-7,'#c0cfd2','center');
    can.setAttribute('aria-label',name+' spectrum with '+lines.length+' tabulated lines. Cursor at '+state.wave+' nanometers.');return;
  }
  if(state.mode==='nucleus'){
    const isotope=(ISOTOPES[a.z]||[])[state.isotope];if(!isotope)return;
    const mass=isotope[0],z=a.z,split=left+wide*z/mass;
    chartText(ctx,'NUCLEON COUNT  /  '+name+'–'+mass,left,18);ctx.fillStyle='#94ddc1';ctx.fillRect(left,h*.4,split-left,23);ctx.fillStyle='#99bdd6';ctx.fillRect(split,h*.4,right-split,23);
    chartText(ctx,z+' protons',left,h*.4+47,'#a6e3cd');chartText(ctx,(mass-z)+' neutrons',right,h*.4+47,'#b7d0e2','right');
    can.setAttribute('aria-label',name+'-'+mass+' contains '+z+' protons and '+(mass-z)+' neutrons');return;
  }
  if(state.mode==='charge'){
    const ls=chargeLevels(a);chartText(ctx,'REMOVAL ENERGY  /  eV',left,18);
    if(ls.length){const max=Math.max(...ls.map(v=>v.num))*1.12;ls.forEach((l,i)=>{const x=left+wide*(i+.5)/ls.length,y=base-high*l.num/max,bw=Math.min(44,wide/ls.length*.45);ctx.fillStyle=l.q===state.q?'#a7eac9':'#4b777d';ctx.fillRect(x-bw/2,y,bw,base-y);chartText(ctx,fmt(l.num,2),x,y-5,'#def5e8','center');chartText(ctx,'q = '+l.q,x,h-7,'#c0cfd2','center');});}
    else chartText(ctx,'No reference values',w/2,h/2,'#dae4e5','center');
    can.setAttribute('aria-label','Energy to remove an electron, in eV, by initial charge for '+name);return;
  }
  const field=state.mode==='field',available=field?a.alpha:partners.includes(name);
  chartText(ctx,field?'INDUCED DIPOLE  /  D':'POTENTIAL ENERGY  /  µeV',left,18);
  if(!available){chartText(ctx,'Reference input unavailable',w/2,h/2,'#dae4e5','center');can.setAttribute('aria-label','Reference input unavailable');return;}
  const val=t=>field?t:1-(20/(20+40*t))**6;
  const xx=t=>left+t*wide,yy=t=>base-high*(.06+.85*val(t));
  ctx.strokeStyle='#a3e7c8';ctx.lineWidth=2.5;ctx.beginPath();for(let i=0;i<=120;i++){const t=i/120;if(!i)ctx.moveTo(xx(t),yy(t));else ctx.lineTo(xx(t),yy(t));}ctx.stroke();
  const t=field?state.field/.001:(state.r-20)/40;marker(xx(t),yy(t));
  chartText(ctx,field?'0':'20',left,h-7);chartText(ctx,field?'Field (a.u.)':'Separation (a₀)',w/2,h-7,'#c0cfd2','center');chartText(ctx,field?'0.001':'60',right,h-7,'#c0cfd2','right');
  chartText(ctx,field?fmt(a.alpha*.001*2.541746,4)+' D':'0 µeV',right,18,'#c0cfd2','right');
  can.setAttribute('aria-label',field?'Induced dipole increases linearly with field strength':'Attractive potential approaches zero as separation increases');
}
function position(el,col,row){el.style.gridColumn=col;el.style.gridRow=row;}
function initTable(){
  const grid=$('grid');
  function label(text,col,row,style){const d=document.createElement('span');d.className=style;d.textContent=text;position(d,col,row);grid.append(d);}
  for(let i=1;i<=18;i++)label(i,i+1,1,'group');
  for(let i=1;i<=7;i++)label(i,1,i+1,'period');
  label('57–71',4,7,'series');label('89–103',4,8,'series');label('6',1,10,'period');label('7',1,11,'period');
  const options=[];
  for(const [s,a] of Object.entries(ATOMS)){
    options.push(option(s,a.z+' · '+a.name+' ('+s+')',s===state.s));
    const b=document.createElement('button');b.dataset.s=s;b.className='el '+a.b+'b';b.title=a.name+' · '+a.z;b.setAttribute('aria-label',a.name+', atomic number '+a.z);b.innerHTML='<small>'+a.z+'</small><b>'+s+'</b>';
    const f=a.z>=57&&a.z<=71||a.z>=89&&a.z<=103;
    position(b,f?(a.z-(a.z<=71?57:89)+4):Number(a.g)+1,f?(a.z<=71?10:11):a.p+1);b.onclick=()=>setSpecies(s,true);grid.append(b);
  }$('picker').innerHTML=options.join('');
}
initTable();$('picker').onchange=e=>setSpecies(e.target.value);
document.querySelectorAll('#modes button').forEach(b=>b.onclick=()=>modeChange(b.dataset.mode));
$('plot').onclick=e=>{if(state.mode!=='light')return;const r=e.target.getBoundingClientRect();state.wave=Math.round((380+371*clamp((e.clientX-r.left-26)/(r.width-50),0,1))*10)/10;$('tune').value=state.wave;if($('lines'))$('lines').value='';refresh();};
new ResizeObserver(()=>draw()).observe($('plot'));render();
