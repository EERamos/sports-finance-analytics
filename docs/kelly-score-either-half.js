"use strict";
/* Kelly marcar en alguna mitad / score either half (ola 65).
   SIMULADOR etiquetado: lambda supuesto de equipo
   supuesto 1,55 supuesto, lambda supuesto rival
   supuesto 1,15 supuesto, fraccion supuesta de primer
   tiempo supuesto 45 % supuesto; equipo supuesto marca
   supuesto alguna supuesta a cuota supuesta 1,273
   supuesta, rival supuesto marca supuesto alguna
   supuesta a 1,48 supuesta, ambos supuestos marcan
   supuestos alguna supuesta a 1,88 supuesta, nadie
   supuesto marca supuesto alguna supuesta a 15,2
   supuesta. Identico a
   crossover/kelly_score_either_half.py. */
const KSE_TEAM=1.55,KSE_RIVAL=1.15,KSE_SHARE=0.45;
const KSE_LINES=[["equipo_marca_alguna",1.273],
  ["rival_marca_alguna",1.48],["ambos_marcan_alguna",1.88],
  ["nadie_marca_alguna",15.2]];
const KSE_LADDER=[0.35,0.40,0.45,0.50,0.55];
function ksePoisson(lam,k){
  let f=1; for(let i=2;i<=k;i++) f*=i;
  return Math.exp(-lam)*Math.pow(lam,k)/f;}
function kseProbabilities(teamLambda,rivalLambda,share){
  if(!(teamLambda>0)||!(rivalLambda>=0)
     ||!(share>0&&share<1))
    throw new Error("supuestos positivos, fraccion en (0,1)");
  const out={equipo_marca_alguna:0,rival_marca_alguna:0,
    ambos_marcan_alguna:0,nadie_marca_alguna:0};
  for(let a=0;a<15;a++)for(let b=0;b<15;b++){
    const p1=ksePoisson(teamLambda*share,a)
      *ksePoisson(rivalLambda*share,b);
    for(let c=0;c<15;c++)for(let d=0;d<15;d++){
      const p=p1*ksePoisson(teamLambda*(1-share),c)
        *ksePoisson(rivalLambda*(1-share),d);
      if(a>0||c>0) out.equipo_marca_alguna+=p;
      if(b>0||d>0) out.rival_marca_alguna+=p;
      if((a>0||c>0)&&(b>0||d>0))
        out.ambos_marcan_alguna+=p;
      if(a===0&&b===0&&c===0&&d===0)
        out.nadie_marca_alguna+=p;}}
  return out;}
function kseLine(key,share){
  const row=KSE_LINES.find((r)=>r[0]===key);
  if(!row) throw new Error("linea supuesta no soportada");
  const prob=kseProbabilities(KSE_TEAM,KSE_RIVAL,share)[key];
  const odds=row[1],b=odds-1;
  const ev=prob*b-(1-prob);
  return {key,odds,prob,evPerUnit:ev,
    kelly:Math.max(0,ev/b),breakevenOdds:1/prob};}
function analyzeKellyScoreEitherHalf(share=KSE_SHARE){
  if(!(share>0&&share<1))
    throw new Error("fraccion supuesta en (0,1)");
  const chosen={};
  KSE_LINES.forEach((r)=>{chosen[r[0]]=kseLine(r[0],share);});
  return {teamLambda:KSE_TEAM,rivalLambda:KSE_RIVAL,
    firstHalfShare:share,chosen,
    all:kseProbabilities(KSE_TEAM,KSE_RIVAL,share),
    ladder:KSE_LADDER.map((x)=>{
      const row={firstHalfShare:x};
      KSE_LINES.forEach((r)=>{row[r[0]]=kseLine(r[0],x);});
      return row;})};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeKellyScoreEitherHalf};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  const names={equipo_marca_alguna:"equipo supuesto marca supuesto en alguna mitad supuesta",
    rival_marca_alguna:"rival supuesto marca supuesto en alguna mitad supuesta",
    ambos_marcan_alguna:"ambos supuestos marcan supuestos en alguna mitad supuesta",
    nadie_marca_alguna:"nadie supuesto marca supuesto en alguna mitad supuesta"};
  function render(){
    const share=Number($("kse-share").value)/100;
    const a=analyzeKellyScoreEitherHalf(share),c=a.chosen;
    $("val-kse-share").textContent="fraccion supuesta de "
      +"primer tiempo supuesto "+fmt(share*100,0)
      +" % supuesto";
    $("out-kse-main").textContent=KSE_LINES.map((r)=>{
      const t=c[r[0]];
      return names[r[0]]+" a cuota supuesta "
        +fmt(t.odds,2)+" supuesta: "
        +fmt(t.prob*100,2)
        +" % supuesto, Kelly supuesto "
        +fmt(t.kelly*100,2)+" % supuesto";
      }).join(" · ");
    $("out-kse-breakeven").textContent="cuotas supuestas "
      +"de equilibrio supuesto: "+KSE_LINES.map((r)=>
      names[r[0]]+" "+fmt(c[r[0]].breakevenOdds,3)
      +" supuesta").join(" · ");
    $("out-kse-share").textContent="marcar supuesto en "
      +"alguna mitad supuesta solo depende supuesto del "
      +"lambda supuesto total supuesto: la fraccion "
      +"supuesta no mueve supuesta ninguna linea supuesta";
    $("out-kse-ladder").textContent=a.ladder.map((x)=>
      "fraccion supuesta "+fmt(x.firstHalfShare*100,0)
      +" % supuesto: Kelly supuesto equipo supuesto "
      +"marca supuesto alguna supuesta "
      +fmt(x.equipo_marca_alguna.kelly*100,2)
      +" % supuesto, nadie supuesto "
      +fmt(x.nadie_marca_alguna.kelly*100,2)+" % supuesto")
      .join(" · ");
  }
  $("kse-share").addEventListener("input",render);
  render();
}
