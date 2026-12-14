"use strict";
/* Umbral de impuesto de lujo y reparto (ola 26).
   ILUSTRATIVO etiquetado: ingresos, parte, equipos,
   múltiplo, nómina y tramos supuestos; ninguna liga real.
   Idéntico a crossover/luxury_tax_threshold.py. */
const LT_BRACKETS=[[5,1.00],[5,1.75],[10,2.50],[Infinity,3.25]];
const LT_LADDER=[180,200,210,220,230,250];
function ltTax(excess){
  if(excess<=0)return 0;
  let tax=0,remaining=excess;
  for(const [width,rate] of LT_BRACKETS){
    const chunk=Math.min(remaining,width);
    tax+=chunk*rate;remaining-=chunk;
    if(remaining<=0)break;}
  return tax;}
function ltMarginalRate(excess){
  if(excess<0)return 0;
  let edge=0;
  for(const [width,rate] of LT_BRACKETS){
    edge+=width;
    if(excess<edge)return rate;}
  return LT_BRACKETS[LT_BRACKETS.length-1][1];}
function ltRow(payroll,threshold){
  const excess=Math.max(0,payroll-threshold);
  const tax=ltTax(excess);
  return {payroll,excess,tax,totalCost:payroll+tax,
    marginalCost:payroll>=threshold
      ?1+ltMarginalRate(excess):1};}
function analyzeLuxuryTaxThreshold(payroll=230,revenue=10000,
    share=0.50,teams=30,thresholdMultiple=1.20,taxpayers=6,
    growth=0.05){
  if(revenue<=0||!(share>0&&share<1)||teams<1)
    throw new Error("supuestos");
  if(payroll<0||thresholdMultiple<=0)throw new Error("supuestos");
  if(taxpayers<0||taxpayers>=teams)throw new Error("supuestos");
  const cap=revenue*share/teams;
  const threshold=cap*thresholdMultiple;
  const main=ltRow(payroll,threshold);
  const pool=taxpayers*main.tax;
  const rebate=pool/(teams-taxpayers);
  let yearsToComply=0;
  if(payroll>threshold&&growth>0)
    yearsToComply=Math.log(payroll/threshold)
      /Math.log(1+growth);
  return {payroll,revenue,share,teams,thresholdMultiple,
    capPerTeam:cap,threshold,main,taxpayers,pool,
    rebatePerNontaxpayer:rebate,growth,yearsToComply,
    ladder:LT_LADDER.map((p)=>ltRow(p,threshold))};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeLuxuryTaxThreshold,LT_BRACKETS,
    LT_LADDER};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=1)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  function render(){
    const payroll=Number($("lt-payroll").value);
    const multiple=Number($("lt-multiple").value)/100;
    $("val-lt-payroll").textContent="$"+fmt(payroll,0)
      +" M supuesta";
    $("val-lt-multiple").textContent=fmt(multiple,2)
      +"× el cap supuesto";
    const a=analyzeLuxuryTaxThreshold(payroll,10000,0.50,30,
      multiple);
    const m=a.main;
    $("out-lt-main").textContent="cap $"+fmt(a.capPerTeam)
      +" M del reparto → umbral $"+fmt(a.threshold,0)
      +" M; exceso $"+fmt(m.excess,0)+" M, impuesto $"
      +fmt(m.tax)+" M, costo total $"+fmt(m.totalCost)+" M";
    $("out-lt-marginal").textContent="el próximo $1 de "
      +"salario cuesta $"+fmt(m.marginalCost,2)
      +" con impuesto (tramos supuestos)";
    $("out-lt-pool").textContent="si 6 equipos supuestos "
      +"pagaran igual: fondo $"+fmt(a.pool,0)
      +" M, cada no contribuyente recibe $"
      +fmt(a.rebatePerNontaxpayer)+" M; crecer hasta "
      +"cumplir al 5 % supuesto: "+fmt(a.yearsToComply,1)
      +" años";
    $("out-lt-ladder").textContent=a.ladder.map((r)=>
      "nómina $"+fmt(r.payroll,0)+" M: impuesto $"
      +fmt(r.tax)+" M, total $"+fmt(r.totalCost,0)+" M")
      .join(" · ");
  }
  ["lt-payroll","lt-multiple"].forEach((id)=>
    $(id).addEventListener("input",render));
  render();
}
