"use strict";
/* Kelly primer goleador (ola 57). SIMULADOR etiquetado:
   lambda supuesto de equipo supuesto 1,55 supuesto,
   lambda supuesto rival supuesto 1,15 supuesto;
   delantero supuesto cuota supuesta 30 % supuesta a
   cuota supuesta 6,50 supuesta, extremo supuesto 20 %
   supuesto a 10,00 supuesta, mediocampista supuesto
   12 % supuesto a 16,00 supuesta, defensa supuesto
   5 % supuesto a 34,00 supuesta. Identico a
   crossover/kelly_first_scorer.py. */
const KFS_TEAM=1.55,KFS_RIVAL=1.15;
const KFS_LINES=[["delantero",0.30,6.50],
  ["extremo",0.20,10.00],["mediocampista",0.12,16.00],
  ["defensa",0.05,34.00]];
const KFS_LADDER=[0.75,0.95,1.15,1.35,1.55];
function kfsProbabilities(teamLambda,rivalLambda){
  if(!(teamLambda>0)||!(rivalLambda>=0))
    throw new Error("lambdas supuestos positivos");
  const total=teamLambda+rivalLambda;
  const anyGoal=1-Math.exp(-total);
  const out={};
  KFS_LINES.forEach((r)=>{
    out[r[0]]=teamLambda*r[1]/total*anyGoal;});
  return out;}
function kfsLine(key,teamLambda,rivalLambda){
  const row=KFS_LINES.find((r)=>r[0]===key);
  if(!row) throw new Error("jugador supuesto no soportado");
  const prob=kfsProbabilities(teamLambda,rivalLambda)[key];
  const odds=row[2],b=odds-1;
  const ev=prob*b-(1-prob);
  return {key,share:row[1],odds,
    playerLambda:teamLambda*row[1],prob,evPerUnit:ev,
    kelly:Math.max(0,ev/b),breakevenOdds:1/prob,
    anytimeProb:1-Math.exp(-teamLambda*row[1])};}
function analyzeKellyFirstScorer(rivalLambda=KFS_RIVAL){
  if(!(rivalLambda>=0))
    throw new Error("lambda supuesto rival supuesto >= 0");
  const chosen={};
  KFS_LINES.forEach((r)=>{
    chosen[r[0]]=kfsLine(r[0],KFS_TEAM,rivalLambda);});
  return {teamLambda:KFS_TEAM,rivalLambda,chosen,
    noGoalProb:Math.exp(-(KFS_TEAM+rivalLambda)),
    ladder:KFS_LADDER.map((x)=>{
      const row={rivalLambda:x};
      KFS_LINES.forEach((r)=>{
        row[r[0]]=kfsLine(r[0],KFS_TEAM,x);});
      return row;})};}

if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeKellyFirstScorer};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  function render(){
    const rival=Number($("kfs-rival").value)/100;
    const a=analyzeKellyFirstScorer(rival),c=a.chosen;
    $("val-kfs-rival").textContent="lambda supuesto de "
      +"rival supuesto "+fmt(rival,2)+" supuesto";
    $("out-kfs-main").textContent=KFS_LINES.map((r)=>{
      const t=c[r[0]];
      return r[0]+" supuesto a cuota supuesta "
        +fmt(t.odds,2)+" supuesta: abre supuesto "
        +fmt(t.prob*100,2)+" % supuesto, Kelly supuesto "
        +fmt(t.kelly*100,2)+" % supuesto";
      }).join(" · ")
      +"; sin gol supuesto "+fmt(a.noGoalProb*100,2)
      +" % supuesto";
    $("out-kfs-breakeven").textContent="cuotas supuestas "
      +"de equilibrio supuesto: "+KFS_LINES.map((r)=>
      r[0]+" supuesto "+fmt(c[r[0]].breakevenOdds,3)
      +" supuesta").join(" · ");
    $("out-kfs-share").textContent="contra marcar supuesto "
      +"en cualquier momento supuesto: "+KFS_LINES.map((r)=>
      r[0]+" supuesto "+fmt(c[r[0]].anytimeProb*100,2)
      +" % supuesto").join(" · ");
    $("out-kfs-ladder").textContent=a.ladder.map((x)=>
      "lambda supuesto rival supuesto "
      +fmt(x.rivalLambda,2)+" supuesto: Kelly supuesto "
      +"delantero supuesto "+fmt(x.delantero.kelly*100,2)
      +" % supuesto, extremo supuesto "
      +fmt(x.extremo.kelly*100,2)+" % supuesto")
      .join(" · ");
  }
  $("kfs-rival").addEventListener("input",render);
  render();
}
