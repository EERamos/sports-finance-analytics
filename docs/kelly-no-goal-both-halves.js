"use strict";
/* Kelly sin gol en ambas mitades / no goal both halves
   (ola 68). SIMULADOR etiquetado: el NO supuesto del
   mercado supuesto gol supuesto en ambas supuestas
   (basta una mitad supuesta sin gol supuesto); lambda
   supuesto de equipo supuesto 1,55 supuesto, lambda
   supuesto rival supuesto 1,15 supuesto, fraccion
   supuesta de primer tiempo supuesto 45 % supuesto; sin
   gol supuesto en ambas supuestas a cuota supuesta 2,25
   supuesta, gol supuesto en ambas supuestas a 1,86
   supuesta, exactamente una mitad supuesta sin gol
   supuesto a 2,60 supuesta, ambas mitades supuestas sin
   gol supuesto a 15,2 supuesta.
   Identico a crossover/kelly_no_goal_both_halves.py. */
const KNG_TEAM=1.55,KNG_RIVAL=1.15,KNG_SHARE=0.45;
const KNG_LINES=[["sin_gol_en_ambas",2.25],
  ["gol_en_ambas",1.86],["exactamente_una_sin_gol",2.60],
  ["ambas_sin_gol",15.2]];
const KNG_LADDER=[0.35,0.40,0.45,0.50,0.55];
function kngPoisson(lam,k){
  let f=1; for(let i=2;i<=k;i++) f*=i;
  return Math.exp(-lam)*Math.pow(lam,k)/f;}
function kngProbabilities(teamLambda,rivalLambda,share){
  if(!(teamLambda>0)||!(rivalLambda>=0)
     ||!(share>0&&share<1))
    throw new Error("supuestos positivos, fraccion en (0,1)");
  const out={sin_gol_en_ambas:0,gol_en_ambas:0,
    exactamente_una_sin_gol:0,ambas_sin_gol:0};
  for(let a=0;a<15;a++)for(let b=0;b<15;b++){
    const p1=kngPoisson(teamLambda*share,a)
      *kngPoisson(rivalLambda*share,b);
    for(let c=0;c<15;c++)for(let d=0;d<15;d++){
      const p=p1*kngPoisson(teamLambda*(1-share),c)
        *kngPoisson(rivalLambda*(1-share),d);
      const first=a+b>0,second=c+d>0;
      if(!(first&&second)) out.sin_gol_en_ambas+=p;
      if(first&&second) out.gol_en_ambas+=p;
      if(first!==second) out.exactamente_una_sin_gol+=p;
      if(!first&&!second) out.ambas_sin_gol+=p;}}
  return out;}
function kngLine(key,share){
  const row=KNG_LINES.find((r)=>r[0]===key);
  if(!row) throw new Error("linea supuesta no soportada");
  const prob=kngProbabilities(KNG_TEAM,KNG_RIVAL,share)[key];
  const odds=row[1],b=odds-1;
  const ev=prob*b-(1-prob);
  return {key,odds,prob,evPerUnit:ev,
    kelly:Math.max(0,ev/b),breakevenOdds:1/prob};}
function analyzeKellyNoGoalBothHalves(share=KNG_SHARE){
  if(!(share>0&&share<1))
    throw new Error("fraccion supuesta en (0,1)");
  const chosen={};
  KNG_LINES.forEach((r)=>{chosen[r[0]]=kngLine(r[0],share);});
  return {teamLambda:KNG_TEAM,rivalLambda:KNG_RIVAL,
    firstHalfShare:share,chosen,
    all:kngProbabilities(KNG_TEAM,KNG_RIVAL,share),
    ladder:KNG_LADDER.map((x)=>{
      const row={firstHalfShare:x};
      KNG_LINES.forEach((r)=>{row[r[0]]=kngLine(r[0],x);});
      return row;})};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeKellyNoGoalBothHalves};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  const names={sin_gol_en_ambas:"sin gol supuesto en ambas mitades supuestas (el NO supuesto)",
    gol_en_ambas:"gol supuesto en ambas mitades supuestas",
    exactamente_una_sin_gol:"exactamente una mitad supuesta sin gol supuesto",
    ambas_sin_gol:"ambas mitades supuestas sin gol supuesto"};
  function render(){
    const share=Number($("kngh-share").value)/100;
    const a=analyzeKellyNoGoalBothHalves(share),c=a.chosen;
    $("val-kngh-share").textContent="fraccion supuesta de "
      +"primer tiempo supuesto "+fmt(share*100,0)
      +" % supuesto";
    $("out-kngh-main").textContent=KNG_LINES.map((r)=>{
      const t=c[r[0]];
      return names[r[0]]+" a cuota supuesta "
        +fmt(t.odds,3)+" supuesta: "
        +fmt(t.prob*100,2)
        +" % supuesto, Kelly supuesto "
        +fmt(t.kelly*100,2)+" % supuesto";
      }).join(" · ");
    $("out-kngh-breakeven").textContent="cuotas supuestas "
      +"de equilibrio supuesto: "+KNG_LINES.map((r)=>
      names[r[0]]+" "+fmt(c[r[0]].breakevenOdds,3)
      +" supuesta").join(" · ");
    $("out-kngh-share").textContent="sin gol supuesto en "
      +"ambas mitades supuestas (el NO supuesto) es minimo "
      +"supuesto al 50 % supuesto; ambas mitades "
      +"supuestas sin gol supuesto no se mueve supuesto "
      +"con la fraccion supuesta";
    $("out-kngh-ladder").textContent=a.ladder.map((x)=>
      "fraccion supuesta "+fmt(x.firstHalfShare*100,0)
      +" % supuesto: Kelly supuesto sin gol "
      +"supuesto en ambas supuestas "
      +fmt(x.sin_gol_en_ambas.kelly*100,2)
      +" % supuesto, gol supuesto en ambas supuestas "
      +fmt(x.gol_en_ambas.kelly*100,2)+" % supuesto")
      .join(" · ");
  }
  $("kngh-share").addEventListener("input",render);
  render();
}
