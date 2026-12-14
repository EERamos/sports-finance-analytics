"use strict";
/* Regalías de merchandising (ola 29). ILUSTRATIVO
   etiquetado: precio, costo, tasa y garantía supuestos.
   Idéntico a crossover/merch_royalty.py. */
const MRC_PRICE=80,MRC_COST=35,MRC_RATE=0.10,
  MRC_MINIMUM=2000000,
  MRC_LADDER=[100000,200000,250000,400000,600000];
function mrcRoyalty(units){
  if(units<0) throw new Error("supuestos");
  return Math.max(MRC_MINIMUM,units*MRC_PRICE*MRC_RATE);}
function analyzeMerchRoyalty(units=200000){
  const paid=mrcRoyalty(units),sales=units*MRC_PRICE;
  return {units,price:MRC_PRICE,cost:MRC_COST,rate:MRC_RATE,
    minimum:MRC_MINIMUM,royaltyPerUnit:MRC_PRICE*MRC_RATE,
    royalty:paid,sales,
    effectiveRate:sales?paid/sales:null,
    guaranteeBinds:units*MRC_PRICE*MRC_RATE<MRC_MINIMUM,
    breakevenUnits:MRC_MINIMUM/(MRC_PRICE*MRC_RATE),
    licenseeProfit:units*(MRC_PRICE-MRC_COST)-paid,
    ladder:MRC_LADDER.map((q)=>{
      const r=mrcRoyalty(q);
      return {units:q,royalty:r,
        effectiveRate:r/(q*MRC_PRICE),
        licenseeProfit:q*(MRC_PRICE-MRC_COST)-r};})};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeMerchRoyalty,mrcRoyalty,MRC_LADDER};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=0)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  function render(){
    const units=Number($("mrc-units").value)*1000;
    $("val-mrc-units").textContent=fmt(units)
      +" unidades supuestas por temporada";
    const a=analyzeMerchRoyalty(units);
    $("out-mrc-main").textContent="regalía pagada $"
      +fmt(a.royalty/1e6,2)+" M supuestos ("
      +(a.guaranteeBinds?"manda la garantía mínima supuesta"
        :"manda la regalía variable supuesta")
      +"), tasa efectiva "+fmt(a.effectiveRate*100,1)+" %";
    $("out-mrc-profit").textContent="beneficio del licenciatario "
      +"supuesto $"+fmt(a.licenseeProfit/1e6,2)
      +" M; ventas supuestas $"+fmt(a.sales/1e6,1)+" M";
    $("out-mrc-breakeven").textContent="la garantía deja de "
      +"mandar en "+fmt(a.breakevenUnits)
      +" unidades supuestas ($"+fmt(a.royaltyPerUnit)
      +" supuestos por unidad)";
    $("out-mrc-ladder").textContent=a.ladder.map((r)=>
      fmt(r.units)+" uds.: $"+fmt(r.royalty/1e6,1)
      +" M, tasa "+fmt(r.effectiveRate*100,1)+" %").join(" · ");
  }
  $("mrc-units").addEventListener("input",render);
  render();
}
