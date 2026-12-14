"use strict";
/* Error del ensamble por formato x transicion de
   superficie (ola 59). DATOS REALES: muestra comun ATP
   n=19.732, pesos congelados, best_of real, transicion =
   mes de inicio del torneo (tourney_date) declarado
   (abr/jun/jul/estable). Bo5 abr a arcilla: validacion
   n=9, test n=0. Identico a
   crossover/ensemble_bestof_surface_transition.py. */
const EBST_SIGNED=[{"label": "Bo3 abr a arcilla", "format": 3, "transition": "abr a arcilla", "period": "validación 2018-2021", "n": 689, "brier": 0.22565, "fav_win_rate": 0.6197, "mean_p_fav": 0.6252, "gap": -0.0055}, {"label": "Bo3 jun a césped", "format": 3, "transition": "jun a césped", "period": "validación 2018-2021", "n": 431, "brier": 0.222428, "fav_win_rate": 0.6357, "mean_p_fav": 0.6199, "gap": 0.0158}, {"label": "Bo3 jul mixto", "format": 3, "transition": "jul mixto", "period": "validación 2018-2021", "n": 684, "brier": 0.234299, "fav_win_rate": 0.6038, "mean_p_fav": 0.6214, "gap": -0.0176}, {"label": "Bo3 estable", "format": 3, "transition": "estable", "period": "validación 2018-2021", "n": 4907, "brier": 0.219471, "fav_win_rate": 0.6407, "mean_p_fav": 0.6352, "gap": 0.0055}, {"label": "Bo5 abr a arcilla", "format": 5, "transition": "abr a arcilla", "period": "validación 2018-2021", "n": 9, "brier": 0.186953, "fav_win_rate": 0.6667, "mean_p_fav": 0.6768, "gap": -0.0101}, {"label": "Bo5 jun a césped", "format": 5, "transition": "jun a césped", "period": "validación 2018-2021", "n": 120, "brier": 0.191838, "fav_win_rate": 0.725, "mean_p_fav": 0.6474, "gap": 0.0776}, {"label": "Bo5 jul mixto", "format": 5, "transition": "jul mixto", "period": "validación 2018-2021", "n": 235, "brier": 0.198195, "fav_win_rate": 0.6979, "mean_p_fav": 0.6675, "gap": 0.0304}, {"label": "Bo5 estable", "format": 5, "transition": "estable", "period": "validación 2018-2021", "n": 1370, "brier": 0.180684, "fav_win_rate": 0.7314, "mean_p_fav": 0.6716, "gap": 0.0598}, {"label": "Bo3 abr a arcilla", "format": 3, "transition": "abr a arcilla", "period": "test 2022-2026", "n": 1195, "brier": 0.217428, "fav_win_rate": 0.6418, "mean_p_fav": 0.6361, "gap": 0.0057}, {"label": "Bo3 jun a césped", "format": 3, "transition": "jun a césped", "period": "test 2022-2026", "n": 611, "brier": 0.222576, "fav_win_rate": 0.6367, "mean_p_fav": 0.6252, "gap": 0.0115}, {"label": "Bo3 jul mixto", "format": 3, "transition": "jul mixto", "period": "test 2022-2026", "n": 849, "brier": 0.222587, "fav_win_rate": 0.6278, "mean_p_fav": 0.6261, "gap": 0.0017}, {"label": "Bo3 estable", "format": 3, "transition": "estable", "period": "test 2022-2026", "n": 6590, "brier": 0.220471, "fav_win_rate": 0.637, "mean_p_fav": 0.6412, "gap": -0.0042}, {"label": "Bo5 jun a césped", "format": 5, "transition": "jun a césped", "period": "test 2022-2026", "n": 219, "brier": 0.189593, "fav_win_rate": 0.7397, "mean_p_fav": 0.6535, "gap": 0.0862}, {"label": "Bo5 jul mixto", "format": 5, "transition": "jul mixto", "period": "test 2022-2026", "n": 225, "brier": 0.185577, "fav_win_rate": 0.7156, "mean_p_fav": 0.6522, "gap": 0.0634}, {"label": "Bo5 estable", "format": 5, "transition": "estable", "period": "test 2022-2026", "n": 1598, "brier": 0.183189, "fav_win_rate": 0.7203, "mean_p_fav": 0.6709, "gap": 0.0494}];
const EBST_BINS=[{"label": "Bo5 abr a arcilla", "format": 5, "transition": "abr a arcilla", "period": "validación 2018-2021", "n": 9, "brier": 0.186953, "fav_win_rate": 0.6667, "mean_p_fav": 0.6768, "gap": -0.0101}, {"label": "Bo5 jun a césped", "format": 5, "transition": "jun a césped", "period": "validación 2018-2021", "n": 120, "brier": 0.191838, "fav_win_rate": 0.725, "mean_p_fav": 0.6474, "gap": 0.0776}, {"label": "Bo5 jul mixto", "format": 5, "transition": "jul mixto", "period": "validación 2018-2021", "n": 235, "brier": 0.198195, "fav_win_rate": 0.6979, "mean_p_fav": 0.6675, "gap": 0.0304}, {"label": "Bo5 estable", "format": 5, "transition": "estable", "period": "validación 2018-2021", "n": 1370, "brier": 0.180684, "fav_win_rate": 0.7314, "mean_p_fav": 0.6716, "gap": 0.0598}, {"label": "Bo5 jun a césped", "format": 5, "transition": "jun a césped", "period": "test 2022-2026", "n": 219, "brier": 0.189593, "fav_win_rate": 0.7397, "mean_p_fav": 0.6535, "gap": 0.0862}, {"label": "Bo5 jul mixto", "format": 5, "transition": "jul mixto", "period": "test 2022-2026", "n": 225, "brier": 0.185577, "fav_win_rate": 0.7156, "mean_p_fav": 0.6522, "gap": 0.0634}, {"label": "Bo5 estable", "format": 5, "transition": "estable", "period": "test 2022-2026", "n": 1598, "brier": 0.183189, "fav_win_rate": 0.7203, "mean_p_fav": 0.6709, "gap": 0.0494}];
const EBST_HEADLINE=[{"label": "Bo3 abr a arcilla", "format": 3, "transition": "abr a arcilla", "period": "test 2022-2026", "n": 1195, "brier": 0.217428, "fav_win_rate": 0.6418, "mean_p_fav": 0.6361, "gap": 0.0057}, {"label": "Bo3 jun a césped", "format": 3, "transition": "jun a césped", "period": "test 2022-2026", "n": 611, "brier": 0.222576, "fav_win_rate": 0.6367, "mean_p_fav": 0.6252, "gap": 0.0115}, {"label": "Bo3 jul mixto", "format": 3, "transition": "jul mixto", "period": "test 2022-2026", "n": 849, "brier": 0.222587, "fav_win_rate": 0.6278, "mean_p_fav": 0.6261, "gap": 0.0017}, {"label": "Bo3 estable", "format": 3, "transition": "estable", "period": "test 2022-2026", "n": 6590, "brier": 0.220471, "fav_win_rate": 0.637, "mean_p_fav": 0.6412, "gap": -0.0042}, {"label": "Bo5 jun a césped", "format": 5, "transition": "jun a césped", "period": "test 2022-2026", "n": 219, "brier": 0.189593, "fav_win_rate": 0.7397, "mean_p_fav": 0.6535, "gap": 0.0862}, {"label": "Bo5 jul mixto", "format": 5, "transition": "jul mixto", "period": "test 2022-2026", "n": 225, "brier": 0.185577, "fav_win_rate": 0.7156, "mean_p_fav": 0.6522, "gap": 0.0634}, {"label": "Bo5 estable", "format": 5, "transition": "estable", "period": "test 2022-2026", "n": 1598, "brier": 0.183189, "fav_win_rate": 0.7203, "mean_p_fav": 0.6709, "gap": 0.0494}];
const EBST_LABELS=["Bo3 abr a arcilla", "Bo3 jun a césped", "Bo3 jul mixto", "Bo3 estable", "Bo5 abr a arcilla", "Bo5 jun a césped", "Bo5 jul mixto", "Bo5 estable"];
function analyzeEnsembleBestofSurfaceTransition(index=0){
  if(!Number.isInteger(index)||index<0||index>=8)
    throw new Error("celda fuera de la tabla");
  const label=EBST_LABELS[index];
  return {index,label,
    rows:EBST_SIGNED.filter((r)=>r.label===label),
    headline:EBST_HEADLINE,bins:EBST_BINS,
    signed:EBST_SIGNED};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeEnsembleBestofSurfaceTransition,
    EBST_SIGNED,EBST_BINS,EBST_HEADLINE};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,dec=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:dec,maximumFractionDigits:dec});
  const signed=(x)=>((x>=0?"+":"")+fmt(x*100)+" pp");
  function render(){
    const a=analyzeEnsembleBestofSurfaceTransition(
      Number($("ebst-bin").value));
    const val=a.rows.find((r)=>r.period.startsWith("val"));
    const test=a.rows.find((r)=>r.period.startsWith("test"));
    $("val-ebst-bin").textContent=a.label;
    $("out-ebst-main").textContent=a.label+": brecha "
      +(val?"validacion "+signed(val.gap)+" (n="
        +val.n.toLocaleString("es-MX")+")"
        :"validacion sin partidos (n=0, celda vacia)")
      +(test?", test "+signed(test.gap)+" (n="
        +test.n.toLocaleString("es-MX")+", Brier "
        +fmt(test.brier,6)+")"
        :", test sin partidos (n=0, celda vacia)");
    $("out-ebst-headline").textContent="Bo5 en test: "
      +EBST_HEADLINE.filter((r)=>r.format===5).map((r)=>
      r.label+" "+signed(r.gap)+" (n="+r.n+")").join(" \u00b7 ")
      +" \u00b7 Bo5 abr a arcilla sin test (n=0)";
    $("out-ebst-bins").textContent="Bo3 en test: "
      +EBST_HEADLINE.filter((r)=>r.format===3).map((r)=>
      r.label+" "+signed(r.gap)+" (n="+r.n+")").join(" \u00b7 ");
    $("out-ebst-ladder").textContent=EBST_SIGNED.map((r)=>
      r.period.split(" ")[0]+" "+r.label+": "
      +signed(r.gap)).join(" \u00b7 ");
  }
  $("ebst-bin").addEventListener("input",render);
  render();
}
