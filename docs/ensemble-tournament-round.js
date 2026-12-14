"use strict";
/* Error del ensamble por ronda del torneo (ola 44).
   DATOS REALES: muestra comun ATP, pesos congelados,
   campo round verificado (R128...F, RR, BR). Identico a
   crossover/ensemble_tournament_round.py. */
const ETR_SIGNED=[{"label": "R128", "period": "validación 2018-2021", "n": 986, "brier": 0.204469, "fav_win_rate": 0.6724, "mean_p_fav": 0.6451, "gap": 0.0273}, {"label": "R64", "period": "validación 2018-2021", "n": 1302, "brier": 0.20738, "fav_win_rate": 0.6674, "mean_p_fav": 0.6437, "gap": 0.0237}, {"label": "R32", "period": "validación 2018-2021", "n": 2614, "brier": 0.216233, "fav_win_rate": 0.6526, "mean_p_fav": 0.6322, "gap": 0.0204}, {"label": "R16", "period": "validación 2018-2021", "n": 1599, "brier": 0.220754, "fav_win_rate": 0.6273, "mean_p_fav": 0.6459, "gap": -0.0186}, {"label": "QF", "period": "validación 2018-2021", "n": 840, "brier": 0.219709, "fav_win_rate": 0.6464, "mean_p_fav": 0.6371, "gap": 0.0093}, {"label": "SF", "period": "validación 2018-2021", "n": 444, "brier": 0.22347, "fav_win_rate": 0.6194, "mean_p_fav": 0.6342, "gap": -0.0148}, {"label": "F", "period": "validación 2018-2021", "n": 227, "brier": 0.205624, "fav_win_rate": 0.696, "mean_p_fav": 0.6325, "gap": 0.0635}, {"label": "resto (RR o BR)", "period": "validación 2018-2021", "n": 433, "brier": 0.201091, "fav_win_rate": 0.6928, "mean_p_fav": 0.6481, "gap": 0.0447}, {"label": "R128", "period": "test 2022-2026", "n": 1595, "brier": 0.213034, "fav_win_rate": 0.6426, "mean_p_fav": 0.6305, "gap": 0.0121}, {"label": "R64", "period": "test 2022-2026", "n": 1752, "brier": 0.20995, "fav_win_rate": 0.6735, "mean_p_fav": 0.6609, "gap": 0.0126}, {"label": "R32", "period": "test 2022-2026", "n": 3358, "brier": 0.216551, "fav_win_rate": 0.6483, "mean_p_fav": 0.6357, "gap": 0.0126}, {"label": "R16", "period": "test 2022-2026", "n": 2053, "brier": 0.211696, "fav_win_rate": 0.6551, "mean_p_fav": 0.6522, "gap": 0.0029}, {"label": "QF", "period": "test 2022-2026", "n": 1060, "brier": 0.211931, "fav_win_rate": 0.6613, "mean_p_fav": 0.6459, "gap": 0.0154}, {"label": "SF", "period": "test 2022-2026", "n": 566, "brier": 0.216224, "fav_win_rate": 0.6307, "mean_p_fav": 0.6375, "gap": -0.0068}, {"label": "F", "period": "test 2022-2026", "n": 290, "brier": 0.218351, "fav_win_rate": 0.6379, "mean_p_fav": 0.6322, "gap": 0.0057}, {"label": "resto (RR o BR)", "period": "test 2022-2026", "n": 613, "brier": 0.218512, "fav_win_rate": 0.6378, "mean_p_fav": 0.645, "gap": -0.0072}];
const ETR_BINS=[{"label": "temprana (R128+R64)", "period": "validación 2018-2021", "n": 2288, "brier": 0.206126, "fav_win_rate": 0.6696, "mean_p_fav": 0.6443, "gap": 0.0253}, {"label": "media (R32+R16)", "period": "validación 2018-2021", "n": 4213, "brier": 0.217949, "fav_win_rate": 0.643, "mean_p_fav": 0.6374, "gap": 0.0056}, {"label": "tardía (QF+SF+F)", "period": "validación 2018-2021", "n": 1511, "brier": 0.218698, "fav_win_rate": 0.6459, "mean_p_fav": 0.6356, "gap": 0.0103}, {"label": "resto (RR o BR)", "period": "validación 2018-2021", "n": 433, "brier": 0.201091, "fav_win_rate": 0.6928, "mean_p_fav": 0.6481, "gap": 0.0447}, {"label": "temprana (R128+R64)", "period": "test 2022-2026", "n": 3347, "brier": 0.21142, "fav_win_rate": 0.6588, "mean_p_fav": 0.6464, "gap": 0.0124}, {"label": "media (R32+R16)", "period": "test 2022-2026", "n": 5411, "brier": 0.214709, "fav_win_rate": 0.6509, "mean_p_fav": 0.642, "gap": 0.0089}, {"label": "tardía (QF+SF+F)", "period": "test 2022-2026", "n": 1916, "brier": 0.214171, "fav_win_rate": 0.6487, "mean_p_fav": 0.6413, "gap": 0.0074}, {"label": "resto (RR o BR)", "period": "test 2022-2026", "n": 613, "brier": 0.218512, "fav_win_rate": 0.6378, "mean_p_fav": 0.645, "gap": -0.0072}];
const ETR_HEADLINE=[{"label": "temprana (R128+R64)", "period": "validación 2018-2021", "n": 2288, "brier": 0.206126, "fav_win_rate": 0.6696, "mean_p_fav": 0.6443, "gap": 0.0253}, {"label": "tardía (QF+SF+F)", "period": "validación 2018-2021", "n": 1511, "brier": 0.218698, "fav_win_rate": 0.6459, "mean_p_fav": 0.6356, "gap": 0.0103}, {"label": "media (R32+R16)", "period": "validación 2018-2021", "n": 4213, "brier": 0.217949, "fav_win_rate": 0.643, "mean_p_fav": 0.6374, "gap": 0.0056}, {"label": "resto (RR o BR)", "period": "validación 2018-2021", "n": 433, "brier": 0.201091, "fav_win_rate": 0.6928, "mean_p_fav": 0.6481, "gap": 0.0447}, {"label": "temprana (R128+R64)", "period": "test 2022-2026", "n": 3347, "brier": 0.21142, "fav_win_rate": 0.6588, "mean_p_fav": 0.6464, "gap": 0.0124}, {"label": "tardía (QF+SF+F)", "period": "test 2022-2026", "n": 1916, "brier": 0.214171, "fav_win_rate": 0.6487, "mean_p_fav": 0.6413, "gap": 0.0074}, {"label": "media (R32+R16)", "period": "test 2022-2026", "n": 5411, "brier": 0.214709, "fav_win_rate": 0.6509, "mean_p_fav": 0.642, "gap": 0.0089}, {"label": "resto (RR o BR)", "period": "test 2022-2026", "n": 613, "brier": 0.218512, "fav_win_rate": 0.6378, "mean_p_fav": 0.645, "gap": -0.0072}];
const ETR_LABELS=["R128","R64","R32","R16","QF","SF","F",
  "resto (RR o BR)"];
