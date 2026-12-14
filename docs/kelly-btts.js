"use strict";
/* Kelly ambos equipos marcan / BTTS (ola 54). SIMULADOR
   etiquetado: lambda supuesto local supuesto 1,55
   supuesto, visitante supuesto 1,15 supuesto, Poisson
   supuesto independiente supuesto; cuotas supuestas
   BTTS supuesto si supuesto 1,95 supuesta, no supuesto
   1,80 supuesta, combos supuestos 2,60/7,50 supuestas.
   Identico a crossover/kelly_btts.py. */
const KB_LINES=[["btts_yes",1.95],["btts_no",1.80],
  ["btts_over",2.60],["btts_under",7.50]];
const KB_LABELS={btts_yes:"ambos supuestos marcan supuesto",
  btts_no:"no supuesto marcan supuesto ambos supuestos",
  btts_over:"ambos supuestos + over supuesto 2,5 supuesto",
  btts_under:"ambos supuestos + under supuesto 2,5 supuesto"};
const KB_AWAY=1.15,KBTTS_LADDER=[1.15,1.35,1.55,1.75,1.95];
function kbPmf(lam,k){
  let fact=1;
  for(let i=2;i<=k;i++) fact*=i;
  return Math.exp(-lam)*Math.pow(lam,k)/fact;}
function kbProbabilities(lamHome,lamAway=KB_AWAY){
  if(!(lamHome>0)||!(lamAway>0))
    throw new Error("lambdas supuestos positivos");
  const yes=(1-Math.exp(-lamHome))
    *(1-Math.exp(-lamAway));
  let over=0,under=0;
  for(let h=1;h<15;h++) for(let a=1;a<15;a++){
    const p=kbPmf(lamHome,h)*kbPmf(lamAway,a);
    if(h+a>=3) over+=p; else under+=p;}
  return {btts_yes:yes,btts_no:1-yes,
    btts_over:over,btts_under:under};}
function kbLine(key,lamHome,lamAway=KB_AWAY){
  const row=KB_LINES.find((r)=>r[0]===key);
  if(!row) throw new Error("linea supuesta no soportada");
  const prob=kbProbabilities(lamHome,lamAway)[key];
  const odds=row[1],b=odds-1;
  const ev=prob*b-(1-prob);
  return {key,odds,prob,evPerUnit:ev,
    kelly:Math.max(0,ev/b),breakevenOdds:1/prob};}
function analyzeKellyBtts(lamHome=1.55,lamAway=KB_AWAY){
  if(!(lamHome>0)||!(lamAway>0))
    throw new Error("lambdas supuestos positivos");
  const chosen={};
  KB_LINES.forEach((r)=>{
    chosen[r[0]]=kbLine(r[0],lamHome,lamAway);});
  return {lamHome,lamAway,chosen,
    ladder:KBTTS_LADDER.map((x)=>{
      const row={lamHome:x};
      KB_LINES.forEach((r)=>{
        row[r[0]]=kbLine(r[0],x,lamAway);});
      return row;})};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeKellyBtts};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  function render(){
    const lam=Number($("kbtts-lambda").value)/100;
    const a=analyzeKellyBtts(lam),c=a.chosen;
    $("val-kbtts-lambda").textContent="lambda supuesto local "
      +"supuesto "+fmt(lam,2)+" supuesto";
    $("out-kbtts-main").textContent=KB_LINES.map((r)=>{
      const t=c[r[0]];
      return KB_LABELS[r[0]]+" a cuota supuesta "
        +fmt(t.odds,2)+" supuesta: probabilidad supuesta "
        +fmt(t.prob*100,2)+" % supuesta, Kelly supuesto "
        +fmt(t.kelly*100,2)+" % supuesto";}).join(" · ");
    $("out-kbtts-breakeven").textContent="cuotas supuestas "
      +"de equilibrio supuesto: "+KB_LINES.map((r)=>
      KB_LABELS[r[0]]+" "+fmt(c[r[0]].breakevenOdds,3)
      +" supuesta").join(" · ");
    $("out-kbtts-share").textContent="valor supuesto "
      +"esperado supuesto por unidad supuesta: "
      +KB_LINES.map((r)=>KB_LABELS[r[0]]+" "
      +fmt(c[r[0]].evPerUnit,3)+" supuesto").join(" · ");
    $("out-kbtts-ladder").textContent=a.ladder.map((x)=>
      "lambda supuesto local supuesto "+fmt(x.lamHome,2)
      +" supuesto: Kelly supuesto ambos supuestos "
      +fmt(x.btts_yes.kelly*100,2)+" % supuesto, combo "
      +"supuesto over supuesto "
      +fmt(x.btts_over.kelly*100,2)+" % supuesto")
      .join(" · ");
  }
  $("kbtts-lambda").addEventListener("input",render);
  render();
}
