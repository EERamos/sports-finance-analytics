"use strict";
/* Kelly ganar alguna mitad / win either half (ola 64).
   SIMULADOR etiquetado: lambda supuesto de equipo
   supuesto 1,55 supuesto, lambda supuesto rival
   supuesto 1,15 supuesto, fraccion supuesta de primer
   tiempo supuesto 45 % supuesto; equipo supuesto alguna
   supuesta a cuota supuesta 1,69 supuesta, rival
   supuesto alguna supuesta a 2,36 supuesta, empate
   supuesto alguna supuesta a 1,60 supuesta, marca
   supuesto alguna supuesta a 1,273 supuesta. Identico a
   crossover/kelly_win_either_half.py. */
const KWE_TEAM=1.55,KWE_RIVAL=1.15,KWE_SHARE=0.45;
const KWE_LINES=[["equipo_alguna",1.69],
  ["rival_alguna",2.36],["empate_alguna",1.60],
  ["marca_alguna",1.273]];
const KWE_LADDER=[0.35,0.40,0.45,0.50,0.55];
function kwePoisson(lam,k){
  let f=1; for(let i=2;i<=k;i++) f*=i;
  return Math.exp(-lam)*Math.pow(lam,k)/f;}
function kweResult(gf,ga){return gf>ga?1:gf===ga?0:-1;}
function kweProbabilities(teamLambda,rivalLambda,share){
  if(!(teamLambda>0)||!(rivalLambda>=0)
     ||!(share>0&&share<1))
    throw new Error("supuestos positivos, fraccion en (0,1)");
  const out={equipo_alguna:0,rival_alguna:0,
    empate_alguna:0,marca_alguna:0};
  for(let a=0;a<15;a++)for(let b=0;b<15;b++){
    const r1=kweResult(a,b);
    const p1=kwePoisson(teamLambda*share,a)
      *kwePoisson(rivalLambda*share,b);
    for(let c=0;c<15;c++)for(let d=0;d<15;d++){
      const r2=kweResult(c,d);
      const p=p1*kwePoisson(teamLambda*(1-share),c)
        *kwePoisson(rivalLambda*(1-share),d);
      if(r1===1||r2===1) out.equipo_alguna+=p;
      if(r1===-1||r2===-1) out.rival_alguna+=p;
      if(r1===0||r2===0) out.empate_alguna+=p;
      if(a>0||c>0) out.marca_alguna+=p;}}
  return out;}
function kweLine(key,share){
  const row=KWE_LINES.find((r)=>r[0]===key);
  if(!row) throw new Error("linea supuesta no soportada");
  const prob=kweProbabilities(KWE_TEAM,KWE_RIVAL,share)[key];
  const odds=row[1],b=odds-1;
  const ev=prob*b-(1-prob);
  return {key,odds,prob,evPerUnit:ev,
    kelly:Math.max(0,ev/b),breakevenOdds:1/prob};}
function analyzeKellyWinEitherHalf(share=KWE_SHARE){
  if(!(share>0&&share<1))
    throw new Error("fraccion supuesta en (0,1)");
  const chosen={};
  KWE_LINES.forEach((r)=>{chosen[r[0]]=kweLine(r[0],share);});
  return {teamLambda:KWE_TEAM,rivalLambda:KWE_RIVAL,
    firstHalfShare:share,chosen,
    all:kweProbabilities(KWE_TEAM,KWE_RIVAL,share),
    ladder:KWE_LADDER.map((x)=>{
      const row={firstHalfShare:x};
      KWE_LINES.forEach((r)=>{row[r[0]]=kweLine(r[0],x);});
      return row;})};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeKellyWinEitherHalf};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  const names={equipo_alguna:"equipo supuesto gana supuesto alguna mitad supuesta",
    rival_alguna:"rival supuesto gana supuesto alguna mitad supuesta",
    empate_alguna:"empate supuesto en alguna mitad supuesta",
    marca_alguna:"equipo supuesto marca supuesto en alguna mitad supuesta"};
  function render(){
    const share=Number($("kwe-share").value)/100;
    const a=analyzeKellyWinEitherHalf(share),c=a.chosen;
    $("val-kwe-share").textContent="fraccion supuesta de "
      +"primer tiempo supuesto "+fmt(share*100,0)
      +" % supuesto";
    $("out-kwe-main").textContent=KWE_LINES.map((r)=>{
      const t=c[r[0]];
      return names[r[0]]+" a cuota supuesta "
        +fmt(t.odds,2)+" supuesta: "
        +fmt(t.prob*100,2)
        +" % supuesto, Kelly supuesto "
        +fmt(t.kelly*100,2)+" % supuesto";
      }).join(" · ");
    $("out-kwe-breakeven").textContent="cuotas supuestas "
      +"de equilibrio supuesto: "+KWE_LINES.map((r)=>
      names[r[0]]+" "+fmt(c[r[0]].breakevenOdds,3)
      +" supuesta").join(" · ");
    $("out-kwe-share").textContent="ganar supuesta alguna "
      +"supuestas es simetrico supuesto en la fraccion "
      +"supuesta: maximo supuesto al 50 % supuesto, y el "
      +"empate supuesto alguna supuesta es minimo "
      +"supuesto ahi supuesto";
    $("out-kwe-ladder").textContent=a.ladder.map((x)=>
      "fraccion supuesta "+fmt(x.firstHalfShare*100,0)
      +" % supuesto: Kelly supuesto equipo supuesto "
      +"alguna supuesta "
      +fmt(x.equipo_alguna.kelly*100,2)
      +" % supuesto, empate supuesto alguna supuesta "
      +fmt(x.empate_alguna.kelly*100,2)+" % supuesto")
      .join(" · ");
  }
  $("kwe-share").addEventListener("input",render);
  render();
}
