"use strict";
/* Error del ensamble por superficie x transicion (ola 69).
   DATOS REALES: muestra comun ATP n=19.732, pesos congelados,
   superficie real; transicion = proxy declarado de mes de
   inicio del torneo en abril/junio/julio (ola 48), resto
   estable. Hierba estable degenerada (n=3 validacion, vacia
   en test), declarada.
   Identico a crossover/ensemble_surface_x_transition.py. */
const ESXT_SIGNED=[{"brier": 0.216559, "fav_win_rate": 0.6701, "gap": 0.0285, "label": "dura transición", "mean_p_fav": 0.6416, "n": 291, "period": "validación 2018-2021", "surface": "Hard", "transition": true}, {"brier": 0.212142, "fav_win_rate": 0.6567, "gap": 0.0123, "label": "dura estable", "mean_p_fav": 0.6444, "n": 4861, "period": "validación 2018-2021", "surface": "Hard", "transition": false}, {"brier": 0.233283, "fav_win_rate": 0.5957, "gap": -0.025, "label": "arcilla transición", "mean_p_fav": 0.6207, "n": 1024, "period": "validación 2018-2021", "surface": "Clay", "transition": true}, {"brier": 0.207315, "fav_win_rate": 0.673, "gap": 0.0344, "label": "arcilla estable", "mean_p_fav": 0.6386, "n": 1413, "period": "validación 2018-2021", "surface": "Clay", "transition": false}, {"brier": 0.212167, "fav_win_rate": 0.6635, "gap": 0.0289, "label": "hierba transición", "mean_p_fav": 0.6346, "n": 853, "period": "validación 2018-2021", "surface": "Grass", "transition": true}, {"brier": 0.107699, "fav_win_rate": 1.0, "gap": 0.3234, "label": "hierba estable", "mean_p_fav": 0.6766, "n": 3, "period": "validación 2018-2021", "surface": "Grass", "transition": false}, {"brier": 0.22314, "fav_win_rate": 0.6266, "gap": 0.0029, "label": "dura transición", "mean_p_fav": 0.6237, "n": 308, "period": "test 2022-2026", "surface": "Hard", "transition": true}, {"brier": 0.212315, "fav_win_rate": 0.657, "gap": 0.0077, "label": "dura estable", "mean_p_fav": 0.6493, "n": 6336, "period": "test 2022-2026", "surface": "Hard", "transition": false}, {"brier": 0.218661, "fav_win_rate": 0.6365, "gap": 0.0017, "label": "arcilla transición", "mean_p_fav": 0.6348, "n": 1678, "period": "test 2022-2026", "surface": "Clay", "transition": true}, {"brier": 0.216204, "fav_win_rate": 0.6404, "gap": 0.0013, "label": "arcilla estable", "mean_p_fav": 0.6391, "n": 1852, "period": "test 2022-2026", "surface": "Clay", "transition": false}, {"brier": 0.208834, "fav_win_rate": 0.6748, "gap": 0.0403, "label": "hierba transición", "mean_p_fav": 0.6345, "n": 1113, "period": "test 2022-2026", "surface": "Grass", "transition": true}];
const ESXT_BINS=[{"brier": 0.216559, "fav_win_rate": 0.6701, "gap": 0.0285, "label": "dura transición", "mean_p_fav": 0.6416, "n": 291, "period": "validación 2018-2021", "surface": "Hard", "transition": true}, {"brier": 0.212142, "fav_win_rate": 0.6567, "gap": 0.0123, "label": "dura estable", "mean_p_fav": 0.6444, "n": 4861, "period": "validación 2018-2021", "surface": "Hard", "transition": false}, {"brier": 0.233283, "fav_win_rate": 0.5957, "gap": -0.025, "label": "arcilla transición", "mean_p_fav": 0.6207, "n": 1024, "period": "validación 2018-2021", "surface": "Clay", "transition": true}, {"brier": 0.207315, "fav_win_rate": 0.673, "gap": 0.0344, "label": "arcilla estable", "mean_p_fav": 0.6386, "n": 1413, "period": "validación 2018-2021", "surface": "Clay", "transition": false}, {"brier": 0.212167, "fav_win_rate": 0.6635, "gap": 0.0289, "label": "hierba transición", "mean_p_fav": 0.6346, "n": 853, "period": "validación 2018-2021", "surface": "Grass", "transition": true}, {"brier": 0.22314, "fav_win_rate": 0.6266, "gap": 0.0029, "label": "dura transición", "mean_p_fav": 0.6237, "n": 308, "period": "test 2022-2026", "surface": "Hard", "transition": true}, {"brier": 0.212315, "fav_win_rate": 0.657, "gap": 0.0077, "label": "dura estable", "mean_p_fav": 0.6493, "n": 6336, "period": "test 2022-2026", "surface": "Hard", "transition": false}, {"brier": 0.218661, "fav_win_rate": 0.6365, "gap": 0.0017, "label": "arcilla transición", "mean_p_fav": 0.6348, "n": 1678, "period": "test 2022-2026", "surface": "Clay", "transition": true}, {"brier": 0.216204, "fav_win_rate": 0.6404, "gap": 0.0013, "label": "arcilla estable", "mean_p_fav": 0.6391, "n": 1852, "period": "test 2022-2026", "surface": "Clay", "transition": false}, {"brier": 0.208834, "fav_win_rate": 0.6748, "gap": 0.0403, "label": "hierba transición", "mean_p_fav": 0.6345, "n": 1113, "period": "test 2022-2026", "surface": "Grass", "transition": true}];
const ESXT_HEADLINE=[{"brier": 0.22314, "fav_win_rate": 0.6266, "gap": 0.0029, "label": "dura transición", "mean_p_fav": 0.6237, "n": 308, "period": "test 2022-2026", "surface": "Hard", "transition": true}, {"brier": 0.212315, "fav_win_rate": 0.657, "gap": 0.0077, "label": "dura estable", "mean_p_fav": 0.6493, "n": 6336, "period": "test 2022-2026", "surface": "Hard", "transition": false}, {"brier": 0.218661, "fav_win_rate": 0.6365, "gap": 0.0017, "label": "arcilla transición", "mean_p_fav": 0.6348, "n": 1678, "period": "test 2022-2026", "surface": "Clay", "transition": true}, {"brier": 0.216204, "fav_win_rate": 0.6404, "gap": 0.0013, "label": "arcilla estable", "mean_p_fav": 0.6391, "n": 1852, "period": "test 2022-2026", "surface": "Clay", "transition": false}, {"brier": 0.208834, "fav_win_rate": 0.6748, "gap": 0.0403, "label": "hierba transición", "mean_p_fav": 0.6345, "n": 1113, "period": "test 2022-2026", "surface": "Grass", "transition": true}];
const ESXT_LABELS=["dura transición", "dura estable", "arcilla transición", "arcilla estable", "hierba transición", "hierba estable"];
function analyzeEnsembleSurfaceXTransition(index=4){
  if(!Number.isInteger(index)||index<0||index>=6)
    throw new Error("celda fuera de la tabla");
  const label=ESXT_LABELS[index];
  return {index,label,
    rows:ESXT_SIGNED.filter((r)=>r.label===label),
    headline:ESXT_HEADLINE,bins:ESXT_BINS,
    signed:ESXT_SIGNED};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeEnsembleSurfaceXTransition,
    EST_SIGNED:ESXT_SIGNED,EST_BINS:ESXT_BINS,EST_HEADLINE:ESXT_HEADLINE};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,dec=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:dec,maximumFractionDigits:dec});
  const signed=(x)=>((x>=0?"+":"")+fmt(x*100)+" pp");
  function render(){
    const a=analyzeEnsembleSurfaceXTransition(
      Number($("esxt-bin").value));
    const val=a.rows.find((r)=>r.period.startsWith("val"));
    const test=a.rows.find((r)=>r.period.startsWith("test"));
    $("val-esxt-bin").textContent=a.label;
    $("out-esxt-main").textContent=a.label+": brecha "
      +(val?"validacion "+signed(val.gap)+" (n="
        +val.n.toLocaleString("es-MX")+")"
        :"validacion sin partidos (n=0, celda vacia)")
      +(test?", test "+signed(test.gap)+" (n="
        +test.n.toLocaleString("es-MX")+", Brier "
        +fmt(test.brier,6)+")"
        :", test sin partidos (n=0, celda vacia, degenerada)");
    $("out-esxt-headline").textContent="hierba transicion replica: "
      +ESXT_SIGNED.filter((r)=>r.label==="hierba transición").map((r)=>
      r.period.split(" ")[0]+" "+signed(r.gap)
      +" (n="+r.n+")").join(" \u00b7 ")
      +"; hierba estable degenerada (n=3 validacion, vacia en test)";
    $("out-esxt-bins").textContent="test celdas n>=250: "
      +ESXT_HEADLINE.map((r)=>r.label+" "
      +signed(r.gap)+" (n="+r.n+")").join(" \u00b7 ");
    $("out-esxt-ladder").textContent=ESXT_BINS.map((r)=>
      r.period.split(" ")[0]+" "+r.label+": "
      +signed(r.gap)).join(" \u00b7 ");
  }
  $("esxt-bin").addEventListener("input",render);
  render();
}
