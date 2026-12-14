"use strict";
/* Error del ensamble por brecha de ranking (ola 40).
   DATOS REALES: muestra comun ATP, pesos congelados,
   s=log2(ranking no favorito/ranking favorito).
   Identico a crossover/ensemble_rank_gap.py. */
const ERG_SIGNED=[{"brier": 0.241448, "fav_win_rate": 0.5722, "gap": 0.0109, "label": "favorito peor ranking", "mean_p_fav": 0.5613, "n": 1571, "period": "validación 2018-2021"}, {"brier": 0.243575, "fav_win_rate": 0.5854, "gap": 0.0034, "label": "favorito ranking 1-1,4x mejor", "mean_p_fav": 0.582, "n": 1112, "period": "validación 2018-2021"}, {"brier": 0.232395, "fav_win_rate": 0.6047, "gap": 0.0052, "label": "favorito ranking 1,4-2x mejor", "mean_p_fav": 0.5995, "n": 1242, "period": "validación 2018-2021"}, {"brier": 0.221515, "fav_win_rate": 0.643, "gap": 0.0052, "label": "favorito ranking 2-4x mejor", "mean_p_fav": 0.6378, "n": 2053, "period": "validación 2018-2021"}, {"brier": 0.192497, "fav_win_rate": 0.7271, "gap": 0.036, "label": "favorito ranking 4-8x mejor", "mean_p_fav": 0.6911, "n": 1297, "period": "validación 2018-2021"}, {"brier": 0.140271, "fav_win_rate": 0.8145, "gap": 0.0271, "label": "favorito ranking 8x+ mejor", "mean_p_fav": 0.7874, "n": 1170, "period": "validación 2018-2021"}, {"brier": 0.245107, "fav_win_rate": 0.5448, "gap": -0.0225, "label": "favorito peor ranking", "mean_p_fav": 0.5673, "n": 2153, "period": "test 2022-2026"}, {"brier": 0.236882, "fav_win_rate": 0.5944, "gap": 0.0082, "label": "favorito ranking 1-1,4x mejor", "mean_p_fav": 0.5862, "n": 1319, "period": "test 2022-2026"}, {"brier": 0.235765, "fav_win_rate": 0.6035, "gap": -0.001, "label": "favorito ranking 1,4-2x mejor", "mean_p_fav": 0.6045, "n": 1561, "period": "test 2022-2026"}, {"brier": 0.222813, "fav_win_rate": 0.6348, "gap": 0.0001, "label": "favorito ranking 2-4x mejor", "mean_p_fav": 0.6347, "n": 2741, "period": "test 2022-2026"}, {"brier": 0.188301, "fav_win_rate": 0.746, "gap": 0.0506, "label": "favorito ranking 4-8x mejor", "mean_p_fav": 0.6954, "n": 1811, "period": "test 2022-2026"}, {"brier": 0.149104, "fav_win_rate": 0.8055, "gap": 0.0275, "label": "favorito ranking 8x+ mejor", "mean_p_fav": 0.778, "n": 1702, "period": "test 2022-2026"}];
const ERG_ABSOLUTE=[{"brier": 0.236835, "fav_win_rate": 0.603, "gap": 0.0132, "label": "0-10 puestos", "mean_p_fav": 0.5898, "n": 1214, "period": "validación 2018-2021"}, {"brier": 0.224687, "fav_win_rate": 0.6248, "gap": 0.0163, "label": "10-30 puestos", "mean_p_fav": 0.6085, "n": 2423, "period": "validación 2018-2021"}, {"brier": 0.210456, "fav_win_rate": 0.6621, "gap": 0.0065, "label": "30-75 puestos", "mean_p_fav": 0.6556, "n": 3090, "period": "validación 2018-2021"}, {"brier": 0.189242, "fav_win_rate": 0.713, "gap": 0.0234, "label": "75+ puestos", "mean_p_fav": 0.6896, "n": 1718, "period": "validación 2018-2021"}, {"brier": 0.231042, "fav_win_rate": 0.593, "gap": 0.002, "label": "0-10 puestos", "mean_p_fav": 0.591, "n": 1597, "period": "test 2022-2026"}, {"brier": 0.227319, "fav_win_rate": 0.6162, "gap": 0.001, "label": "10-30 puestos", "mean_p_fav": 0.6152, "n": 3108, "period": "test 2022-2026"}, {"brier": 0.207975, "fav_win_rate": 0.6722, "gap": 0.0132, "label": "30-75 puestos", "mean_p_fav": 0.659, "n": 4122, "period": "test 2022-2026"}, {"brier": 0.195511, "fav_win_rate": 0.7024, "gap": 0.0158, "label": "75+ puestos", "mean_p_fav": 0.6866, "n": 2460, "period": "test 2022-2026"}];
const ERG_HEADLINE=[{"brier": 0.192497, "fav_win_rate": 0.7271, "gap": 0.036, "label": "favorito ranking 4-8x mejor", "mean_p_fav": 0.6911, "n": 1297, "period": "validación 2018-2021"}, {"brier": 0.140271, "fav_win_rate": 0.8145, "gap": 0.0271, "label": "favorito ranking 8x+ mejor", "mean_p_fav": 0.7874, "n": 1170, "period": "validación 2018-2021"}, {"brier": 0.241448, "fav_win_rate": 0.5722, "gap": 0.0109, "label": "favorito peor ranking", "mean_p_fav": 0.5613, "n": 1571, "period": "validación 2018-2021"}, {"brier": 0.188301, "fav_win_rate": 0.746, "gap": 0.0506, "label": "favorito ranking 4-8x mejor", "mean_p_fav": 0.6954, "n": 1811, "period": "test 2022-2026"}, {"brier": 0.149104, "fav_win_rate": 0.8055, "gap": 0.0275, "label": "favorito ranking 8x+ mejor", "mean_p_fav": 0.778, "n": 1702, "period": "test 2022-2026"}, {"brier": 0.245107, "fav_win_rate": 0.5448, "gap": -0.0225, "label": "favorito peor ranking", "mean_p_fav": 0.5673, "n": 2153, "period": "test 2022-2026"}];
const ERG_LABELS=["favorito peor ranking", "favorito ranking 1-1,4x mejor", "favorito ranking 1,4-2x mejor", "favorito ranking 2-4x mejor", "favorito ranking 4-8x mejor", "favorito ranking 8x+ mejor"];
function analyzeEnsembleRankGap(index=4){
  if(!Number.isInteger(index)||index<0||index>=6)
    throw new Error("tramo fuera de la tabla");
  const label=ERG_LABELS[index];
  return {index,label,
    rows:ERG_SIGNED.filter((r)=>r.label===label),
    headline:ERG_HEADLINE,absolute:ERG_ABSOLUTE};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeEnsembleRankGap,ERG_SIGNED,
    ERG_ABSOLUTE,ERG_HEADLINE};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  const signed=(x)=>((x>=0?"+":"")+fmt(x*100)+" pp");
  function render(){
    const a=analyzeEnsembleRankGap(
      Number($("erg-bin").value));
    const val=a.rows[0],test=a.rows[1];
    const big=ERG_HEADLINE[3],worse=ERG_HEADLINE[5];
    $("val-erg-bin").textContent=a.label;
    $("out-erg-main").textContent=a.label+": brecha "
      +"validacion "+signed(val.gap)+" (n="
      +val.n.toLocaleString("es-MX")+"), test "
      +signed(test.gap)+" (n="
      +test.n.toLocaleString("es-MX")+", Brier "
      +fmt(test.brier,6)+")";
    $("out-erg-headline").textContent="test: favorito "
      +"ranking 4-8x mejor "+signed(big.gap)+" (n="
      +big.n.toLocaleString("es-MX")+", Brier "
      +fmt(big.brier,6)+"); favorito peor ranking "
      +signed(worse.gap)+" (n="
      +worse.n.toLocaleString("es-MX")+")";
    const abs=ERG_ABSOLUTE.filter(
      (r)=>r.period.startsWith("test"));
    $("out-erg-absolute").textContent="magnitud test "
      +"(puestos, sin signo): "+abs.map((r)=>r.label+" "
      +signed(r.gap)).join(" \u00b7 ");
    $("out-erg-ladder").textContent=ERG_SIGNED.filter(
      (r)=>r.period.startsWith("test")).map((r)=>
      r.label.replace("favorito ","")+": "
      +signed(r.gap)).join(" \u00b7 ");
  }
  $("erg-bin").addEventListener("input",render);
  render();
}
