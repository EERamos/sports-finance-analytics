"use strict";
/* Seguro de drawdown (ola 15). Simulación etiquetada: mulberry32
   idéntico a crossover/drawdown_insurance.py; las mismas 1.000
   trayectorias x 250 apuestas bajo sin regla / stop-loss / trailing.
   Defecto p=55 %, cuota 2,00, f=10 %: mediana 3,16x sin regla con
   drawdown mediano 75,0 %; trailing 2,42x y 59,2 % (-12,7 % de
   crecimiento); stop-loss 0,69x, se dispara 62,8 %. */
function ddRng(seed){
  let state=seed>>>0;
  return function(){
    state=(state+0x6D2B79F5)>>>0;
    let t=state;
    t=Math.imul(t^(t>>>15),t|1);
    t^=t+Math.imul(t^(t>>>7),t|61);
    return ((t^(t>>>14))>>>0)/4294967296;};}
function ddMedian(xs){const s=[...xs].sort((a,b)=>a-b);
  const m=Math.floor(s.length/2);
  return s.length%2?s[m]:(s[m-1]+s[m])/2;}
function analyzeDrawdown(p=0.55,odds=2.0,f=0.10,trigger=0.30,cut=0.5,
                         nBets=250,paths=1000,seed=42){
  const rng=ddRng(seed);
  const finals={none:[],stop:[],trail:[]};
  const dds={none:[],stop:[],trail:[]};
  const trig={none:0,stop:0,trail:0};
  for(let path=0;path<paths;path++){
    const outcomes=[];
    for(let i=0;i<nBets;i++)outcomes.push(rng()<p);
    for(const rule of ["none","stop","trail"]){
      let bank=1,peak=1,maxDd=0,triggered=false;
      for(const win of outcomes){
        if(rule==="stop"&&triggered)break;
        let frac=f;
        if(rule==="trail"&&bank<=peak*(1-trigger)){
          frac=f*cut;triggered=true;}
        bank*=win?(1+frac*(odds-1)):(1-frac);
        peak=Math.max(peak,bank);
        maxDd=Math.max(maxDd,1-bank/peak);
        if(rule==="stop"&&bank<=1-trigger)triggered=true;}
      finals[rule].push(bank);dds[rule].push(maxDd);
      if(triggered)trig[rule]++;}}
  const out={p,odds,f,trigger,cut,nBets,paths,seed};
  for(const rule of ["none","stop","trail"]){
    out[rule]={
      medianFinal:ddMedian(finals[rule]),
      meanLogGrowth:finals[rule].reduce(
        (s,x)=>s+Math.log(x),0)/paths/nBets,
      medianMaxDd:ddMedian(dds[rule]),
      pDd50:dds[rule].filter((d)=>d>=0.5).length/paths,
      pTrigger:trig[rule]/paths};}
  const base=out.none.meanLogGrowth;
  for(const rule of ["stop","trail"]){
    out[rule].growthCostPct=base>0
      ?100*(out[rule].meanLogGrowth/base-1):NaN;}
  return out;}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeDrawdown};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=1)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  const ids=["dd-p","dd-f","dd-trigger","dd-cut"];
  function render(){
    const p=Number($("dd-p").value)/100,
      f=Number($("dd-f").value)/1000,
      trigger=Number($("dd-trigger").value)/100,
      cut=Number($("dd-cut").value)/100;
    $("val-dd-p").textContent=fmt(p*100,0)+" % a cuota 2,00";
    $("val-dd-f").textContent=fmt(f*100,1)+" % del bankroll";
    $("val-dd-trigger").textContent=fmt(trigger*100,0)+" %";
    $("val-dd-cut").textContent="×"+fmt(cut,2);
    const a=analyzeDrawdown(p,2.0,f,trigger,cut);
    $("out-dd-none").textContent=fmt(a.none.medianFinal,2)
      +"× · DD mediano "+fmt(a.none.medianMaxDd*100)+" %";
    $("out-dd-trail").textContent=fmt(a.trail.medianFinal,2)
      +"× · DD mediano "+fmt(a.trail.medianMaxDd*100)+" %";
    $("out-dd-stop").textContent=fmt(a.stop.medianFinal,2)
      +"× · se dispara "+fmt(a.stop.pTrigger*100)+" %";
    $("out-dd-p50").textContent=fmt(a.none.pDd50*100)+" % → "
      +fmt(a.trail.pDd50*100)+" % (trailing)";
    $("out-dd-cost").textContent=isFinite(a.trail.growthCostPct)
      ?fmt(a.trail.growthCostPct)+" % trailing · "
        +fmt(a.stop.growthCostPct)+" % stop-loss"
      :"no aplica: sin regla el crecimiento log medio ya es ≤ 0";
  }
  ids.forEach((id)=>$(id).addEventListener("input",render)); render();
}
