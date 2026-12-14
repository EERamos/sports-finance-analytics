"use strict";
/* Kelly handicap asiatico (ola 52). SIMULADOR etiquetado:
   margen supuesto ganar 2+ 35 % supuesto, ganar 1 25 %
   supuesto, empate 20 % supuesto; cuotas supuestas
   1,80/2,00/2,25/2,50 supuestas. Identico a
   crossover/kelly_asian_handicap.py. */
const KAH_BASE=[0.35,0.25,0.20,0.12,0.08];
const KAH_LINES=[-0.5,-0.75,-1.0,-1.25];
const KAH_ODDS={"-0.5":1.80,"-0.75":2.00,"-1":2.25,
  "-1.25":2.50};
const KAH_LADDER=[0.25,0.30,0.35,0.40,0.45];
function kahProbs(probWin2){
  if(!(probWin2>0&&probWin2<1))
    throw new Error("supuestos fuera de rango");
  const rest=(1-probWin2)/(1-KAH_BASE[0]);
  return [probWin2,...KAH_BASE.slice(1).map((p)=>p*rest)];}
function kahReturns(line,odds){
  const b=odds-1;
  if(line===-0.5) return [b,b,-1,-1,-1];
  if(line===-0.75) return [b,b/2,-1,-1,-1];
  if(line===-1.0) return [b,0,-1,-1,-1];
  if(line===-1.25) return [b,-0.5,-1,-1,-1];
  throw new Error("linea supuesta no soportada");}
function kahKelly(probs,returns){
  const ev=probs.reduce((s,p,i)=>s+p*returns[i],0);
  if(ev<=0) return 0;
  let lo=0,hi=0.999999;
  for(let i=0;i<200;i++){
    const mid=0.5*(lo+hi);
    const deriv=probs.reduce(
      (s,p,j)=>s+p*returns[j]/(1+mid*returns[j]),0);
    if(deriv>0) lo=mid; else hi=mid;}
  return 0.5*(lo+hi);}
function kahLine(line,probWin2){
  const odds=KAH_ODDS[String(line)];
  const probs=kahProbs(probWin2);
  const returns=kahReturns(line,odds);
  const ev=probs.reduce((s,p,i)=>s+p*returns[i],0);
  const coef=probs.reduce((s,p,i)=>
    returns[i]>0?s+p*returns[i]/(odds-1):s,0);
  const fixed=probs.reduce((s,p,i)=>
    returns[i]<=0?s+p*returns[i]:s,0);
  return {line,odds,probs,returns,evPerUnit:ev,
    kelly:kahKelly(probs,returns),
    breakevenOdds:1-fixed/coef};}
function analyzeKellyAsianHandicap(probWin2=0.35){
  const chosen={};
  KAH_LINES.forEach((l)=>{chosen[String(l)]=
    kahLine(l,probWin2);});
  return {probWin2,chosen,
    ladder:KAH_LADDER.map((p)=>{
      const row={probWin2:p};
      KAH_LINES.forEach((l)=>{row[String(l)]=kahLine(l,p);});
      return row;})};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeKellyAsianHandicap};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  function render(){
    const p=Number($("kah-win2").value)/1000;
    const a=analyzeKellyAsianHandicap(p),c=a.chosen;
    $("val-kah-win2").textContent="ganar supuesto por 2+ "
      +"supuesto "+fmt(p*100,1)+" % supuesto";
    $("out-kah-main").textContent=KAH_LINES.map((l)=>{
      const t=c[String(l)];
      return "linea supuesta "+fmt(l,2)+" supuesta a "
        +"cuota supuesta "+fmt(t.odds,2)+" supuesta: "
        +"Kelly supuesto "+fmt(t.kelly*100,2)
        +" % supuesto";}).join(" · ");
    $("out-kah-breakeven").textContent="cuotas supuestas "
      +"de equilibrio supuesto: "+KAH_LINES.map((l)=>
      fmt(l,2)+" supuesto "+fmt(c[String(l)].breakevenOdds,3)
      +" supuesta").join(" · ");
    $("out-kah-share").textContent="valor supuesto "
      +"esperado supuesto por unidad supuesta: "
      +KAH_LINES.map((l)=>fmt(l,2)+" supuesto "
      +fmt(c[String(l)].evPerUnit,3)+" supuesto").join(" · ");
    $("out-kah-ladder").textContent=a.ladder.map((x)=>
      fmt(x.probWin2*100,1)+" % supuesto: Kelly supuesto "
      +"-0,75 supuesto "+fmt(x["-0.75"].kelly*100,2)
      +" % supuesto").join(" · ");
  }
  $("kah-win2").addEventListener("input",render);
  render();
}
