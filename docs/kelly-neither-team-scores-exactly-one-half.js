"use strict";
/* Kelly ninguno marca en exactamente una mitad /
   neither team scores in exactly one half (ola 81).
   SIMULADOR etiquetado: en exactamente una mitad
   supuesta ninguno supuesto marca supuesto y en la
   otra supuesta al menos uno supuesto marca supuesto.
   lambda supuesto de equipo supuesto 1,55 supuesto,
   lambda supuesto rival supuesto 1,15 supuesto,
   fraccion supuesta de primer tiempo supuesto 45 %
   supuesto; exactamente primera mitad supuesta sin gol
   supuesto a cuota supuesta 4,55 supuesta,
   exactamente segunda a 6,60 supuesta, exactamente
   una mitad supuesta a 2,70 supuesta, ambas mitades
   supuestas sin gol supuesto a 15,5 supuesta.
   Identico a
   crossover/kelly_neither_team_scores_exactly_one_half.py. */
const KNTS_TEAM=1.55,KNTS_RIVAL=1.15,KNTS_SHARE=0.45;
const KNTS_LINES=[["ninguno_exactamente_primera_mitad",4.55],
  ["ninguno_exactamente_segunda_mitad",6.60],
  ["ninguno_exactamente_una_mitad",2.70],
  ["ninguno_ambas_mitades",15.5]];
const KNTS_LADDER=[0.35,0.40,0.45,0.50,0.55];
function kntsPoisson(lam,k){
  let f=1; for(let i=2;i<=k;i++) f*=i;
  return Math.exp(-lam)*Math.pow(lam,k)/f;}
function kntsProbabilities(teamLambda,rivalLambda,share){
  if(!(teamLambda>0)||!(rivalLambda>=0)
     ||!(share>0&&share<1))
    throw new Error("supuestos positivos, fraccion en (0,1)");
  const out={ninguno_exactamente_una_mitad:0,
    ninguno_exactamente_primera_mitad:0,ninguno_exactamente_segunda_mitad:0,
    ninguno_ambas_mitades:0};
  for(let a=0;a<15;a++)for(let b=0;b<15;b++){
    const p1=kntsPoisson(teamLambda*share,a)
      *kntsPoisson(rivalLambda*share,b);
    for(let c=0;c<15;c++)for(let d=0;d<15;d++){
      const p=p1*kntsPoisson(teamLambda*(1-share),c)
        *kntsPoisson(rivalLambda*(1-share),d);
      const first=a===0&&b===0,second=c===0&&d===0;
      if(first!==second) out.ninguno_exactamente_una_mitad+=p;
      if(first&&!second) out.ninguno_exactamente_primera_mitad+=p;
      if(second&&!first) out.ninguno_exactamente_segunda_mitad+=p;
      if(first&&second) out.ninguno_ambas_mitades+=p;}}
  return out;}
function kntsLine(key,share){
  const row=KNTS_LINES.find((r)=>r[0]===key);
  if(!row) throw new Error("linea supuesta no soportada");
  const prob=kntsProbabilities(KNTS_TEAM,KNTS_RIVAL,share)[key];
  const odds=row[1],b=odds-1;
  const ev=prob*b-(1-prob);
  return {key,odds,prob,evPerUnit:ev,
    kelly:Math.max(0,ev/b),breakevenOdds:1/prob};}
function analyzeKellyNeitherTeamScoresExactlyOneHalf(share=KNTS_SHARE){
  if(!(share>0&&share<1))
    throw new Error("fraccion supuesta en (0,1)");
  const chosen={};
  KNTS_LINES.forEach((r)=>{chosen[r[0]]=kntsLine(r[0],share);});
  return {teamLambda:KNTS_TEAM,rivalLambda:KNTS_RIVAL,
    firstHalfShare:share,chosen,
    all:kntsProbabilities(KNTS_TEAM,KNTS_RIVAL,share),
    ladder:KNTS_LADDER.map((x)=>{
      const row={firstHalfShare:x};
      KNTS_LINES.forEach((r)=>{row[r[0]]=kntsLine(r[0],x);});
      return row;})};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeKellyNeitherTeamScoresExactlyOneHalf};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  const names={ninguno_exactamente_primera_mitad:"ninguno supuesto marca supuesto en exactamente la primera mitad supuesta",
    ninguno_exactamente_segunda_mitad:"ninguno supuesto marca supuesto en exactamente la segunda mitad supuesta",
    ninguno_exactamente_una_mitad:"ninguno supuesto marca supuesto en exactamente una mitad supuesta",
    ninguno_ambas_mitades:"ninguno supuesto marca supuesto en ambas mitades supuestas"};
  function render(){
    const share=Number($("knts-share").value)/100;
    const a=analyzeKellyNeitherTeamScoresExactlyOneHalf(share),c=a.chosen;
    $("val-knts-share").textContent="fraccion supuesta de "
      +"primer tiempo supuesto "+fmt(share*100,0)
      +" % supuesto";
    $("out-knts-main").textContent=KNTS_LINES.map((r)=>{
      const t=c[r[0]];
      return names[r[0]]+" a cuota supuesta "
        +fmt(t.odds,3)+" supuesta: "
        +fmt(t.prob*100,2)
        +" % supuesto, Kelly supuesto "
        +fmt(t.kelly*100,2)+" % supuesto";
      }).join(" · ");
    $("out-knts-breakeven").textContent="cuotas supuestas "
      +"de equilibrio supuesto: "+KNTS_LINES.map((r)=>
      names[r[0]]+" "+fmt(c[r[0]].breakevenOdds,3)
      +" supuesta").join(" · ");
    $("out-knts-share").textContent="exactamente una mitad "
      +"supuesta mas ambas mitades supuestas es el evento "
      +"supuesto de ninguno supuesto en una mitad supuesta "
      +"(ola 74), declarado";
    $("out-knts-ladder").textContent=a.ladder.map((x)=>
      "fraccion supuesta "+fmt(x.firstHalfShare*100,0)
      +" % supuesto: Kelly supuesto exactamente una mitad "
      +"supuesta "
      +fmt(x.ninguno_exactamente_una_mitad.kelly*100,2)
      +" % supuesto, ambas mitades supuestas "
      +fmt(x.ninguno_ambas_mitades.kelly*100,2)+" % supuesto")
      .join(" · ");
  }
  $("knts-share").addEventListener("input",render);
  render();
}
