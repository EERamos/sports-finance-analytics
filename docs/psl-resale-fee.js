"use strict";
/* Reventa PSL y cuota de transferencia (ola 33).
   ILUSTRATIVO etiquetado: precios y cuota supuestos, sin
   licencia real. Identico a crossover/psl_resale_fee.py. */
const PRF_ORIGINAL=25000,PRF_FIXED=500,PRF_YEARS=10;
const PRF_LADDER=[0,0.05,0.10,0.15,0.20];
function prfNet(price,feeRate){
  if(price<0||feeRate<0||feeRate>=1)
    throw new Error("supuestos fuera de rango");
  return price*(1-feeRate)-PRF_FIXED;}
function prfBreakeven(feeRate){
  if(feeRate<0||feeRate>=1)
    throw new Error("supuestos fuera de rango");
  return (PRF_ORIGINAL+PRF_FIXED)/(1-feeRate);}
function analyzePslResaleFee(feeRate=0.10,price=30000){
  const net=prfNet(price,feeRate),be=prfBreakeven(feeRate);
  return {feeRate,price,original:PRF_ORIGINAL,
    fixedFee:PRF_FIXED,holdYears:PRF_YEARS,
    feeTotal:price-net,sellerNet:net,
    netGain:net-PRF_ORIGINAL,
    netGainPct:net/PRF_ORIGINAL-1,
    priceGainPct:price/PRF_ORIGINAL-1,
    breakevenPrice:be,breakevenGainPct:be/PRF_ORIGINAL-1,
    netCagr:net>0?Math.pow(net/PRF_ORIGINAL,1/PRF_YEARS)-1
      :-Infinity,
    priceCagr:Math.pow(price/PRF_ORIGINAL,1/PRF_YEARS)-1,
    ladder:PRF_LADDER.map((x)=>({feeRate:x,
      sellerNet:prfNet(price,x),
      breakevenPrice:prfBreakeven(x)}))};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzePslResaleFee,prfNet,prfBreakeven,
    PRF_LADDER};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  function render(){
    const fee=Number($("prf-fee").value)/100;
    const a=analyzePslResaleFee(fee,30000);
    $("val-prf-fee").textContent="cuota supuesta "
      +fmt(fee*100,0)+" % + $500 fijos supuestos sobre "
      +"reventa supuesta $30.000 (original supuesto "
      +"$25.000)";
    $("out-prf-main").textContent="vendedor cobra $"
      +fmt(a.sellerNet,0)+" supuestos netos: "
      +fmt(a.netGainPct*100,1)+" % supuesto, no +20 %";
    $("out-prf-breakeven").textContent="equilibrio "
      +"supuesto $"+fmt(a.breakevenPrice,0)+" ("
      +fmt(a.breakevenGainPct*100,1)+" % de apreciacion "
      +"supuesta solo para empatar)";
    $("out-prf-cagr").textContent="en "+a.holdYears
      +" años supuestos: neto "+fmt(a.netCagr*100)
      +" %/año supuesto contra precio bruto "
      +fmt(a.priceCagr*100)+" %/año supuesto";
    $("out-prf-ladder").textContent=a.ladder.map((r)=>
      fmt(r.feeRate*100,0)+" %: neto $"
      +fmt(r.sellerNet,0)+", equilibrio $"
      +fmt(r.breakevenPrice,0)).join(" · ");
  }
  $("prf-fee").addEventListener("input",render);
  render();
}
