"use strict";
/* Kelly gol en exactamente una mitad / goal in exactly
   one half (ola 71). SIMULADOR etiquetado: gol supuesto
   en exactamente una mitad supuesta (el XOR supuesto,
   minima supuesta al 50 % supuesto de fraccion
   supuesta); lambda supuesto de equipo supuesto 1,55
   supuesto, lambda supuesto rival supuesto 1,15
   supuesto, fraccion supuesta de primer tiempo supuesto
   45 % supuesto; exactamente una supuesta a cuota
   supuesta 2,60 supuesta, sin gol supuesto en ninguna
   supuesta a 15,4 supuesta, gol supuesto en alguna
   supuesta a 1,073 supuesta, gol supuesto en ambas
   supuestas a 1,86 supuesta.
   Identico a crossover/kelly_goal_exactly_one_half.py. */
const KGEO_TEAM=1.55,KGEO_RIVAL=1.15,KGEO_SHARE=0.45;
const KGEO_LINES=[["exactamente_una_con_gol",2.60],
  ["sin_gol_en_ninguna",15.4],["gol_en_alguna",1.073],
  ["gol_en_ambas",1.86]];
const KGEO_LADDER=[0.35,0.40,0.45,0.50,0.55];
function kgeoPoisson(lam,k){
  let f=1; for(let i=2;i<=k;i++) f*=i;
  return Math.exp(-lam)*Math.pow(lam,k)/f;}
function kgeoProbabilities(teamLambda,rivalLambda,share){
  if(!(teamLambda>0)||!(rivalLambda>=0)
     ||!(share>0&&share<1))
    throw new Error("supuestos positivos, fraccion en (0,1)");
  const out={sin_gol_en_ninguna:0,gol_en_alguna:0,
    exactamente_una_con_gol:0,gol_en_ambas:0};
  for(let a=0;a<15;a++)for(let b=0;b<15;b++){
    const p1=kgeoPoisson(teamLambda*share,a)
      *kgeoPoisson(rivalLambda*share,b);
    for(let c=0;c<15;c++)for(let d=0;d<15;d++){
      const p=p1*kgeoPoisson(teamLambda*(1-share),c)
        *kgeoPoisson(rivalLambda*(1-share),d);
      const first=a+b>0,second=c+d>0;
      if(first||second) out.gol_en_alguna+=p;
      if(first&&second) out.gol_en_ambas+=p;
      if(first!==second) out.exactamente_una_con_gol+=p;
      if(!first&&!second) out.sin_gol_en_ninguna+=p;}}
  return out;}
function kgeoLine(key,share){
  const row=KGEO_LINES.find((r)=>r[0]===key);
  if(!row) throw new Error("linea supuesta no soportada");
  const prob=kgeoProbabilities(KGEO_TEAM,KGEO_RIVAL,share)[key];
  const odds=row[1],b=odds-1;
  const ev=prob*b-(1-prob);
  return {key,odds,prob,evPerUnit:ev,
    kelly:Math.max(0,ev/b),breakevenOdds:1/prob};}
function analyzeKellyGoalExactlyOneHalf(share=KGEO_SHARE){
  if(!(share>0&&share<1))
    throw new Error("fraccion supuesta en (0,1)");
  const chosen={};
  KGEO_LINES.forEach((r)=>{chosen[r[0]]=kgeoLine(r[0],share);});
  return {teamLambda:KGEO_TEAM,rivalLambda:KGEO_RIVAL,
    firstHalfShare:share,chosen,
    all:kgeoProbabilities(KGEO_TEAM,KGEO_RIVAL,share),
    ladder:KGEO_LADDER.map((x)=>{
      const row={firstHalfShare:x};
      KGEO_LINES.forEach((r)=>{row[r[0]]=kgeoLine(r[0],x);});
      return row;})};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeKellyGoalExactlyOneHalf};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  const names={sin_gol_en_ninguna:"sin gol supuesto en ninguna mitad supuesta",
    gol_en_alguna:"gol supuesto en alguna mitad supuesta",
    exactamente_una_con_gol:"exactamente una mitad supuesta con gol supuesto",
    gol_en_ambas:"gol supuesto en ambas mitades supuestas"};
  function render(){
    const share=Number($("kgeo-share").value)/100;
    const a=analyzeKellyGoalExactlyOneHalf(share),c=a.chosen;
    $("val-kgeo-share").textContent="fraccion supuesta de "
      +"primer tiempo supuesto "+fmt(share*100,0)
      +" % supuesto";
    $("out-kgeo-main").textContent=KGEO_LINES.map((r)=>{
      const t=c[r[0]];
      return names[r[0]]+" a cuota supuesta "
        +fmt(t.odds,3)+" supuesta: "
        +fmt(t.prob*100,2)
        +" % supuesto, Kelly supuesto "
        +fmt(t.kelly*100,2)+" % supuesto";
      }).join(" · ");
    $("out-kgeo-breakeven").textContent="cuotas supuestas "
      +"de equilibrio supuesto: "+KGEO_LINES.map((r)=>
      names[r[0]]+" "+fmt(c[r[0]].breakevenOdds,3)
      +" supuesta").join(" · ");
    $("out-kgeo-share").textContent="exactamente una "
      +"mitad supuesta con gol supuesto es minima "
      +"supuesta al 50 % supuesto de fraccion supuesta "
      +"de primer tiempo supuesto, al reves supuesto de "
      +"ambas supuestas, que es maxima supuesta ahi; "
      +"ninguna supuesta y alguna supuesta no se mueven "
      +"supuestas con la fraccion supuesta";
    $("out-kgeo-ladder").textContent=a.ladder.map((x)=>
      "fraccion supuesta "+fmt(x.firstHalfShare*100,0)
      +" % supuesto: Kelly supuesto exactamente "
      +"una supuesta "
      +fmt(x.exactamente_una_con_gol.kelly*100,2)
      +" % supuesto, gol supuesto en ambas supuestas "
      +fmt(x.gol_en_ambas.kelly*100,2)+" % supuesto")
      .join(" · ");
  }
  $("kgeo-share").addEventListener("input",render);
  render();
}
