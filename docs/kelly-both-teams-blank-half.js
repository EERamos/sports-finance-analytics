"use strict";
/* Kelly ambos equipos sin gol en una mitad / both
   teams blank in a half (ola 77). SIMULADOR
   etiquetado: en la mitad supuesta nombrada supuesta,
   ambos equipos supuestos quedan sin gol supuesto a
   la vez supuesta; identidad declarada con ninguno
   supuesto marca supuesto en una mitad supuesta (ola
   74), distinto de exactamente uno supuesto (ola 76).
   lambda supuesto de equipo supuesto 1,55 supuesto,
   lambda supuesto rival supuesto 1,15 supuesto,
   fraccion supuesta de primer tiempo supuesto 45 %
   supuesto; primera mitad supuesta a cuota supuesta
   3,48 supuesta, segunda a 4,52 supuesta, alguna mitad
   supuesta a 2,21 supuesta, cada mitad supuesta a
   15,0 supuesta. Identico a
   crossover/kelly_both_teams_blank_half.py. */
const KBBH_TEAM=1.55,KBBH_RIVAL=1.15,KBBH_SHARE=0.45;
const KBBH_LINES=[["ambos_sin_gol_primera_mitad",3.48],
  ["ambos_sin_gol_segunda_mitad",4.52],
  ["ambos_sin_gol_alguna_mitad",2.21],
  ["ambos_sin_gol_cada_mitad",15.0]];
const KBBH_LADDER=[0.35,0.40,0.45,0.50,0.55];
function kbbhPoisson(lam,k){
  let f=1; for(let i=2;i<=k;i++) f*=i;
  return Math.exp(-lam)*Math.pow(lam,k)/f;}
function kbbhProbabilities(teamLambda,rivalLambda,share){
  if(!(teamLambda>0)||!(rivalLambda>=0)
     ||!(share>0&&share<1))
    throw new Error("supuestos positivos, fraccion en (0,1)");
  const out={ambos_sin_gol_alguna_mitad:0,
    ambos_sin_gol_primera_mitad:0,ambos_sin_gol_segunda_mitad:0,
    ambos_sin_gol_cada_mitad:0};
  for(let a=0;a<15;a++)for(let b=0;b<15;b++){
    const p1=kbbhPoisson(teamLambda*share,a)
      *kbbhPoisson(rivalLambda*share,b);
    for(let c=0;c<15;c++)for(let d=0;d<15;d++){
      const p=p1*kbbhPoisson(teamLambda*(1-share),c)
        *kbbhPoisson(rivalLambda*(1-share),d);
      const first=(a===0&&b===0),second=(c===0&&d===0);
      if(first||second) out.ambos_sin_gol_alguna_mitad+=p;
      if(first) out.ambos_sin_gol_primera_mitad+=p;
      if(second) out.ambos_sin_gol_segunda_mitad+=p;
      if(first&&second) out.ambos_sin_gol_cada_mitad+=p;}}
  return out;}
function kbbhLine(key,share){
  const row=KBBH_LINES.find((r)=>r[0]===key);
  if(!row) throw new Error("linea supuesta no soportada");
  const prob=kbbhProbabilities(KBBH_TEAM,KBBH_RIVAL,share)[key];
  const odds=row[1],b=odds-1;
  const ev=prob*b-(1-prob);
  return {key,odds,prob,evPerUnit:ev,
    kelly:Math.max(0,ev/b),breakevenOdds:1/prob};}
function analyzeKellyBothTeamsBlankHalf(share=KBBH_SHARE){
  if(!(share>0&&share<1))
    throw new Error("fraccion supuesta en (0,1)");
  const chosen={};
  KBBH_LINES.forEach((r)=>{chosen[r[0]]=kbbhLine(r[0],share);});
  return {teamLambda:KBBH_TEAM,rivalLambda:KBBH_RIVAL,
    firstHalfShare:share,chosen,
    all:kbbhProbabilities(KBBH_TEAM,KBBH_RIVAL,share),
    ladder:KBBH_LADDER.map((x)=>{
      const row={firstHalfShare:x};
      KBBH_LINES.forEach((r)=>{row[r[0]]=kbbhLine(r[0],x);});
      return row;})};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeKellyBothTeamsBlankHalf};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  const names={ambos_sin_gol_primera_mitad:"ambos equipos supuestos sin gol supuesto en la primera mitad supuesta",
    ambos_sin_gol_segunda_mitad:"ambos equipos supuestos sin gol supuesto en la segunda mitad supuesta",
    ambos_sin_gol_alguna_mitad:"ambos equipos supuestos sin gol supuesto en alguna mitad supuesta",
    ambos_sin_gol_cada_mitad:"ambos equipos supuestos sin gol supuesto en cada mitad supuesta"};
  function render(){
    const share=Number($("kbbh-share").value)/100;
    const a=analyzeKellyBothTeamsBlankHalf(share),c=a.chosen;
    $("val-kbbh-share").textContent="fraccion supuesta de "
      +"primer tiempo supuesto "+fmt(share*100,0)
      +" % supuesto";
    $("out-kbbh-main").textContent=KBBH_LINES.map((r)=>{
      const t=c[r[0]];
      return names[r[0]]+" a cuota supuesta "
        +fmt(t.odds,3)+" supuesta: "
        +fmt(t.prob*100,2)
        +" % supuesto, Kelly supuesto "
        +fmt(t.kelly*100,2)+" % supuesto";
      }).join(" · ");
    $("out-kbbh-breakeven").textContent="cuotas supuestas "
      +"de equilibrio supuesto: "+KBBH_LINES.map((r)=>
      names[r[0]]+" "+fmt(c[r[0]].breakevenOdds,3)
      +" supuesta").join(" · ");
    $("out-kbbh-share").textContent="es el mismo evento "
      +"supuesto que ninguno supuesto marca supuesto en "
      +"una mitad supuesta (ola 74), declarado; cargar "
      +"supuesto goles supuestos al primer tiempo "
      +"supuesto baja supuesta la probabilidad supuesta "
      +"de la primera mitad supuesta";
    $("out-kbbh-ladder").textContent=a.ladder.map((x)=>
      "fraccion supuesta "+fmt(x.firstHalfShare*100,0)
      +" % supuesto: Kelly supuesto primera mitad "
      +"supuesta sin gol supuesto "
      +fmt(x.ambos_sin_gol_primera_mitad.kelly*100,2)
      +" % supuesto, cada mitad supuesta "
      +fmt(x.ambos_sin_gol_cada_mitad.kelly*100,2)+" % supuesto")
      .join(" · ");
  }
  $("kbbh-share").addEventListener("input",render);
  render();
}
