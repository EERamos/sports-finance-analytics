"use strict";
/* Kelly ambos equipos en blanco en exactamente una
   mitad cada uno / both teams blank in exactly one
   half (ola 82). SIMULADOR etiquetado: cada equipo
   supuesto en blanco supuesto en exactamente una
   mitad supuesta. lambda supuesto de equipo supuesto
   1,55 supuesto, lambda supuesto rival supuesto 1,15
   supuesto, fraccion supuesta de primer tiempo
   supuesto 45 % supuesto; cada uno supuesto a cuota
   supuesta 4,20 supuesta, misma mitad supuesta a 8,30
   supuesta, mitades supuestas opuestas a 8,60
   supuesta, ambas mitades supuestas a 15,5 supuesta.
   Identico a
   crossover/kelly_both_teams_blank_exactly_one_half.py. */
const KBTB_TEAM=1.55,KBTB_RIVAL=1.15,KBTB_SHARE=0.45;
const KBTB_LINES=[["ambos_en_blanco_exactamente_una_cada_uno",4.20],
  ["en_blanco_misma_mitad_exactamente_una",8.30],
  ["en_blanco_mitades_opuestas",8.60],
  ["ambos_en_blanco_ambas_mitades",15.5]];
const KBTB_LADDER=[0.35,0.40,0.45,0.50,0.55];
function kbtbPoisson(lam,k){
  let f=1; for(let i=2;i<=k;i++) f*=i;
  return Math.exp(-lam)*Math.pow(lam,k)/f;}
function kbtbProbabilities(teamLambda,rivalLambda,share){
  if(!(teamLambda>0)||!(rivalLambda>=0)
     ||!(share>0&&share<1))
    throw new Error("supuestos positivos, fraccion en (0,1)");
  const out={ambos_en_blanco_exactamente_una_cada_uno:0,
    en_blanco_misma_mitad_exactamente_una:0,
    en_blanco_mitades_opuestas:0,
    ambos_en_blanco_ambas_mitades:0};
  for(let a=0;a<15;a++)for(let b=0;b<15;b++){
    const p1=kbtbPoisson(teamLambda*share,a)
      *kbtbPoisson(rivalLambda*share,b);
    for(let c=0;c<15;c++)for(let d=0;d<15;d++){
      const p=p1*kbtbPoisson(teamLambda*(1-share),c)
        *kbtbPoisson(rivalLambda*(1-share),d);
      const tb1=a===0,tb2=c===0,rb1=b===0,rb2=d===0;
      if(tb1!==tb2&&rb1!==rb2){
        out.ambos_en_blanco_exactamente_una_cada_uno+=p;
        if(tb1===rb1)
          out.en_blanco_misma_mitad_exactamente_una+=p;
        else out.en_blanco_mitades_opuestas+=p;}
      if(tb1&&tb2&&rb1&&rb2)
        out.ambos_en_blanco_ambas_mitades+=p;}}
  return out;}
function kbtbLine(key,share){
  const row=KBTB_LINES.find((r)=>r[0]===key);
  if(!row) throw new Error("linea supuesta no soportada");
  const prob=kbtbProbabilities(KBTB_TEAM,KBTB_RIVAL,share)[key];
  const odds=row[1],b=odds-1;
  const ev=prob*b-(1-prob);
  return {key,odds,prob,evPerUnit:ev,
    kelly:Math.max(0,ev/b),breakevenOdds:1/prob};}
function analyzeKellyBothTeamsBlankExactlyOneHalf(share=KBTB_SHARE){
  if(!(share>0&&share<1))
    throw new Error("fraccion supuesta en (0,1)");
  const chosen={};
  KBTB_LINES.forEach((r)=>{chosen[r[0]]=kbtbLine(r[0],share);});
  return {teamLambda:KBTB_TEAM,rivalLambda:KBTB_RIVAL,
    firstHalfShare:share,chosen,
    all:kbtbProbabilities(KBTB_TEAM,KBTB_RIVAL,share),
    ladder:KBTB_LADDER.map((x)=>{
      const row={firstHalfShare:x};
      KBTB_LINES.forEach((r)=>{row[r[0]]=kbtbLine(r[0],x);});
      return row;})};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeKellyBothTeamsBlankExactlyOneHalf};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  const names={ambos_en_blanco_exactamente_una_cada_uno:"ambos supuestos en blanco supuesto en exactamente una mitad supuesta cada uno supuesto",
    en_blanco_misma_mitad_exactamente_una:"en blanco supuesto en la misma mitad supuesta exactamente una",
    en_blanco_mitades_opuestas:"en blanco supuesto en mitades supuestas opuestas",
    ambos_en_blanco_ambas_mitades:"ambos supuestos en blanco supuesto en ambas mitades supuestas"};
  function render(){
    const share=Number($("kbtb-share").value)/100;
    const a=analyzeKellyBothTeamsBlankExactlyOneHalf(share),c=a.chosen;
    $("val-kbtb-share").textContent="fraccion supuesta de "
      +"primer tiempo supuesto "+fmt(share*100,0)
      +" % supuesto";
    $("out-kbtb-main").textContent=KBTB_LINES.map((r)=>{
      const t=c[r[0]];
      return names[r[0]]+" a cuota supuesta "
        +fmt(t.odds,3)+" supuesta: "
        +fmt(t.prob*100,2)
        +" % supuesto, Kelly supuesto "
        +fmt(t.kelly*100,2)+" % supuesto";
      }).join(" · ");
    $("out-kbtb-breakeven").textContent="cuotas supuestas "
      +"de equilibrio supuesto: "+KBTB_LINES.map((r)=>
      names[r[0]]+" "+fmt(c[r[0]].breakevenOdds,3)
      +" supuesta").join(" · ");
    $("out-kbtb-share").textContent="misma mitad supuesta "
      +"mas mitades supuestas opuestas suma supuesto el "
      +"total supuesto de cada uno supuesto en blanco "
      +"supuesto en exactamente una mitad supuesta, "
      +"declarado";
    $("out-kbtb-ladder").textContent=a.ladder.map((x)=>
      "fraccion supuesta "+fmt(x.firstHalfShare*100,0)
      +" % supuesto: Kelly supuesto cada uno supuesto "
      +"en blanco supuesto en exactamente una mitad "
      +"supuesta "
      +fmt(x.ambos_en_blanco_exactamente_una_cada_uno.kelly*100,2)
      +" % supuesto, ambas mitades supuestas "
      +fmt(x.ambos_en_blanco_ambas_mitades.kelly*100,2)+" % supuesto")
      .join(" · ");
  }
  $("kbtb-share").addEventListener("input",render);
  render();
}
