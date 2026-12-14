"use strict";
/* Agente libre como subasta de valor común (ola 23).
   ILUSTRATIVO etiquetado: valor, ruido y años supuestos;
   mulberry32 idéntico a crossover/free_agent_auction.py.
   Enlaza la subasta de la ola 7. */
const FA_VMAX=20;
function faMulberry32(seed){
  let state=seed>>>0;
  return function(){
    state=(state+0x6d2b79f5)>>>0;
    let t=state;
    t=Math.imul(t^(t>>>15),t|1);
    t^=t+Math.imul(t^(t>>>7),t|61);
    return ((t^(t>>>14))>>>0)/4294967296;};}
function faEvaluate(auctions,shade,years){
  let wins=0,profit=0;
  for(const [value,mine,rivalBest] of auctions){
    const bid=mine-shade;
    if(bid>rivalBest){wins++;profit+=value-bid;}}
  return {shade,pWin:wins/auctions.length,
    meanProfitIfWin:wins?profit/wins:0,
    expectedProfit:profit/auctions.length,
    totalIfWin:wins?profit/wins*years:0};}
function analyzeFreeAgentAuction(nBidders=6,noise=4,shade=0,
    years=5,trials=20000,seed=42){
  if(!Number.isInteger(nBidders)||nBidders<2||noise<=0
     ||shade<0||years<1||trials<1)throw new Error("supuestos");
  const rng=faMulberry32(seed);
  const auctions=[];
  for(let i=0;i<trials;i++){
    const value=FA_VMAX*rng();
    const mine=value+(2*rng()-1)*noise;
    let rivalBest=-Infinity;
    for(let j=0;j<nBidders-1;j++)
      rivalBest=Math.max(rivalBest,value+(2*rng()-1)*noise);
    auctions.push([value,mine,rivalBest]);}
  const main=faEvaluate(auctions,shade,years);
  const ladder=[0,1,2,3,4].map((s)=>faEvaluate(auctions,s,years));
  let best=null;
  for(let i=0;i<15;i++){
    const row=faEvaluate(auctions,0.5*i,years);
    if(!best||row.expectedProfit>best.expectedProfit)best=row;}
  return {nBidders,noise,shade,years,trials,vmax:FA_VMAX,
    main,ladder,bestShade:best.shade,
    bestExpectedProfit:best.expectedProfit,
    bestPWin:best.pWin};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeFreeAgentAuction};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=1)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  function render(){
    const n=Number($("fa-n").value);
    const noise=Number($("fa-noise").value);
    $("val-fa-n").textContent=fmt(n,0)+" supuestos";
    $("val-fa-noise").textContent="±$"+fmt(noise,0)
      +" M/año supuesto";
    const a=analyzeFreeAgentAuction(n,noise);
    $("out-fa-win").textContent="ganas pujando tu señal "
      +fmt(100*a.main.pWin,1)+" % de las subastas";
    $("out-fa-profit").textContent="al ganar, "
      +fmt(a.main.meanProfitIfWin,2)+" $M/año en esperanza ("
      +fmt(a.main.totalIfWin,1)+" $M a "+a.years
      +" años garantizados supuestos)";
    $("out-fa-shade").textContent="sombrear $"
      +fmt(a.bestShade,1)+" M/año maximiza la esperanza ("
      +fmt(a.bestExpectedProfit,3)+" $M/subasta) ganando "
      +fmt(100*a.bestPWin,1)+" %";
    $("out-fa-ladder").textContent=a.ladder.map((r)=>
      "sombra $"+fmt(r.shade,0)+"M: gana "
      +fmt(100*r.pWin,1)+" %, esperanza "
      +fmt(r.expectedProfit,3)).join(" · ");
  }
  ["fa-n","fa-noise"].forEach((id)=>
    $(id).addEventListener("input",render));
  render();
}
