"use strict";
/* Vida media de la eficiencia: descubrimiento de precio (ola
   17). SIMULADOR ETIQUETADO: ningún mercado real; la noticia
   (p0 -> p1), la vida media H y el margen son supuestos del
   lector. Idéntico a crossover/price_discovery.py. Por
   defecto: 50 % -> 65 %, H=30 min, margen 5 %: EV +23,8 % en
   t=0, +7,7 % tras una vida media, cero a los ~68 min. */
function analyzePriceDiscovery(p0=0.5,p1=0.65,halfLifeMin=30,
                               margin=0.05,liquidityB=100){
  if(!(p0>0&&p0<1)||!(p1>0&&p1<1))
    throw new Error("p0 y p1 deben estar en (0, 1)");
  if(p0===p1)throw new Error("sin noticia no hay descubrimiento");
  if(halfLifeMin<=0)throw new Error("half_life_min debe ser positivo");
  if(!(margin>=0&&margin<1))
    throw new Error("margin debe estar en [0, 1)");
  if(liquidityB<=0)throw new Error("liquidity_b debe ser positivo");
  const logit=(p)=>Math.log(p/(1-p));
  const marketP=(t)=>p1-(p1-p0)*Math.pow(0.5,t/halfLifeMin);
  const evAt=(t)=>p1*(1/(marketP(t)*(1+margin)))-1;
  const rows=[0,0.5,1,2,3,4].map((mult)=>{
    const t=mult*halfLifeMin,pm=marketP(t);
    return {halfLives:mult,minutes:t,marketP:pm,
      oddsOffered:1/(pm*(1+margin)),ev:evAt(t),
      gapPp:(p1-pm)*100};});
  const pBreakeven=p1/(1+margin);
  const frac=(p1-pBreakeven)/(p1-p0);
  let tBreakeven;
  if(frac>0&&frac<1)tBreakeven=halfLifeMin*Math.log2(1/frac);
  else if(frac>=1)tBreakeven=0;
  else tBreakeven=Infinity;
  const pMid=(p0+p1)/2;
  return {p0,p1,halfLifeMin,margin,liquidityB,rows,
    evAtZero:evAt(0),evOneHalfLife:evAt(halfLifeMin),
    tBreakevenMin:tBreakeven,
    lmsrSharesToMid:liquidityB*(logit(pMid)-logit(p0)),
    lmsrCostToMid:liquidityB*(
      Math.log(1+Math.exp(logit(pMid)))
      -Math.log(1+Math.exp(logit(p0))))};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzePriceDiscovery};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=1)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  const pct=(x)=>(x>=0?"+":"")+fmt(x*100,1)+" %";
  function render(){
    const p1=Number($("pd-p1").value)/100;
    const halfLife=Number($("pd-hl").value);
    const margin=Number($("pd-margin").value)/100;
    const b=Number($("pd-b").value);
    $("val-pd-p1").textContent=fmt(p1*100,0)+" % (desde 50 %)";
    $("val-pd-hl").textContent=fmt(halfLife,0)+" min";
    $("val-pd-margin").textContent=fmt(margin*100,0)+" %";
    $("val-pd-b").textContent="b = "+fmt(b,0);
    const a=analyzePriceDiscovery(0.5,p1,halfLife,margin,b);
    $("out-pd-ev0").textContent=pct(a.evAtZero)+" de EV en t=0";
    $("out-pd-evhl").textContent=pct(a.evOneHalfLife)
      +" tras una vida media ("+fmt(halfLife,0)+" min)";
    $("out-pd-breakeven").textContent=isFinite(a.tBreakevenMin)
      ?"EV cero a los "+fmt(a.tBreakevenMin,0)+" min"
      :"EV positivo siempre (sin margen, decae a cero)";
    $("out-pd-rows").textContent=a.rows.map((r)=>
      fmt(r.minutes,0)+" min: precio "+fmt(r.marketP*100,1)
      +" %, EV "+pct(r.ev)).join(" · ");
    $("out-pd-lmsr").textContent="LMSR: "+fmt(a.lmsrSharesToMid,1)
      +" acciones ($"+fmt(a.lmsrCostToMid,1)
      +") llevan el precio a mitad de camino";
  }
  ["pd-p1","pd-hl","pd-margin","pd-b"].forEach((id)=>
    $(id).addEventListener("input",render));
  render();
}
