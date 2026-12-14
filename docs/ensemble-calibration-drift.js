"use strict";
/* Calibración del ensamble por año: deriva (ola 36).
   DATOS REALES: muestra comun ATP, pesos congelados,
   brecha del favorito por año. Identico a
   crossover/ensemble_calibration_drift.py. */
const ECD_ROWS=[{"year": 2018, "n": 2518, "brier": 0.21608, "log_loss": 0.619831, "fav_win_rate": 0.6446, "mean_p_fav": 0.6396, "gap": 0.005, "ece_fav": 0.012022, "a_opt": 1.1, "brier_a": 0.215969}, {"year": 2019, "n": 2398, "brier": 0.216483, "log_loss": 0.621093, "fav_win_rate": 0.6447, "mean_p_fav": 0.6369, "gap": 0.0078, "ece_fav": 0.017467, "a_opt": 1.11, "brier_a": 0.216284}, {"year": 2020, "n": 1194, "brier": 0.208838, "log_loss": 0.603069, "fav_win_rate": 0.6725, "mean_p_fav": 0.6443, "gap": 0.0282, "ece_fav": 0.028646, "a_opt": 1.23, "brier_a": 0.208247}, {"year": 2021, "n": 2335, "brier": 0.211902, "log_loss": 0.610106, "fav_win_rate": 0.6617, "mean_p_fav": 0.6396, "gap": 0.0221, "ece_fav": 0.022033, "a_opt": 1.19, "brier_a": 0.211484}, {"year": 2022, "n": 2515, "brier": 0.210756, "log_loss": 0.60891, "fav_win_rate": 0.6596, "mean_p_fav": 0.6407, "gap": 0.0189, "ece_fav": 0.028127, "a_opt": 1.22, "brier_a": 0.209942}, {"year": 2023, "n": 2463, "brier": 0.215404, "log_loss": 0.619004, "fav_win_rate": 0.6468, "mean_p_fav": 0.6429, "gap": 0.0039, "ece_fav": 0.012078, "a_opt": 1.09, "brier_a": 0.215279}, {"year": 2024, "n": 2662, "brier": 0.212358, "log_loss": 0.611703, "fav_win_rate": 0.6491, "mean_p_fav": 0.6443, "gap": 0.0048, "ece_fav": 0.01912, "a_opt": 1.14, "brier_a": 0.212107}, {"year": 2025, "n": 2428, "brier": 0.216521, "log_loss": 0.620738, "fav_win_rate": 0.6512, "mean_p_fav": 0.6437, "gap": 0.0075, "ece_fav": 0.010544, "a_opt": 1.05, "brier_a": 0.216502}, {"year": 2026, "n": 1219, "brier": 0.21502, "log_loss": 0.61824, "fav_win_rate": 0.6563, "mean_p_fav": 0.6468, "gap": 0.0095, "ece_fav": 0.016865, "a_opt": 1.07, "brier_a": 0.214925}];
const ECD_POOLED=[{"period": "validación 2018-2021", "n": 8445, "brier": 0.214015, "log_loss": 0.61513, "fav_win_rate": 0.6533, "mean_p_fav": 0.6395, "gap": 0.0138, "a_opt": 1.15}, {"period": "test 2022-2026", "n": 11287, "brier": 0.213849, "log_loss": 0.615323, "fav_win_rate": 0.6522, "mean_p_fav": 0.6433, "gap": 0.0089, "a_opt": 1.12}];
const ECD_DRIFT={"years": "2018-2025", "n_years": 8, "slope_pp_per_year": -0.087619, "se_pp": 0.152174, "t": -0.5758, "r": -0.2288, "mean_gap": 0.012275, "weighted_slope_pp_per_year": -0.058343, "weighted_mean_gap": 0.011057};
function analyzeEnsembleCalibrationDrift(index=8){
  if(!Number.isInteger(index)||index<0||index>=ECD_ROWS.length)
    throw new Error("año fuera de la tabla");
  return {index,row:ECD_ROWS[index],rows:ECD_ROWS,
    pooled:ECD_POOLED,drift:ECD_DRIFT};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeEnsembleCalibrationDrift,ECD_ROWS,
    ECD_POOLED,ECD_DRIFT};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  function render(){
    const idx=Number($("ecd-year").value);
    const a=analyzeEnsembleCalibrationDrift(idx),r=a.row;
    $("val-ecd-year").textContent=r.year
      +(r.year===2026?" parcial":"")+" (n="
      +r.n.toLocaleString("es-MX")+")";
    $("out-ecd-main").textContent="favorito gana "
      +fmt(r.fav_win_rate*100,1)+" %; predicho "
      +fmt(r.mean_p_fav*100,1)+" %; brecha "
      +(r.gap>=0?"+":"")+fmt(r.gap*100)+" pp, ECE "
      +fmt(r.ece_fav*100)+" pp";
    $("out-ecd-brier").textContent="Brier "+fmt(r.brier,6)
      +", con a óptima in-sample "+fmt(r.a_opt)+" baja a "
      +fmt(r.brier_a,6)+" (descriptivo, no fuera de muestra)";
    $("out-ecd-drift").textContent="deriva 2018-2025: "
      +fmt(a.drift.slope_pp_per_year,3)+" pp/año (EE "
      +fmt(a.drift.se_pp,3)+", t="+fmt(a.drift.t)
      +"): nivel sin tendencia; validación brecha +"
      +fmt(a.pooled[0].gap*100)+" pp, test +"
      +fmt(a.pooled[1].gap*100)+" pp";
    $("out-ecd-ladder").textContent=ECD_ROWS.map((x)=>
      x.year+": "+(x.gap>=0?"+":"")+fmt(x.gap*100,1)+" pp")
      .join(" \u00b7 ");
  }
  $("ecd-year").addEventListener("input",render);
  render();
}
