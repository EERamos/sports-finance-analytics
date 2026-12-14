"use strict";
/* Ensamble Bo5 por brecha (ola 34). DATOS REALES: test
   2022-2026, pesos congelados, temperatura por brecha
   elegida solo en validacion. Identico a
   crossover/ensemble_bo5_gap.py. */
const EBG_ROWS=[{"bin": "0–100", "chosen_a": 1.5, "gap": {"brier": 0.232767, "fav_win_rate": 0.5959, "log_loss": 0.657682, "mean_p_fav": 0.608, "n": 933}, "hi": 100.0, "lo": 0.0, "period": "test 2022-2026", "raw": {"brier": 0.234534, "fav_win_rate": 0.5959, "log_loss": 0.661622, "mean_p_fav": 0.5737, "n": 933}, "single": {"brier": 0.232765, "fav_win_rate": 0.5959, "log_loss": 0.657677, "mean_p_fav": 0.6093, "n": 933}, "single_a": 1.52}, {"bin": "100–200", "chosen_a": 1.36, "gap": {"brier": 0.175767, "fav_win_rate": 0.7692, "log_loss": 0.534949, "mean_p_fav": 0.7356, "n": 585}, "hi": 200.0, "lo": 100.0, "period": "test 2022-2026", "raw": {"brier": 0.182304, "fav_win_rate": 0.7692, "log_loss": 0.5514, "mean_p_fav": 0.6814, "n": 585}, "single": {"brier": 0.17485, "fav_win_rate": 0.7692, "log_loss": 0.532506, "mean_p_fav": 0.7573, "n": 585}, "single_a": 1.52}, {"bin": "200+", "chosen_a": 1.6, "gap": {"brier": 0.090598, "fav_win_rate": 0.8931, "log_loss": 0.318539, "mean_p_fav": 0.9091, "n": 524}, "hi": null, "lo": 200.0, "period": "test 2022-2026", "raw": {"brier": 0.096458, "fav_win_rate": 0.8931, "log_loss": 0.34342, "mean_p_fav": 0.8171, "n": 524}, "single": {"brier": 0.090365, "fav_win_rate": 0.8931, "log_loss": 0.317537, "mean_p_fav": 0.9002, "n": 524}, "single_a": 1.52}];
const EBG_SUMMARIES=[{"chosen_a": {"0–100": 1.5, "100–200": 1.36, "200+": 1.6}, "gap": {"brier": 0.179955, "fav_win_rate": 0.7218, "log_loss": 0.535493, "mean_p_fav": 0.7218, "n": 2042}, "period": "test 2022-2026", "raw": {"brier": 0.184139, "fav_win_rate": 0.7218, "log_loss": 0.548391, "mean_p_fav": 0.667, "n": 2042}, "single": {"brier": 0.179632, "fav_win_rate": 0.7218, "log_loss": 0.534534, "mean_p_fav": 0.7264, "n": 2042}, "single_a": 1.52}, {"chosen_a": {"0–100": 1.5, "100–200": 1.36, "200+": 1.6}, "gap": {"brier": 0.180034, "fav_win_rate": 0.7261, "log_loss": 0.53162, "mean_p_fav": 0.724, "n": 1734}, "period": "validación 2018-2021", "raw": {"brier": 0.183862, "fav_win_rate": 0.7261, "log_loss": 0.54608, "mean_p_fav": 0.6694, "n": 1734}, "single": {"brier": 0.180137, "fav_win_rate": 0.7261, "log_loss": 0.532359, "mean_p_fav": 0.7292, "n": 1734}, "single_a": 1.52}];
function analyzeEnsembleBo5Gap(index=2){
  if(!Number.isInteger(index)||index<0||index>=EBG_ROWS.length)
    throw new Error("celda fuera de la tabla");
  return {index,row:EBG_ROWS[index],rows:EBG_ROWS,
    summaries:EBG_SUMMARIES};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeEnsembleBo5Gap,EBG_ROWS,
    EBG_SUMMARIES};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  function render(){
    const idx=Number($("ebg-cell").value);
    const a=analyzeEnsembleBo5Gap(idx),r=a.row;
    const test=EBG_SUMMARIES[0];
    $("val-ebg-cell").textContent="Bo5, brecha "+r.bin
      +" puntos Elo (n="+r.raw.n.toLocaleString("es-MX")
      +", a de validacion "+fmt(r.chosen_a)+")";
    $("out-ebg-main").textContent="favorito gana "
      +fmt(r.raw.fav_win_rate*100,1)+" %; predicho crudo "
      +fmt(r.raw.mean_p_fav*100,1)+" %, por brecha "
      +fmt(r.gap.mean_p_fav*100,1)+" %, a unica "
      +fmt(r.single.mean_p_fav*100,1)+" %";
    $("out-ebg-brier").textContent="Brier celda: crudo "
      +fmt(r.raw.brier,6)+", por brecha "
      +fmt(r.gap.brier,6)+", a unica 1,52 "
      +fmt(r.single.brier,6);
    $("out-ebg-contrast").textContent="Bo5 agrupado test "
      +"(n="+test.raw.n.toLocaleString("es-MX")+"): crudo "
      +fmt(test.raw.brier,6)+", por brecha "
      +fmt(test.gap.brier,6)+", a unica "
      +fmt(test.single.brier,6)
      +": partir por brecha no gana";
    $("out-ebg-ladder").textContent=EBG_ROWS.map((x)=>
      x.bin+" a="+fmt(x.chosen_a)+": Brier brecha "
      +fmt(x.gap.brier,6)+" contra unica "
      +fmt(x.single.brier,6)).join(" · ");
  }
  $("ebg-cell").addEventListener("input",render);
  render();
}
