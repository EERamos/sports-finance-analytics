"use strict";
/* Make-good de patrocinio (ola 32). ILUSTRATIVO etiquetado:
   fee, garantia, estados y costo supuestos, sin contrato
   real. Identico a crossover/sponsorship_makegood.py. */
const SM_FEE=10,SM_GUARANTEE=200,SM_OPPORTUNITY=0.40;
const SM_STATES=[[0.30,140],[0.50,200],[0.20,260]];
const SM_LADDER=[50,70,90,100,130];
function smRebate(audience){
  if(audience<0) throw new Error("supuestos");
  return SM_FEE*Math.max(0,1-audience/SM_GUARANTEE);}
function smShortfall(audience){
  return Math.max(0,SM_GUARANTEE-audience);}
function smInKind(audience){
  return smShortfall(audience)*(SM_FEE/SM_GUARANTEE)
    *SM_OPPORTUNITY;}
function analyzeSponsorshipMakegood(pct=70){
  if(pct<0||pct>200) throw new Error("supuestos");
  const audience=SM_GUARANTEE*pct/100;
  const expRebate=SM_STATES.reduce(
    (s,[p,a])=>s+p*smRebate(a),0);
  const expKind=SM_STATES.reduce(
    (s,[p,a])=>s+p*smInKind(a),0);
  return {pct,audience,fee:SM_FEE,guarantee:SM_GUARANTEE,
    cpm:SM_FEE/SM_GUARANTEE*1000,rebate:smRebate(audience),
    shortfall:smShortfall(audience),
    inKindCost:smInKind(audience),
    effectiveCpmNoClause:audience
      ?SM_FEE/audience*1000:Infinity,
    expectedRebate:expRebate,expectedInKind:expKind,
    expectedFeeRetained:SM_FEE-expRebate,
    ladder:SM_LADDER.map((x)=>({pct:x,
      rebate:smRebate(SM_GUARANTEE*x/100),
      shortfall:smShortfall(SM_GUARANTEE*x/100)}))};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeSponsorshipMakegood,smRebate,
    smShortfall,SM_LADDER};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  function render(){
    const pct=Number($("sm-pct").value);
    const a=analyzeSponsorshipMakegood(pct);
    $("val-sm-pct").textContent="audiencia supuesta "
      +fmt(pct)+" % de la garantia supuesta ("
      +fmt(a.audience,0)+" M de impresiones supuestas, "
      +"fee supuesto $10 M, CPM supuesto $50)";
    $("out-sm-main").textContent="rebate supuesto $"
      +fmt(a.rebate)+" M; faltan "+fmt(a.shortfall,0)
      +" M de impresiones supuestas";
    $("out-sm-kind").textContent="compensar en especie cuesta "
      +"$"+fmt(a.inKindCost)+" M supuestos; sin clausula el "
      +"CPM efectivo supuesto seria $"
      +fmt(a.effectiveCpmNoClause);
    $("out-sm-expected").textContent="en esperanza supuesta: "
      +"rebate $"+fmt(a.expectedRebate)+" M contra especie $"
      +fmt(a.expectedInKind)+" M; fee retenido esperado "
      +"supuesto $"+fmt(a.expectedFeeRetained)+" M";
    $("out-sm-ladder").textContent=a.ladder.map((r)=>
      fmt(r.pct,0)+" %: rebate $"+fmt(r.rebate)
      +" M, faltan "+fmt(r.shortfall,0)+" M").join(" · ");
  }
  $("sm-pct").addEventListener("input",render);
  render();
}
