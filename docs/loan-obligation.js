"use strict";
/* Cesion con obligacion de compra (ola 38).
   ILUSTRATIVO etiquetado: cuota, obligacion, escenarios
   y descuento supuestos. Identico a
   crossover/loan_obligation.py. */
const LO_SCENARIOS=[["fracaso",8,0.40],["sólido",25,0.40],
  ["estrella",40,0.20]];
function analyzeLoanObligation(obligation=18,fee=2){
  if(!(obligation>0)||fee<0)
    throw new Error("obligacion/cuota supuestas validas");
  const pv=(x)=>x/1.05;
  const expectedValue=LO_SCENARIOS.reduce((s,[,v,p])=>
    s+p*v,0);
  const pvCost=fee+pv(obligation);
  const pvValue=pv(expectedValue);
  const overpay=pv(LO_SCENARIOS.reduce((s,[,v,p])=>
    s+p*Math.max(obligation-v,0),0));
  const optionValuePv=pv(LO_SCENARIOS.reduce((s,[,v,p])=>
    s+(v>obligation?p*v:0),0));
  const optionCostPv=fee+pv(LO_SCENARIOS.reduce((s,[,v,p])=>
    s+(v>obligation?p*obligation:0),0));
  return {valueToday:20,fee,obligation,expectedValue,
    pvCost,pvValue,netPv:pvValue-pvCost,
    gainVsToday:20-pvCost,fairFee:20-pv(obligation),
    expectedOverpayPv:overpay,
    optionNetPv:optionValuePv-optionCostPv,
    breakevenStarProb:((fee*1.05+obligation)-16.5)/23.5,
    scenarios:LO_SCENARIOS.map(([name,value,prob])=>({
      name,value,prob,
      overpay:Math.max(obligation-value,0)})),
    ladder:[15,18,21].map((k)=>({obligation:k,
      pvCost:fee+pv(k),fairFee:20-pv(k),
      expectedOverpayPv:pv(LO_SCENARIOS.reduce(
        (s,[,v,p])=>s+p*Math.max(k-v,0),0))}))};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeLoanObligation};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  function render(){
    const obligation=Number($("lo-obligation").value);
    const a=analyzeLoanObligation(obligation);
    $("val-lo-obligation").textContent="obligacion "
      +"supuesta $"+fmt(obligation,0)+" M supuestos en "
      +"1 año supuesto (cuota supuesta $2 M)";
    $("out-lo-main").textContent="costo PV supuesto $"
      +fmt(a.pvCost)+" M supuestos contra $20 M "
      +"supuestos hoy; cuota justa supuesta $"
      +fmt(a.fairFee)+" M supuestos, ganancia supuesta $"
      +fmt(a.gainVsToday)+" M supuestos";
    $("out-lo-overpay").textContent="sobrepago "
      +"esperado supuesto PV $"
      +fmt(a.expectedOverpayPv)+" M supuestos; neto "
      +"supuesto obligacion $"+fmt(a.netPv)
      +" M supuestos contra opcion gemela supuesta $"
      +fmt(a.optionNetPv)+" M supuestos";
    $("out-lo-breakeven").textContent="equilibrio "
      +"supuesto: prob. estrella supuesta "
      +fmt(a.breakevenStarProb*100,1)
      +" %; valor esperado supuesto $"
      +fmt(a.expectedValue,1)+" M supuestos";
    $("out-lo-ladder").textContent=a.ladder.map((r)=>
      "obligacion supuesta $"+fmt(r.obligation,0)
      +" M: PV supuesto $"+fmt(r.pvCost)
      +" M supuestos").join(" · ");
  }
  $("lo-obligation").addEventListener("input",render);
  render();
}
