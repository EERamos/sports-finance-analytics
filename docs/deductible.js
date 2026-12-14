"use strict";
/* Deducible óptimo para un equipo (ola 18). ILUSTRATIVO:
   pérdida anual discreta SUPUESTA en $M (0: 80 %, 5: 12 %,
   20: 6 %, 60: 2 %), prima=(1+recargo)·E[máx(pérdida−d,0)],
   d elegido por equivalente cierto CRRA. Ningún equipo ni
   prima real. Idéntico a crossover/deductible.py. */
const DED_SCENARIOS=[[0.8,0],[0.12,5],[0.06,20],[0.02,60]];
const DED_GRID=[0,2.5,5,10,15,20,30,40,60];
function dedCe(outcomes,gamma){
  if(gamma===0)return outcomes.reduce((s,[p,w])=>s+p*w,0);
  if(gamma===1)return Math.exp(
    outcomes.reduce((s,[p,w])=>s+p*Math.log(w),0));
  return Math.pow(outcomes.reduce(
    (s,[p,w])=>s+p*Math.pow(w,1-gamma),0),1/(1-gamma));}
function analyzeDeductible(loading=0.3,gamma=2,wealth=200){
  if(loading<0||gamma<0||wealth<=60)throw new Error("rango");
  const rows=DED_GRID.map((d)=>{
    const expInd=DED_SCENARIOS.reduce(
      (s,[p,l])=>s+p*Math.max(l-d,0),0);
    const premium=(1+loading)*expInd;
    const expRet=DED_SCENARIOS.reduce(
      (s,[p,l])=>s+p*Math.min(l,d),0);
    const ce=dedCe(DED_SCENARIOS.map(
      ([p,l])=>[p,wealth-premium-Math.min(l,d)]),gamma);
    return {deductible:d,premium,expectedRetained:expRet,
      expectedTotalCost:premium+expRet,certaintyEquivalent:ce};});
  const best=rows.reduce((a,b)=>
    b.certaintyEquivalent>a.certaintyEquivalent?b:a);
  return {rows,best,
    expectedLoss:DED_SCENARIOS.reduce((s,[p,l])=>s+p*l,0),
    fullCoverage:rows[0],noInsurance:rows[rows.length-1],
    ceGainVsFull:best.certaintyEquivalent
      -rows[0].certaintyEquivalent};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeDeductible};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=1)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  function render(){
    const loading=Number($("de-loading").value)/100;
    const gamma=Number($("de-gamma").value)/10;
    const wealth=Number($("de-wealth").value);
    $("val-de-loading").textContent=fmt(loading*100,0)+" %";
    $("val-de-gamma").textContent="γ = "+fmt(gamma,1);
    $("val-de-wealth").textContent="$"+fmt(wealth,0)+" M";
    const a=analyzeDeductible(loading,gamma,wealth);
    $("out-de-best").textContent="d = $"+fmt(a.best.deductible,0)
      +" M · prima $"+fmt(a.best.premium,2)+" M";
    $("out-de-ce").textContent="CE $"
      +fmt(a.best.certaintyEquivalent,2)+" M vs $"
      +fmt(a.fullCoverage.certaintyEquivalent,2)
      +" M cobertura total";
    $("out-de-rows").textContent=a.rows.map((r)=>
      "d "+fmt(r.deductible,r.deductible%1?1:0)+": prima "+fmt(r.premium,2)
      +" CE "+fmt(r.certaintyEquivalent,1)).join(" · ");
    $("out-de-loss").textContent="pérdida esperada supuesta $"
      +fmt(a.expectedLoss,1)+" M/año";
  }
  ["de-loading","de-gamma","de-wealth"].forEach((id)=>
    $(id).addEventListener("input",render));
  render();
}
