"use strict";
/* Error del ensamble por mes de transicion de superficie
   (ola 48). DATOS REALES: muestra comun ATP, pesos
   congelados, proxy declarado de mes de inicio del
   torneo (abr/jun/jul transicion, resto estable).
   Identico a crossover/ensemble_surface_transition.py. */
const EST_SIGNED=[{"label": "abr a arcilla", "period": "validación 2018-2021", "n": 698, "brier": 0.225151, "fav_win_rate": 0.6203, "mean_p_fav": 0.6259, "gap": -0.0056}, {"label": "jun a césped", "period": "validación 2018-2021", "n": 551, "brier": 0.215766, "fav_win_rate": 0.6552, "mean_p_fav": 0.6259, "gap": 0.0293}, {"label": "jul mixto", "period": "validación 2018-2021", "n": 919, "brier": 0.225067, "fav_win_rate": 0.6279, "mean_p_fav": 0.6332, "gap": -0.0053}, {"label": "estable", "period": "validación 2018-2021", "n": 6277, "brier": 0.211005, "fav_win_rate": 0.6605, "mean_p_fav": 0.6431, "gap": 0.0174}, {"label": "abr a arcilla", "period": "test 2022-2026", "n": 1195, "brier": 0.217428, "fav_win_rate": 0.6418, "mean_p_fav": 0.6361, "gap": 0.0057}, {"label": "jun a césped", "period": "test 2022-2026", "n": 830, "brier": 0.213873, "fav_win_rate": 0.6639, "mean_p_fav": 0.6326, "gap": 0.0313}, {"label": "jul mixto", "period": "test 2022-2026", "n": 1074, "brier": 0.214834, "fav_win_rate": 0.6462, "mean_p_fav": 0.6315, "gap": 0.0147}, {"label": "estable", "period": "test 2022-2026", "n": 8188, "brier": 0.213195, "fav_win_rate": 0.6533, "mean_p_fav": 0.647, "gap": 0.0063}];
const EST_BINS=[{"label": "transición", "period": "validación 2018-2021", "n": 2168, "brier": 0.22273, "fav_win_rate": 0.6324, "mean_p_fav": 0.629, "gap": 0.0034}, {"label": "estable", "period": "validación 2018-2021", "n": 6277, "brier": 0.211005, "fav_win_rate": 0.6605, "mean_p_fav": 0.6431, "gap": 0.0174}, {"label": "transición", "period": "test 2022-2026", "n": 3099, "brier": 0.215577, "fav_win_rate": 0.6492, "mean_p_fav": 0.6336, "gap": 0.0156}, {"label": "estable", "period": "test 2022-2026", "n": 8188, "brier": 0.213195, "fav_win_rate": 0.6533, "mean_p_fav": 0.647, "gap": 0.0063}];
const EST_HEADLINE=[{"label": "transición", "period": "validación 2018-2021", "n": 2168, "brier": 0.22273, "fav_win_rate": 0.6324, "mean_p_fav": 0.629, "gap": 0.0034}, {"label": "estable", "period": "validación 2018-2021", "n": 6277, "brier": 0.211005, "fav_win_rate": 0.6605, "mean_p_fav": 0.6431, "gap": 0.0174}, {"label": "transición", "period": "test 2022-2026", "n": 3099, "brier": 0.215577, "fav_win_rate": 0.6492, "mean_p_fav": 0.6336, "gap": 0.0156}, {"label": "estable", "period": "test 2022-2026", "n": 8188, "brier": 0.213195, "fav_win_rate": 0.6533, "mean_p_fav": 0.647, "gap": 0.0063}];
const EST_LABELS=["abr a arcilla","jun a césped","jul mixto","estable"];
function analyzeEnsembleSurfaceTransition(index=0){
  if(!Number.isInteger(index)||index<0||index>=4)
    throw new Error("etiqueta fuera de la tabla");
  const label=EST_LABELS[index];
  return {index,label,
    rows:EST_SIGNED.filter((r)=>r.label===label),
    headline:EST_HEADLINE,bins:EST_BINS,
    signed:EST_SIGNED};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeEnsembleSurfaceTransition,
    EST_SIGNED,EST_BINS,EST_HEADLINE};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  const signed=(x)=>((x>=0?"+":"")+fmt(x*100)+" pp");
  function render(){
    const a=analyzeEnsembleSurfaceTransition(
      Number($("est-bin").value));
    const val=a.rows.find((r)=>r.period.startsWith("val"));
    const test=a.rows.find((r)=>r.period.startsWith("test"));
    const tr=EST_HEADLINE[2],es=EST_HEADLINE[3];
    $("val-est-bin").textContent=a.label;
    $("out-est-main").textContent=a.label+": brecha "
      +"validacion "+signed(val.gap)+" (n="
      +val.n.toLocaleString("es-MX")+"), test "
      +signed(test.gap)+" (n="
      +test.n.toLocaleString("es-MX")+", Brier "
      +fmt(test.brier,6)+")";
    $("out-est-headline").textContent="test: transicion "
      +signed(tr.gap)+" (n="
      +tr.n.toLocaleString("es-MX")+", Brier "
      +fmt(tr.brier,6)+"); estable "
      +signed(es.gap)+" (n="
      +es.n.toLocaleString("es-MX")+")";
    $("out-est-bins").textContent="por etiqueta en test: "
      +EST_SIGNED.filter(
      (r)=>r.period.startsWith("test")).map((r)=>r.label
      +" "+signed(r.gap)).join(" \u00b7 ");
    $("out-est-ladder").textContent=EST_BINS.map((r)=>
      r.period.split(" ")[0]+" "+r.label+": "
      +signed(r.gap)).join(" \u00b7 ");
  }
  $("est-bin").addEventListener("input",render);
  render();
}
