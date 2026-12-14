"use strict";
/* Kelly empate / draw (ola 61).
   SIMULADOR etiquetado: lambda supuesto de equipo
   supuesto 1,55 supuesto, lambda supuesto rival
   supuesto 1,15 supuesto; empate supuesto a cuota
   supuesta 4,10 supuesta, empate supuesto con goles
   supuestos a 5,80 supuesta, 1-1 supuesto a 8,80
   supuesta, sin empate supuesto a 1,34 supuesta.
   Identico a crossover/kelly_draw.py. */
const KD_TEAM=1.55,KD_RIVAL=1.15;
const KD_LINES=[["empate",4.10],
  ["empate_con_goles",5.80],["uno_uno",8.80],
  ["sin_empate",1.34]];
const KD_LADDER=[0.75,0.95,1.15,1.35,1.55];
function kdPoisson(lam,k){
  let f=1; for(let i=2;i<=k;i++) f*=i;
  return Math.exp(-lam)*Math.pow(lam,k)/f;}
function kdProbabilities(teamLambda,rivalLambda){
  if(!(teamLambda>0)||!(rivalLambda>=0))
    throw new Error("lambdas supuestos positivos");
  let empate=0;
  for(let k=0;k<30;k++)
    empate+=kdPoisson(teamLambda,k)
      *kdPoisson(rivalLambda,k);
  const ceroCero=Math.exp(-(teamLambda+rivalLambda));
  return {empate,
    empate_con_goles:empate-ceroCero,
    uno_uno:kdPoisson(teamLambda,1)
      *kdPoisson(rivalLambda,1),
    sin_empate:1-empate};}
function kdLine(key,teamLambda,rivalLambda){
  const row=KD_LINES.find((r)=>r[0]===key);
  if(!row) throw new Error("linea supuesta no soportada");
  const prob=kdProbabilities(teamLambda,rivalLambda)[key];
  const odds=row[1],b=odds-1;
  const ev=prob*b-(1-prob);
  return {key,odds,prob,evPerUnit:ev,
    kelly:Math.max(0,ev/b),breakevenOdds:1/prob};}
function analyzeKellyDraw(rivalLambda=KD_RIVAL){
  if(!(rivalLambda>=0))
    throw new Error("lambda supuesto rival supuesto >= 0");
  const chosen={};
  KD_LINES.forEach((r)=>{
    chosen[r[0]]=kdLine(r[0],KD_TEAM,rivalLambda);});
  return {teamLambda:KD_TEAM,rivalLambda,chosen,
    noGoalProb:Math.exp(-(KD_TEAM+rivalLambda)),
    ladder:KD_LADDER.map((x)=>{
      const row={rivalLambda:x};
      KD_LINES.forEach((r)=>{
        row[r[0]]=kdLine(r[0],KD_TEAM,x);});
      return row;})};}

if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeKellyDraw};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  const names={empate:"empate supuesto",
    empate_con_goles:"empate supuesto con goles supuestos",
    uno_uno:"1-1 supuesto",
    sin_empate:"sin empate supuesto"};
  function render(){
    const rival=Number($("kd-rival").value)/100;
    const a=analyzeKellyDraw(rival),c=a.chosen;
    $("val-kd-rival").textContent="lambda supuesto de "
      +"rival supuesto "+fmt(rival,2)+" supuesto";
    $("out-kd-main").textContent=KD_LINES.map((r)=>{
      const t=c[r[0]];
      return names[r[0]]+" a cuota supuesta "
        +fmt(t.odds,2)+" supuesta: "
        +fmt(t.prob*100,2)
        +" % supuesto, Kelly supuesto "
        +fmt(t.kelly*100,2)+" % supuesto";
      }).join(" · ");
    $("out-kd-breakeven").textContent="cuotas supuestas "
      +"de equilibrio supuesto: "+KD_LINES.map((r)=>
      names[r[0]]+" "+fmt(c[r[0]].breakevenOdds,3)
      +" supuesta").join(" · ");
    $("out-kd-share").textContent="el 0-0 supuesto ("
      +fmt(a.noGoalProb*100,2)+" % supuesto) vive "
      +"supuesto dentro del empate supuesto total "
      +"supuesto, no del empate supuesto con goles "
      +"supuestos";
    $("out-kd-ladder").textContent=a.ladder.map((x)=>
      "lambda supuesto rival supuesto "
      +fmt(x.rivalLambda,2)+" supuesto: Kelly supuesto "
      +"empate supuesto "+fmt(x.empate.kelly*100,2)
      +" % supuesto, con goles supuestos "
      +fmt(x.empate_con_goles.kelly*100,2)+" % supuesto")
      .join(" · ");
  }
  $("kd-rival").addEventListener("input",render);
  render();
}
