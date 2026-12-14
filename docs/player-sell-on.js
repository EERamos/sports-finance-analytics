"use strict";
/* Clausula sell-on (ola 34). ILUSTRATIVO etiquetado:
   ventas, porcentaje y descuento supuestos, sin club
   real. Identico a crossover/player_sell_on.py. */
const SO_INITIAL=10,SO_PCT=0.20,SO_ALT=13;
const SO_DISCOUNT=0.08,SO_YEARS=3;
function analyzePlayerSellOn(futureFee=30){
  if(futureFee<0) throw new Error("venta futura supuesta >= 0");
  const gross=SO_PCT*futureFee;
  const profit=SO_PCT*Math.max(0,futureFee-SO_INITIAL);
  const disc=Math.pow(1+SO_DISCOUNT,SO_YEARS);
  return {futureFee,initialFee:SO_INITIAL,pct:SO_PCT,
    alternative:SO_ALT,discount:SO_DISCOUNT,years:SO_YEARS,
    clauseGross:gross,clauseProfit:profit,
    totalGross:SO_INITIAL+gross,
    totalProfit:SO_INITIAL+profit,
    difference:gross-profit,
    pvGross:gross/disc,pvProfit:profit/disc,
    breakevenGross:(SO_ALT-SO_INITIAL)/SO_PCT,
    breakevenProfit:SO_INITIAL+(SO_ALT-SO_INITIAL)/SO_PCT,
    ladder:[0,8,10,20,30,50].map((x)=>({futureFee:x,
      totalGross:SO_INITIAL+SO_PCT*x,
      totalProfit:SO_INITIAL
        +SO_PCT*Math.max(0,x-SO_INITIAL)}))};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzePlayerSellOn};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  function render(){
    const fee=Number($("so-fee").value);
    const a=analyzePlayerSellOn(fee);
    $("val-so-fee").textContent="venta futura supuesta $"
      +fmt(fee,0)+" M (inicial supuesta $10 M, sell-on "
      +"supuesto 20 %)";
    $("out-so-main").textContent="sobre bruto: clausula $"
      +fmt(a.clauseGross,1)+" M supuestos, total $"
      +fmt(a.totalGross,1)+" M supuestos";
    $("out-so-profit").textContent="sobre plusvalia: "
      +"clausula $"+fmt(a.clauseProfit,1)
      +" M supuestos, total $"+fmt(a.totalProfit,1)
      +" M supuestos; diferencia $"+fmt(a.difference,1)
      +" M supuestos";
    $("out-so-breakeven").textContent="para empatar $13 M "
      +"supuestos hoy: venta futura supuesta $"
      +fmt(a.breakevenGross,0)+" M en bruto contra $"
      +fmt(a.breakevenProfit,0)+" M en plusvalia; PV "
      +"supuesto $"+fmt(a.pvGross)+" M contra $"
      +fmt(a.pvProfit)+" M supuestos";
    $("out-so-ladder").textContent=a.ladder.map((r)=>
      "futura supuesta $"+fmt(r.futureFee,0)
      +" M: total bruto $"+fmt(r.totalGross,1)
      +" M / plusvalia $"+fmt(r.totalProfit,1)
      +" M supuestos").join(" · ");
  }
  $("so-fee").addEventListener("input",render);
  render();
}
