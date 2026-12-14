"use strict";
/* Kelly ambos equipos marcan en exactamente una mitad /
   both teams score in exactly one half (ola 80).
   SIMULADOR etiquetado: en exactamente una mitad
   supuesta ambos equipos supuestos marcan supuesto y
   en la otra supuesta no marcan supuesto los dos
   supuestos. lambda supuesto de equipo supuesto 1,55
   supuesto, lambda supuesto rival supuesto 1,15
   supuesto, fraccion supuesta de primer tiempo
   supuesto 45 % supuesto; exactamente primera mitad
   supuesta a cuota supuesta 6,90 supuesta,
   exactamente segunda a 4,80 supuesta, exactamente
   una mitad supuesta a 2,85 supuesta, ambas mitades
   supuestas a 19,0 supuesta. Identico a
   crossover/kelly_both_teams_score_exactly_one_half.py. */
const KBTS_TEAM=1.55,KBTS_RIVAL=1.15,KBTS_SHARE=0.45;
const KBTS_LINES=[["ambos_marcan_exactamente_primera_mitad",6.90],
  ["ambos_marcan_exactamente_segunda_mitad",4.80],
  ["ambos_marcan_exactamente_una_mitad",2.85],
  ["ambos_marcan_ambas_mitades",19.0]];
const KBTS_LADDER=[0.35,0.40,0.45,0.50,0.55];
function kbtsPoisson(lam,k){
  let f=1; for(let i=2;i<=k;i++) f*=i;
  return Math.exp(-lam)*Math.pow(lam,k)/f;}
function kbtsProbabilities(teamLambda,rivalLambda,share){
  if(!(teamLambda>0)||!(rivalLambda>=0)
     ||!(share>0&&share<1))
    throw new Error("supuestos positivos, fraccion en (0,1)");
  const out={ambos_marcan_exactamente_una_mitad:0,
    ambos_marcan_exactamente_primera_mitad:0,ambos_marcan_exactamente_segunda_mitad:0,
    ambos_marcan_ambas_mitades:0};
  for(let a=0;a<15;a++)for(let b=0;b<15;b++){
    const p1=kbtsPoisson(teamLambda*share,a)
      *kbtsPoisson(rivalLambda*share,b);
    for(let c=0;c<15;c++)for(let d=0;d<15;d++){
      const p=p1*kbtsPoisson(teamLambda*(1-share),c)
        *kbtsPoisson(rivalLambda*(1-share),d);
      const first=a>=1&&b>=1,second=c>=1&&d>=1;
      if(first!==second) out.ambos_marcan_exactamente_una_mitad+=p;
      if(first&&!second) out.ambos_marcan_exactamente_primera_mitad+=p;
      if(second&&!first) out.ambos_marcan_exactamente_segunda_mitad+=p;
      if(first&&second) out.ambos_marcan_ambas_mitades+=p;}}
  return out;}
function kbtsLine(key,share){
  const row=KBTS_LINES.find((r)=>r[0]===key);
  if(!row) throw new Error("linea supuesta no soportada");
  const prob=kbtsProbabilities(KBTS_TEAM,KBTS_RIVAL,share)[key];
  const odds=row[1],b=odds-1;
  const ev=prob*b-(1-prob);
  return {key,odds,prob,evPerUnit:ev,
    kelly:Math.max(0,ev/b),breakevenOdds:1/prob};}
function analyzeKellyBothTeamsScoreExactlyOneHalf(share=KBTS_SHARE){
  if(!(share>0&&share<1))
    throw new Error("fraccion supuesta en (0,1)");
  const chosen={};
  KBTS_LINES.forEach((r)=>{chosen[r[0]]=kbtsLine(r[0],share);});
  return {teamLambda:KBTS_TEAM,rivalLambda:KBTS_RIVAL,
    firstHalfShare:share,chosen,
    all:kbtsProbabilities(KBTS_TEAM,KBTS_RIVAL,share),
    ladder:KBTS_LADDER.map((x)=>{
      const row={firstHalfShare:x};
      KBTS_LINES.forEach((r)=>{row[r[0]]=kbtsLine(r[0],x);});
      return row;})};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeKellyBothTeamsScoreExactlyOneHalf};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  const names={ambos_marcan_exactamente_primera_mitad:"ambos equipos supuestos marcan supuesto en exactamente la primera mitad supuesta",
    ambos_marcan_exactamente_segunda_mitad:"ambos equipos supuestos marcan supuesto en exactamente la segunda mitad supuesta",
    ambos_marcan_exactamente_una_mitad:"ambos equipos supuestos marcan supuesto en exactamente una mitad supuesta",
    ambos_marcan_ambas_mitades:"ambos equipos supuestos marcan supuesto en ambas mitades supuestas"};
  function render(){
    const share=Number($("kbts-share").value)/100;
    const a=analyzeKellyBothTeamsScoreExactlyOneHalf(share),c=a.chosen;
    $("val-kbts-share").textContent="fraccion supuesta de "
      +"primer tiempo supuesto "+fmt(share*100,0)
      +" % supuesto";
    $("out-kbts-main").textContent=KBTS_LINES.map((r)=>{
      const t=c[r[0]];
      return names[r[0]]+" a cuota supuesta "
        +fmt(t.odds,3)+" supuesta: "
        +fmt(t.prob*100,2)
        +" % supuesto, Kelly supuesto "
        +fmt(t.kelly*100,2)+" % supuesto";
      }).join(" · ");
    $("out-kbts-breakeven").textContent="cuotas supuestas "
      +"de equilibrio supuesto: "+KBTS_LINES.map((r)=>
      names[r[0]]+" "+fmt(c[r[0]].breakevenOdds,3)
      +" supuesta").join(" · ");
    $("out-kbts-share").textContent="exactamente una mitad "
      +"supuesta mas ambas mitades supuestas es el evento "
      +"supuesto de ambos supuestos en una mitad supuesta "
      +"(ola 73), declarado";
    $("out-kbts-ladder").textContent=a.ladder.map((x)=>
      "fraccion supuesta "+fmt(x.firstHalfShare*100,0)
      +" % supuesto: Kelly supuesto exactamente una mitad "
      +"supuesta "
      +fmt(x.ambos_marcan_exactamente_una_mitad.kelly*100,2)
      +" % supuesto, ambas mitades supuestas "
      +fmt(x.ambos_marcan_ambas_mitades.kelly*100,2)+" % supuesto")
      .join(" · ");
  }
  $("kbts-share").addEventListener("input",render);
  render();
}
