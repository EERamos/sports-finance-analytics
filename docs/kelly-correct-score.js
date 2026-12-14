"use strict";
/* Kelly marcador exacto (ola 55). SIMULADOR etiquetado:
   lambda supuesto local supuesto 1,55 supuesto,
   visitante supuesto 1,15 supuesto, Poisson supuesto
   independiente supuesto; cuotas supuestas 1-0
   supuesto 10,50 supuesta, 2-1 supuesto 11,50 supuesta,
   1-1 supuesto 8,00 supuesta, 2-0 supuesto 13,00
   supuesta, 0-0 supuesto 15,50 supuesta. Identico a
   crossover/kelly_correct_score.py. */
const KCS_LINES=[["1-0",1,0,10.50],["2-1",2,1,11.50],
  ["1-1",1,1,8.00],["2-0",2,0,13.00],["0-0",0,0,15.50]];
const KCS_AWAY=1.15,KCSC_LADDER=[1.15,1.35,1.55,1.75,1.95];
function kcsPmf(lam,k){
  let fact=1;
  for(let i=2;i<=k;i++) fact*=i;
  return Math.exp(-lam)*Math.pow(lam,k)/fact;}
function kcsProbabilities(lamHome,lamAway=KCS_AWAY){
  if(!(lamHome>0)||!(lamAway>0))
    throw new Error("lambdas supuestos positivos");
  const out={};
  KCS_LINES.forEach((r)=>{
    out[r[0]]=kcsPmf(lamHome,r[1])*kcsPmf(lamAway,r[2]);});
  return out;}
function kcsLine(key,lamHome,lamAway=KCS_AWAY){
  const row=KCS_LINES.find((r)=>r[0]===key);
  if(!row) throw new Error("marcador supuesto no soportado");
  const prob=kcsProbabilities(lamHome,lamAway)[key];
  const odds=row[3],b=odds-1;
  const ev=prob*b-(1-prob);
  return {key,odds,prob,evPerUnit:ev,
    kelly:Math.max(0,ev/b),breakevenOdds:1/prob};}
function analyzeKellyCorrectScore(lamHome=1.55,lamAway=KCS_AWAY){
  if(!(lamHome>0)||!(lamAway>0))
    throw new Error("lambdas supuestos positivos");
  const chosen={};
  KCS_LINES.forEach((r)=>{
    chosen[r[0]]=kcsLine(r[0],lamHome,lamAway);});
  return {lamHome,lamAway,chosen,
    top5Prob:KCS_LINES.reduce((s,r)=>s+chosen[r[0]].prob,0),
    ladder:KCSC_LADDER.map((x)=>{
      const row={lamHome:x};
      KCS_LINES.forEach((r)=>{
        row[r[0]]=kcsLine(r[0],x,lamAway);});
      return row;})};}

if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeKellyCorrectScore};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  function render(){
    const lam=Number($("kcsx-lambda").value)/100;
    const a=analyzeKellyCorrectScore(lam),c=a.chosen;
    $("val-kcsx-lambda").textContent="lambda supuesto local "
      +"supuesto "+fmt(lam,2)+" supuesto";
    $("out-kcsx-main").textContent=KCS_LINES.map((r)=>{
      const t=c[r[0]];
      return "marcador supuesto "+r[0]+" supuesto a cuota "
        +"supuesta "+fmt(t.odds,2)+" supuesta: probabilidad "
        +"supuesta "+fmt(t.prob*100,2)+" % supuesta, Kelly "
        +"supuesto "+fmt(t.kelly*100,2)+" % supuesto";
      }).join(" · ");
    $("out-kcsx-breakeven").textContent="cuotas supuestas "
      +"de equilibrio supuesto: "+KCS_LINES.map((r)=>
      r[0]+" supuesto "+fmt(c[r[0]].breakevenOdds,3)
      +" supuesta").join(" · ");
    $("out-kcsx-share").textContent="los cinco marcadores "
      +"supuestos suman "+fmt(a.top5Prob*100,2)
      +" % supuesto de probabilidad supuesta; valor "
      +"supuesto esperado supuesto por unidad supuesta: "
      +KCS_LINES.map((r)=>r[0]+" supuesto "
      +fmt(c[r[0]].evPerUnit,3)+" supuesto").join(" · ");
    $("out-kcsx-ladder").textContent=a.ladder.map((x)=>
      "lambda supuesto local supuesto "+fmt(x.lamHome,2)
      +" supuesto: Kelly supuesto 1-0 supuesto "
      +fmt(x["1-0"].kelly*100,2)+" % supuesto, 1-1 "
      +"supuesto "+fmt(x["1-1"].kelly*100,2)+" % supuesto")
      .join(" · ");
  }
  $("kcsx-lambda").addEventListener("input",render);
  render();
}
