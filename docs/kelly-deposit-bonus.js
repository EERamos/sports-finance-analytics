"use strict";
/* Kelly con bono de deposito y rollover (ola 45).
   SIMULADOR etiquetado: deposito supuesto $500
   supuestos, bono supuesto 100 % supuesto, margen
   supuesto 5 % supuesto. Identico a
   crossover/kelly_deposit_bonus.py. */
const KDB_DEPOSIT=500,KDB_EDGE=0.05;
const KDB_LADDER=[1,5,10,15,20,30];
function kdbBonusValue(multiple){
  if(!(multiple>=0))
    throw new Error("supuestos fuera de rango");
  const bonus=KDB_DEPOSIT,required=multiple*bonus;
  const cost=required*KDB_EDGE;
  return {multiple,bonus,requiredTurnover:required,
    expectedCost:cost,netValue:bonus-cost,
    valuePerBonusDollar:(bonus-cost)/bonus};}
function analyzeKellyDepositBonus(multiple=10){
  if(!(multiple>=0))
    throw new Error("multiplo supuesto no negativo");
  return {chosen:kdbBonusValue(multiple),
    breakevenMultiple:1/KDB_EDGE,
    breakevenMultipleDepositPlusBonus:
      KDB_DEPOSIT/((KDB_DEPOSIT+KDB_DEPOSIT)*KDB_EDGE),
    ladder:KDB_LADDER.map(kdbBonusValue)};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeKellyDepositBonus};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=0)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  function render(){
    const m=Number($("kdb-multiple").value);
    const a=analyzeKellyDepositBonus(m);
    $("val-kdb-multiple").textContent="requisito supuesto "
      +fmt(m)+"x supuesto sobre el bono supuesto";
    $("out-kdb-main").textContent="bono supuesto $"
      +fmt(a.chosen.bonus)+" supuestos: apostar $"
      +fmt(a.chosen.requiredTurnover)+" supuestos, costo "
      +"supuesto esperado $"+fmt(a.chosen.expectedCost)
      +" supuestos, valor supuesto neto $"
      +fmt(a.chosen.netValue)+" supuestos";
    $("out-kdb-breakeven").textContent="multiplo supuesto "
      +"de equilibrio "+fmt(a.breakevenMultiple)
      +"x supuesto sobre el bono supuesto; "
      +fmt(a.breakevenMultipleDepositPlusBonus)
      +"x supuesto si el requisito supuesto es sobre "
      +"deposito mas bono supuestos";
    $("out-kdb-share").textContent="cada dolar supuesto "
      +"de bono supuesto vale $"
      +fmt(a.chosen.valuePerBonusDollar,2)
      +" supuestos netos supuestos";
    $("out-kdb-ladder").textContent=a.ladder.map((r)=>
      fmt(r.multiple)+"x supuesto: $"
      +fmt(r.netValue)+" supuestos").join(" · ");
  }
  $("kdb-multiple").addEventListener("input",render);
  render();
}
