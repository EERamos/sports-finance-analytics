"use strict";
/* Precio del paquete hospitality (ola 37).
   ILUSTRATIVO etiquetado: demanda, capacidad, costos
   y canibalizacion supuestos. Identico a
   crossover/hospitality_package_pricing.py. */
const HPP_A=120,HPP_B=0.008,HPP_MC=3000,HPP_FIXED=80000,
  HPP_PARTS=10500,HPP_SHARE=0.50,HPP_MARGIN=4000;
function hppAt(price,capacity){
  const demand=Math.max(0,HPP_A-HPP_B*price);
  const sold=Math.min(capacity,demand);
  return {price,demand,sold,occupancy:sold/capacity,
    revenue:price*sold,
    profit:(price-HPP_MC)*sold-HPP_FIXED};}
function hppOptimal(capacity){
  const monopoly=(HPP_A/HPP_B+HPP_MC)/2;
  const fill=(HPP_A-capacity)/HPP_B;
  return hppAt(Math.max(monopoly,fill),capacity);}
function analyzeHospitalityPackagePricing(capacity=50){
  if(!(capacity>0&&capacity<HPP_A))
    throw new Error("capacidad supuesta valida");
  const optimal=hppOptimal(capacity);
  const cannibalized=optimal.sold*HPP_SHARE*HPP_MARGIN;
  return {capacity,optimal,
    fill:hppAt((HPP_A-capacity)/HPP_B,capacity),
    parts:hppAt(HPP_PARTS,capacity),
    bundleDiscount:1-optimal.price/HPP_PARTS,
    cannibalized,
    incrementalProfit:optimal.profit-cannibalized,
    breakevenPackages:HPP_FIXED/(optimal.price-HPP_MC),
    ladder:[30,40,50,60].map((cap)=>{
      const r=hppOptimal(cap);
      return {capacity:cap,price:r.price,sold:r.sold,
        profit:r.profit};})};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeHospitalityPackagePricing};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=0)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  function render(){
    const cap=Number($("hpp-capacity").value);
    const a=analyzeHospitalityPackagePricing(cap);
    $("val-hpp-capacity").textContent=fmt(cap)
      +" suites supuestas (suma de partes supuesta $10.500)";
    $("out-hpp-main").textContent="precio supuesto optimo $"
      +fmt(a.optimal.price)+" supuesto, "+fmt(a.optimal.sold)
      +" paquetes supuestos, beneficio supuesto $"
      +fmt(a.optimal.profit)+" (descuento supuesto "
      +fmt(a.bundleDiscount*100,1)+" % contra partes)";
    $("out-hpp-fill").textContent="llenar supuesto: $"
      +fmt(a.fill.price)+" supuesto, beneficio supuesto $"
      +fmt(a.fill.profit)+"; a precio de partes supuesto: "
      +fmt(a.parts.sold)+" paquetes supuestos, $"
      +fmt(a.parts.profit)+" supuestos";
    $("out-hpp-cannibal").textContent="canibalizacion "
      +"supuesta $"+fmt(a.cannibalized)+" supuestos: "
      +"incremental supuesto $"+fmt(a.incrementalProfit)
      +"; equilibrio supuesto "
      +fmt(a.breakevenPackages,1)+" paquetes supuestos";
    $("out-hpp-ladder").textContent=a.ladder.map((r)=>
      "cap. supuesta "+fmt(r.capacity)+": $"+fmt(r.price)
      +" supuesto, $"+fmt(r.profit)+" supuestos")
      .join(" · ");
  }
  $("hpp-capacity").addEventListener("input",render);
  render();
}
