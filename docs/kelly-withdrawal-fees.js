"use strict";
/* Kelly con comisiones de retiro (ola 44). SIMULADOR
   etiquetado: necesidad supuesta $6.000 supuestos/ano
   supuesto, comision supuesta fija mas 0,5 % supuesto,
   descuento personal supuesto 0,8 % supuesto/mes
   supuesto. Identico a
   crossover/kelly_withdrawal_fees.py. */
const KWF_TOTAL=6000,KWF_PCT=0.005,KWF_DISC=0.008;
const KWF_LADDER=[1,2,4,6,12,24,52];
function kwfPvNet(k,fixedFee){
  if(!Number.isInteger(k)||k<1||fixedFee<0)
    throw new Error("supuestos fuera de rango");
  const netEach=KWF_TOTAL/k-fixedFee
    -KWF_PCT*KWF_TOTAL/k;
  let pv=0;
  for(let i=1;i<=k;i++)
    pv+=netEach/Math.pow(1+KWF_DISC,12*i/k);
  return pv;}
function kwfBreakeven(kA,kB){
  const a0=kwfPvNet(kA,0),a1=kwfPvNet(kA,1);
  const b0=kwfPvNet(kB,0),b1=kwfPvNet(kB,1);
  return (a0-b0)/((a0-a1)-(b0-b1));}
function analyzeKellyWithdrawalFees(fixedFee=15){
  if(!(fixedFee>=0))
    throw new Error("comision supuesta no negativa");
  const ladder=KWF_LADDER.map((k)=>({k,
    pvNet:kwfPvNet(k,fixedFee),
    feesTotal:k*fixedFee+KWF_PCT*KWF_TOTAL}));
  const best=ladder.reduce((m,r)=>
    r.pvNet>m.pvNet?r:m,ladder[0]);
  return {fixedFee,total:KWF_TOTAL,ladder,best,
    pvMonthly:kwfPvNet(12,fixedFee),
    pvQuarterly:kwfPvNet(4,fixedFee),
    pvAnnual:kwfPvNet(1,fixedFee),
    breakevenMonthlyQuarterly:kwfBreakeven(12,4)};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeKellyWithdrawalFees};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  function render(){
    const fee=Number($("kwf-fee").value);
    const a=analyzeKellyWithdrawalFees(fee);
    $("val-kwf-fee").textContent="comisión supuesta fija $"
      +fmt(fee,0)+" supuestos";
    $("out-kwf-main").textContent="óptimo supuesto: "
      +a.best.k+" retiros supuestos/ano supuesto, PV "
      +"supuesto neto $"+fmt(a.best.pvNet,0)+" supuestos; "
      +"mensual supuesto $"+fmt(a.pvMonthly,0)
      +" supuestos, trimestral supuesto $"
      +fmt(a.pvQuarterly,0)+" supuestos, anual supuesto $"
      +fmt(a.pvAnnual,0)+" supuestos";
    $("out-kwf-fees").textContent="comisiones supuestas "
      +"totales en el óptimo supuesto: $"
      +fmt(a.best.feesTotal,0)+" supuestos (el porcentaje "
      +"supuesto suma lo mismo a cualquier frecuencia "
      +"supuesta)";
    $("out-kwf-breakeven").textContent="la comisión "
      +"supuesta fija de equilibrio mensual supuesto "
      +"contra trimestral supuesto es $"
      +fmt(a.breakevenMonthlyQuarterly)+" supuestos";
    $("out-kwf-ladder").textContent=a.ladder.map((r)=>
      r.k+" retiros supuestos: PV supuesto $"
      +fmt(r.pvNet,0)+" supuestos").join(" · ");
  }
  $("kwf-fee").addEventListener("input",render);
  render();
}
