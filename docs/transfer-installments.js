"use strict";
/* Traspaso en cuotas y add-ons (ola 35). ILUSTRATIVO
   etiquetado: cuotas, bonus, probabilidades y
   descuento supuestos. Identico a
   crossover/transfer_installments.py. */
const TI_INST=[[0,10],[1,10],[2,10]];
const TI_ADDONS=[["partidos",2,0.60,1],["titulo",3,0.25,2]];
const TI_CASH=26.0;
function tiPvInst(rate){
  return TI_INST.reduce((s,x)=>s+x[1]/Math.pow(1+rate,x[0]),0);}
function tiPvAddons(rate){
  return TI_ADDONS.reduce(
    (s,x)=>s+x[1]*x[2]/Math.pow(1+rate,x[3]),0);}
function tiBreakeven(){
  let lo=0,hi=1;
  while(tiPvInst(hi)>TI_CASH) hi*=2;
  for(let i=0;i<200;i++){const mid=(lo+hi)/2;
    if(tiPvInst(mid)>TI_CASH) lo=mid; else hi=mid;}
  return (lo+hi)/2;}
function analyzeTransferInstallments(rate=0.08){
  if(rate<0) throw new Error("descuento supuesto >= 0");
  const pvInst=tiPvInst(rate),pvAdd=tiPvAddons(rate);
  return {rate,cashToday:TI_CASH,headline:30,
    headlineWithAddons:35,pvInstallments:pvInst,
    pvAddons:pvAdd,pvTotal:pvInst+pvAdd,
    vsCash:pvInst-TI_CASH,vsCashTotal:pvInst+pvAdd-TI_CASH,
    timeCost:30-pvInst,breakevenRate:tiBreakeven(),
    addonScaleToHeadline:(30-pvInst)/pvAdd,
    ladder:[0,0.05,0.08,0.12,0.20].map((r)=>({rate:r,
      pvInstallments:tiPvInst(r),
      pvTotal:tiPvInst(r)+tiPvAddons(r)}))};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeTransferInstallments};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  function render(){
    const rate=Number($("ti-rate").value)/100;
    const a=analyzeTransferInstallments(rate);
    $("val-ti-rate").textContent="descuento supuesto "
      +fmt(rate*100,0)+" % (cuotas supuestas $10 M x3)";
    $("out-ti-main").textContent="PV cuotas supuesto $"
      +fmt(a.pvInstallments)+" M contra titular supuesto"
      +" $30 M y efectivo supuesto $26 M hoy";
    $("out-ti-addons").textContent="add-ons supuestos $"
      +fmt(a.pvAddons)+" M en esperanza descontada; total"
      +" supuesto $"+fmt(a.pvTotal)+" M (titular nominal"
      +" supuesto $35 M)";
    $("out-ti-breakeven").textContent="equilibrio supuesto "
      +fmt(a.breakevenRate*100,1)+" % de descuento; escalar"
      +" probabilidades supuestas x"
      +fmt(a.addonScaleToHeadline)+" para llegar a $30 M hoy";
    $("out-ti-ladder").textContent=a.ladder.map((r)=>
      "r supuesto "+fmt(r.rate*100,0)+" %: PV $"
      +fmt(r.pvTotal)+" M supuestos").join(" · ");
  }
  $("ti-rate").addEventListener("input",render);
  render();
}
