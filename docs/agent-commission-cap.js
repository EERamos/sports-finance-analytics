"use strict";
/* Tope a la comision del agente (ola 40).
   ILUSTRATIVO etiquetado: tasa y topes supuestos, sin
   afirmacion sobre regulaciones reales. Identico a
   crossover/agent_commission_cap.py. */
const ACC_RATE=0.06,ACC_CAP_ABS=1.5,ACC_CAP_RATE=0.03;
const ACC_LADDER=[5,10,20,25,40,60,100];
function accFee(value){
  if(!(value>0)) throw new Error("valor supuesto positivo");
  return Math.min(ACC_RATE*value,ACC_CAP_ABS);}
function analyzeAgentCommissionCap(value=40){
  const fee=accFee(value);
  return {value,fee,effectiveRate:fee/value,
    feeRateCap:ACC_CAP_RATE*value,
    feeUncapped:ACC_RATE*value,
    threshold:ACC_CAP_ABS/ACC_RATE,
    ladder:ACC_LADDER.map((v)=>{
      const f=accFee(v);
      return {value:v,feeAbsCap:f,effectiveRate:f/v,
        feeRateCap:ACC_CAP_RATE*v,
        feeUncapped:ACC_RATE*v};})};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeAgentCommissionCap};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  function render(){
    const value=Number($("acc-value").value);
    const a=analyzeAgentCommissionCap(value);
    $("val-acc-value").textContent="contrato supuesto $"
      +fmt(value,0)+" M supuestos";
    $("out-acc-main").textContent="tope absoluto supuesto "
      +"$1,5 M supuestos: comision supuesta $"+fmt(a.fee)
      +" M supuestos, tasa efectiva supuesta "
      +fmt(a.effectiveRate*100)+" % supuesta";
    $("out-acc-compare").textContent="sin tope supuesto: $"
      +fmt(a.feeUncapped)+" M supuestos; tope de tasa "
      +"supuesta 3% supuesta: $"+fmt(a.feeRateCap)
      +" M supuestos; el tope absoluto supuesto muerde "
      +"desde $"+fmt(a.threshold,0)+" M supuestos";
    $("out-acc-marginal").textContent="comision marginal "
      +"supuesta sobre el umbral supuesto: cero supuesta "
      +"con tope absoluto supuesto, 3% supuesta con tope "
      +"de tasa supuesta";
    $("out-acc-ladder").textContent=a.ladder.map((r)=>
      "$"+fmt(r.value,0)+" M supuestos: $"
      +fmt(r.feeAbsCap)+" M supuestos ("
      +fmt(r.effectiveRate*100)+" % supuesta)").join(" · ");
  }
  $("acc-value").addEventListener("input",render);
  render();
}
