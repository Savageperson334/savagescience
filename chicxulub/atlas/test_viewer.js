// DOM / Canvas stub smoke test for data and event paths (not a real GPU render).
const fs=require('fs'),vm=require('vm'),assert=require('assert');
const html=fs.readFileSync(__dirname+'/index.html','utf8');
const src=html.split('<script>')[1].split('</script>')[0];
let els={};
const noop=()=>{};
const context2d={setTransform:noop,clearRect:noop,beginPath:noop,arc:noop,fill:noop,stroke:noop,fillRect:noop,fillText:noop,moveTo:noop,lineTo:noop,closePath:noop,measureText:t=>({width:t.length*6})};
function element(id){return {id,value:'',children:[],style:{},setAttribute:noop,append(...e){this.children.push(...e)},replaceChildren(...e){this.children=e},getContext:t=>t==='2d'?context2d:null,getBoundingClientRect:()=>({width:900,height:700,left:0,top:0}),addEventListener:noop,setPointerCapture:noop}}
let sandbox={document:{getElementById:id=>els[id]??(els[id]=element(id)),createElement:tag=>element(tag)},ResizeObserver:class{observe(){}},devicePixelRatio:1,atob:s=>Buffer.from(s,'base64').toString('latin1')};
sandbox.document.getElementById('frame').value='scotese2016_m15g60_v2d3';
vm.createContext(sandbox);vm.runInContext(src,sandbox);
assert.equal(els.count.textContent,'34 records · 16 mapped in this frame');
els.frame.value='modern';els.frame.onchange();assert.equal(els.count.textContent,'34 records · 27 mapped in this frame');
els.search.value='Knudsen';els.search.oninput();assert.equal(els.count.textContent,'2 records · 2 mapped in this frame');els.list.children[0].onclick();assert.equal(els.details.children[0].textContent,"Knudsen's Coulee");
els.search.value='';els.search.oninput();els.frame.value='range';els.frame.onchange();assert.equal(els.count.textContent,'34 records · 0 mapped in this frame');els.field.value='max_amp_m';els.field.onchange();
els.frame.value='climate';els.frame.onchange();assert(els.frameNote.textContent.includes('not post-impact heating'));
els.frame.value='seton2012_2012.1';els.frame.onchange();assert.equal(els.count.textContent,'34 records · 20 mapped in this frame');
els.zin.onclick();els.zout.onclick();els.labels.onclick();els.reset.onclick();
console.log('Atlas DOM/Canvas-fallback smoke test passed.');
