"use strict";
/* Kelly gol en alguna mitad / goal either half
   (ola 69). SIMULADOR etiquetado: basta un gol supuesto
   de cualquier equipo supuesto en alguna mitad
   supuesta (complemento supuesto del 0-0 supuesto);
   lambda supuesto de equipo supuesto 1,55 supuesto,
   lambda supuesto rival supuesto 1,15 supuesto,
   fraccion supuesta de primer tiempo supuesto 45 %
   supuesto; gol supuesto en alguna supuesta a cuota
   supuesta 1,073 supuesta, gol supuesto en ambas
   supuestas a 1,86 supuesta, exactamente una mitad
   supuesta con gol supuesto a 2,60 supuesta, ninguna
   con gol supuesto a 15,2 supuesta.
   Identico a crossover/kelly_goal_either_half.py. */
const KGE_TEAM=1.55,KGE_RIVAL=1.15,KGE_SHARE=0.45;
const KGE_LINES=[["gol_en_alguna",1.073],
  ["gol_en_ambas",1.86],["exactamente_una_con_gol",2.60],
  ["ninguna_con_gol",15.2]];
const KGE_LADDER=[0.35,0.40,0.45,0.50,0.55];
function kgePoisson(lam,k){
  let f=1; for(let i=2;i<=k;i++) f*=i;
  return Math.exp(-lam)*Math.pow(lam,k)/f;}
function kgeProbabilities(teamLambda,rivalLambda,share){
  if(!(teamLambda>0)||!(rivalLambda>=0)
     ||!(share>0&&share<1))
    throw new Error("supuestos positivos, fraccion en (0,1)");
  const out={gol_en_alguna:0,gol_en_ambas:0,
    exactamente_una_con_gol:0,ninguna_con_gol:0};
  for(let a=0;a<15;a++)for(let b=0;b<15;b++){
    const p1=kgePoisson(teamLambda*share,a)
      *kgePoisson(rivalLambda*share,b);
    for(let c=0;c<15;c++)for(let d=0;d<15;d++){
      const p=p1*kgePoisson(teamLambda*(1-share),c)
        *kgePoisson(rivalLambda*(1-share),d);
      const first=a+b>0,second=c+d>0;
      if(first||second) out.gol_en_alguna+=p;
      if(first&&second) out.gol_en_ambas+=p;
      if(first!==second) out.exactamente_una_con_gol+=p;
      if(!first&&!second) out.ninguna_con_gol+=p;}}
  return out;}
function kgeLine(key,share){
  const row=KGE_LINES.find((r)=>r[0]===key);
  if(!row) throw new Error("linea supuesta no soportada");
  const prob=kgeProbabilities(KGE_TEAM,KGE_RIVAL,share)[key];
  const odds=row[1],b=odds-1;
  const ev=prob*b-(1-prob);
  return {key,odds,prob,evPerUnit:ev,
    kelly:Math.max(0,ev/b),breakevenOdds:1/prob};}
function analyzeKellyGoalEitherHalf(share=KGE_SHARE){
  if(!(share>0&&share<1))
    throw new Error("fraccion supuesta en (0,1)");
  const chosen={};
  KGE_LINES.forEach((r)=>{chosen[r[0]]=kgeLine(r[0],share);});
  return {teamLambda:KGE_TEAM,rivalLambda:KGE_RIVAL,
    firstHalfShare:share,chosen,
    all:kgeProbabilities(KGE_TEAM,KGE_RIVAL,share),
    ladder:KGE_LADDER.map((x)=>{
      const row={firstHalfShare:x};
      KGE_LINES.forEach((r)=>{row[r[0]]=kgeLine(r[0],x);});
      return row;})};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeKellyGoalEitherHalf};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  const names={gol_en_alguna:"gol supuesto en alguna mitad supuesta",
    gol_en_ambas:"gol supuesto en ambas mitades supuestas",
    exactamente_una_con_gol:"exactamente una mitad supuesta con gol supuesto",
    ninguna_con_gol:"ninguna mitad supuesta con gol supuesto"};
  function render(){
    const share=Number($("kgeh-share").value)/100;
    const a=analyzeKellyGoalEitherHalf(share),c=a.chosen;
    $("val-kgeh-share").textContent="fraccion supuesta de "
      +"primer tiempo supuesto "+fmt(share*100,0)
      +" % supuesto";
    $("out-kgeh-main").textContent=KGE_LINES.map((r)=>{
      const t=c[r[0]];
      return names[r[0]]+" a cuota supuesta "
        +fmt(t.odds,3)+" supuesta: "
        +fmt(t.prob*100,2)
        +" % supuesto, Kelly supuesto "
        +fmt(t.kelly*100,2)+" % supuesto";
      }).join(" · ");
    $("out-kgeh-breakeven").textContent="cuotas supuestas "
      +"de equilibrio supuesto: "+KGE_LINES.map((r)=>
      names[r[0]]+" "+fmt(c[r[0]].breakevenOdds,3)
      +" supuesta").join(" · ");
    $("out-kgeh-share").textContent="gol supuesto en "
      +"alguna mitad supuesta no se mueve supuesto con la "
      +"fraccion supuesta de primer tiempo supuesto (solo "
      +"depende supuesto del lambda supuesto total "
      +"supuesto); ambas supuestas es maxima supuesta al "
      +"50 % supuesto";
    $("out-kgeh-ladder").textContent=a.ladder.map((x)=>
      "fraccion supuesta "+fmt(x.firstHalfShare*100,0)
      +" % supuesto: Kelly supuesto gol "
      +"supuesto en alguna supuesta "
      +fmt(x.gol_en_alguna.kelly*100,2)
      +" % supuesto, gol supuesto en ambas supuestas "
      +fmt(x.gol_en_ambas.kelly*100,2)+" % supuesto")
      .join(" · ");
  }
  $("kgeh-share").addEventListener("input",render);
  render();
}
