"use strict";
/* Kelly marcar en ambas mitades / score both halves (ola 66).
   SIMULADOR etiquetado: lambda supuesto de equipo
   supuesto 1,55 supuesto, lambda supuesto rival
   supuesto 1,15 supuesto, fraccion supuesta de primer
   tiempo supuesto 45 % supuesto; equipo supuesto marca
   supuesto ambas supuestas a cuota supuesta 3,60
   supuesta, rival supuesto marca supuesto ambas
   supuestas a 5,45 supuesta, ambos supuestos marcan
   supuestos ambas supuestas a 18,8 supuesta, alguno
   supuesto marca supuesto ambas supuestas a 2,42
   supuesta. Identico a
   crossover/kelly_score_both_halves.py. */
const KSB_TEAM=1.55,KSB_RIVAL=1.15,KSB_SHARE=0.45;
const KSB_LINES=[["equipo_marca_ambas",3.60],
  ["rival_marca_ambas",5.45],["ambos_marcan_ambas",18.8],
  ["alguno_marca_ambas",2.42]];
const KSB_LADDER=[0.35,0.40,0.45,0.50,0.55];
function ksbPoisson(lam,k){
  let f=1; for(let i=2;i<=k;i++) f*=i;
  return Math.exp(-lam)*Math.pow(lam,k)/f;}
function ksbProbabilities(teamLambda,rivalLambda,share){
  if(!(teamLambda>0)||!(rivalLambda>=0)
     ||!(share>0&&share<1))
    throw new Error("supuestos positivos, fraccion en (0,1)");
  const out={equipo_marca_ambas:0,rival_marca_ambas:0,
    ambos_marcan_ambas:0,alguno_marca_ambas:0};
  for(let a=0;a<15;a++)for(let b=0;b<15;b++){
    const p1=ksbPoisson(teamLambda*share,a)
      *ksbPoisson(rivalLambda*share,b);
    for(let c=0;c<15;c++)for(let d=0;d<15;d++){
      const p=p1*ksbPoisson(teamLambda*(1-share),c)
        *ksbPoisson(rivalLambda*(1-share),d);
      if(a>0&&c>0) out.equipo_marca_ambas+=p;
      if(b>0&&d>0) out.rival_marca_ambas+=p;
      if(a>0&&c>0&&b>0&&d>0)
        out.ambos_marcan_ambas+=p;
      if((a>0&&c>0)||(b>0&&d>0))
        out.alguno_marca_ambas+=p;}}
  return out;}
function ksbLine(key,share){
  const row=KSB_LINES.find((r)=>r[0]===key);
  if(!row) throw new Error("linea supuesta no soportada");
  const prob=ksbProbabilities(KSB_TEAM,KSB_RIVAL,share)[key];
  const odds=row[1],b=odds-1;
  const ev=prob*b-(1-prob);
  return {key,odds,prob,evPerUnit:ev,
    kelly:Math.max(0,ev/b),breakevenOdds:1/prob};}
function analyzeKellyScoreBothHalves(share=KSB_SHARE){
  if(!(share>0&&share<1))
    throw new Error("fraccion supuesta en (0,1)");
  const chosen={};
  KSB_LINES.forEach((r)=>{chosen[r[0]]=ksbLine(r[0],share);});
  return {teamLambda:KSB_TEAM,rivalLambda:KSB_RIVAL,
    firstHalfShare:share,chosen,
    all:ksbProbabilities(KSB_TEAM,KSB_RIVAL,share),
    ladder:KSB_LADDER.map((x)=>{
      const row={firstHalfShare:x};
      KSB_LINES.forEach((r)=>{row[r[0]]=ksbLine(r[0],x);});
      return row;})};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeKellyScoreBothHalves};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  const names={equipo_marca_ambas:"equipo supuesto marca supuesto en ambas mitades supuestas",
    rival_marca_ambas:"rival supuesto marca supuesto en ambas mitades supuestas",
    ambos_marcan_ambas:"ambos supuestos marcan supuestos en ambas mitades supuestas",
    alguno_marca_ambas:"alguno supuesto marca supuesto en ambas mitades supuestas"};
  function render(){
    const share=Number($("ksbh-share").value)/100;
    const a=analyzeKellyScoreBothHalves(share),c=a.chosen;
    $("val-ksbh-share").textContent="fraccion supuesta de "
      +"primer tiempo supuesto "+fmt(share*100,0)
      +" % supuesto";
    $("out-ksbh-main").textContent=KSB_LINES.map((r)=>{
      const t=c[r[0]];
      return names[r[0]]+" a cuota supuesta "
        +fmt(t.odds,2)+" supuesta: "
        +fmt(t.prob*100,2)
        +" % supuesto, Kelly supuesto "
        +fmt(t.kelly*100,2)+" % supuesto";
      }).join(" · ");
    $("out-ksbh-breakeven").textContent="cuotas supuestas "
      +"de equilibrio supuesto: "+KSB_LINES.map((r)=>
      names[r[0]]+" "+fmt(c[r[0]].breakevenOdds,3)
      +" supuesta").join(" · ");
    $("out-ksbh-share").textContent="marcar supuesto en "
      +"ambas mitades supuestas exige supuesto gol "
      +"supuesto en cada mitad supuesta: la fraccion "
      +"supuesta mueve supuesta la linea supuesta y es "
      +"maxima supuesta al 50 % supuesto";
    $("out-ksbh-ladder").textContent=a.ladder.map((x)=>
      "fraccion supuesta "+fmt(x.firstHalfShare*100,0)
      +" % supuesto: Kelly supuesto equipo supuesto "
      +"marca supuesto ambas supuestas "
      +fmt(x.equipo_marca_ambas.kelly*100,2)
      +" % supuesto, alguno supuesto "
      +fmt(x.alguno_marca_ambas.kelly*100,2)+" % supuesto")
      .join(" · ");
  }
  $("ksbh-share").addEventListener("input",render);
  render();
}
