"use strict";
/* Precio dinámico de renovación de abonos (ola 24).
   ILUSTRATIVO etiquetado: segmentos, elasticidades y precio
   supuestos; renovación logística y PV a 5 años. Idéntico a
   crossover/season_ticket_renewal.py. */
const ST_SEGMENTS=[
 {name:"leales",share:0.60,baseRenewal:0.92,sensitivity:3.0},
 {name:"en riesgo",share:0.40,baseRenewal:0.70,
  sensitivity:5.0}];
const ST_BASE_PRICE=1000,ST_DISCOUNT=0.05,ST_YEARS=5;
function stRenewalProb(segment,multiplier,performance=0){
  if(multiplier<=0)throw new Error("multiplicador positivo");
  const base=segment.baseRenewal;
  const logit=Math.log(base/(1-base))
    -segment.sensitivity*Math.log(multiplier)+performance;
  return 1/(1+Math.exp(-logit));}
function stPvPerHolder(price,renewal){
  const q=renewal/(1+ST_DISCOUNT);
  let s=0;for(let t=0;t<ST_YEARS;t++)s+=q**t;
  return price*renewal*s;}
function stScenario(multipliers,performance=0){
  const rows=ST_SEGMENTS.map((seg,i)=>{
    const mult=multipliers[i];
    const r=stRenewalProb(seg,mult,performance);
    const price=ST_BASE_PRICE*mult;
    return {name:seg.name,share:seg.share,multiplier:mult,
      price,renewal:r,
      revenuePerHolder:seg.share*price*r,
      pvPerHolder:seg.share*stPvPerHolder(price,r)};});
  return {multipliers:[...multipliers],rows,
    renewal:rows.reduce((s,r)=>s+r.share*r.renewal,0),
    revenuePerHolder:rows.reduce(
      (s,r)=>s+r.revenuePerHolder,0),
    pvPerHolder:rows.reduce((s,r)=>s+r.pvPerHolder,0)};}
function analyzeSeasonTicketRenewal(loyalChange=0.12,
    riskChange=-0.05,uniformChange=0.10,performance=0){
  if(loyalChange<=-1||riskChange<=-1||uniformChange<=-1)
    throw new Error("cambios > -100 %");
  const base=stScenario([1,1],performance);
  const uniform=stScenario([1+uniformChange,1+uniformChange],
    performance);
  const dynamic=stScenario([1+loyalChange,1+riskChange],
    performance);
  return {loyalChange,riskChange,uniformChange,performance,
    basePrice:ST_BASE_PRICE,base,uniform,dynamic,
    dynamicPvGain:dynamic.pvPerHolder-uniform.pvPerHolder,
    dynamicRevenueGain:dynamic.revenuePerHolder
      -uniform.revenuePerHolder,
    uniformPvVsBase:uniform.pvPerHolder-base.pvPerHolder};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeSeasonTicketRenewal,ST_SEGMENTS};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=0)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  function render(){
    const loyal=Number($("st-loyal").value)/100;
    const risk=Number($("st-risk").value)/100;
    $("val-st-loyal").textContent=(loyal>=0?"+":"")
      +fmt(100*loyal)+" % supuesto";
    $("val-st-risk").textContent=(risk>=0?"+":"")
      +fmt(100*risk)+" % supuesto";
    const a=analyzeSeasonTicketRenewal(loyal,risk);
    $("out-st-dynamic").textContent="dinámico: renueva "
      +fmt(100*a.dynamic.renewal,1)+" %, ingreso $"
      +fmt(a.dynamic.revenuePerHolder)
      +"/abonado, PV5 $"+fmt(a.dynamic.pvPerHolder);
    $("out-st-uniform").textContent="uniforme +10 % supuesto: "
      +"renueva "+fmt(100*a.uniform.renewal,1)+" %, ingreso $"
      +fmt(a.uniform.revenuePerHolder)+", PV5 $"
      +fmt(a.uniform.pvPerHolder);
    $("out-st-base").textContent="sin cambio: renueva "
      +fmt(100*a.base.renewal,1)+" %, ingreso $"
      +fmt(a.base.revenuePerHolder)+", PV5 $"
      +fmt(a.base.pvPerHolder);
    $("out-st-ladder").textContent=a.dynamic.rows.map((r)=>
      r.name+" $"+fmt(r.price)+": renueva "
      +fmt(100*r.renewal,1)+" %").join(" · ")
      +" · uniforme en riesgo renueva "
      +fmt(100*a.uniform.rows[1].renewal,1)+" %";
  }
  ["st-loyal","st-risk"].forEach((id)=>
    $(id).addEventListener("input",render));
  render();
}
