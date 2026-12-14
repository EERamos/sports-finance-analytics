"use strict";
/* Error del ensamble por mes/temporada (ola 47).
   DATOS REALES: muestra comun ATP, pesos congelados,
   mes/trimestre del inicio del torneo (tourney_date es
   fecha de inicio, declarado). Identico a
   crossover/ensemble_month_season.py. */
const EMS_SIGNED=[{"label": "ene", "period": "validación 2018-2021", "n": 687, "brier": 0.203012, "fav_win_rate": 0.6652, "mean_p_fav": 0.6554, "gap": 0.0098}, {"label": "feb", "period": "validación 2018-2021", "n": 1195, "brier": 0.216241, "fav_win_rate": 0.651, "mean_p_fav": 0.6324, "gap": 0.0186}, {"label": "mar", "period": "validación 2018-2021", "n": 648, "brier": 0.231602, "fav_win_rate": 0.6111, "mean_p_fav": 0.6488, "gap": -0.0377}, {"label": "abr", "period": "validación 2018-2021", "n": 698, "brier": 0.225151, "fav_win_rate": 0.6203, "mean_p_fav": 0.6259, "gap": -0.0056}, {"label": "may", "period": "validación 2018-2021", "n": 827, "brier": 0.198271, "fav_win_rate": 0.6953, "mean_p_fav": 0.651, "gap": 0.0443}, {"label": "jun", "period": "validación 2018-2021", "n": 551, "brier": 0.215766, "fav_win_rate": 0.6552, "mean_p_fav": 0.6259, "gap": 0.0293}, {"label": "jul", "period": "validación 2018-2021", "n": 919, "brier": 0.225067, "fav_win_rate": 0.6279, "mean_p_fav": 0.6332, "gap": -0.0053}, {"label": "ago", "period": "validación 2018-2021", "n": 998, "brier": 0.204631, "fav_win_rate": 0.6743, "mean_p_fav": 0.6479, "gap": 0.0264}, {"label": "sep", "period": "validación 2018-2021", "n": 635, "brier": 0.220435, "fav_win_rate": 0.6252, "mean_p_fav": 0.6292, "gap": -0.004}, {"label": "oct", "period": "validación 2018-2021", "n": 882, "brier": 0.210568, "fav_win_rate": 0.6712, "mean_p_fav": 0.6362, "gap": 0.035}, {"label": "nov", "period": "validación 2018-2021", "n": 327, "brier": 0.208258, "fav_win_rate": 0.6789, "mean_p_fav": 0.6527, "gap": 0.0262}, {"label": "dic", "period": "validación 2018-2021", "n": 78, "brier": 0.186348, "fav_win_rate": 0.7179, "mean_p_fav": 0.6597, "gap": 0.0582}, {"label": "ene", "period": "test 2022-2026", "n": 1276, "brier": 0.208346, "fav_win_rate": 0.6567, "mean_p_fav": 0.6501, "gap": 0.0066}, {"label": "feb", "period": "test 2022-2026", "n": 1451, "brier": 0.213182, "fav_win_rate": 0.6644, "mean_p_fav": 0.6435, "gap": 0.0209}, {"label": "mar", "period": "test 2022-2026", "n": 1041, "brier": 0.215837, "fav_win_rate": 0.6523, "mean_p_fav": 0.6493, "gap": 0.003}, {"label": "abr", "period": "test 2022-2026", "n": 1195, "brier": 0.217428, "fav_win_rate": 0.6418, "mean_p_fav": 0.6361, "gap": 0.0057}, {"label": "may", "period": "test 2022-2026", "n": 1248, "brier": 0.205761, "fav_win_rate": 0.6715, "mean_p_fav": 0.6512, "gap": 0.0203}, {"label": "jun", "period": "test 2022-2026", "n": 830, "brier": 0.213873, "fav_win_rate": 0.6639, "mean_p_fav": 0.6326, "gap": 0.0313}, {"label": "jul", "period": "test 2022-2026", "n": 1074, "brier": 0.214834, "fav_win_rate": 0.6462, "mean_p_fav": 0.6315, "gap": 0.0147}, {"label": "ago", "period": "test 2022-2026", "n": 1077, "brier": 0.211363, "fav_win_rate": 0.649, "mean_p_fav": 0.6505, "gap": -0.0015}, {"label": "sep", "period": "test 2022-2026", "n": 630, "brier": 0.227845, "fav_win_rate": 0.6048, "mean_p_fav": 0.636, "gap": -0.0312}, {"label": "oct", "period": "test 2022-2026", "n": 1098, "brier": 0.215653, "fav_win_rate": 0.6557, "mean_p_fav": 0.6471, "gap": 0.0086}, {"label": "nov", "period": "test 2022-2026", "n": 268, "brier": 0.215459, "fav_win_rate": 0.6418, "mean_p_fav": 0.639, "gap": 0.0028}, {"label": "dic", "period": "test 2022-2026", "n": 99, "brier": 0.235108, "fav_win_rate": 0.5859, "mean_p_fav": 0.6374, "gap": -0.0515}];
const EMS_BINS=[{"label": "ene-mar", "period": "validación 2018-2021", "n": 2530, "brier": 0.216583, "fav_win_rate": 0.6447, "mean_p_fav": 0.6428, "gap": 0.0019}, {"label": "abr-jun", "period": "validación 2018-2021", "n": 2076, "brier": 0.211952, "fav_win_rate": 0.6594, "mean_p_fav": 0.6359, "gap": 0.0235}, {"label": "jul-sep", "period": "validación 2018-2021", "n": 2552, "brier": 0.215923, "fav_win_rate": 0.6454, "mean_p_fav": 0.638, "gap": 0.0074}, {"label": "oct-dic", "period": "validación 2018-2021", "n": 1287, "brier": 0.208514, "fav_win_rate": 0.676, "mean_p_fav": 0.6418, "gap": 0.0342}, {"label": "ene-mar", "period": "test 2022-2026", "n": 3768, "brier": 0.212278, "fav_win_rate": 0.6584, "mean_p_fav": 0.6473, "gap": 0.0111}, {"label": "abr-jun", "period": "test 2022-2026", "n": 3273, "brier": 0.212078, "fav_win_rate": 0.6587, "mean_p_fav": 0.641, "gap": 0.0177}, {"label": "jul-sep", "period": "test 2022-2026", "n": 2781, "brier": 0.216437, "fav_win_rate": 0.6379, "mean_p_fav": 0.6399, "gap": -0.002}, {"label": "oct-dic", "period": "test 2022-2026", "n": 1465, "brier": 0.216932, "fav_win_rate": 0.6485, "mean_p_fav": 0.6449, "gap": 0.0036}];
const EMS_HEADLINE=[{"label": "ene-mar", "period": "validación 2018-2021", "n": 2530, "brier": 0.216583, "fav_win_rate": 0.6447, "mean_p_fav": 0.6428, "gap": 0.0019}, {"label": "abr-jun", "period": "validación 2018-2021", "n": 2076, "brier": 0.211952, "fav_win_rate": 0.6594, "mean_p_fav": 0.6359, "gap": 0.0235}, {"label": "jul-sep", "period": "validación 2018-2021", "n": 2552, "brier": 0.215923, "fav_win_rate": 0.6454, "mean_p_fav": 0.638, "gap": 0.0074}, {"label": "oct-dic", "period": "validación 2018-2021", "n": 1287, "brier": 0.208514, "fav_win_rate": 0.676, "mean_p_fav": 0.6418, "gap": 0.0342}, {"label": "ene-mar", "period": "test 2022-2026", "n": 3768, "brier": 0.212278, "fav_win_rate": 0.6584, "mean_p_fav": 0.6473, "gap": 0.0111}, {"label": "abr-jun", "period": "test 2022-2026", "n": 3273, "brier": 0.212078, "fav_win_rate": 0.6587, "mean_p_fav": 0.641, "gap": 0.0177}, {"label": "jul-sep", "period": "test 2022-2026", "n": 2781, "brier": 0.216437, "fav_win_rate": 0.6379, "mean_p_fav": 0.6399, "gap": -0.002}, {"label": "oct-dic", "period": "test 2022-2026", "n": 1465, "brier": 0.216932, "fav_win_rate": 0.6485, "mean_p_fav": 0.6449, "gap": 0.0036}];
const EMS_LABELS=["ene-mar","abr-jun","jul-sep","oct-dic"];
function analyzeEnsembleMonthSeason(index=0){
  if(!Number.isInteger(index)||index<0||index>=4)
    throw new Error("temporada fuera de la tabla");
  const label=EMS_LABELS[index];
  return {index,label,
    rows:EMS_BINS.filter((r)=>r.label===label),
    headline:EMS_HEADLINE,bins:EMS_BINS,
    signed:EMS_SIGNED};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeEnsembleMonthSeason,
    EMS_SIGNED,EMS_BINS,EMS_HEADLINE};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  const signed=(x)=>((x>=0?"+":"")+fmt(x*100)+" pp");
  function render(){
    const a=analyzeEnsembleMonthSeason(
      Number($("ems-bin").value));
    const val=a.rows.find((r)=>r.period.startsWith("val"));
    const test=a.rows.find((r)=>r.period.startsWith("test"));
    const abr=EMS_HEADLINE[5],jul=EMS_HEADLINE[6];
    $("val-ems-bin").textContent=a.label;
    $("out-ems-main").textContent=a.label+": brecha "
      +"validacion "+signed(val.gap)+" (n="
      +val.n.toLocaleString("es-MX")+"), test "
      +signed(test.gap)+" (n="
      +test.n.toLocaleString("es-MX")+", Brier "
      +fmt(test.brier,6)+")";
    $("out-ems-headline").textContent="test: abr-jun "
      +signed(abr.gap)+" (n="
      +abr.n.toLocaleString("es-MX")+", Brier "
      +fmt(abr.brier,6)+"); jul-sep "
      +signed(jul.gap)+" (n="
      +jul.n.toLocaleString("es-MX")+")";
    $("out-ems-bins").textContent="por mes en test: "
      +EMS_SIGNED.filter(
      (r)=>r.period.startsWith("test")).map((r)=>r.label
      +" "+signed(r.gap)).join(" \u00b7 ");
    $("out-ems-ladder").textContent=EMS_BINS.filter(
      (r)=>r.period.startsWith("test")).map((r)=>
      r.label+": "+signed(r.gap)).join(" \u00b7 ");
  }
  $("ems-bin").addEventListener("input",render);
  render();
}
