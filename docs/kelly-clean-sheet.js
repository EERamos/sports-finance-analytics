"use strict";
/* Kelly porteria a cero / clean sheet (ola 59).
   SIMULADOR etiquetado: lambda supuesto de equipo
   supuesto 1,55 supuesto, lambda supuesto rival
   supuesto 1,15 supuesto; local supuesto a cero
   supuesto a cuota supuesta 3,30 supuesta, visitante
   supuesto a 4,90 supuesta, ambas supuestas a 15,50
   supuesta, ninguna supuesta a 1,88 supuesta. Identico
   a crossover/kelly_clean_sheet.py. */
const KCS_TEAM=1.55,KCS_RIVAL=1.15;
const KCLS_LINES=[["local",3.30],["visitante",4.90],
  ["ambas",15.50],["ninguna",1.88]];
const KCLS_LADDER=[0.75,0.95,1.15,1.35,1.55];
function kclsProbabilities(teamLambda,rivalLambda){
  if(!(teamLambda>0)||!(rivalLambda>=0))
    throw new Error("lambdas supuestos positivos");
  const local=Math.exp(-rivalLambda);
  const visitante=Math.exp(-teamLambda);
  return {local,visitante,ambas:local*visitante,
    ninguna:(1-local)*(1-visitante)};}
function kclsLine(key,teamLambda,rivalLambda){
  const row=KCLS_LINES.find((r)=>r[0]===key);
  if(!row) throw new Error("linea supuesta no soportada");
  const prob=kclsProbabilities(teamLambda,rivalLambda)[key];
  const odds=row[1],b=odds-1;
  const ev=prob*b-(1-prob);
  return {key,odds,prob,evPerUnit:ev,
    kelly:Math.max(0,ev/b),breakevenOdds:1/prob};}
function analyzeKellyCleanSheet(rivalLambda=KCS_RIVAL){
  if(!(rivalLambda>=0))
    throw new Error("lambda supuesto rival supuesto >= 0");
  const chosen={};
  KCLS_LINES.forEach((r)=>{
    chosen[r[0]]=kclsLine(r[0],KCS_TEAM,rivalLambda);});
  return {teamLambda:KCS_TEAM,rivalLambda,chosen,
    noGoalProb:Math.exp(-(KCS_TEAM+rivalLambda)),
    ladder:KCLS_LADDER.map((x)=>{
      const row={rivalLambda:x};
      KCLS_LINES.forEach((r)=>{
        row[r[0]]=kclsLine(r[0],KCS_TEAM,x);});
      return row;})};}

if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeKellyCleanSheet};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  function render(){
    const rival=Number($("kpc-rival").value)/100;
    const a=analyzeKellyCleanSheet(rival),c=a.chosen;
    $("val-kpc-rival").textContent="lambda supuesto de "
      +"rival supuesto "+fmt(rival,2)+" supuesto";
    $("out-kpc-main").textContent=KCLS_LINES.map((r)=>{
      const t=c[r[0]];
      return r[0]+" supuesto a cuota supuesta "
        +fmt(t.odds,2)+" supuesta: porteria supuesta "
        +"a cero supuesta "+fmt(t.prob*100,2)
        +" % supuesto, Kelly supuesto "
        +fmt(t.kelly*100,2)+" % supuesto";
      }).join(" · ");
    $("out-kpc-breakeven").textContent="cuotas supuestas "
      +"de equilibrio supuesto: "+KCLS_LINES.map((r)=>
      r[0]+" supuesto "+fmt(c[r[0]].breakevenOdds,3)
      +" supuesta").join(" · ");
    $("out-kpc-share").textContent="ambas supuestas a "
      +"cero supuesto es el 0-0 supuesto ("
      +fmt(a.noGoalProb*100,2)+" % supuesto) y vive "
      +"supuesta dentro de las dos porterias supuestas: "
      +"los Kelly supuestos no se suman supuestos";
    $("out-kpc-ladder").textContent=a.ladder.map((x)=>
      "lambda supuesto rival supuesto "
      +fmt(x.rivalLambda,2)+" supuesto: Kelly supuesto "
      +"local supuesto "+fmt(x.local.kelly*100,2)
      +" % supuesto, ninguna supuesta "
      +fmt(x.ninguna.kelly*100,2)+" % supuesto")
      .join(" · ");
  }
  $("kpc-rival").addEventListener("input",render);
  render();
}
