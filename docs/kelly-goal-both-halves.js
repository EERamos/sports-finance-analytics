"use strict";
/* Kelly gol en ambas mitades / goal both halves (ola 67).
   SIMULADOR etiquetado: lambda supuesto de equipo
   supuesto 1,55 supuesto, lambda supuesto rival
   supuesto 1,15 supuesto, fraccion supuesta de primer
   tiempo supuesto 45 % supuesto; gol supuesto en ambas
   supuestas a cuota supuesta 1,86 supuesta, gol
   supuesto en exactamente una supuesta a 2,60 supuesta,
   gol supuesto en alguna supuesta a 1,073 supuesta, sin
   gol supuesto en ninguna supuesta a 15,2 supuesta.
   Identico a crossover/kelly_goal_both_halves.py. */
const KGB_TEAM=1.55,KGB_RIVAL=1.15,KGB_SHARE=0.45;
const KGB_LINES=[["gol_ambas",1.86],
  ["gol_exactamente_una",2.60],["gol_alguna",1.073],
  ["sin_gol_ninguna",15.2]];
const KGB_LADDER=[0.35,0.40,0.45,0.50,0.55];
function kgbPoisson(lam,k){
  let f=1; for(let i=2;i<=k;i++) f*=i;
  return Math.exp(-lam)*Math.pow(lam,k)/f;}
function kgbProbabilities(teamLambda,rivalLambda,share){
  if(!(teamLambda>0)||!(rivalLambda>=0)
     ||!(share>0&&share<1))
    throw new Error("supuestos positivos, fraccion en (0,1)");
  const out={gol_ambas:0,gol_exactamente_una:0,
    gol_alguna:0,sin_gol_ninguna:0};
  for(let a=0;a<15;a++)for(let b=0;b<15;b++){
    const p1=kgbPoisson(teamLambda*share,a)
      *kgbPoisson(rivalLambda*share,b);
    for(let c=0;c<15;c++)for(let d=0;d<15;d++){
      const p=p1*kgbPoisson(teamLambda*(1-share),c)
        *kgbPoisson(rivalLambda*(1-share),d);
      const first=a+b>0,second=c+d>0;
      if(first&&second) out.gol_ambas+=p;
      if(first!==second) out.gol_exactamente_una+=p;
      if(first||second) out.gol_alguna+=p;
      if(!first&&!second) out.sin_gol_ninguna+=p;}}
  return out;}
function kgbLine(key,share){
  const row=KGB_LINES.find((r)=>r[0]===key);
  if(!row) throw new Error("linea supuesta no soportada");
  const prob=kgbProbabilities(KGB_TEAM,KGB_RIVAL,share)[key];
  const odds=row[1],b=odds-1;
  const ev=prob*b-(1-prob);
  return {key,odds,prob,evPerUnit:ev,
    kelly:Math.max(0,ev/b),breakevenOdds:1/prob};}
function analyzeKellyGoalBothHalves(share=KGB_SHARE){
  if(!(share>0&&share<1))
    throw new Error("fraccion supuesta en (0,1)");
  const chosen={};
  KGB_LINES.forEach((r)=>{chosen[r[0]]=kgbLine(r[0],share);});
  return {teamLambda:KGB_TEAM,rivalLambda:KGB_RIVAL,
    firstHalfShare:share,chosen,
    all:kgbProbabilities(KGB_TEAM,KGB_RIVAL,share),
    ladder:KGB_LADDER.map((x)=>{
      const row={firstHalfShare:x};
      KGB_LINES.forEach((r)=>{row[r[0]]=kgbLine(r[0],x);});
      return row;})};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeKellyGoalBothHalves};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  const names={gol_ambas:"gol supuesto en ambas mitades supuestas",
    gol_exactamente_una:"gol supuesto en exactamente una mitad supuesta",
    gol_alguna:"gol supuesto en alguna mitad supuesta",
    sin_gol_ninguna:"sin gol supuesto en ninguna mitad supuesta"};
  function render(){
    const share=Number($("kgbh-share").value)/100;
    const a=analyzeKellyGoalBothHalves(share),c=a.chosen;
    $("val-kgbh-share").textContent="fraccion supuesta de "
      +"primer tiempo supuesto "+fmt(share*100,0)
      +" % supuesto";
    $("out-kgbh-main").textContent=KGB_LINES.map((r)=>{
      const t=c[r[0]];
      return names[r[0]]+" a cuota supuesta "
        +fmt(t.odds,3)+" supuesta: "
        +fmt(t.prob*100,2)
        +" % supuesto, Kelly supuesto "
        +fmt(t.kelly*100,2)+" % supuesto";
      }).join(" · ");
    $("out-kgbh-breakeven").textContent="cuotas supuestas "
      +"de equilibrio supuesto: "+KGB_LINES.map((r)=>
      names[r[0]]+" "+fmt(c[r[0]].breakevenOdds,3)
      +" supuesta").join(" · ");
    $("out-kgbh-share").textContent="gol supuesto en "
      +"ambas mitades supuestas es maxima supuesta al "
      +"50 % supuesto; gol supuesto en alguna supuesta y "
      +"sin gol supuesto en ninguna supuesta no se "
      +"mueven supuestos con la fraccion supuesta";
    $("out-kgbh-ladder").textContent=a.ladder.map((x)=>
      "fraccion supuesta "+fmt(x.firstHalfShare*100,0)
      +" % supuesto: Kelly supuesto gol supuesto "
      +"ambas supuestas "
      +fmt(x.gol_ambas.kelly*100,2)
      +" % supuesto, exactamente una supuesta "
      +fmt(x.gol_exactamente_una.kelly*100,2)+" % supuesto")
      .join(" · ");
  }
  $("kgbh-share").addEventListener("input",render);
  render();
}
