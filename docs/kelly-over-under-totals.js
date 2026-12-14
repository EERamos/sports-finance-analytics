"use strict";
/* Kelly over/under de totales (ola 53). SIMULADOR
   etiquetado: lambda supuesto 2,70 supuesto goles
   supuestos, Poisson supuesto; cuotas supuestas over
   supuesto 1,5/2,5/3,5 supuesto 1,35/2,05/3,60
   supuestas, under supuesto 2,5 supuesto 1,85 supuesta.
   Identico a crossover/kelly_over_under_totals.py. */
const KOU_LINES=[["over_1_5",1,true,1.35],
  ["over_2_5",2,true,2.05],["over_3_5",3,true,3.60],
  ["under_2_5",2,false,1.85]];
const KOU_LABELS={over_1_5:"over supuesto 1,5 supuesto",
  over_2_5:"over supuesto 2,5 supuesto",
  over_3_5:"over supuesto 3,5 supuesto",
  under_2_5:"under supuesto 2,5 supuesto"};
const KOU_LADDER=[2.20,2.50,2.70,3.00,3.30];
function kouCdf(lam,k){
  if(!(lam>0)||k<0)
    throw new Error("supuestos fuera de rango");
  let s=0,fact=1;
  for(let i=0;i<=k;i++){
    if(i>0) fact*=i;
    s+=Math.exp(-lam)*Math.pow(lam,i)/fact;}
  return s;}
function kouLine(key,lam){
  const row=KOU_LINES.find((r)=>r[0]===key);
  if(!row) throw new Error("linea supuesta no soportada");
  const cdf=kouCdf(lam,row[1]);
  const prob=row[2]?1-cdf:cdf;
  const odds=row[3],b=odds-1;
  const ev=prob*b-(1-prob);
  return {key,cut:row[1],isOver:row[2],odds,prob,
    evPerUnit:ev,kelly:Math.max(0,ev/b),
    breakevenOdds:1/prob};}
function analyzeKellyOverUnderTotals(lam=2.70){
  if(!(lam>0))
    throw new Error("lambda supuesto positivo");
  const chosen={};
  KOU_LINES.forEach((r)=>{chosen[r[0]]=kouLine(r[0],lam);});
  return {lam,chosen,
    ladder:KOU_LADDER.map((x)=>{
      const row={lam:x};
      KOU_LINES.forEach((r)=>{row[r[0]]=kouLine(r[0],x);});
      return row;})};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeKellyOverUnderTotals};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  function render(){
    const lam=Number($("kou-lambda").value)/100;
    const a=analyzeKellyOverUnderTotals(lam),c=a.chosen;
    $("val-kou-lambda").textContent="lambda supuesto "
      +fmt(lam,2)+" supuesto goles supuestos";
    $("out-kou-main").textContent=KOU_LINES.map((r)=>{
      const t=c[r[0]];
      return KOU_LABELS[r[0]]+" a cuota supuesta "
        +fmt(t.odds,2)+" supuesta: probabilidad supuesta "
        +fmt(t.prob*100,2)+" % supuesta, Kelly supuesto "
        +fmt(t.kelly*100,2)+" % supuesto";}).join(" · ");
    $("out-kou-breakeven").textContent="cuotas supuestas "
      +"de equilibrio supuesto: "+KOU_LINES.map((r)=>
      KOU_LABELS[r[0]]+" "+fmt(c[r[0]].breakevenOdds,3)
      +" supuesta").join(" · ");
    $("out-kou-share").textContent="valor supuesto "
      +"esperado supuesto por unidad supuesta: "
      +KOU_LINES.map((r)=>KOU_LABELS[r[0]]+" "
      +fmt(c[r[0]].evPerUnit,3)+" supuesto").join(" · ");
    $("out-kou-ladder").textContent=a.ladder.map((x)=>
      "lambda supuesto "+fmt(x.lam,2)+" supuesto: Kelly "
      +"supuesto over supuesto 2,5 supuesto "
      +fmt(x.over_2_5.kelly*100,2)+" % supuesto, under "
      +"supuesto "+fmt(x.under_2_5.kelly*100,2)
      +" % supuesto").join(" · ");
  }
  $("kou-lambda").addEventListener("input",render);
  render();
}
