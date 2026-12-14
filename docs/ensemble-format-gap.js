"use strict";
/* Ensamble Bo5 contra Bo3 (ola 33). DATOS REALES: test
   2022-2026, pesos congelados, temperatura por formato
   elegida solo en validacion. Identico a
   crossover/ensemble_format_gap.py. */
const EFG_ROWS=[{"bin": "0–100", "brier_elo": 0.24624, "brier_ens": 0.24348, "fav_win_rate": 0.5629, "format": 3, "gain_brier": 0.002761, "hi": 100.0, "label": "Bo3", "lo": 0.0, "mean_gap": 47.1, "mean_p_fav": 0.57, "n": 5010, "period": "test 2022-2026", "share": 0.4439}, {"bin": "100–200", "brier_elo": 0.2175, "brier_ens": 0.21638, "fav_win_rate": 0.6764, "format": 3, "gain_brier": 0.001123, "hi": 200.0, "label": "Bo3", "lo": 100.0, "mean_gap": 143.2, "mean_p_fav": 0.6739, "n": 2645, "period": "test 2022-2026", "share": 0.2343}, {"bin": "200+", "brier_elo": 0.15556, "brier_ens": 0.15442, "fav_win_rate": 0.8038, "format": 3, "gain_brier": 0.001141, "hi": null, "label": "Bo3", "lo": 200.0, "mean_gap": 284.4, "mean_p_fav": 0.7933, "n": 1590, "period": "test 2022-2026", "share": 0.1409}, {"bin": "0–100", "brier_elo": 0.23676, "brier_ens": 0.23453, "fav_win_rate": 0.5959, "format": 5, "gain_brier": 0.002228, "hi": 100.0, "label": "Bo5", "lo": 0.0, "mean_gap": 47.9, "mean_p_fav": 0.5737, "n": 933, "period": "test 2022-2026", "share": 0.0827}, {"bin": "100–200", "brier_elo": 0.18215, "brier_ens": 0.1823, "fav_win_rate": 0.7692, "format": 5, "gain_brier": -0.000157, "hi": 200.0, "label": "Bo5", "lo": 100.0, "mean_gap": 146.4, "mean_p_fav": 0.6814, "n": 585, "period": "test 2022-2026", "share": 0.0518}, {"bin": "200+", "brier_elo": 0.09384, "brier_ens": 0.09646, "fav_win_rate": 0.8931, "format": 5, "gain_brier": -0.002623, "hi": null, "label": "Bo5", "lo": 200.0, "mean_gap": 308.6, "mean_p_fav": 0.8171, "n": 524, "period": "test 2022-2026", "share": 0.0464}];
const EFG_SUMMARIES=[{"after": {"brier": 0.22041, "fav_win_rate": 0.6368, "log_loss": 0.630088, "mean_p_fav": 0.6416, "n": 9245}, "before": {"brier": 0.220411, "fav_win_rate": 0.6368, "log_loss": 0.630107, "mean_p_fav": 0.6381, "n": 9245}, "brier_elo": 0.222425, "chosen_a": 1.03, "format": 3, "global_a": {"brier": 0.220714, "fav_win_rate": 0.6368, "log_loss": 0.63088, "mean_p_fav": 0.6551, "n": 9245}, "label": "Bo3", "period": "test 2022-2026"}, {"after": {"brier": 0.179632, "fav_win_rate": 0.7218, "log_loss": 0.534534, "mean_p_fav": 0.7264, "n": 2042}, "before": {"brier": 0.184139, "fav_win_rate": 0.7218, "log_loss": 0.548391, "mean_p_fav": 0.667, "n": 2042}, "brier_elo": 0.184439, "chosen_a": 1.52, "format": 5, "global_a": {"brier": 0.181736, "fav_win_rate": 0.7218, "log_loss": 0.54128, "mean_p_fav": 0.686, "n": 2042}, "label": "Bo5", "period": "test 2022-2026"}];
function analyzeEnsembleFormatGap(index=5){
  if(!Number.isInteger(index)||index<0||index>=EFG_ROWS.length)
    throw new Error("celda fuera de la tabla");
  return {index,row:EFG_ROWS[index],rows:EFG_ROWS,
    summaries:EFG_SUMMARIES};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeEnsembleFormatGap,EFG_ROWS,
    EFG_SUMMARIES};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  const signed=(x,d=6)=>(x>0?"+":"")+fmt(x,d);
  function render(){
    const idx=Number($("efg-cell").value);
    const a=analyzeEnsembleFormatGap(idx),r=a.row;
    const bo3=EFG_SUMMARIES[0],bo5=EFG_SUMMARIES[1];
    $("val-efg-cell").textContent=r.label+", brecha "+r.bin
      +" puntos Elo (n="+r.n.toLocaleString("es-MX")+", "
      +fmt(r.share*100,1)+" % del test, brecha media "
      +fmt(r.mean_gap,1)+")";
    $("out-efg-main").textContent="favorito gana "
      +fmt(r.fav_win_rate*100,1)+" %; ensamble predice "
      +fmt(r.mean_p_fav*100,1)+" %";
    $("out-efg-brier").textContent="Brier ensamble "
      +fmt(r.brier_ens,5)+" contra Elo "+fmt(r.brier_elo,5)
      +": ganancia "+signed(r.gain_brier);
    $("out-efg-contrast").textContent="temperatura por "
      +"formato (validacion): Bo5 a="+fmt(bo5.chosen_a)
      +" baja el Brier test "+fmt(bo5.before.brier,6)
      +" a "+fmt(bo5.after.brier,6)+"; Bo3 a="
      +fmt(bo3.chosen_a)+" apenas mueve "
      +fmt(bo3.before.brier,6)+" a "+fmt(bo3.after.brier,6)
      +"; la global a=1,15 dejaba Bo5 en "
      +fmt(bo5.global_a.brier,6);
    $("out-efg-ladder").textContent=EFG_ROWS.map((x)=>
      x.label+" "+x.bin+": "+signed(x.gain_brier)).join(" · ");
  }
  $("efg-cell").addEventListener("input",render);
  render();
}
