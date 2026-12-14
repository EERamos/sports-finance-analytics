"use strict";
/* Error del ensamble por formato x brecha de altura (ola 54).
   DATOS REALES: muestra comun ATP con altura plausible,
   pesos congelados, best_of y alturas favorito-rival
   reales, sin proxy. Identico a
   crossover/ensemble_bestof_height_gap.py. */
const EBHT_SIGNED=[{"label": "Bo3 fav 7+ bajo", "format": 3, "height_bin": "fav 7+ bajo", "period": "validación 2018-2021", "n": 1378, "brier": 0.236503, "fav_win_rate": 0.5762, "mean_p_fav": 0.6194, "gap": -0.0432}, {"label": "Bo3 fav 0-7 bajo", "format": 3, "height_bin": "fav 0-7 bajo", "period": "validación 2018-2021", "n": 1243, "brier": 0.227382, "fav_win_rate": 0.6348, "mean_p_fav": 0.6216, "gap": 0.0132}, {"label": "Bo3 fav 0-7 alto", "format": 3, "height_bin": "fav 0-7 alto", "period": "validación 2018-2021", "n": 2096, "brier": 0.217829, "fav_win_rate": 0.6379, "mean_p_fav": 0.632, "gap": 0.0059}, {"label": "Bo3 fav 7+ alto", "format": 3, "height_bin": "fav 7+ alto", "period": "validación 2018-2021", "n": 1991, "brier": 0.212478, "fav_win_rate": 0.6705, "mean_p_fav": 0.6464, "gap": 0.0241}, {"label": "Bo5 fav 7+ bajo", "format": 5, "height_bin": "fav 7+ bajo", "period": "validación 2018-2021", "n": 355, "brier": 0.184649, "fav_win_rate": 0.7437, "mean_p_fav": 0.6519, "gap": 0.0918}, {"label": "Bo5 fav 0-7 bajo", "format": 5, "height_bin": "fav 0-7 bajo", "period": "validación 2018-2021", "n": 271, "brier": 0.206516, "fav_win_rate": 0.6642, "mean_p_fav": 0.6431, "gap": 0.0211}, {"label": "Bo5 fav 0-7 alto", "format": 5, "height_bin": "fav 0-7 alto", "period": "validación 2018-2021", "n": 556, "brier": 0.189995, "fav_win_rate": 0.714, "mean_p_fav": 0.6774, "gap": 0.0366}, {"label": "Bo5 fav 7+ alto", "format": 5, "height_bin": "fav 7+ alto", "period": "validación 2018-2021", "n": 552, "brier": 0.166055, "fav_win_rate": 0.7572, "mean_p_fav": 0.6855, "gap": 0.0717}, {"label": "Bo3 fav 7+ bajo", "format": 3, "height_bin": "fav 7+ bajo", "period": "test 2022-2026", "n": 1615, "brier": 0.225996, "fav_win_rate": 0.6198, "mean_p_fav": 0.6182, "gap": 0.0016}, {"label": "Bo3 fav 0-7 bajo", "format": 3, "height_bin": "fav 0-7 bajo", "period": "test 2022-2026", "n": 1603, "brier": 0.22445, "fav_win_rate": 0.6251, "mean_p_fav": 0.6317, "gap": -0.0066}, {"label": "Bo3 fav 0-7 alto", "format": 3, "height_bin": "fav 0-7 alto", "period": "test 2022-2026", "n": 3193, "brier": 0.222927, "fav_win_rate": 0.6267, "mean_p_fav": 0.6359, "gap": -0.0092}, {"label": "Bo3 fav 7+ alto", "format": 3, "height_bin": "fav 7+ alto", "period": "test 2022-2026", "n": 2808, "brier": 0.212365, "fav_win_rate": 0.6642, "mean_p_fav": 0.6558, "gap": 0.0084}, {"label": "Bo5 fav 7+ bajo", "format": 5, "height_bin": "fav 7+ bajo", "period": "test 2022-2026", "n": 334, "brier": 0.206633, "fav_win_rate": 0.6707, "mean_p_fav": 0.6363, "gap": 0.0344}, {"label": "Bo5 fav 0-7 bajo", "format": 5, "height_bin": "fav 0-7 bajo", "period": "test 2022-2026", "n": 346, "brier": 0.184148, "fav_win_rate": 0.7081, "mean_p_fav": 0.6604, "gap": 0.0477}, {"label": "Bo5 fav 0-7 alto", "format": 5, "height_bin": "fav 0-7 alto", "period": "test 2022-2026", "n": 692, "brier": 0.183626, "fav_win_rate": 0.7211, "mean_p_fav": 0.6697, "gap": 0.0514}, {"label": "Bo5 fav 7+ alto", "format": 5, "height_bin": "fav 7+ alto", "period": "test 2022-2026", "n": 662, "brier": 0.173999, "fav_win_rate": 0.7523, "mean_p_fav": 0.6832, "gap": 0.0691}];
const EBHT_BINS=[{"label": "Bo5 fav 7+ bajo", "format": 5, "height_bin": "fav 7+ bajo", "period": "validación 2018-2021", "n": 355, "brier": 0.184649, "fav_win_rate": 0.7437, "mean_p_fav": 0.6519, "gap": 0.0918}, {"label": "Bo5 fav 0-7 bajo", "format": 5, "height_bin": "fav 0-7 bajo", "period": "validación 2018-2021", "n": 271, "brier": 0.206516, "fav_win_rate": 0.6642, "mean_p_fav": 0.6431, "gap": 0.0211}, {"label": "Bo5 fav 0-7 alto", "format": 5, "height_bin": "fav 0-7 alto", "period": "validación 2018-2021", "n": 556, "brier": 0.189995, "fav_win_rate": 0.714, "mean_p_fav": 0.6774, "gap": 0.0366}, {"label": "Bo5 fav 7+ alto", "format": 5, "height_bin": "fav 7+ alto", "period": "validación 2018-2021", "n": 552, "brier": 0.166055, "fav_win_rate": 0.7572, "mean_p_fav": 0.6855, "gap": 0.0717}, {"label": "Bo5 fav 7+ bajo", "format": 5, "height_bin": "fav 7+ bajo", "period": "test 2022-2026", "n": 334, "brier": 0.206633, "fav_win_rate": 0.6707, "mean_p_fav": 0.6363, "gap": 0.0344}, {"label": "Bo5 fav 0-7 bajo", "format": 5, "height_bin": "fav 0-7 bajo", "period": "test 2022-2026", "n": 346, "brier": 0.184148, "fav_win_rate": 0.7081, "mean_p_fav": 0.6604, "gap": 0.0477}, {"label": "Bo5 fav 0-7 alto", "format": 5, "height_bin": "fav 0-7 alto", "period": "test 2022-2026", "n": 692, "brier": 0.183626, "fav_win_rate": 0.7211, "mean_p_fav": 0.6697, "gap": 0.0514}, {"label": "Bo5 fav 7+ alto", "format": 5, "height_bin": "fav 7+ alto", "period": "test 2022-2026", "n": 662, "brier": 0.173999, "fav_win_rate": 0.7523, "mean_p_fav": 0.6832, "gap": 0.0691}];
const EBHT_HEADLINE=[{"label": "Bo3 fav 7+ bajo", "format": 3, "height_bin": "fav 7+ bajo", "period": "test 2022-2026", "n": 1615, "brier": 0.225996, "fav_win_rate": 0.6198, "mean_p_fav": 0.6182, "gap": 0.0016}, {"label": "Bo3 fav 0-7 bajo", "format": 3, "height_bin": "fav 0-7 bajo", "period": "test 2022-2026", "n": 1603, "brier": 0.22445, "fav_win_rate": 0.6251, "mean_p_fav": 0.6317, "gap": -0.0066}, {"label": "Bo3 fav 0-7 alto", "format": 3, "height_bin": "fav 0-7 alto", "period": "test 2022-2026", "n": 3193, "brier": 0.222927, "fav_win_rate": 0.6267, "mean_p_fav": 0.6359, "gap": -0.0092}, {"label": "Bo3 fav 7+ alto", "format": 3, "height_bin": "fav 7+ alto", "period": "test 2022-2026", "n": 2808, "brier": 0.212365, "fav_win_rate": 0.6642, "mean_p_fav": 0.6558, "gap": 0.0084}, {"label": "Bo5 fav 7+ bajo", "format": 5, "height_bin": "fav 7+ bajo", "period": "test 2022-2026", "n": 334, "brier": 0.206633, "fav_win_rate": 0.6707, "mean_p_fav": 0.6363, "gap": 0.0344}, {"label": "Bo5 fav 0-7 bajo", "format": 5, "height_bin": "fav 0-7 bajo", "period": "test 2022-2026", "n": 346, "brier": 0.184148, "fav_win_rate": 0.7081, "mean_p_fav": 0.6604, "gap": 0.0477}, {"label": "Bo5 fav 0-7 alto", "format": 5, "height_bin": "fav 0-7 alto", "period": "test 2022-2026", "n": 692, "brier": 0.183626, "fav_win_rate": 0.7211, "mean_p_fav": 0.6697, "gap": 0.0514}, {"label": "Bo5 fav 7+ alto", "format": 5, "height_bin": "fav 7+ alto", "period": "test 2022-2026", "n": 662, "brier": 0.173999, "fav_win_rate": 0.7523, "mean_p_fav": 0.6832, "gap": 0.0691}];
const EBHT_LABELS=["Bo3 fav 7+ bajo","Bo3 fav 0-7 bajo","Bo3 fav 0-7 alto","Bo3 fav 7+ alto","Bo5 fav 7+ bajo","Bo5 fav 0-7 bajo","Bo5 fav 0-7 alto","Bo5 fav 7+ alto"];
function analyzeEnsembleBestofHeightGap(index=7){
  if(!Number.isInteger(index)||index<0||index>=8)
    throw new Error("celda fuera de la tabla");
  const label=EBHT_LABELS[index];
  return {index,label,
    rows:EBHT_SIGNED.filter((r)=>r.label===label),
    headline:EBHT_HEADLINE,bins:EBHT_BINS,
    signed:EBHT_SIGNED};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeEnsembleBestofHeightGap,
    EBHT_SIGNED,EBHT_BINS,EBHT_HEADLINE};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  const signed=(x)=>((x>=0?"+":"")+fmt(x*100)+" pp");
  function render(){
    const a=analyzeEnsembleBestofHeightGap(
      Number($("ebht-bin").value));
    const val=a.rows.find((r)=>r.period.startsWith("val"));
    const test=a.rows.find((r)=>r.period.startsWith("test"));
    $("val-ebht-bin").textContent=a.label;
    $("out-ebht-main").textContent=a.label+": brecha "
      +"validacion "+signed(val.gap)+" (n="
      +val.n.toLocaleString("es-MX")+"), test "
      +signed(test.gap)+" (n="
      +test.n.toLocaleString("es-MX")+", Brier "
      +fmt(test.brier,6)+")";
    $("out-ebht-headline").textContent="Bo5 en test: "
      +EBHT_HEADLINE.filter((r)=>r.format===5).map((r)=>
      r.label+" "+signed(r.gap)+" (n="+r.n+")").join(" \u00b7 ");
    $("out-ebht-bins").textContent="Bo3 en test: "
      +EBHT_HEADLINE.filter((r)=>r.format===3).map((r)=>
      r.label+" "+signed(r.gap)+" (n="+r.n+")").join(" \u00b7 ");
    $("out-ebht-ladder").textContent=EBHT_SIGNED.map((r)=>
      r.period.split(" ")[0]+" "+r.label+": "
      +signed(r.gap)).join(" \u00b7 ");
  }
  $("ebht-bin").addEventListener("input",render);
  render();
}
