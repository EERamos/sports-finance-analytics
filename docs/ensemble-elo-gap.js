"use strict";
/* Ensamble por brecha de Elo (ola 30). DATOS REALES: test
   2022-2026 por tramo de brecha mezclada, pesos congelados.
   Idéntico a crossover/ensemble_elo_gap.py. */
const EEG_ROWS=[{"period": "test 2022-2026", "bin": "0–25", "lo": 0.0, "hi": 25.0, "n": 1663, "share": 0.1473, "mean_gap": 12.7, "fav_win_rate": 0.5412, "mean_p_fav": 0.5381, "mean_p_fav_elo": 0.5182, "calibration_gap": 0.003, "brier_ens": 0.24612, "brier_elo": 0.24974, "gain_brier": 0.003619, "gain_log_loss": 0.007304}, {"period": "test 2022-2026", "bin": "25–50", "lo": 25.0, "hi": 50.0, "n": 1554, "share": 0.1377, "mean_gap": 37.2, "fav_win_rate": 0.5418, "mean_p_fav": 0.5561, "mean_p_fav_elo": 0.5534, "calibration_gap": -0.0142, "brier_ens": 0.24773, "brier_elo": 0.24782, "gain_brier": 9.3e-05, "gain_log_loss": 0.000194}, {"period": "test 2022-2026", "bin": "50–100", "lo": 50.0, "hi": 100.0, "n": 2726, "share": 0.2415, "mean_gap": 74.0, "fav_win_rate": 0.5994, "mean_p_fav": 0.5986, "mean_p_fav_elo": 0.6048, "calibration_gap": 0.0008, "brier_ens": 0.23639, "brier_elo": 0.23997, "gain_brier": 0.003575, "gain_log_loss": 0.007426}, {"period": "test 2022-2026", "bin": "100–200", "lo": 100.0, "hi": 200.0, "n": 3230, "share": 0.2862, "mean_gap": 143.8, "fav_win_rate": 0.6932, "mean_p_fav": 0.6753, "mean_p_fav_elo": 0.6948, "calibration_gap": 0.0179, "brier_ens": 0.21021, "brier_elo": 0.2111, "gain_brier": 0.000891, "gain_log_loss": 0.002078}, {"period": "test 2022-2026", "bin": "200–300", "lo": 200.0, "hi": 300.0, "n": 1393, "share": 0.1234, "mean_gap": 241.2, "fav_win_rate": 0.7889, "mean_p_fav": 0.7662, "mean_p_fav_elo": 0.7991, "calibration_gap": 0.0227, "brier_ens": 0.16454, "brier_elo": 0.16553, "gain_brier": 0.000987, "gain_log_loss": 0.003065}, {"period": "test 2022-2026", "bin": "300+", "lo": 300.0, "hi": null, "n": 721, "share": 0.0639, "mean_gap": 385.4, "fav_win_rate": 0.8974, "mean_p_fav": 0.8628, "mean_p_fav_elo": 0.8957, "calibration_gap": 0.0345, "brier_ens": 0.09274, "brier_elo": 0.09144, "gain_brier": -0.001297, "gain_log_loss": -0.006071}];
function analyzeEnsembleEloGap(index=5){
  if(!Number.isInteger(index)||index<0||index>=EEG_ROWS.length)
    throw new Error("tramo fuera de la tabla");
  return {index,row:EEG_ROWS[index],rows:EEG_ROWS};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeEnsembleEloGap,EEG_ROWS};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  const signed=(x,d=6)=>(x>0?"+":"")+fmt(x,d);
  function render(){
    const idx=Number($("eeg-bin").value);
    const a=analyzeEnsembleEloGap(idx),r=a.row;
    $("val-eeg-bin").textContent="brecha "+r.bin+" puntos Elo (n="
      +r.n.toLocaleString("es-MX")+", "+fmt(r.share*100,1)
      +" % del test, brecha media "+fmt(r.mean_gap,1)+")";
    $("out-eeg-main").textContent="favorito gana "
      +fmt(r.fav_win_rate*100,1)+" %; ensamble predice "
      +fmt(r.mean_p_fav*100,1)+" %, Elo solo "
      +fmt(r.mean_p_fav_elo*100,1)+" % (brecha de calibración "
      +signed(r.calibration_gap*100,1)+" pp)";
    $("out-eeg-brier").textContent="Brier ensamble "
      +fmt(r.brier_ens,5)+" contra Elo "+fmt(r.brier_elo,5)
      +": ganancia "+signed(r.gain_brier)+" (log-loss "
      +signed(r.gain_log_loss)+")";
    const last=EEG_ROWS[EEG_ROWS.length-1];
    $("out-eeg-tail").textContent="en 300+ (n="
      +last.n.toLocaleString("es-MX")+") la ganancia se invierte: "
      +signed(last.gain_brier)+" de Brier, "
      +signed(last.gain_log_loss)+" de log-loss; también en "
      +"validación 2018-2021 (-0,001047)";
    $("out-eeg-ladder").textContent=EEG_ROWS.map((x)=>
      x.bin+": "+signed(x.gain_brier)).join(" · ");
  }
  $("eeg-bin").addEventListener("input",render);
  render();
}
