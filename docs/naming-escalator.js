"use strict";
/* Escalador de naming rights con collar (ola 40).
   ILUSTRATIVO etiquetado: fee, inflacion y collar
   supuestos. Identico a crossover/naming_escalator.py. */
const NE_STATES=[[-0.01,0.10],[0.02,0.40],[0.04,0.30],
  [0.07,0.20]];
const NE_BASE=10,NE_YEARS=20,NE_DISCOUNT=0.08,NE_FLOOR=0.01;
function nePv(growth){
  let total=0;
  for(let t=0;t<NE_YEARS;t++)
    total+=NE_BASE*Math.pow(1+growth,t)
      /Math.pow(1+NE_DISCOUNT,t);
  return total;}
function neExpectedEscalator(floor,cap){
  return NE_STATES.reduce((s,[pi,w])=>
    s+w*Math.min(Math.max(pi,floor),cap),0);}
function analyzeNamingEscalator(cap=0.04,floor=NE_FLOOR){
  if(!(floor<=cap)) throw new Error("piso supuesto <= techo");
  const eEsc=neExpectedEscalator(floor,cap);
  const eInf=NE_STATES.reduce((s,[pi,w])=>s+w*pi,0);
  return {cap,floor,expectedInflation:eInf,
    expectedEscalator:eEsc,pvCollared:nePv(eEsc),
    pvUncapped:nePv(eInf),pvFixed3:nePv(0.03),
    scenarios:NE_STATES.map(([pi,w])=>{
      const esc=Math.min(Math.max(pi,floor),cap);
      return {inflation:pi,prob:w,escalator:esc,
        pvCollared:nePv(esc),pvUncapped:nePv(pi)};}),
    ladder:[0.02,0.03,0.04,0.05,0.10].map((c)=>{
      const e=neExpectedEscalator(floor,c);
      return {cap:c,expectedEscalator:e,pv:nePv(e)};})};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeNamingEscalator};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  function render(){
    const cap=Number($("ne-cap").value)/100;
    const a=analyzeNamingEscalator(cap);
    $("val-ne-cap").textContent="techo supuesto "
      +fmt(cap*100,1)+"% supuesto (piso supuesto 1% supuesto)";
    $("out-ne-main").textContent="escalador esperado "
      +"supuesto "+fmt(a.expectedEscalator*100)
      +"% supuesto contra inflacion esperada supuesta "
      +fmt(a.expectedInflation*100)+"% supuesta: PV "
      +"supuesto con collar supuesto $"+fmt(a.pvCollared,1)
      +" M supuestos";
    $("out-ne-compare").textContent="sin collar supuesto "
      +"PV supuesto $"+fmt(a.pvUncapped,1)+" M supuestos; "
      +"crecimiento fijo supuesto 3% supuesto: $"
      +fmt(a.pvFixed3,1)+" M supuestos";
    const hi=a.scenarios[3],lo=a.scenarios[0];
    $("out-ne-scenarios").textContent="inflacion supuesta "
      +"7% supuesta persistente supuesta: PV supuesto $"
      +fmt(hi.pvCollared,1)+" M supuestos con collar "
      +"supuesto contra $"+fmt(hi.pvUncapped,1)
      +" M supuestos sin; deflacion supuesta -1% supuesta: $"
      +fmt(lo.pvCollared,1)+" M supuestos contra $"
      +fmt(lo.pvUncapped,1)+" M supuestos";
    $("out-ne-ladder").textContent=a.ladder.map((r)=>
      "techo supuesto "+fmt(r.cap*100,0)+"% supuesto: PV "
      +"supuesto $"+fmt(r.pv,1)+" M supuestos").join(" · ");
  }
  $("ne-cap").addEventListener("input",render);
  render();
}
