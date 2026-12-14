"use strict";
/* Kelly ambas mitades / both halves (ola 63).
   SIMULADOR etiquetado: lambda supuesto de equipo
   supuesto 1,55 supuesto, lambda supuesto rival
   supuesto 1,15 supuesto, fraccion supuesta de primer
   tiempo supuesto 45 % supuesto; equipo supuesto ambas
   supuestas a cuota supuesta 7,80 supuesta, rival
   supuesto ambas supuestas a 17,50 supuesta, empate
   supuesto ambas supuestas a 6,90 supuesta, marca
   supuesto ambas supuestas a 3,60 supuesta. Identico a
   crossover/kelly_both_halves.py. */
const KBH_TEAM=1.55,KBH_RIVAL=1.15,KBH_SHARE=0.45;
const KBH_LINES=[["equipo_ambas",7.80],
  ["rival_ambas",17.50],["empate_ambas",6.90],
  ["marca_ambas",3.60]];
const KBH_LADDER=[0.35,0.40,0.45,0.50,0.55];
function kbhPoisson(lam,k){
  let f=1; for(let i=2;i<=k;i++) f*=i;
  return Math.exp(-lam)*Math.pow(lam,k)/f;}
function kbhResult(gf,ga){return gf>ga?1:gf===ga?0:-1;}
function kbhProbabilities(teamLambda,rivalLambda,share){
  if(!(teamLambda>0)||!(rivalLambda>=0)
     ||!(share>0&&share<1))
    throw new Error("supuestos positivos, fraccion en (0,1)");
  const out={equipo_ambas:0,rival_ambas:0,
    empate_ambas:0,marca_ambas:0};
  for(let a=0;a<15;a++)for(let b=0;b<15;b++){
    const r1=kbhResult(a,b);
    const p1=kbhPoisson(teamLambda*share,a)
      *kbhPoisson(rivalLambda*share,b);
    for(let c=0;c<15;c++)for(let d=0;d<15;d++){
      const r2=kbhResult(c,d);
      const p=p1*kbhPoisson(teamLambda*(1-share),c)
        *kbhPoisson(rivalLambda*(1-share),d);
      if(r1===1&&r2===1) out.equipo_ambas+=p;
      if(r1===-1&&r2===-1) out.rival_ambas+=p;
      if(r1===0&&r2===0) out.empate_ambas+=p;
      if(a>0&&c>0) out.marca_ambas+=p;}}
  return out;}
function kbhLine(key,share){
  const row=KBH_LINES.find((r)=>r[0]===key);
  if(!row) throw new Error("linea supuesta no soportada");
  const prob=kbhProbabilities(KBH_TEAM,KBH_RIVAL,share)[key];
  const odds=row[1],b=odds-1;
  const ev=prob*b-(1-prob);
  return {key,odds,prob,evPerUnit:ev,
    kelly:Math.max(0,ev/b),breakevenOdds:1/prob};}
function analyzeKellyBothHalves(share=KBH_SHARE){
  if(!(share>0&&share<1))
    throw new Error("fraccion supuesta en (0,1)");
  const chosen={};
  KBH_LINES.forEach((r)=>{chosen[r[0]]=kbhLine(r[0],share);});
  return {teamLambda:KBH_TEAM,rivalLambda:KBH_RIVAL,
    firstHalfShare:share,chosen,
    all:kbhProbabilities(KBH_TEAM,KBH_RIVAL,share),
    ladder:KBH_LADDER.map((x)=>{
      const row={firstHalfShare:x};
      KBH_LINES.forEach((r)=>{row[r[0]]=kbhLine(r[0],x);});
      return row;})};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeKellyBothHalves};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  const names={equipo_ambas:"equipo supuesto gana supuesto ambas mitades supuestas",
    rival_ambas:"rival supuesto gana supuesto ambas mitades supuestas",
    empate_ambas:"empate supuesto en ambas mitades supuestas",
    marca_ambas:"equipo supuesto marca supuesto en ambas mitades supuestas"};
  function render(){
    const share=Number($("kbh-share").value)/100;
    const a=analyzeKellyBothHalves(share),c=a.chosen;
    $("val-kbh-share").textContent="fraccion supuesta de "
      +"primer tiempo supuesto "+fmt(share*100,0)
      +" % supuesto";
    $("out-kbh-main").textContent=KBH_LINES.map((r)=>{
      const t=c[r[0]];
      return names[r[0]]+" a cuota supuesta "
        +fmt(t.odds,2)+" supuesta: "
        +fmt(t.prob*100,2)
        +" % supuesto, Kelly supuesto "
        +fmt(t.kelly*100,2)+" % supuesto";
      }).join(" · ");
    $("out-kbh-breakeven").textContent="cuotas supuestas "
      +"de equilibrio supuesto: "+KBH_LINES.map((r)=>
      names[r[0]]+" "+fmt(c[r[0]].breakevenOdds,3)
      +" supuesta").join(" · ");
    $("out-kbh-share").textContent="ganar supuesta ambas "
      +"supuestas es simetrico supuesto en la fraccion "
      +"supuesta: maximo supuesto al 50 % supuesto, y el "
      +"empate supuesto ambas supuestas es minimo "
      +"supuesto ahi supuesto";
    $("out-kbh-ladder").textContent=a.ladder.map((x)=>
      "fraccion supuesta "+fmt(x.firstHalfShare*100,0)
      +" % supuesto: Kelly supuesto equipo supuesto "
      +"ambas supuestas "
      +fmt(x.equipo_ambas.kelly*100,2)
      +" % supuesto, empate supuesto ambas supuestas "
      +fmt(x.empate_ambas.kelly*100,2)+" % supuesto")
      .join(" · ");
  }
  $("kbh-share").addEventListener("input",render);
  render();
}
