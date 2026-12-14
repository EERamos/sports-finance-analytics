"use strict";
/* Error del ensamble por formato x cruce de manos (ola 52).
   DATOS REALES: muestra comun ATP, pesos congelados,
   best_of y manos favorito-rival reales, sin proxy.
   Identico a crossover/ensemble_bestof_handedness.py. */
const EBH_SIGNED=[{"label": "Bo3 L-R", "format": 3, "matchup": "L-R", "period": "validación 2018-2021", "n": 711, "brier": 0.223385, "fav_win_rate": 0.6132, "mean_p_fav": 0.6206, "gap": -0.0074}, {"label": "Bo3 R-L", "format": 3, "matchup": "R-L", "period": "validación 2018-2021", "n": 883, "brier": 0.221076, "fav_win_rate": 0.6365, "mean_p_fav": 0.6333, "gap": 0.0032}, {"label": "Bo3 L-L", "format": 3, "matchup": "L-L", "period": "validación 2018-2021", "n": 149, "brier": 0.230306, "fav_win_rate": 0.5772, "mean_p_fav": 0.6157, "gap": -0.0385}, {"label": "Bo3 R-R", "format": 3, "matchup": "R-R", "period": "validación 2018-2021", "n": 4968, "brier": 0.221455, "fav_win_rate": 0.6389, "mean_p_fav": 0.6336, "gap": 0.0053}, {"label": "Bo5 L-R", "format": 5, "matchup": "L-R", "period": "validación 2018-2021", "n": 191, "brier": 0.167746, "fav_win_rate": 0.7277, "mean_p_fav": 0.6734, "gap": 0.0543}, {"label": "Bo5 R-L", "format": 5, "matchup": "R-L", "period": "validación 2018-2021", "n": 228, "brier": 0.182698, "fav_win_rate": 0.7588, "mean_p_fav": 0.6724, "gap": 0.0864}, {"label": "Bo5 L-L", "format": 5, "matchup": "L-L", "period": "validación 2018-2021", "n": 25, "brier": 0.200041, "fav_win_rate": 0.68, "mean_p_fav": 0.7045, "gap": -0.0245}, {"label": "Bo5 R-R", "format": 5, "matchup": "R-R", "period": "validación 2018-2021", "n": 1290, "brier": 0.18614, "fav_win_rate": 0.7209, "mean_p_fav": 0.6676, "gap": 0.0533}, {"label": "Bo3 L-R", "format": 3, "matchup": "L-R", "period": "test 2022-2026", "n": 984, "brier": 0.230527, "fav_win_rate": 0.6148, "mean_p_fav": 0.6174, "gap": -0.0026}, {"label": "Bo3 R-L", "format": 3, "matchup": "R-L", "period": "test 2022-2026", "n": 1114, "brier": 0.221843, "fav_win_rate": 0.6454, "mean_p_fav": 0.6418, "gap": 0.0036}, {"label": "Bo3 L-L", "format": 3, "matchup": "L-L", "period": "test 2022-2026", "n": 139, "brier": 0.232482, "fav_win_rate": 0.5755, "mean_p_fav": 0.6248, "gap": -0.0493}, {"label": "Bo3 R-R", "format": 3, "matchup": "R-R", "period": "test 2022-2026", "n": 6984, "brier": 0.218619, "fav_win_rate": 0.6396, "mean_p_fav": 0.6408, "gap": -0.0012}, {"label": "Bo5 L-R", "format": 5, "matchup": "L-R", "period": "test 2022-2026", "n": 212, "brier": 0.197246, "fav_win_rate": 0.6792, "mean_p_fav": 0.6419, "gap": 0.0373}, {"label": "Bo5 R-L", "format": 5, "matchup": "R-L", "period": "test 2022-2026", "n": 265, "brier": 0.191735, "fav_win_rate": 0.7057, "mean_p_fav": 0.6678, "gap": 0.0379}, {"label": "Bo5 L-L", "format": 5, "matchup": "L-L", "period": "test 2022-2026", "n": 32, "brier": 0.187663, "fav_win_rate": 0.6562, "mean_p_fav": 0.6427, "gap": 0.0135}, {"label": "Bo5 R-R", "format": 5, "matchup": "R-R", "period": "test 2022-2026", "n": 1525, "brier": 0.181217, "fav_win_rate": 0.7305, "mean_p_fav": 0.6709, "gap": 0.0596}];
const EBH_BINS=[{"label": "Bo5 L-R", "format": 5, "matchup": "L-R", "period": "validación 2018-2021", "n": 191, "brier": 0.167746, "fav_win_rate": 0.7277, "mean_p_fav": 0.6734, "gap": 0.0543}, {"label": "Bo5 R-L", "format": 5, "matchup": "R-L", "period": "validación 2018-2021", "n": 228, "brier": 0.182698, "fav_win_rate": 0.7588, "mean_p_fav": 0.6724, "gap": 0.0864}, {"label": "Bo5 L-L", "format": 5, "matchup": "L-L", "period": "validación 2018-2021", "n": 25, "brier": 0.200041, "fav_win_rate": 0.68, "mean_p_fav": 0.7045, "gap": -0.0245}, {"label": "Bo5 R-R", "format": 5, "matchup": "R-R", "period": "validación 2018-2021", "n": 1290, "brier": 0.18614, "fav_win_rate": 0.7209, "mean_p_fav": 0.6676, "gap": 0.0533}, {"label": "Bo5 L-R", "format": 5, "matchup": "L-R", "period": "test 2022-2026", "n": 212, "brier": 0.197246, "fav_win_rate": 0.6792, "mean_p_fav": 0.6419, "gap": 0.0373}, {"label": "Bo5 R-L", "format": 5, "matchup": "R-L", "period": "test 2022-2026", "n": 265, "brier": 0.191735, "fav_win_rate": 0.7057, "mean_p_fav": 0.6678, "gap": 0.0379}, {"label": "Bo5 L-L", "format": 5, "matchup": "L-L", "period": "test 2022-2026", "n": 32, "brier": 0.187663, "fav_win_rate": 0.6562, "mean_p_fav": 0.6427, "gap": 0.0135}, {"label": "Bo5 R-R", "format": 5, "matchup": "R-R", "period": "test 2022-2026", "n": 1525, "brier": 0.181217, "fav_win_rate": 0.7305, "mean_p_fav": 0.6709, "gap": 0.0596}];
const EBH_HEADLINE=[{"label": "Bo3 L-R", "format": 3, "matchup": "L-R", "period": "test 2022-2026", "n": 984, "brier": 0.230527, "fav_win_rate": 0.6148, "mean_p_fav": 0.6174, "gap": -0.0026}, {"label": "Bo3 R-L", "format": 3, "matchup": "R-L", "period": "test 2022-2026", "n": 1114, "brier": 0.221843, "fav_win_rate": 0.6454, "mean_p_fav": 0.6418, "gap": 0.0036}, {"label": "Bo3 L-L", "format": 3, "matchup": "L-L", "period": "test 2022-2026", "n": 139, "brier": 0.232482, "fav_win_rate": 0.5755, "mean_p_fav": 0.6248, "gap": -0.0493}, {"label": "Bo3 R-R", "format": 3, "matchup": "R-R", "period": "test 2022-2026", "n": 6984, "brier": 0.218619, "fav_win_rate": 0.6396, "mean_p_fav": 0.6408, "gap": -0.0012}, {"label": "Bo5 L-R", "format": 5, "matchup": "L-R", "period": "test 2022-2026", "n": 212, "brier": 0.197246, "fav_win_rate": 0.6792, "mean_p_fav": 0.6419, "gap": 0.0373}, {"label": "Bo5 R-L", "format": 5, "matchup": "R-L", "period": "test 2022-2026", "n": 265, "brier": 0.191735, "fav_win_rate": 0.7057, "mean_p_fav": 0.6678, "gap": 0.0379}, {"label": "Bo5 L-L", "format": 5, "matchup": "L-L", "period": "test 2022-2026", "n": 32, "brier": 0.187663, "fav_win_rate": 0.6562, "mean_p_fav": 0.6427, "gap": 0.0135}, {"label": "Bo5 R-R", "format": 5, "matchup": "R-R", "period": "test 2022-2026", "n": 1525, "brier": 0.181217, "fav_win_rate": 0.7305, "mean_p_fav": 0.6709, "gap": 0.0596}];
const EBH_LABELS=["Bo3 L-R", "Bo3 R-L", "Bo3 L-L", "Bo3 R-R", "Bo5 L-R", "Bo5 R-L", "Bo5 L-L", "Bo5 R-R"];
function analyzeEnsembleBestofHandedness(index=2){
  if(!Number.isInteger(index)||index<0||index>=8)
    throw new Error("celda fuera de la tabla");
  const label=EBH_LABELS[index];
  return {index,label,
    rows:EBH_SIGNED.filter((r)=>r.label===label),
    headline:EBH_HEADLINE,bins:EBH_BINS,
    signed:EBH_SIGNED};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeEnsembleBestofHandedness,
    EBH_SIGNED,EBH_BINS,EBH_HEADLINE};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  const signed=(x)=>((x>=0?"+":"")+fmt(x*100)+" pp");
  function render(){
    const a=analyzeEnsembleBestofHandedness(
      Number($("ebh-bin").value));
    const val=a.rows.find((r)=>r.period.startsWith("val"));
    const test=a.rows.find((r)=>r.period.startsWith("test"));
    $("val-ebh-bin").textContent=a.label;
    $("out-ebh-main").textContent=a.label+": brecha "
      +"validacion "+signed(val.gap)+" (n="
      +val.n.toLocaleString("es-MX")+"), test "
      +signed(test.gap)+" (n="
      +test.n.toLocaleString("es-MX")+", Brier "
      +fmt(test.brier,6)+")";
    $("out-ebh-headline").textContent="Bo5 en test: "
      +EBH_HEADLINE.filter((r)=>r.format===5).map((r)=>
      r.label+" "+signed(r.gap)+" (n="+r.n+")").join(" \u00b7 ");
    $("out-ebh-bins").textContent="Bo3 en test: "
      +EBH_HEADLINE.filter((r)=>r.format===3).map((r)=>
      r.label+" "+signed(r.gap)+" (n="+r.n+")").join(" \u00b7 ");
    $("out-ebh-ladder").textContent=EBH_SIGNED.map((r)=>
      r.period.split(" ")[0]+" "+r.label+": "
      +signed(r.gap)).join(" \u00b7 ");
  }
  $("ebh-bin").addEventListener("input",render);
  render();
}
