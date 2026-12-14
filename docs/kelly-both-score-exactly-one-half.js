"use strict";
/* Kelly ambos marcan en exactamente una mitad /
   both teams score in exactly one half (ola 86).
   SIMULADOR etiquetado: en exactamente una mitad
   supuesta marcan supuesto los dos equipos
   supuestos. lambda supuesto de equipo supuesto
   1,55 supuesto, lambda supuesto rival supuesto 1,15
   supuesto, fraccion supuesta de primer tiempo
   supuesto 45 % supuesto; exactamente una mitad
   supuesta a cuota supuesta 2,86 supuesta, al menos
   una supuesta a 2,48 supuesta, ambas supuestas a
   19,00 supuesta, ninguna supuesta a 1,78 supuesta.
   Identico a
   crossover/kelly_both_score_exactly_one_half.py. */
const KBSE_TEAM=1.55,KBSE_RIVAL=1.15,KBSE_SHARE=0.45;
const KBSE_LINES=[["ambos_marca_exactamente_una_mitad",2.86],
  ["al_menos_una_mitad_ambos_marca",2.48],
  ["ambas_mitades_ambos_marca",19.00],
  ["ninguna_mitad_ambos_marca",1.78]];
const KBSE_LADDER=[0.35,0.40,0.45,0.50,0.55];
function kbsePoisson(lam,k){
  let f=1; for(let i=2;i<=k;i++) f*=i;
  return Math.exp(-lam)*Math.pow(lam,k)/f;}
function kbseProbabilities(teamLambda,rivalLambda,share){
  if(!(teamLambda>0)||!(rivalLambda>=0)
     ||!(share>0&&share<1))
    throw new Error("supuestos positivos, fraccion en (0,1)");
  const out={ambos_marca_exactamente_una_mitad:0,
    al_menos_una_mitad_ambos_marca:0,
    ambas_mitades_ambos_marca:0,
    ninguna_mitad_ambos_marca:0};
  for(let a=0;a<15;a++)for(let b=0;b<15;b++){
    const p1=kbsePoisson(teamLambda*share,a)
      *kbsePoisson(rivalLambda*share,b);
    for(let c=0;c<15;c++)for(let d=0;d<15;d++){
      const p=p1*kbsePoisson(teamLambda*(1-share),c)
        *kbsePoisson(rivalLambda*(1-share),d);
      const first=(a>0&&b>0),second=(c>0&&d>0);
      const count=(first?1:0)+(second?1:0);
      if(count>=1)
        out.al_menos_una_mitad_ambos_marca+=p;
      if(count===1)
        out.ambos_marca_exactamente_una_mitad+=p;
      else if(count===2)
        out.ambas_mitades_ambos_marca+=p;
      else
        out.ninguna_mitad_ambos_marca+=p;}}
  return out;}
function kbseLine(key,share){
  const row=KBSE_LINES.find((r)=>r[0]===key);
  if(!row) throw new Error("linea supuesta no soportada");
  const prob=kbseProbabilities(KBSE_TEAM,KBSE_RIVAL,share)[key];
  const odds=row[1],b=odds-1;
  const ev=prob*b-(1-prob);
  return {key,odds,prob,evPerUnit:ev,
    kelly:Math.max(0,ev/b),breakevenOdds:1/prob};}
function analyzeKellyBothScoreExactlyOneHalf(share=KBSE_SHARE){
  if(!(share>0&&share<1))
    throw new Error("fraccion supuesta en (0,1)");
  const chosen={};
  KBSE_LINES.forEach((r)=>{chosen[r[0]]=kbseLine(r[0],share);});
  return {teamLambda:KBSE_TEAM,rivalLambda:KBSE_RIVAL,
    firstHalfShare:share,chosen,
    all:kbseProbabilities(KBSE_TEAM,KBSE_RIVAL,share),
    ladder:KBSE_LADDER.map((x)=>{
      const row={firstHalfShare:x};
      KBSE_LINES.forEach((r)=>{row[r[0]]=kbseLine(r[0],x);});
      return row;})};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeKellyBothScoreExactlyOneHalf};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  const names={ambos_marca_exactamente_una_mitad:"ambos supuesto marcan supuesto en exactamente una mitad supuesta",
    al_menos_una_mitad_ambos_marca:"al menos una mitad supuesta con ambos supuesto marcando supuesto",
    ambas_mitades_ambos_marca:"ambas mitades supuestas con ambos supuesto marcando supuesto",
    ninguna_mitad_ambos_marca:"ninguna mitad supuesta con ambos supuesto marcando supuesto"};
  function render(){
    const share=Number($("kbse-share").value)/100;
    const a=analyzeKellyBothScoreExactlyOneHalf(share),c=a.chosen;
    $("val-kbse-share").textContent="fraccion supuesta de "
      +"primer tiempo supuesto "+fmt(share*100,0)
      +" % supuesto";
    $("out-kbse-main").textContent=KBSE_LINES.map((r)=>{
      const t=c[r[0]];
      return names[r[0]]+" a cuota supuesta "
        +fmt(t.odds,3)+" supuesta: "
        +fmt(t.prob*100,2)
        +" % supuesto, Kelly supuesto "
        +fmt(t.kelly*100,2)+" % supuesto";
      }).join(" · ");
    $("out-kbse-breakeven").textContent="cuotas supuestas "
      +"de equilibrio supuesto: "+KBSE_LINES.map((r)=>
      names[r[0]]+" "+fmt(c[r[0]].breakevenOdds,3)
      +" supuesta").join(" · ");
    $("out-kbse-share").textContent="exactamente una "
      +"mitad supuesta mas ambas supuestas mas ninguna "
      +"supuesta suma supuesto uno supuesto, y "
      +"exactamente una supuesta mas ambas supuestas es "
      +"al menos una supuesta, declarado";
    $("out-kbse-ladder").textContent=a.ladder.map((x)=>
      "fraccion supuesta "+fmt(x.firstHalfShare*100,0)
      +" % supuesto: Kelly supuesto ambos supuesto "
      +"marcan supuesto en exactamente una mitad "
      +"supuesta "
      +fmt(x.ambos_marca_exactamente_una_mitad.kelly*100,2)
      +" % supuesto, al menos una supuesta "
      +fmt(x.al_menos_una_mitad_ambos_marca.kelly*100,2)+" % supuesto")
      .join(" · ");
  }
  $("kbse-share").addEventListener("input",render);
  render();
}
