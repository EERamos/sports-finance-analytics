"use strict";
/* Valor del bye en playoffs (ola 18): DP EXACTO, 6 equipos
   HIPOTÉTICOS en escalera Elo, semillas 1-2 con bye, cuadro
   fijo. Contrafactual declarado: ronda previa extra contra la
   semilla más débil y después el mismo camino. Sin descanso
   ni óxido modelados. Idéntico a crossover/playoff_bye.py. */
function byeWinProb(a,b){return 1/(1+Math.pow(10,-(a-b)/400));}
function byeNode(left,right,ratings){
  const dist={};
  Object.keys(left).forEach((i)=>{Object.keys(right).forEach((j)=>{
    const w=left[i]*right[j], p=byeWinProb(ratings[i],ratings[j]);
    dist[i]=(dist[i]||0)+w*p; dist[j]=(dist[j]||0)+w*(1-p);});});
  return dist;}
function analyzePlayoffBye(step=50,top=2100){
  if(step<0)throw new Error("paso >= 0");
  const ratings=[0,1,2,3,4,5].map((i)=>top-step*i);
  const sf1=byeNode({0:1},byeNode({3:1},{4:1},ratings),ratings);
  const sf2=byeNode({1:1},byeNode({2:1},{5:1},ratings),ratings);
  const fin=byeNode(sf1,sf2,ratings);
  const title=[0,1,2,3,4,5].map((i)=>fin[i]||0);
  const rows=[[0,5],[1,4]].map(([seed,opp])=>{
    const pExtra=byeWinProb(ratings[seed],ratings[opp]);
    const noBye=title[seed]*pExtra;
    return {seed:seed+1,titleBye:title[seed],pExtraRound:pExtra,
      titleNoBye:noBye,byeValuePp:100*(title[seed]-noBye)};});
  return {ratings,title,rows,
    top2TitleShare:title[0]+title[1],expectedMatches:5,
    effectiveContenders:1/title.reduce((s,p)=>s+p*p,0)};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzePlayoffBye};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=1)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  function render(){
    const step=Number($("pb-step").value);
    $("val-pb-step").textContent=fmt(step,0)+" pts entre semillas";
    const a=analyzePlayoffBye(step);
    $("out-pb-seed1").textContent=fmt(a.rows[0].titleBye*100)
      +" % con bye · "+fmt(a.rows[0].titleNoBye*100)
      +" % sin · vale +"+fmt(a.rows[0].byeValuePp)+" pp";
    $("out-pb-seed2").textContent=fmt(a.rows[1].titleBye*100)
      +" % con bye · "+fmt(a.rows[1].titleNoBye*100)
      +" % sin · vale +"+fmt(a.rows[1].byeValuePp)+" pp";
    $("out-pb-title").textContent=a.title.map((p,i)=>
      "S"+(i+1)+" "+fmt(p*100)+" %").join(" · ");
    $("out-pb-top2").textContent="top-2 se lleva "
      +fmt(a.top2TitleShare*100)+" % de títulos · "
      +fmt(a.effectiveContenders)+" contendientes efectivos";
  }
  $("pb-step").addEventListener("input",render); render();
}
