"use strict";
/* Kelly exactamente un equipo sin gol en una mitad /
   exactly one team blank in a half (ola 76). SIMULADOR
   etiquetado: en la mitad supuesta nombrada supuesta,
   exactamente un equipo supuesto queda sin gol supuesto
   y el otro supuesto marca supuesto; distinto de al
   menos uno supuesto (ola 75) y de ninguno supuesto en
   una mitad supuesta (ola 74). lambda supuesto de
   equipo supuesto 1,55 supuesto, lambda supuesto rival
   supuesto 1,15 supuesto, fraccion supuesta de primer
   tiempo supuesto 45 % supuesto; primera mitad
   supuesta a cuota supuesta 2,04 supuesta, segunda a
   2,02 supuesta, alguna mitad supuesta a 1,36 supuesta,
   cada mitad supuesta a 4,05 supuesta. Identico a
   crossover/kelly_exactly_one_team_blank_half.py. */
const KEOB_TEAM=1.55,KEOB_RIVAL=1.15,KEOB_SHARE=0.45;
const KEOB_LINES=[["exactamente_uno_primera_mitad",2.04],
  ["exactamente_uno_segunda_mitad",2.02],
  ["exactamente_uno_alguna_mitad",1.36],
  ["exactamente_uno_cada_mitad",4.05]];
const KEOB_LADDER=[0.35,0.40,0.45,0.50,0.55];
function keobPoisson(lam,k){
  let f=1; for(let i=2;i<=k;i++) f*=i;
  return Math.exp(-lam)*Math.pow(lam,k)/f;}
function keobProbabilities(teamLambda,rivalLambda,share){
  if(!(teamLambda>0)||!(rivalLambda>=0)
     ||!(share>0&&share<1))
    throw new Error("supuestos positivos, fraccion en (0,1)");
  const out={exactamente_uno_alguna_mitad:0,
    exactamente_uno_primera_mitad:0,exactamente_uno_segunda_mitad:0,
    exactamente_uno_cada_mitad:0};
  for(let a=0;a<15;a++)for(let b=0;b<15;b++){
    const p1=keobPoisson(teamLambda*share,a)
      *keobPoisson(rivalLambda*share,b);
    for(let c=0;c<15;c++)for(let d=0;d<15;d++){
      const p=p1*keobPoisson(teamLambda*(1-share),c)
        *keobPoisson(rivalLambda*(1-share),d);
      const first=(a===0)!==(b===0),second=(c===0)!==(d===0);
      if(first||second) out.exactamente_uno_alguna_mitad+=p;
      if(first) out.exactamente_uno_primera_mitad+=p;
      if(second) out.exactamente_uno_segunda_mitad+=p;
      if(first&&second) out.exactamente_uno_cada_mitad+=p;}}
  return out;}
function keobLine(key,share){
  const row=KEOB_LINES.find((r)=>r[0]===key);
  if(!row) throw new Error("linea supuesta no soportada");
  const prob=keobProbabilities(KEOB_TEAM,KEOB_RIVAL,share)[key];
  const odds=row[1],b=odds-1;
  const ev=prob*b-(1-prob);
  return {key,odds,prob,evPerUnit:ev,
    kelly:Math.max(0,ev/b),breakevenOdds:1/prob};}
function analyzeKellyExactlyOneTeamBlankHalf(share=KEOB_SHARE){
  if(!(share>0&&share<1))
    throw new Error("fraccion supuesta en (0,1)");
  const chosen={};
  KEOB_LINES.forEach((r)=>{chosen[r[0]]=keobLine(r[0],share);});
  return {teamLambda:KEOB_TEAM,rivalLambda:KEOB_RIVAL,
    firstHalfShare:share,chosen,
    all:keobProbabilities(KEOB_TEAM,KEOB_RIVAL,share),
    ladder:KEOB_LADDER.map((x)=>{
      const row={firstHalfShare:x};
      KEOB_LINES.forEach((r)=>{row[r[0]]=keobLine(r[0],x);});
      return row;})};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeKellyExactlyOneTeamBlankHalf};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  const names={exactamente_uno_primera_mitad:"exactamente un equipo supuesto sin gol supuesto en la primera mitad supuesta",
    exactamente_uno_segunda_mitad:"exactamente un equipo supuesto sin gol supuesto en la segunda mitad supuesta",
    exactamente_uno_alguna_mitad:"exactamente un equipo supuesto sin gol supuesto en alguna mitad supuesta",
    exactamente_uno_cada_mitad:"exactamente un equipo supuesto sin gol supuesto en cada mitad supuesta"};
  function render(){
    const share=Number($("keob-share").value)/100;
    const a=analyzeKellyExactlyOneTeamBlankHalf(share),c=a.chosen;
    $("val-keob-share").textContent="fraccion supuesta de "
      +"primer tiempo supuesto "+fmt(share*100,0)
      +" % supuesto";
    $("out-keob-main").textContent=KEOB_LINES.map((r)=>{
      const t=c[r[0]];
      return names[r[0]]+" a cuota supuesta "
        +fmt(t.odds,3)+" supuesta: "
        +fmt(t.prob*100,2)
        +" % supuesto, Kelly supuesto "
        +fmt(t.kelly*100,2)+" % supuesto";
      }).join(" · ");
    $("out-keob-breakeven").textContent="cuotas supuestas "
      +"de equilibrio supuesto: "+KEOB_LINES.map((r)=>
      names[r[0]]+" "+fmt(c[r[0]].breakevenOdds,3)
      +" supuesta").join(" · ");
    $("out-keob-share").textContent="es casi un volado "
      +"supuesto en cada mitad supuesta; cargar supuesto "
      +"goles supuestos al primer tiempo supuesto apenas "
      +"mueve supuesta la probabilidad supuesta";
    $("out-keob-ladder").textContent=a.ladder.map((x)=>
      "fraccion supuesta "+fmt(x.firstHalfShare*100,0)
      +" % supuesto: Kelly supuesto primera mitad "
      +"supuesta sin gol supuesto "
      +fmt(x.exactamente_uno_primera_mitad.kelly*100,2)
      +" % supuesto, cada mitad supuesta "
      +fmt(x.exactamente_uno_cada_mitad.kelly*100,2)+" % supuesto")
      .join(" · ");
  }
  $("keob-share").addEventListener("input",render);
  render();
}
