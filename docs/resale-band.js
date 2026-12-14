"use strict";
/* Banda de reventa (ola 32). ILUSTRATIVO etiquetado: facial,
   estados, piso y tope supuestos, sin evento real.
   Identico a crossover/resale_band.py. */
const RB_FACE=100,RB_CAP_PCT=0.20;
const RB_STATES=[[0.5,160],[0.5,70]];
const RB_LADDER=[30,15,7,0];
function rbFloor(days){
  if(days<0||days>30) throw new Error("supuestos");
  return RB_FACE*(0.4+0.6*days/30);}
function rbCap(){return RB_FACE*(1+RB_CAP_PCT);}
function rbOutcome(floor,cap){
  let seller=0,buyer=0,trades=0;
  for(const [prob,value] of RB_STATES){
    if(value>=floor){const price=Math.min(value,cap);
      seller+=prob*price;buyer+=prob*(value-price);
      trades+=prob;}}
  return {sellerEv:seller,buyerEv:buyer,tradeProb:trades};}
function analyzeResaleBand(days=0){
  const floor=rbFloor(days),cap=rbCap();
  const dyn=rbOutcome(floor,cap),stat=rbOutcome(RB_FACE,cap);
  const unc=rbOutcome(floor,Infinity);
  return {days,face:RB_FACE,floor,cap,
    sellerEv:dyn.sellerEv,buyerEv:dyn.buyerEv,
    tradeProb:dyn.tradeProb,staticSellerEv:stat.sellerEv,
    staticTradeProb:stat.tradeProb,
    uncappedSellerEv:unc.sellerEv,
    capTransferHigh:RB_STATES[0][1]-cap,
    ladder:RB_LADDER.map((d)=>({days:d,floor:rbFloor(d),
      ...rbOutcome(rbFloor(d),cap)}))};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeResaleBand,rbFloor,rbOutcome,
    RB_LADDER};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=0)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  function render(){
    const days=Number($("rb-days").value);
    const a=analyzeResaleBand(days);
    $("val-rb-days").textContent=fmt(days)
      +" dias supuestos al evento: piso dinamico supuesto $"
      +fmt(a.floor)+", tope supuesto $"+fmt(a.cap)
      +" (facial supuesto $100)";
    $("out-rb-main").textContent="vendedor esperado supuesto $"
      +fmt(a.sellerEv)+" contra $"+fmt(a.staticSellerEv)
      +" con piso fijo supuesto al facial";
    $("out-rb-trade").textContent="probabilidad supuesta de "
      +"venta "+fmt(a.tradeProb*100)+" % contra "
      +fmt(a.staticTradeProb*100)+" %; excedente supuesto "
      +"del comprador $"+fmt(a.buyerEv);
    $("out-rb-cap").textContent="el tope supuesto transfiere $"
      +fmt(a.capTransferHigh)+" supuestos al comprador en "
      +"demanda alta supuesta; sin tope el vendedor "
      +"esperaria $"+fmt(a.uncappedSellerEv)+" supuestos";
    $("out-rb-ladder").textContent=a.ladder.map((r)=>
      fmt(r.days)+" dias: piso $"+fmt(r.floor)
      +", vendedor $"+fmt(r.sellerEv)+", venta "
      +fmt(r.tradeProb*100)+" %").join(" · ");
  }
  $("rb-days").addEventListener("input",render);
  render();
}
