"use strict";
/* Kelly exactamente un equipo marca en una mitad /
   exactly one team scores in a half (ola 79). SIMULADOR
   etiquetado: en la mitad supuesta nombrada supuesta,
   exactamente un equipo supuesto marca supuesto y el
   otro supuesto queda sin gol supuesto; mismo evento
   supuesto que exactamente uno supuesto sin gol
   supuesto (ola 76), declarado, con cuotas supuestas
   distintas supuestas. lambda supuesto de equipo
   supuesto 1,55 supuesto, lambda supuesto rival
   supuesto 1,15 supuesto, fraccion supuesta de primer
   tiempo supuesto 45 % supuesto; primera mitad
   supuesta a cuota supuesta 2,06 supuesta, segunda a
   2,00 supuesta, alguna mitad supuesta a 1,38
   supuesta, cada mitad supuesta a 4,10 supuesta.
   Identico a
   crossover/kelly_exactly_one_team_scores_half.py. */
const KEOTS_TEAM=1.55,KEOTS_RIVAL=1.15,KEOTS_SHARE=0.45;
const KEOTS_LINES=[["exactamente_uno_marca_primera_mitad",2.06],
  ["exactamente_uno_marca_segunda_mitad",2.00],
  ["exactamente_uno_marca_alguna_mitad",1.38],
  ["exactamente_uno_marca_cada_mitad",4.10]];
const KEOTS_LADDER=[0.35,0.40,0.45,0.50,0.55];
function keotsPoisson(lam,k){
  let f=1; for(let i=2;i<=k;i++) f*=i;
  return Math.exp(-lam)*Math.pow(lam,k)/f;}
function keotsProbabilities(teamLambda,rivalLambda,share){
  if(!(teamLambda>0)||!(rivalLambda>=0)
     ||!(share>0&&share<1))
    throw new Error("supuestos positivos, fraccion en (0,1)");
  const out={exactamente_uno_marca_alguna_mitad:0,
    exactamente_uno_marca_primera_mitad:0,exactamente_uno_marca_segunda_mitad:0,
    exactamente_uno_marca_cada_mitad:0};
  for(let a=0;a<15;a++)for(let b=0;b<15;b++){
    const p1=keotsPoisson(teamLambda*share,a)
      *keotsPoisson(rivalLambda*share,b);
    for(let c=0;c<15;c++)for(let d=0;d<15;d++){
      const p=p1*keotsPoisson(teamLambda*(1-share),c)
        *keotsPoisson(rivalLambda*(1-share),d);
      const first=(a>=1)!==(b>=1),second=(c>=1)!==(d>=1);
      if(first||second) out.exactamente_uno_marca_alguna_mitad+=p;
      if(first) out.exactamente_uno_marca_primera_mitad+=p;
      if(second) out.exactamente_uno_marca_segunda_mitad+=p;
      if(first&&second) out.exactamente_uno_marca_cada_mitad+=p;}}
  return out;}
function keotsLine(key,share){
  const row=KEOTS_LINES.find((r)=>r[0]===key);
  if(!row) throw new Error("linea supuesta no soportada");
  const prob=keotsProbabilities(KEOTS_TEAM,KEOTS_RIVAL,share)[key];
  const odds=row[1],b=odds-1;
  const ev=prob*b-(1-prob);
  return {key,odds,prob,evPerUnit:ev,
    kelly:Math.max(0,ev/b),breakevenOdds:1/prob};}
function analyzeKellyExactlyOneTeamScoresHalf(share=KEOTS_SHARE){
  if(!(share>0&&share<1))
    throw new Error("fraccion supuesta en (0,1)");
  const chosen={};
  KEOTS_LINES.forEach((r)=>{chosen[r[0]]=keotsLine(r[0],share);});
  return {teamLambda:KEOTS_TEAM,rivalLambda:KEOTS_RIVAL,
    firstHalfShare:share,chosen,
    all:keotsProbabilities(KEOTS_TEAM,KEOTS_RIVAL,share),
    ladder:KEOTS_LADDER.map((x)=>{
      const row={firstHalfShare:x};
      KEOTS_LINES.forEach((r)=>{row[r[0]]=keotsLine(r[0],x);});
      return row;})};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeKellyExactlyOneTeamScoresHalf};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  const names={exactamente_uno_marca_primera_mitad:"exactamente un equipo supuesto marca supuesto en la primera mitad supuesta",
    exactamente_uno_marca_segunda_mitad:"exactamente un equipo supuesto marca supuesto en la segunda mitad supuesta",
    exactamente_uno_marca_alguna_mitad:"exactamente un equipo supuesto marca supuesto en alguna mitad supuesta",
    exactamente_uno_marca_cada_mitad:"exactamente un equipo supuesto marca supuesto en cada mitad supuesta"};
  function render(){
    const share=Number($("keots-share").value)/100;
    const a=analyzeKellyExactlyOneTeamScoresHalf(share),c=a.chosen;
    $("val-keots-share").textContent="fraccion supuesta de "
      +"primer tiempo supuesto "+fmt(share*100,0)
      +" % supuesto";
    $("out-keots-main").textContent=KEOTS_LINES.map((r)=>{
      const t=c[r[0]];
      return names[r[0]]+" a cuota supuesta "
        +fmt(t.odds,3)+" supuesta: "
        +fmt(t.prob*100,2)
        +" % supuesto, Kelly supuesto "
        +fmt(t.kelly*100,2)+" % supuesto";
      }).join(" · ");
    $("out-keots-breakeven").textContent="cuotas supuestas "
      +"de equilibrio supuesto: "+KEOTS_LINES.map((r)=>
      names[r[0]]+" "+fmt(c[r[0]].breakevenOdds,3)
      +" supuesta").join(" · ");
    $("out-keots-share").textContent="es el mismo evento "
      +"supuesto que exactamente un equipo supuesto sin "
      +"gol supuesto en una mitad supuesta (ola 76), "
      +"declarado; cambian supuestas las cuotas supuestas";
    $("out-keots-ladder").textContent=a.ladder.map((x)=>
      "fraccion supuesta "+fmt(x.firstHalfShare*100,0)
      +" % supuesto: Kelly supuesto primera mitad "
      +"supuesta que marca supuesto "
      +fmt(x.exactamente_uno_marca_primera_mitad.kelly*100,2)
      +" % supuesto, cada mitad supuesta "
      +fmt(x.exactamente_uno_marca_cada_mitad.kelly*100,2)+" % supuesto")
      .join(" · ");
  }
  $("keots-share").addEventListener("input",render);
  render();
}
