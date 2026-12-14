"use strict";
/* Kelly equipo sin gol en ninguna mitad / team goal in
   neither half (ola 72). SIMULADOR etiquetado: el equipo
   supuesto nombrado supuesto no marca supuesto en
   ninguna mitad supuesta (el rival supuesto si puede
   supuesto); distinto del 0-0 supuesto de la ola 70.
   lambda supuesto de equipo supuesto 1,55 supuesto,
   lambda supuesto rival supuesto 1,15 supuesto,
   fraccion supuesta de primer tiempo supuesto 45 %
   supuesto; equipo supuesto sin gol supuesto en ninguna
   supuesta a cuota supuesta 4,85 supuesta, rival
   supuesto sin gol supuesto en ninguna supuesta a 3,25
   supuesta, sin gol supuesto en ninguna supuesta del
   partido supuesto a 15,4 supuesta, equipo supuesto
   marca supuesto en alguna supuesta a 1,275 supuesta.
   Identico a crossover/kelly_goal_neither_half.py. */
const KGNH_TEAM=1.55,KGNH_RIVAL=1.15,KGNH_SHARE=0.45;
const KGNH_LINES=[["equipo_sin_gol_ninguna",4.85],
  ["rival_sin_gol_ninguna",3.25],
  ["sin_gol_en_ninguna",15.4],
  ["equipo_marca_alguna",1.275]];
const KGNH_LADDER=[0.35,0.40,0.45,0.50,0.55];
function kgnhPoisson(lam,k){
  let f=1; for(let i=2;i<=k;i++) f*=i;
  return Math.exp(-lam)*Math.pow(lam,k)/f;}
function kgnhProbabilities(teamLambda,rivalLambda,share){
  if(!(teamLambda>0)||!(rivalLambda>=0)
     ||!(share>0&&share<1))
    throw new Error("supuestos positivos, fraccion en (0,1)");
  const out={equipo_sin_gol_ninguna:0,
    rival_sin_gol_ninguna:0,sin_gol_en_ninguna:0,
    equipo_marca_alguna:0};
  for(let a=0;a<15;a++)for(let b=0;b<15;b++){
    const p1=kgnhPoisson(teamLambda*share,a)
      *kgnhPoisson(rivalLambda*share,b);
    for(let c=0;c<15;c++)for(let d=0;d<15;d++){
      const p=p1*kgnhPoisson(teamLambda*(1-share),c)
        *kgnhPoisson(rivalLambda*(1-share),d);
      const team=a+c>0,rival=b+d>0;
      if(!team) out.equipo_sin_gol_ninguna+=p;
      if(!rival) out.rival_sin_gol_ninguna+=p;
      if(!team&&!rival) out.sin_gol_en_ninguna+=p;
      if(team) out.equipo_marca_alguna+=p;}}
  return out;}
function kgnhLine(key,share){
  const row=KGNH_LINES.find((r)=>r[0]===key);
  if(!row) throw new Error("linea supuesta no soportada");
  const prob=kgnhProbabilities(KGNH_TEAM,KGNH_RIVAL,share)[key];
  const odds=row[1],b=odds-1;
  const ev=prob*b-(1-prob);
  return {key,odds,prob,evPerUnit:ev,
    kelly:Math.max(0,ev/b),breakevenOdds:1/prob};}
function analyzeKellyGoalNeitherHalf(share=KGNH_SHARE){
  if(!(share>0&&share<1))
    throw new Error("fraccion supuesta en (0,1)");
  const chosen={};
  KGNH_LINES.forEach((r)=>{chosen[r[0]]=kgnhLine(r[0],share);});
  return {teamLambda:KGNH_TEAM,rivalLambda:KGNH_RIVAL,
    firstHalfShare:share,chosen,
    all:kgnhProbabilities(KGNH_TEAM,KGNH_RIVAL,share),
    ladder:KGNH_LADDER.map((x)=>{
      const row={firstHalfShare:x};
      KGNH_LINES.forEach((r)=>{row[r[0]]=kgnhLine(r[0],x);});
      return row;})};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeKellyGoalNeitherHalf};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  const names={equipo_sin_gol_ninguna:"equipo supuesto sin gol supuesto en ninguna mitad supuesta",
    rival_sin_gol_ninguna:"rival supuesto sin gol supuesto en ninguna mitad supuesta",
    sin_gol_en_ninguna:"sin gol supuesto en ninguna mitad supuesta del partido supuesto (el 0-0 supuesto)",
    equipo_marca_alguna:"equipo supuesto marca supuesto en alguna mitad supuesta"};
  function render(){
    const share=Number($("kgnh-share").value)/100;
    const a=analyzeKellyGoalNeitherHalf(share),c=a.chosen;
    $("val-kgnh-share").textContent="fraccion supuesta de "
      +"primer tiempo supuesto "+fmt(share*100,0)
      +" % supuesto";
    $("out-kgnh-main").textContent=KGNH_LINES.map((r)=>{
      const t=c[r[0]];
      return names[r[0]]+" a cuota supuesta "
        +fmt(t.odds,3)+" supuesta: "
        +fmt(t.prob*100,2)
        +" % supuesto, Kelly supuesto "
        +fmt(t.kelly*100,2)+" % supuesto";
      }).join(" · ");
    $("out-kgnh-breakeven").textContent="cuotas supuestas "
      +"de equilibrio supuesto: "+KGNH_LINES.map((r)=>
      names[r[0]]+" "+fmt(c[r[0]].breakevenOdds,3)
      +" supuesta").join(" · ");
    $("out-kgnh-share").textContent="equipo supuesto "
      +"sin gol supuesto en ninguna supuesta no se mueve "
      +"supuesto con la fraccion supuesta de primer "
      +"tiempo supuesto: solo depende supuesto del "
      +"lambda supuesto total supuesto del equipo "
      +"supuesto; el producto supuesto con el rival "
      +"supuesto sin gol supuesto es el 0-0 supuesto";
    $("out-kgnh-ladder").textContent=a.ladder.map((x)=>
      "fraccion supuesta "+fmt(x.firstHalfShare*100,0)
      +" % supuesto: Kelly supuesto equipo supuesto "
      +"sin gol supuesto en ninguna supuesta "
      +fmt(x.equipo_sin_gol_ninguna.kelly*100,2)
      +" % supuesto, 0-0 supuesto "
      +fmt(x.sin_gol_en_ninguna.kelly*100,2)+" % supuesto")
      .join(" · ");
  }
  $("kgnh-share").addEventListener("input",render);
  render();
}
