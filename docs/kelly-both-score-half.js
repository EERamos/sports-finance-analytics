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
const KBSH_TEAM=1.55,KBSH_RIVAL=1.15,KBSH_SHARE=0.45;
const KBSH_LINES=[["ambos_misma_mitad",2.45],
  ["ambos_primera_mitad",5.05],
  ["ambos_segunda_mitad",3.80],
  ["ambos_cada_mitad",18.8]];
const KBSH_LADDER=[0.35,0.40,0.45,0.50,0.55];
function kbshPoisson(lam,k){
  let f=1; for(let i=2;i<=k;i++) f*=i;
  return Math.exp(-lam)*Math.pow(lam,k)/f;}
function kbshProbabilities(teamLambda,rivalLambda,share){
  if(!(teamLambda>0)||!(rivalLambda>=0)
     ||!(share>0&&share<1))
    throw new Error("supuestos positivos, fraccion en (0,1)");
  const out={ambos_misma_mitad:0,
    ambos_primera_mitad:0,ambos_segunda_mitad:0,
    ambos_cada_mitad:0};
  for(let a=0;a<15;a++)for(let b=0;b<15;b++){
    const p1=kbshPoisson(teamLambda*share,a)
      *kbshPoisson(rivalLambda*share,b);
    for(let c=0;c<15;c++)for(let d=0;d<15;d++){
      const p=p1*kbshPoisson(teamLambda*(1-share),c)
        *kbshPoisson(rivalLambda*(1-share),d);
      const first=a>0&&b>0,second=c>0&&d>0;
      if(first||second) out.ambos_misma_mitad+=p;
      if(first) out.ambos_primera_mitad+=p;
      if(second) out.ambos_segunda_mitad+=p;
      if(first&&second) out.ambos_cada_mitad+=p;}}
  return out;}
function kbshLine(key,share){
  const row=KBSH_LINES.find((r)=>r[0]===key);
  if(!row) throw new Error("linea supuesta no soportada");
  const prob=kbshProbabilities(KBSH_TEAM,KBSH_RIVAL,share)[key];
  const odds=row[1],b=odds-1;
  const ev=prob*b-(1-prob);
  return {key,odds,prob,evPerUnit:ev,
    kelly:Math.max(0,ev/b),breakevenOdds:1/prob};}
function analyzeKellyBothScoreHalf(share=KBSH_SHARE){
  if(!(share>0&&share<1))
    throw new Error("fraccion supuesta en (0,1)");
  const chosen={};
  KBSH_LINES.forEach((r)=>{chosen[r[0]]=kbshLine(r[0],share);});
  return {teamLambda:KBSH_TEAM,rivalLambda:KBSH_RIVAL,
    firstHalfShare:share,chosen,
    all:kbshProbabilities(KBSH_TEAM,KBSH_RIVAL,share),
    ladder:KBSH_LADDER.map((x)=>{
      const row={firstHalfShare:x};
      KBSH_LINES.forEach((r)=>{row[r[0]]=kbshLine(r[0],x);});
      return row;})};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeKellyBothScoreHalf};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  const names={ambos_misma_mitad:"ambos equipos supuestos marcan supuesto en una misma mitad supuesta",
    ambos_primera_mitad:"ambos equipos supuestos marcan supuesto en la primera mitad supuesta",
    ambos_segunda_mitad:"ambos equipos supuestos marcan supuesto en la segunda mitad supuesta",
    ambos_cada_mitad:"ambos equipos supuestos marcan supuesto en cada mitad supuesta"};
  function render(){
    const share=Number($("kbs-share").value)/100;
    const a=analyzeKellyBothScoreHalf(share),c=a.chosen;
    $("val-kbs-share").textContent="fraccion supuesta de "
      +"primer tiempo supuesto "+fmt(share*100,0)
      +" % supuesto";
    $("out-kbs-main").textContent=KBSH_LINES.map((r)=>{
      const t=c[r[0]];
      return names[r[0]]+" a cuota supuesta "
        +fmt(t.odds,3)+" supuesta: "
        +fmt(t.prob*100,2)
        +" % supuesto, Kelly supuesto "
        +fmt(t.kelly*100,2)+" % supuesto";
      }).join(" · ");
    $("out-kbs-breakeven").textContent="cuotas supuestas "
      +"de equilibrio supuesto: "+KBSH_LINES.map((r)=>
      names[r[0]]+" "+fmt(c[r[0]].breakevenOdds,3)
      +" supuesta").join(" · ");
    $("out-kbs-share").textContent="la coincidencia "
      +"supuesta en una misma mitad supuesta depende "
      +"supuesta de la fraccion supuesta de primer tiempo "
      +"supuesto: repartir supuesto los goles supuestos "
      +"entre mitades supuestas cambia supuesta donde se "
      +"cruzan supuestos ambos equipos supuestos";
    $("out-kbs-ladder").textContent=a.ladder.map((x)=>
      "fraccion supuesta "+fmt(x.firstHalfShare*100,0)
      +" % supuesto: Kelly supuesto misma mitad "
      +"supuesta "
      +fmt(x.ambos_misma_mitad.kelly*100,2)
      +" % supuesto, cada mitad supuesta "
      +fmt(x.ambos_cada_mitad.kelly*100,2)+" % supuesto")
      .join(" · ");
  }
  $("kbs-share").addEventListener("input",render);
  render();
}
