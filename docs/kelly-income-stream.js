"use strict";
/* Kelly con ingresos/capital humano (ola 29). SIMULACIÓN
   etiquetada: p, cuota e ingreso supuestos.
   Idéntico a crossover/kelly_income_stream.py. */
const KIS_LADDER_H=[0,0.5,1,2,5,9];
function kisKelly(p=0.55,odds=2.0){
  if(!(p>0&&p<1)||odds<=1) throw new Error("supuestos");
  const b=odds-1; return (b*p-(1-p))/b;}
function kisGrowth(f,incomeRatio,p=0.55,odds=2.0){
  if(incomeRatio<0||f<0||1-f+incomeRatio<=0)
    throw new Error("supuestos");
  const b=odds-1;
  return p*Math.log(1+b*f+incomeRatio)
    +(1-p)*Math.log(1-f+incomeRatio);}
function analyzeKellyIncomeStream(incomeRatio=0.05,humanRatio=1.0){
  if(incomeRatio<0||humanRatio<0) throw new Error("supuestos");
  const fNaive=Math.max(0,kisKelly());
  const fStar=fNaive*(1+incomeRatio);
  const fLiquid=fNaive*(1+humanRatio);
  return {incomeRatio,humanRatio,fNaive,fStar,
    growthStar:kisGrowth(fStar,incomeRatio),
    growthNaive:kisGrowth(fNaive,incomeRatio),
    fOfLiquid:fLiquid,fCapped:Math.min(fLiquid,1),
    liquidityBinds:fLiquid>1,
    humanRatioFullLiquid:1/fNaive-1,
    ladder:KIS_LADDER_H.map((h)=>{
      const frac=fNaive*(1+h);
      return {humanRatio:h,fOfLiquid:frac,
        fCapped:Math.min(frac,1),liquidityBinds:frac>1};})};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeKellyIncomeStream,kisKelly,kisGrowth,
    KIS_LADDER_H};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  function render(){
    const y=Number($("kis-income").value)/100;
    $("val-kis-income").textContent="y = "+fmt(y*100,0)
      +" % supuesto del bankroll por periodo";
    const a=analyzeKellyIncomeStream(y,1.0);
    $("out-kis-main").textContent="f* = "+fmt(a.fStar*100)
      +" % del bankroll líquido contra Kelly ingenuo "
      +fmt(a.fNaive*100)+" % (identidad f* = f·(1+y))";
    $("out-kis-growth").textContent="crecimiento log por periodo "
      +fmt(a.growthStar*100,3)+" % contra "
      +fmt(a.growthNaive*100,3)+" % apostando el ingenuo";
    $("out-kis-human").textContent="capitalizando el flujo: con "
      +"capital humano supuesto H/B = 1, el stake es "
      +fmt(a.fOfLiquid*100,0)+" % del líquido (sigue 10 % de la "
      +"riqueza total); con H/B = "+fmt(a.humanRatioFullLiquid,0)
      +" sería el 100 % del líquido y manda la liquidez";
    $("out-kis-ladder").textContent=a.ladder.map((r)=>
      "H/B "+fmt(r.humanRatio,1)+": "+fmt(r.fOfLiquid*100,0)
      +" % del líquido").join(" · ");
  }
  $("kis-income").addEventListener("input",render);
  render();
}
