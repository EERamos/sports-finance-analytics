"use strict";
/* Error del ensamble por formato x brecha de ranking (ola 55).
   DATOS REALES: muestra comun ATP n=19.732, pesos
   congelados, best_of y rankings favorito-rival
   reales, sin proxy. Identico a
   crossover/ensemble_bestof_rank_gap.py. */
const EBRG_SIGNED=[{"label": "Bo3 fav peor ranking", "format": 3, "rank_bin": "fav peor ranking", "period": "validación 2018-2021", "n": 1327, "brier": 0.242341, "fav_win_rate": 0.5705, "mean_p_fav": 0.5609, "gap": 0.0096}, {"label": "Bo3 fav ranking 1-2x mejor", "format": 3, "rank_bin": "fav ranking 1-2x mejor", "period": "validación 2018-2021", "n": 1978, "brier": 0.240303, "fav_win_rate": 0.5859, "mean_p_fav": 0.5895, "gap": -0.0036}, {"label": "Bo3 fav ranking 2-4x mejor", "format": 3, "rank_bin": "fav ranking 2-4x mejor", "period": "validación 2018-2021", "n": 1668, "brier": 0.225514, "fav_win_rate": 0.6295, "mean_p_fav": 0.6371, "gap": -0.0076}, {"label": "Bo3 fav ranking 4x+ mejor", "format": 3, "rank_bin": "fav ranking 4x+ mejor", "period": "validación 2018-2021", "n": 1738, "brier": 0.181519, "fav_win_rate": 0.7434, "mean_p_fav": 0.7288, "gap": 0.0146}, {"label": "Bo5 fav peor ranking", "format": 5, "rank_bin": "fav peor ranking", "period": "validación 2018-2021", "n": 244, "brier": 0.236591, "fav_win_rate": 0.582, "mean_p_fav": 0.5636, "gap": 0.0184}, {"label": "Bo5 fav ranking 1-2x mejor", "format": 5, "rank_bin": "fav ranking 1-2x mejor", "period": "validación 2018-2021", "n": 376, "brier": 0.22386, "fav_win_rate": 0.6463, "mean_p_fav": 0.6004, "gap": 0.0459}, {"label": "Bo5 fav ranking 2-4x mejor", "format": 5, "rank_bin": "fav ranking 2-4x mejor", "period": "validación 2018-2021", "n": 385, "brier": 0.204186, "fav_win_rate": 0.7013, "mean_p_fav": 0.6407, "gap": 0.0606}, {"label": "Bo5 fav ranking 4x+ mejor", "format": 5, "rank_bin": "fav ranking 4x+ mejor", "period": "validación 2018-2021", "n": 729, "brier": 0.134849, "fav_win_rate": 0.8285, "mean_p_fav": 0.7556, "gap": 0.0729}, {"label": "Bo3 fav peor ranking", "format": 3, "rank_bin": "fav peor ranking", "period": "test 2022-2026", "n": 1811, "brier": 0.246509, "fav_win_rate": 0.5395, "mean_p_fav": 0.5676, "gap": -0.0281}, {"label": "Bo3 fav ranking 1-2x mejor", "format": 3, "rank_bin": "fav ranking 1-2x mejor", "period": "test 2022-2026", "n": 2488, "brier": 0.238308, "fav_win_rate": 0.5936, "mean_p_fav": 0.5957, "gap": -0.0021}, {"label": "Bo3 fav ranking 2-4x mejor", "format": 3, "rank_bin": "fav ranking 2-4x mejor", "period": "test 2022-2026", "n": 2270, "brier": 0.226267, "fav_win_rate": 0.6251, "mean_p_fav": 0.6331, "gap": -0.008}, {"label": "Bo3 fav ranking 4x+ mejor", "format": 3, "rank_bin": "fav ranking 4x+ mejor", "period": "test 2022-2026", "n": 2676, "brier": 0.181141, "fav_win_rate": 0.7526, "mean_p_fav": 0.7295, "gap": 0.0231}, {"label": "Bo5 fav peor ranking", "format": 5, "rank_bin": "fav peor ranking", "period": "test 2022-2026", "n": 342, "brier": 0.237687, "fav_win_rate": 0.5731, "mean_p_fav": 0.566, "gap": 0.0071}, {"label": "Bo5 fav ranking 1-2x mejor", "format": 5, "rank_bin": "fav ranking 1-2x mejor", "period": "test 2022-2026", "n": 392, "brier": 0.223383, "fav_win_rate": 0.6352, "mean_p_fav": 0.5985, "gap": 0.0367}, {"label": "Bo5 fav ranking 2-4x mejor", "format": 5, "rank_bin": "fav ranking 2-4x mejor", "period": "test 2022-2026", "n": 471, "brier": 0.206165, "fav_win_rate": 0.6815, "mean_p_fav": 0.6422, "gap": 0.0393}, {"label": "Bo5 fav ranking 4x+ mejor", "format": 5, "rank_bin": "fav ranking 4x+ mejor", "period": "test 2022-2026", "n": 837, "brier": 0.131486, "fav_win_rate": 0.8459, "mean_p_fav": 0.7543, "gap": 0.0916}];
const EBRG_BINS=[{"label": "Bo5 fav peor ranking", "format": 5, "rank_bin": "fav peor ranking", "period": "validación 2018-2021", "n": 244, "brier": 0.236591, "fav_win_rate": 0.582, "mean_p_fav": 0.5636, "gap": 0.0184}, {"label": "Bo5 fav ranking 1-2x mejor", "format": 5, "rank_bin": "fav ranking 1-2x mejor", "period": "validación 2018-2021", "n": 376, "brier": 0.22386, "fav_win_rate": 0.6463, "mean_p_fav": 0.6004, "gap": 0.0459}, {"label": "Bo5 fav ranking 2-4x mejor", "format": 5, "rank_bin": "fav ranking 2-4x mejor", "period": "validación 2018-2021", "n": 385, "brier": 0.204186, "fav_win_rate": 0.7013, "mean_p_fav": 0.6407, "gap": 0.0606}, {"label": "Bo5 fav ranking 4x+ mejor", "format": 5, "rank_bin": "fav ranking 4x+ mejor", "period": "validación 2018-2021", "n": 729, "brier": 0.134849, "fav_win_rate": 0.8285, "mean_p_fav": 0.7556, "gap": 0.0729}, {"label": "Bo5 fav peor ranking", "format": 5, "rank_bin": "fav peor ranking", "period": "test 2022-2026", "n": 342, "brier": 0.237687, "fav_win_rate": 0.5731, "mean_p_fav": 0.566, "gap": 0.0071}, {"label": "Bo5 fav ranking 1-2x mejor", "format": 5, "rank_bin": "fav ranking 1-2x mejor", "period": "test 2022-2026", "n": 392, "brier": 0.223383, "fav_win_rate": 0.6352, "mean_p_fav": 0.5985, "gap": 0.0367}, {"label": "Bo5 fav ranking 2-4x mejor", "format": 5, "rank_bin": "fav ranking 2-4x mejor", "period": "test 2022-2026", "n": 471, "brier": 0.206165, "fav_win_rate": 0.6815, "mean_p_fav": 0.6422, "gap": 0.0393}, {"label": "Bo5 fav ranking 4x+ mejor", "format": 5, "rank_bin": "fav ranking 4x+ mejor", "period": "test 2022-2026", "n": 837, "brier": 0.131486, "fav_win_rate": 0.8459, "mean_p_fav": 0.7543, "gap": 0.0916}];
const EBRG_HEADLINE=[{"label": "Bo3 fav peor ranking", "format": 3, "rank_bin": "fav peor ranking", "period": "test 2022-2026", "n": 1811, "brier": 0.246509, "fav_win_rate": 0.5395, "mean_p_fav": 0.5676, "gap": -0.0281}, {"label": "Bo3 fav ranking 1-2x mejor", "format": 3, "rank_bin": "fav ranking 1-2x mejor", "period": "test 2022-2026", "n": 2488, "brier": 0.238308, "fav_win_rate": 0.5936, "mean_p_fav": 0.5957, "gap": -0.0021}, {"label": "Bo3 fav ranking 2-4x mejor", "format": 3, "rank_bin": "fav ranking 2-4x mejor", "period": "test 2022-2026", "n": 2270, "brier": 0.226267, "fav_win_rate": 0.6251, "mean_p_fav": 0.6331, "gap": -0.008}, {"label": "Bo3 fav ranking 4x+ mejor", "format": 3, "rank_bin": "fav ranking 4x+ mejor", "period": "test 2022-2026", "n": 2676, "brier": 0.181141, "fav_win_rate": 0.7526, "mean_p_fav": 0.7295, "gap": 0.0231}, {"label": "Bo5 fav peor ranking", "format": 5, "rank_bin": "fav peor ranking", "period": "test 2022-2026", "n": 342, "brier": 0.237687, "fav_win_rate": 0.5731, "mean_p_fav": 0.566, "gap": 0.0071}, {"label": "Bo5 fav ranking 1-2x mejor", "format": 5, "rank_bin": "fav ranking 1-2x mejor", "period": "test 2022-2026", "n": 392, "brier": 0.223383, "fav_win_rate": 0.6352, "mean_p_fav": 0.5985, "gap": 0.0367}, {"label": "Bo5 fav ranking 2-4x mejor", "format": 5, "rank_bin": "fav ranking 2-4x mejor", "period": "test 2022-2026", "n": 471, "brier": 0.206165, "fav_win_rate": 0.6815, "mean_p_fav": 0.6422, "gap": 0.0393}, {"label": "Bo5 fav ranking 4x+ mejor", "format": 5, "rank_bin": "fav ranking 4x+ mejor", "period": "test 2022-2026", "n": 837, "brier": 0.131486, "fav_win_rate": 0.8459, "mean_p_fav": 0.7543, "gap": 0.0916}];
const EBRG_LABELS=["Bo3 fav peor ranking", "Bo3 fav ranking 1-2x mejor", "Bo3 fav ranking 2-4x mejor", "Bo3 fav ranking 4x+ mejor", "Bo5 fav peor ranking", "Bo5 fav ranking 1-2x mejor", "Bo5 fav ranking 2-4x mejor", "Bo5 fav ranking 4x+ mejor"];
function analyzeEnsembleBestofRankGap(index=7){
  if(!Number.isInteger(index)||index<0||index>=8)
    throw new Error("celda fuera de la tabla");
  const label=EBRG_LABELS[index];
  return {index,label,
    rows:EBRG_SIGNED.filter((r)=>r.label===label),
    headline:EBRG_HEADLINE,bins:EBRG_BINS,
    signed:EBRG_SIGNED};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeEnsembleBestofRankGap,
    EBRG_SIGNED,EBRG_BINS,EBRG_HEADLINE};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  const signed=(x)=>((x>=0?"+":"")+fmt(x*100)+" pp");
  function render(){
    const a=analyzeEnsembleBestofRankGap(
      Number($("ebrg-bin").value));
    const val=a.rows.find((r)=>r.period.startsWith("val"));
    const test=a.rows.find((r)=>r.period.startsWith("test"));
    $("val-ebrg-bin").textContent=a.label;
    $("out-ebrg-main").textContent=a.label+": brecha "
      +"validacion "+signed(val.gap)+" (n="
      +val.n.toLocaleString("es-MX")+"), test "
      +signed(test.gap)+" (n="
      +test.n.toLocaleString("es-MX")+", Brier "
      +fmt(test.brier,6)+")";
    $("out-ebrg-headline").textContent="Bo5 en test: "
      +EBRG_HEADLINE.filter((r)=>r.format===5).map((r)=>
      r.label+" "+signed(r.gap)+" (n="+r.n+")").join(" \u00b7 ");
    $("out-ebrg-bins").textContent="Bo3 en test: "
      +EBRG_HEADLINE.filter((r)=>r.format===3).map((r)=>
      r.label+" "+signed(r.gap)+" (n="+r.n+")").join(" \u00b7 ");
    $("out-ebrg-ladder").textContent=EBRG_SIGNED.map((r)=>
      r.period.split(" ")[0]+" "+r.label+": "
      +signed(r.gap)).join(" \u00b7 ");
  }
  $("ebrg-bin").addEventListener("input",render);
  render();
}
