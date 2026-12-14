"use strict";
/* IC bootstrap de la recalibración (ola 27). DATOS REALES:
   a=1,15 congelado, bootstrap pareado B=5.000 semilla 42.
   Idéntico a crossover/ensemble_recalibration_ci.py. */
const ERC_ROWS=[
 {period:"test 2022-2026",metric:"brier",n:11287,gain:0.000187,
  boot_se:0.000162,ci90:[-0.000079,0.000462],
  ci95:[-0.000131,0.000511],ci99:[-0.000215,0.000605],
  p_gain_le_zero:0.1202},
 {period:"test 2022-2026",metric:"log_loss",n:11287,gain:0.000653,
  boot_se:0.000443,ci90:[-0.000068,0.001405],
  ci95:[-0.000212,0.001526],ci99:[-0.000469,0.001807],
  p_gain_le_zero:0.0676},
 {period:"validación 2018-2021",metric:"brier",n:8445,gain:0.000264,
  boot_se:0.00018,ci90:[-0.000037,0.000552],
  ci95:[-0.000089,0.000613],ci99:[-0.000222,0.000729],
  p_gain_le_zero:0.0728},
 {period:"validación 2018-2021",metric:"log_loss",n:8445,
  gain:0.001028,boot_se:0.000486,ci90:[0.000229,0.001826],
  ci95:[0.000052,0.001967],ci99:[-0.000267,0.00229],
  p_gain_le_zero:0.02}];
function analyzeEnsembleRecalibrationCi(index=0){
  if(!Number.isInteger(index)||index<0||index>=ERC_ROWS.length)
    throw new Error("fila fuera de la tabla");
  const row=ERC_ROWS[index];
  return {index,row,rows:ERC_ROWS,chosenA:1.15,
    excludesZero95:row.ci95[0]>0};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeEnsembleRecalibrationCi,ERC_ROWS};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=1)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  const labels=["test 2022–2026 · Brier","test 2022–2026 · log-loss",
    "validación 2018–2021 · Brier",
    "validación 2018–2021 · log-loss"];
  function render(){
    const idx=Number($("erc-row").value);
    const a=analyzeEnsembleRecalibrationCi(idx),r=a.row;
    $("val-erc-row").textContent=labels[idx];
    $("out-erc-main").textContent="ganancia +"+fmt(r.gain,6)
      +" (EE bootstrap "+fmt(r.boot_se,6)+", n="
      +r.n.toLocaleString("es-MX")+")";
    $("out-erc-ci").textContent="IC 95 % ["+fmt(r.ci95[0],6)
      +", +"+fmt(r.ci95[1],6)+"], "
      +(a.excludesZero95?"excluye cero":"cruza cero");
    $("out-erc-p").textContent="P(ganancia ≤ 0) = "
      +fmt(100*r.p_gain_le_zero)+" %; IC 90 % ["
      +fmt(r.ci90[0],6)+", +"+fmt(r.ci90[1],6)+"], IC 99 % ["
      +fmt(r.ci99[0],6)+", +"+fmt(r.ci99[1],6)+"]";
    $("out-erc-ladder").textContent=ERC_ROWS.map((x,i)=>
      labels[i]+": +"+fmt(x.gain,6)+", P≤0 "
      +fmt(100*x.p_gain_le_zero)+" %").join(" · ");
  }
  $("erc-row").addEventListener("input",render);
  render();
}