function analyzeEnsembleTournamentRound(index=6){
  if(!Number.isInteger(index)||index<0||index>=8)
    throw new Error("ronda fuera de la tabla");
  const label=ETR_LABELS[index];
  return {index,label,
    rows:ETR_SIGNED.filter((r)=>r.label===label),
    headline:ETR_HEADLINE,roundBins:ETR_BINS};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeEnsembleTournamentRound,
    ETR_SIGNED,ETR_BINS,ETR_HEADLINE};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  const signed=(x)=>((x>=0?"+":"")+fmt(x*100)+" pp");
  function render(){
    const a=analyzeEnsembleTournamentRound(
      Number($("etr-bin").value));
    const val=a.rows[0],test=a.rows[1]||a.rows[0];
    const early=ETR_HEADLINE[4],late=ETR_HEADLINE[5];
    $("val-etr-bin").textContent=a.label;
    $("out-etr-main").textContent=a.label+": brecha "
      +"validacion "+signed(val.gap)
      +" (n="+val.n.toLocaleString("es-MX") +"), test "
      +signed(test.gap)+" (n="
      +test.n.toLocaleString("es-MX")+", Brier "
      +fmt(test.brier,6)+")";
    $("out-etr-headline").textContent="test: temprana "
      +"(R128+R64) "+signed(early.gap)+" (n="
      +early.n.toLocaleString("es-MX")+", Brier "
      +fmt(early.brier,6)+"); tardía (QF+SF+F) "
      +signed(late.gap)+" (n="
      +late.n.toLocaleString("es-MX")+")";
    const bins=ETR_BINS.filter(
      (r)=>r.period.startsWith("test"));
    $("out-etr-bins").textContent="por tramo, "
      +"test: "+bins.map((r)=>r.label+" "
      +signed(r.gap)).join(" \u00b7 ");
    $("out-etr-ladder").textContent=ETR_SIGNED.filter(
      (r)=>r.period.startsWith("test")).map((r)=>
      r.label+": "+signed(r.gap)).join(" \u00b7 ");
  }
  $("etr-bin").addEventListener("input",render);
  render();
}
