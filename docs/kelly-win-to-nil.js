"use strict";
/* Kelly ganar a cero / win to nil (ola 60).
   SIMULADOR etiquetado: lambda supuesto de equipo
   supuesto 1,55 supuesto, lambda supuesto rival
   supuesto 1,15 supuesto; local supuesto a cero
   supuesto a cuota supuesta 4,30 supuesta, visitante
   supuesto a 6,60 supuesta, cualquiera supuesto a
   2,62 supuesta, ninguno supuesto a 1,68 supuesta.
   Identico a crossover/kelly_win_to_nil.py. */
const KWN_TEAM=1.55,KWN_RIVAL=1.15;
const KWN_LINES=[["local",4.30],["visitante",6.60],
  ["cualquiera",2.62],["ninguno",1.68]];
const KWN_LADDER=[0.75,0.95,1.15,1.35,1.55];
function kwnProbabilities(teamLambda,rivalLambda){
  if(!(teamLambda>0)||!(rivalLambda>=0))
    throw new Error("lambdas supuestos positivos");
  const local=(1-Math.exp(-teamLambda))
    *Math.exp(-rivalLambda);
  const visitante=(1-Math.exp(-rivalLambda))
    *Math.exp(-teamLambda);
  return {local,visitante,
    cualquiera:local+visitante,
    ninguno:1-local-visitante};}
function kwnLine(key,teamLambda,rivalLambda){
  const row=KWN_LINES.find((r)=>r[0]===key);
  if(!row) throw new Error("linea supuesta no soportada");
  const prob=kwnProbabilities(teamLambda,rivalLambda)[key];
  const odds=row[1],b=odds-1;
  const ev=prob*b-(1-prob);
  return {key,odds,prob,evPerUnit:ev,
    kelly:Math.max(0,ev/b),breakevenOdds:1/prob};}
function analyzeKellyWinToNil(rivalLambda=KWN_RIVAL){
  if(!(rivalLambda>=0))
    throw new Error("lambda supuesto rival supuesto >= 0");
  const chosen={};
  KWN_LINES.forEach((r)=>{
    chosen[r[0]]=kwnLine(r[0],KWN_TEAM,rivalLambda);});
  return {teamLambda:KWN_TEAM,rivalLambda,chosen,
    noGoalProb:Math.exp(-(KWN_TEAM+rivalLambda)),
    cleanSheetLocal:Math.exp(-rivalLambda),
    ladder:KWN_LADDER.map((x)=>{
      const row={rivalLambda:x};
      KWN_LINES.forEach((r)=>{
        row[r[0]]=kwnLine(r[0],KWN_TEAM,x);});
      return row;})};}

if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeKellyWinToNil};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  function render(){
    const rival=Number($("kwn-rival").value)/100;
    const a=analyzeKellyWinToNil(rival),c=a.chosen;
    $("val-kwn-rival").textContent="lambda supuesto de "
      +"rival supuesto "+fmt(rival,2)+" supuesto";
    $("out-kwn-main").textContent=KWN_LINES.map((r)=>{
      const t=c[r[0]];
      return r[0]+" supuesto a cuota supuesta "
        +fmt(t.odds,2)+" supuesta: ganar supuesto a "
        +"cero supuesto "+fmt(t.prob*100,2)
        +" % supuesto, Kelly supuesto "
        +fmt(t.kelly*100,2)+" % supuesto";
      }).join(" · ");
    $("out-kwn-breakeven").textContent="cuotas supuestas "
      +"de equilibrio supuesto: "+KWN_LINES.map((r)=>
      r[0]+" supuesto "+fmt(c[r[0]].breakevenOdds,3)
      +" supuesta").join(" · ");
    $("out-kwn-share").textContent="el 0-0 supuesto ("
      +fmt(a.noGoalProb*100,2)+" % supuesto) ya no paga "
      +"supuesto: la porteria supuesta local supuesta es "
      +fmt(a.cleanSheetLocal*100,2)+" % supuesto, ganar "
      +"supuesto a cero supuesto es menos supuesto";
    $("out-kwn-ladder").textContent=a.ladder.map((x)=>
      "lambda supuesto rival supuesto "
      +fmt(x.rivalLambda,2)+" supuesto: Kelly supuesto "
      +"local supuesto "+fmt(x.local.kelly*100,2)
      +" % supuesto, ninguno supuesto "
      +fmt(x.ninguno.kelly*100,2)+" % supuesto")
      .join(" · ");
  }
  $("kwn-rival").addEventListener("input",render);
  render();
}
