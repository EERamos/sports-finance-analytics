"use strict";
/* Cesion con opcion de compra (ola 31). ILUSTRATIVO
   etiquetado: valores, cuota, strike y p supuestos, sin
   cifras reales. Identico a crossover/player_loan_option.py. */
const PL_VALUE=20,PL_FEE=2,PL_STRIKE=18,PL_UP=32,PL_DOWN=8,
  PL_R=0.05,PL_LADDER=[0.3,0.5,0.7];
function plCheck(p){if(p<0||p>1) throw new Error("supuestos");}
function plOptionValue(p){plCheck(p);
  return p*Math.max(PL_UP-PL_STRIKE,0)/(1+PL_R);}
function plLenderPv(p,fee=PL_FEE){plCheck(p);
  return fee+(p*PL_STRIKE+(1-p)*PL_DOWN)/(1+PL_R);}
function plFairFee(p){return PL_VALUE-plLenderPv(p,0);}
function analyzePlayerLoanOption(p=0.5){
  plCheck(p);
  return {p,valueToday:PL_VALUE,fee:PL_FEE,strike:PL_STRIKE,
    valueUp:PL_UP,valueDown:PL_DOWN,discount:PL_R,
    optionValue:plOptionValue(p),lenderPv:plLenderPv(p),
    fairFee:plFairFee(p),borrowerEv:plOptionValue(p)-PL_FEE,
    breakevenP:PL_FEE*(1+PL_R)/(PL_UP-PL_STRIKE),
    ladder:PL_LADDER.map((q)=>({p:q,
      optionValue:plOptionValue(q),lenderPv:plLenderPv(q),
      fairFee:plFairFee(q),
      borrowerEv:plOptionValue(q)-PL_FEE}))};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzePlayerLoanOption,plOptionValue,
    plLenderPv,plFairFee,PL_LADDER};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  function render(){
    const p=Number($("pl-p").value)/100;
    $("val-pl-p").textContent="probabilidad supuesta de "
      +"exito "+fmt(p*100,0)+" % (vale $32 M supuestos; "
      +"si no, $8 M supuestos)";
    const a=analyzePlayerLoanOption(p);
    $("out-pl-main").textContent="la opcion vale $"
      +fmt(a.optionValue)+" M supuestos en PV y la cuota "
      +"supuesta es $"+fmt(a.fee,0)+" M";
    $("out-pl-lender").textContent="el dueno recibe $"
      +fmt(a.lenderPv)+" M supuestos en PV contra $"
      +fmt(a.valueToday,0)+" M supuestos de vender hoy";
    $("out-pl-fair").textContent="cuota justa supuesta $"
      +fmt(a.fairFee)+" M; el cesionario gana $"
      +fmt(a.borrowerEv)+" M supuestos en esperanza "
      +"(equilibrio en p supuesta 15 %)";
    $("out-pl-ladder").textContent=a.ladder.map((r)=>
      "p "+fmt(r.p*100,0)+" %: opcion $"+fmt(r.optionValue)
      +" M, cuota justa $"+fmt(r.fairFee)+" M").join(" · ");
  }
  $("pl-p").addEventListener("input",render);
  render();
}
