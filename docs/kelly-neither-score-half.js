"use strict";
/* Kelly ningun equipo marca en una mitad / neither
   team scores in a half (ola 74). SIMULADOR etiquetado:
   la mitad supuesta nombrada supuesta queda 0-0
   supuesto; distinto de ambos supuesto en una misma
   mitad supuesta (ola 73) y de equipo supuesto sin gol
   supuesto en ninguna supuesta (ola 72). lambda
   supuesto de equipo supuesto 1,55 supuesto, lambda
   supuesto rival supuesto 1,15 supuesto, fraccion
   supuesta de primer tiempo supuesto 45 % supuesto;
   primera mitad supuesta sin gol supuesto a cuota
   supuesta 3,55 supuesta, segunda a 4,60 supuesta,
   cualquiera supuesta a 2,25 supuesta, cada mitad
   supuesta a 15,4 supuesta. Identico a
   crossover/kelly_neither_score_half.py. */
const KNS_TEAM=1.55,KNS_RIVAL=1.15,KNS_SHARE=0.45;
const KNS_LINES=[["ninguno_primera_mitad",3.55],
  ["ninguno_segunda_mitad",4.60],
  ["ninguno_cualquiera_mitad",2.25],
  ["ninguno_cada_mitad",15.4]];
const KNS_LADDER=[0.35,0.40,0.45,0.50,0.55];
function knsPoisson(lam,k){
  let f=1; for(let i=2;i<=k;i++) f*=i;
  return Math.exp(-lam)*Math.pow(lam,k)/f;}
function knsProbabilities(teamLambda,rivalLambda,share){
  if(!(teamLambda>0)||!(rivalLambda>=0)
     ||!(share>0&&share<1))
    throw new Error("supuestos positivos, fraccion en (0,1)");
  const out={ninguno_cualquiera_mitad:0,
    ninguno_primera_mitad:0,ninguno_segunda_mitad:0,
    ninguno_cada_mitad:0};
  for(let a=0;a<15;a++)for(let b=0;b<15;b++){
    const p1=knsPoisson(teamLambda*share,a)
      *knsPoisson(rivalLambda*share,b);
    for(let c=0;c<15;c++)for(let d=0;d<15;d++){
      const p=p1*knsPoisson(teamLambda*(1-share),c)
        *knsPoisson(rivalLambda*(1-share),d);
      const first=a===0&&b===0,second=c===0&&d===0;
      if(first||second) out.ninguno_cualquiera_mitad+=p;
      if(first) out.ninguno_primera_mitad+=p;
      if(second) out.ninguno_segunda_mitad+=p;
      if(first&&second) out.ninguno_cada_mitad+=p;}}
  return out;}
function knsLine(key,share){
  const row=KNS_LINES.find((r)=>r[0]===key);
  if(!row) throw new Error("linea supuesta no soportada");
  const prob=knsProbabilities(KNS_TEAM,KNS_RIVAL,share)[key];
  const odds=row[1],b=odds-1;
  const ev=prob*b-(1-prob);
  return {key,odds,prob,evPerUnit:ev,
    kelly:Math.max(0,ev/b),breakevenOdds:1/prob};}
function analyzeKellyNeitherScoreHalf(share=KNS_SHARE){
  if(!(share>0&&share<1))
    throw new Error("fraccion supuesta en (0,1)");
  const chosen={};
  KNS_LINES.forEach((r)=>{chosen[r[0]]=knsLine(r[0],share);});
  return {teamLambda:KNS_TEAM,rivalLambda:KNS_RIVAL,
    firstHalfShare:share,chosen,
    all:knsProbabilities(KNS_TEAM,KNS_RIVAL,share),
    ladder:KNS_LADDER.map((x)=>{
      const row={firstHalfShare:x};
      KNS_LINES.forEach((r)=>{row[r[0]]=knsLine(r[0],x);});
      return row;})};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeKellyNeitherScoreHalf};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  const names={ninguno_primera_mitad:"ningun equipo supuesto marca supuesto en la primera mitad supuesta",
    ninguno_segunda_mitad:"ningun equipo supuesto marca supuesto en la segunda mitad supuesta",
    ninguno_cualquiera_mitad:"ningun equipo supuesto marca supuesto en cualquiera supuesta de las mitades supuestas",
    ninguno_cada_mitad:"ningun equipo supuesto marca supuesto en cada mitad supuesta"};
  function render(){
    const share=Number($("kns-share").value)/100;
    const a=analyzeKellyNeitherScoreHalf(share),c=a.chosen;
    $("val-kns-share").textContent="fraccion supuesta de "
      +"primer tiempo supuesto "+fmt(share*100,0)
      +" % supuesto";
    $("out-kns-main").textContent=KNS_LINES.map((r)=>{
      const t=c[r[0]];
      return names[r[0]]+" a cuota supuesta "
        +fmt(t.odds,3)+" supuesta: "
        +fmt(t.prob*100,2)
        +" % supuesto, Kelly supuesto "
        +fmt(t.kelly*100,2)+" % supuesto";
      }).join(" · ");
    $("out-kns-breakeven").textContent="cuotas supuestas "
      +"de equilibrio supuesto: "+KNS_LINES.map((r)=>
      names[r[0]]+" "+fmt(c[r[0]].breakevenOdds,3)
      +" supuesta").join(" · ");
    $("out-kns-share").textContent="la primera mitad "
      +"supuesta sin gol supuesto depende supuesta de la "
      +"fraccion supuesta de primer tiempo supuesto: "
      +"cargar supuesto goles supuestos al primer tiempo "
      +"supuesto vacia supuesta la segunda mitad supuesta";
    $("out-kns-ladder").textContent=a.ladder.map((x)=>
      "fraccion supuesta "+fmt(x.firstHalfShare*100,0)
      +" % supuesto: Kelly supuesto primera mitad "
      +"supuesta sin gol supuesto "
      +fmt(x.ninguno_cualquiera_mitad.kelly*100,2)
      +" % supuesto, cada mitad supuesta "
      +fmt(x.ninguno_cada_mitad.kelly*100,2)+" % supuesto")
      .join(" · ");
  }
  $("kns-share").addEventListener("input",render);
  render();
}
