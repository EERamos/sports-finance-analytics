"use strict";
/* Kelly goleador en cualquier momento (ola 56). SIMULADOR
   etiquetado: lambda supuesto de equipo supuesto 1,55
   supuesto; delantero supuesto cuota supuesta 30 %
   supuesta a cuota supuesta 2,70 supuesta, extremo
   supuesto 20 % supuesto a 4,00 supuesta,
   mediocampista supuesto 12 % supuesto a 6,50 supuesta,
   defensa supuesto 5 % supuesto a 13,00 supuesta.
   Identico a crossover/kelly_anytime_scorer.py. */
const KAS_LINES=[["delantero",0.30,2.70],
  ["extremo",0.20,4.00],["mediocampista",0.12,6.50],
  ["defensa",0.05,13.00]];
const KAS_LADDER=[1.15,1.35,1.55,1.75,1.95];
function kasProbabilities(teamLambda){
  if(!(teamLambda>0))
    throw new Error("lambda supuesto positivo");
  const out={};
  KAS_LINES.forEach((r)=>{
    out[r[0]]=1-Math.exp(-teamLambda*r[1]);});
  return out;}
function kasLine(key,teamLambda){
  const row=KAS_LINES.find((r)=>r[0]===key);
  if(!row) throw new Error("jugador supuesto no soportado");
  const prob=kasProbabilities(teamLambda)[key];
  const odds=row[2],b=odds-1;
  const ev=prob*b-(1-prob);
  return {key,share:row[1],odds,
    playerLambda:teamLambda*row[1],prob,evPerUnit:ev,
    kelly:Math.max(0,ev/b),breakevenOdds:1/prob};}
function analyzeKellyAnytimeScorer(teamLambda=1.55){
  if(!(teamLambda>0))
    throw new Error("lambda supuesto positivo");
  const chosen={};
  KAS_LINES.forEach((r)=>{
    chosen[r[0]]=kasLine(r[0],teamLambda);});
  return {teamLambda,chosen,
    ladder:KAS_LADDER.map((x)=>{
      const row={teamLambda:x};
      KAS_LINES.forEach((r)=>{
        row[r[0]]=kasLine(r[0],x);});
      return row;})};}

if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeKellyAnytimeScorer};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  function render(){
    const lam=Number($("kas-lambda").value)/100;
    const a=analyzeKellyAnytimeScorer(lam),c=a.chosen;
    $("val-kas-lambda").textContent="lambda supuesto de "
      +"equipo supuesto "+fmt(lam,2)+" supuesto";
    $("out-kas-main").textContent=KAS_LINES.map((r)=>{
      const t=c[r[0]];
      return r[0]+" supuesto a cuota supuesta "
        +fmt(t.odds,2)+" supuesta: marca supuesto "
        +fmt(t.prob*100,2)+" % supuesto, Kelly supuesto "
        +fmt(t.kelly*100,2)+" % supuesto";
      }).join(" · ");
    $("out-kas-breakeven").textContent="cuotas supuestas "
      +"de equilibrio supuesto: "+KAS_LINES.map((r)=>
      r[0]+" supuesto "+fmt(c[r[0]].breakevenOdds,3)
      +" supuesta").join(" · ");
    $("out-kas-share").textContent="lambda supuesto de "
      +"jugador supuesto y valor supuesto esperado "
      +"supuesto por unidad supuesta: "+KAS_LINES.map((r)=>
      r[0]+" supuesto "+fmt(c[r[0]].playerLambda,3)
      +" supuesto, "+fmt(c[r[0]].evPerUnit,3)
      +" supuesto").join(" · ");
    $("out-kas-ladder").textContent=a.ladder.map((x)=>
      "lambda supuesto de equipo supuesto "
      +fmt(x.teamLambda,2)+" supuesto: Kelly supuesto "
      +"delantero supuesto "+fmt(x.delantero.kelly*100,2)
      +" % supuesto, extremo supuesto "
      +fmt(x.extremo.kelly*100,2)+" % supuesto")
      .join(" · ");
  }
  $("kas-lambda").addEventListener("input",render);
  render();
}
