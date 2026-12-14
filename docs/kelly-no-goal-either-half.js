"use strict";
/* Kelly sin gol en ninguna mitad / no goal either half
   (ola 70). SIMULADOR etiquetado: ninguna mitad
   supuesta con gol supuesto (el 0-0 supuesto, NO
   supuesto de gol supuesto en alguna supuesta);
   lambda supuesto de equipo supuesto 1,55 supuesto,
   lambda supuesto rival supuesto 1,15 supuesto,
   fraccion supuesta de primer tiempo supuesto 45 %
   supuesto; sin gol supuesto en ninguna supuesta a cuota
   supuesta 15,4 supuesta, gol supuesto en alguna
   supuesta a 1,073 supuesta, exactamente una mitad
   supuesta con gol supuesto a 2,60 supuesta, gol
   supuesto en ambas supuestas a 1,86 supuesta.
   Identico a crossover/kelly_no_goal_either_half.py. */
const KNG_TEAM=1.55,KNG_RIVAL=1.15,KNG_SHARE=0.45;
const KNG_LINES=[["sin_gol_en_ninguna",15.4],
  ["gol_en_alguna",1.073],["exactamente_una_con_gol",2.60],
  ["gol_en_ambas",1.86]];
const KNG_LADDER=[0.35,0.40,0.45,0.50,0.55];
function kngPoisson(lam,k){
  let f=1; for(let i=2;i<=k;i++) f*=i;
  return Math.exp(-lam)*Math.pow(lam,k)/f;}
function kngProbabilities(teamLambda,rivalLambda,share){
  if(!(teamLambda>0)||!(rivalLambda>=0)
     ||!(share>0&&share<1))
    throw new Error("supuestos positivos, fraccion en (0,1)");
  const out={sin_gol_en_ninguna:0,gol_en_alguna:0,
    exactamente_una_con_gol:0,gol_en_ambas:0};
  for(let a=0;a<15;a++)for(let b=0;b<15;b++){
    const p1=kngPoisson(teamLambda*share,a)
      *kngPoisson(rivalLambda*share,b);
    for(let c=0;c<15;c++)for(let d=0;d<15;d++){
      const p=p1*kngPoisson(teamLambda*(1-share),c)
        *kngPoisson(rivalLambda*(1-share),d);
      const first=a+b>0,second=c+d>0;
      if(first||second) out.gol_en_alguna+=p;
      if(first&&second) out.gol_en_ambas+=p;
      if(first!==second) out.exactamente_una_con_gol+=p;
      if(!first&&!second) out.sin_gol_en_ninguna+=p;}}
  return out;}
function kngLine(key,share){
  const row=KNG_LINES.find((r)=>r[0]===key);
  if(!row) throw new Error("linea supuesta no soportada");
  const prob=kngProbabilities(KNG_TEAM,KNG_RIVAL,share)[key];
  const odds=row[1],b=odds-1;
  const ev=prob*b-(1-prob);
  return {key,odds,prob,evPerUnit:ev,
    kelly:Math.max(0,ev/b),breakevenOdds:1/prob};}
function analyzeKellyNoGoalEitherHalf(share=KNG_SHARE){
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
  module.exports={analyzeKellyNoGoalEitherHalf};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  const names={sin_gol_en_ninguna:"sin gol supuesto en ninguna mitad supuesta",
    gol_en_alguna:"gol supuesto en alguna mitad supuesta",
    exactamente_una_con_gol:"exactamente una mitad supuesta con gol supuesto",
    gol_en_ambas:"gol supuesto en ambas mitades supuestas"};
  function render(){
    const share=Number($("knge-share").value)/100;
    const a=analyzeKellyNoGoalEitherHalf(share),c=a.chosen;
    $("val-knge-share").textContent="fraccion supuesta de "
      +"primer tiempo supuesto "+fmt(share*100,0)
      +" % supuesto";
    $("out-knge-main").textContent=KNG_LINES.map((r)=>{
      const t=c[r[0]];
      return names[r[0]]+" a cuota supuesta "
        +fmt(t.odds,3)+" supuesta: "
        +fmt(t.prob*100,2)
        +" % supuesto, Kelly supuesto "
        +fmt(t.kelly*100,2)+" % supuesto";
      }).join(" · ");
    $("out-knge-breakeven").textContent="cuotas supuestas "
      +"de equilibrio supuesto: "+KNG_LINES.map((r)=>
      names[r[0]]+" "+fmt(c[r[0]].breakevenOdds,3)
      +" supuesta").join(" · ");
    $("out-knge-share").textContent="sin gol supuesto en "
      +"ninguna mitad supuesta no se mueve supuesto con la "
      +"fraccion supuesta de primer tiempo supuesto (solo "
      +"depende supuesto del lambda supuesto total "
      +"supuesto); ambas supuestas es maxima supuesta al "
      +"50 % supuesto";
    $("out-knge-ladder").textContent=a.ladder.map((x)=>
      "fraccion supuesta "+fmt(x.firstHalfShare*100,0)
      +" % supuesto: Kelly supuesto sin gol "
      +"supuesto en ninguna supuesta "
      +fmt(x.sin_gol_en_ninguna.kelly*100,2)
      +" % supuesto, gol supuesto en ambas supuestas "
      +fmt(x.gol_en_ambas.kelly*100,2)+" % supuesto")
      .join(" · ");
  }
  $("knge-share").addEventListener("input",render);
  render();
}
