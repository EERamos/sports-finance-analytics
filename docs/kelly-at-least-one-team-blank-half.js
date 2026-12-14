"use strict";
/* Kelly al menos un equipo sin gol en una mitad / at
   least one team blank in a half (ola 75). SIMULADOR
   etiquetado: en la mitad supuesta nombrada supuesta,
   al menos un equipo supuesto queda sin gol supuesto;
   distinto de ningun equipo supuesto marca supuesto en
   una mitad supuesta (ola 74) y de ambos supuesto en
   una misma mitad supuesta (ola 73). lambda supuesto
   de equipo supuesto 1,55 supuesto, lambda supuesto
   rival supuesto 1,15 supuesto, fraccion supuesta de
   primer tiempo supuesto 45 % supuesto; primera mitad
   supuesta a cuota supuesta 1,27 supuesta, segunda a
   1,39 supuesta, alguna mitad supuesta a 1,07 supuesta,
   cada mitad supuesta a 1,76 supuesta. Identico a
   crossover/kelly_at_least_one_team_blank_half.py. */
const KALO_TEAM=1.55,KALO_RIVAL=1.15,KALO_SHARE=0.45;
const KALO_LINES=[["al_menos_uno_primera_mitad",1.27],
  ["al_menos_uno_segunda_mitad",1.39],
  ["al_menos_uno_alguna_mitad",1.07],
  ["al_menos_uno_cada_mitad",1.76]];
const KALO_LADDER=[0.35,0.40,0.45,0.50,0.55];
function kaloPoisson(lam,k){
  let f=1; for(let i=2;i<=k;i++) f*=i;
  return Math.exp(-lam)*Math.pow(lam,k)/f;}
function kaloProbabilities(teamLambda,rivalLambda,share){
  if(!(teamLambda>0)||!(rivalLambda>=0)
     ||!(share>0&&share<1))
    throw new Error("supuestos positivos, fraccion en (0,1)");
  const out={al_menos_uno_alguna_mitad:0,
    al_menos_uno_primera_mitad:0,al_menos_uno_segunda_mitad:0,
    al_menos_uno_cada_mitad:0};
  for(let a=0;a<15;a++)for(let b=0;b<15;b++){
    const p1=kaloPoisson(teamLambda*share,a)
      *kaloPoisson(rivalLambda*share,b);
    for(let c=0;c<15;c++)for(let d=0;d<15;d++){
      const p=p1*kaloPoisson(teamLambda*(1-share),c)
        *kaloPoisson(rivalLambda*(1-share),d);
      const first=a===0||b===0,second=c===0||d===0;
      if(first||second) out.al_menos_uno_alguna_mitad+=p;
      if(first) out.al_menos_uno_primera_mitad+=p;
      if(second) out.al_menos_uno_segunda_mitad+=p;
      if(first&&second) out.al_menos_uno_cada_mitad+=p;}}
  return out;}
function kaloLine(key,share){
  const row=KALO_LINES.find((r)=>r[0]===key);
  if(!row) throw new Error("linea supuesta no soportada");
  const prob=kaloProbabilities(KALO_TEAM,KALO_RIVAL,share)[key];
  const odds=row[1],b=odds-1;
  const ev=prob*b-(1-prob);
  return {key,odds,prob,evPerUnit:ev,
    kelly:Math.max(0,ev/b),breakevenOdds:1/prob};}
function analyzeKellyAtLeastOneTeamBlankHalf(share=KALO_SHARE){
  if(!(share>0&&share<1))
    throw new Error("fraccion supuesta en (0,1)");
  const chosen={};
  KALO_LINES.forEach((r)=>{chosen[r[0]]=kaloLine(r[0],share);});
  return {teamLambda:KALO_TEAM,rivalLambda:KALO_RIVAL,
    firstHalfShare:share,chosen,
    all:kaloProbabilities(KALO_TEAM,KALO_RIVAL,share),
    ladder:KALO_LADDER.map((x)=>{
      const row={firstHalfShare:x};
      KALO_LINES.forEach((r)=>{row[r[0]]=kaloLine(r[0],x);});
      return row;})};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeKellyAtLeastOneTeamBlankHalf};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  const names={al_menos_uno_primera_mitad:"al menos un equipo supuesto sin gol supuesto en la primera mitad supuesta",
    al_menos_uno_segunda_mitad:"al menos un equipo supuesto sin gol supuesto en la segunda mitad supuesta",
    al_menos_uno_alguna_mitad:"al menos un equipo supuesto sin gol supuesto en alguna mitad supuesta",
    al_menos_uno_cada_mitad:"al menos un equipo supuesto sin gol supuesto en cada mitad supuesta"};
  function render(){
    const share=Number($("kalo-share").value)/100;
    const a=analyzeKellyAtLeastOneTeamBlankHalf(share),c=a.chosen;
    $("val-kalo-share").textContent="fraccion supuesta de "
      +"primer tiempo supuesto "+fmt(share*100,0)
      +" % supuesto";
    $("out-kalo-main").textContent=KALO_LINES.map((r)=>{
      const t=c[r[0]];
      return names[r[0]]+" a cuota supuesta "
        +fmt(t.odds,3)+" supuesta: "
        +fmt(t.prob*100,2)
        +" % supuesto, Kelly supuesto "
        +fmt(t.kelly*100,2)+" % supuesto";
      }).join(" · ");
    $("out-kalo-breakeven").textContent="cuotas supuestas "
      +"de equilibrio supuesto: "+KALO_LINES.map((r)=>
      names[r[0]]+" "+fmt(c[r[0]].breakevenOdds,3)
      +" supuesta").join(" · ");
    $("out-kalo-share").textContent="cargar supuesto "
      +"goles supuestos al primer tiempo supuesto baja "
      +"supuesta la primera mitad supuesta y sube supuesta "
      +"la segunda mitad supuesta; alguna mitad supuesta "
      +"apenas se mueve supuesta";
    $("out-kalo-ladder").textContent=a.ladder.map((x)=>
      "fraccion supuesta "+fmt(x.firstHalfShare*100,0)
      +" % supuesto: Kelly supuesto primera mitad "
      +"supuesta sin gol supuesto "
      +fmt(x.al_menos_uno_primera_mitad.kelly*100,2)
      +" % supuesto, cada mitad supuesta "
      +fmt(x.al_menos_uno_cada_mitad.kelly*100,2)+" % supuesto")
      .join(" · ");
  }
  $("kalo-share").addEventListener("input",render);
  render();
}
