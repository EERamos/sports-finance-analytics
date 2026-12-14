"use strict";
/* Incertidumbre del gran ensamble (ola 23). DATOS REALES:
   bootstrap pareado B=5.000, semilla 42, pesos congelados de
   la ola 22; tabla medida, sin interpolar. Idéntico a
   crossover/ensemble_uncertainty.py. */
const EU_ROWS=[
 {period:"test 2022-2026",base:"Elo solo (ola 18)",n:11287,
  brierGrand:0.21385,brierBase:0.21555,gain:0.001704,
  bootSe:0.000414,ci90:[0.001042,0.002385],
  ci95:[0.000916,0.002497],ci99:[0.000676,0.002768],
  pGainLeZero:0},
 {period:"test 2022-2026",base:"Elo + saque/resto (ola 21)",
  n:11287,brierGrand:0.21385,brierBase:0.21393,gain:0.000079,
  bootSe:0.000046,ci90:[0.000002,0.000155],
  ci95:[-0.000011,0.000171],ci99:[-0.000039,0.000196],
  pGainLeZero:0.0458},
 {period:"validación 2018-2021",base:"Elo solo (ola 18)",
  n:8445,brierGrand:0.21402,brierBase:0.216,gain:0.001987,
  bootSe:0.000462,ci90:[0.001234,0.002775],
  ci95:[0.001094,0.002902],ci99:[0.000837,0.003178],
  pGainLeZero:0},
 {period:"validación 2018-2021",
  base:"Elo + saque/resto (ola 21)",n:8445,brierGrand:0.21402,
  brierBase:0.21402,gain:0.000004,bootSe:0.000049,
  ci90:[-0.000077,0.000085],ci95:[-0.000092,0.0001],
  ci99:[-0.000125,0.000128],pGainLeZero:0.4632}];
function analyzeEnsembleUncertainty(index=1){
  if(!Number.isInteger(index)||index<0||index>=EU_ROWS.length)
    throw new Error("comparación fuera de la tabla");
  return {index,row:EU_ROWS[index],rows:EU_ROWS,
    testVsElo:EU_ROWS[0],testVsSr:EU_ROWS[1],
    valVsElo:EU_ROWS[2],valVsSr:EU_ROWS[3]};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeEnsembleUncertainty,EU_ROWS};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=6)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  const labels=["test vs Elo solo","test vs Elo+saque/resto",
    "validación vs Elo solo","validación vs Elo+saque/resto"];
  function render(){
    const idx=Number($("eu-method").value);
    const a=analyzeEnsembleUncertainty(idx),r=a.row;
    $("val-eu-method").textContent=labels[idx];
    $("out-eu-gain").textContent="ganancia +"+fmt(r.gain)
      +" de Brier ("+fmt(r.brierGrand,5)+" vs "
      +fmt(r.brierBase,5)+", n="+r.n.toLocaleString("es-MX")+")";
    $("out-eu-ci").textContent="IC 95 % ["+fmt(r.ci95[0])
      +", "+fmt(r.ci95[1])+"] · IC 90 % ["+fmt(r.ci90[0])
      +", "+fmt(r.ci90[1])+"]";
    $("out-eu-p").textContent="P(ganancia ≤ 0) = "
      +fmt(100*r.pGainLeZero,1)+" % · EE bootstrap "
      +fmt(r.bootSe);
    $("out-eu-ladder").textContent=a.rows.map((x,i)=>
      labels[i]+": +"+fmt(x.gain)+" (P≤0 "
      +fmt(100*x.pGainLeZero,1)+" %)").join(" · ");
  }
  $("eu-method").addEventListener("input",render);
  render();
}
