"use strict";
/* Kelly al menos un equipo marca en una mitad / at
   least one team scores in a half (ola 78). SIMULADOR
   etiquetado: en la mitad supuesta nombrada supuesta,
   al menos un equipo supuesto marca supuesto;
   complemento supuesto exacto de ambos equipos
   supuestos sin gol supuesto (ola 77), declarado,
   distinto de ambos supuestos marcan supuesto (ola 73).
   lambda supuesto de equipo supuesto 1,55 supuesto,
   lambda supuesto rival supuesto 1,15 supuesto,
   fraccion supuesta de primer tiempo supuesto 45 %
   supuesto; primera mitad supuesta a cuota supuesta
   1,43 supuesta, segunda a 1,30 supuesta, alguna mitad
   supuesta a 1,075 supuesta, cada mitad supuesta a
   1,86 supuesta. Identico a
   crossover/kelly_at_least_one_team_scores_half.py. */
const KALOS_TEAM=1.55,KALOS_RIVAL=1.15,KALOS_SHARE=0.45;
const KALOS_LINES=[["al_menos_uno_marca_primera_mitad",1.43],
  ["al_menos_uno_marca_segunda_mitad",1.30],
  ["al_menos_uno_marca_alguna_mitad",1.075],
  ["al_menos_uno_marca_cada_mitad",1.86]];
const KALOS_LADDER=[0.35,0.40,0.45,0.50,0.55];
function kalosPoisson(lam,k){
  let f=1; for(let i=2;i<=k;i++) f*=i;
  return Math.exp(-lam)*Math.pow(lam,k)/f;}
function kalosProbabilities(teamLambda,rivalLambda,share){
  if(!(teamLambda>0)||!(rivalLambda>=0)
     ||!(share>0&&share<1))
    throw new Error("supuestos positivos, fraccion en (0,1)");
  const out={al_menos_uno_marca_alguna_mitad:0,
    al_menos_uno_marca_primera_mitad:0,al_menos_uno_marca_segunda_mitad:0,
    al_menos_uno_marca_cada_mitad:0};
  for(let a=0;a<15;a++)for(let b=0;b<15;b++){
    const p1=kalosPoisson(teamLambda*share,a)
      *kalosPoisson(rivalLambda*share,b);
    for(let c=0;c<15;c++)for(let d=0;d<15;d++){
      const p=p1*kalosPoisson(teamLambda*(1-share),c)
        *kalosPoisson(rivalLambda*(1-share),d);
      const first=(a+b>=1),second=(c+d>=1);
      if(first||second) out.al_menos_uno_marca_alguna_mitad+=p;
      if(first) out.al_menos_uno_marca_primera_mitad+=p;
      if(second) out.al_menos_uno_marca_segunda_mitad+=p;
      if(first&&second) out.al_menos_uno_marca_cada_mitad+=p;}}
  return out;}
function kalosLine(key,share){
  const row=KALOS_LINES.find((r)=>r[0]===key);
  if(!row) throw new Error("linea supuesta no soportada");
  const prob=kalosProbabilities(KALOS_TEAM,KALOS_RIVAL,share)[key];
  const odds=row[1],b=odds-1;
  const ev=prob*b-(1-prob);
  return {key,odds,prob,evPerUnit:ev,
    kelly:Math.max(0,ev/b),breakevenOdds:1/prob};}
function analyzeKellyAtLeastOneTeamScoresHalf(share=KALOS_SHARE){
  if(!(share>0&&share<1))
    throw new Error("fraccion supuesta en (0,1)");
  const chosen={};
  KALOS_LINES.forEach((r)=>{chosen[r[0]]=kalosLine(r[0],share);});
  return {teamLambda:KALOS_TEAM,rivalLambda:KALOS_RIVAL,
    firstHalfShare:share,chosen,
    all:kalosProbabilities(KALOS_TEAM,KALOS_RIVAL,share),
    ladder:KALOS_LADDER.map((x)=>{
      const row={firstHalfShare:x};
      KALOS_LINES.forEach((r)=>{row[r[0]]=kalosLine(r[0],x);});
      return row;})};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeKellyAtLeastOneTeamScoresHalf};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  const names={al_menos_uno_marca_primera_mitad:"al menos un equipo supuesto marca supuesto en la primera mitad supuesta",
    al_menos_uno_marca_segunda_mitad:"al menos un equipo supuesto marca supuesto en la segunda mitad supuesta",
    al_menos_uno_marca_alguna_mitad:"al menos un equipo supuesto marca supuesto en alguna mitad supuesta",
    al_menos_uno_marca_cada_mitad:"al menos un equipo supuesto marca supuesto en cada mitad supuesta"};
  function render(){
    const share=Number($("kalos-share").value)/100;
    const a=analyzeKellyAtLeastOneTeamScoresHalf(share),c=a.chosen;
    $("val-kalos-share").textContent="fraccion supuesta de "
      +"primer tiempo supuesto "+fmt(share*100,0)
      +" % supuesto";
    $("out-kalos-main").textContent=KALOS_LINES.map((r)=>{
      const t=c[r[0]];
      return names[r[0]]+" a cuota supuesta "
        +fmt(t.odds,3)+" supuesta: "
        +fmt(t.prob*100,2)
        +" % supuesto, Kelly supuesto "
        +fmt(t.kelly*100,2)+" % supuesto";
      }).join(" · ");
    $("out-kalos-breakeven").textContent="cuotas supuestas "
      +"de equilibrio supuesto: "+KALOS_LINES.map((r)=>
      names[r[0]]+" "+fmt(c[r[0]].breakevenOdds,3)
      +" supuesta").join(" · ");
    $("out-kalos-share").textContent="es el complemento "
      +"supuesto exacto de ambos equipos supuestos sin "
      +"gol supuesto en una mitad supuesta (ola 77), "
      +"declarado; cargar supuesto goles supuestos al "
      +"primer tiempo supuesto sube supuesta la "
      +"probabilidad supuesta de la primera mitad supuesta";
    $("out-kalos-ladder").textContent=a.ladder.map((x)=>
      "fraccion supuesta "+fmt(x.firstHalfShare*100,0)
      +" % supuesto: Kelly supuesto primera mitad "
      +"supuesta con gol supuesto "
      +fmt(x.al_menos_uno_marca_primera_mitad.kelly*100,2)
      +" % supuesto, cada mitad supuesta "
      +fmt(x.al_menos_uno_marca_cada_mitad.kelly*100,2)+" % supuesto")
      .join(" · ");
  }
  $("kalos-share").addEventListener("input",render);
  render();
}
