"use strict";
/* Suite: arrendamiento vs por partido (ola 38).
   ILUSTRATIVO etiquetado: precios, partidos y uso
   supuestos. Identico a crossover/suite_lease.py. */
const SL_GAMES=41,SL_LEASE=164000,SL_PER=6500,
  SL_RESALE=2000;
function slPv(base,growth){
  let total=0;
  for(let t=0;t<3;t++)
    total+=base*Math.pow(1+growth,t)/Math.pow(1.06,t);
  return total;}
function analyzeSuiteLease(used=30){
  if(!(used>=0&&used<=SL_GAMES))
    throw new Error("uso supuesto entre 0 y 41");
  const rentCost=SL_PER*used;
  const leaseNetResale=SL_LEASE-SL_RESALE*(SL_GAMES-used);
  return {games:SL_GAMES,lease:SL_LEASE,perGame:SL_PER,
    resale:SL_RESALE,used,rentCost,leaseCost:SL_LEASE,
    savingLease:rentCost-SL_LEASE,
    leasePerGameFull:SL_LEASE/SL_GAMES,
    breakevenUsed:SL_LEASE/SL_PER,
    breakevenUsedResale:(SL_LEASE-SL_RESALE*SL_GAMES)
      /(SL_PER-SL_RESALE),
    leaseNetResale,savingLeaseResale:rentCost
      -leaseNetResale,
    pvLease3y:slPv(SL_LEASE,0.03),
    pvRent3y:slPv(SL_PER*30,0.05),
    ladder:[20,25,26,30,35,41].map((u)=>({used:u,
      rentCost:SL_PER*u,leaseCost:SL_LEASE,
      savingLease:SL_PER*u-SL_LEASE}))};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeSuiteLease};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=0)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  function render(){
    const used=Number($("sl-used").value);
    const a=analyzeSuiteLease(used);
    $("val-sl-used").textContent=fmt(used,0)
      +" partidos supuestos usados de 41 supuestos";
    $("out-sl-main").textContent="arrendamiento "
      +"supuesto $"+fmt(a.leaseCost)+" supuestos contra "
      +"renta supuesta $"+fmt(a.rentCost)+" supuestos: "
      +(a.savingLease>=0
        ?"arrendar supuesto ahorra $"+fmt(a.savingLease)
          +" supuestos"
        :"rentar supuesto ahorra $"+fmt(-a.savingLease)
          +" supuestos");
    $("out-sl-breakeven").textContent="equilibrio "
      +"supuesto "+fmt(a.breakevenUsed,2)+" partidos "
      +"supuestos; revendiendo no usados a $2.000 "
      +"supuestos, "+fmt(a.breakevenUsedResale,2)
      +" partidos supuestos (neto supuesto $"
      +fmt(a.leaseNetResale)+" supuestos)";
    $("out-sl-pv").textContent="PV supuesto a 3 años "
      +"supuestos: arrendamiento supuesto $"
      +fmt(a.pvLease3y)+" supuestos contra renta "
      +"supuesta $"+fmt(a.pvRent3y)
      +" supuestos a 30 usos supuestos/año";
    $("out-sl-ladder").textContent=a.ladder.map((r)=>
      fmt(r.used,0)+" usos supuestos: renta supuesta $"
      +fmt(r.rentCost)+" supuestos").join(" · ");
  }
  $("sl-used").addEventListener("input",render);
  render();
}
