"use strict";
/* Error del ensamble por superficie x indoor proxy (ola 67).
   DATOS REALES: muestra comun ATP n=19.732, pesos congelados,
   superficie real; indoor proxy por nombre de torneo
   (INDOOR_NAMES ola 46), resto proxy outdoor/no clasificado.
   Celdas vacias: hierba indoor proxy (sin partidos) y
   arcilla indoor proxy en test (solo n=15 en validacion).
   Identico a crossover/ensemble_surface_indoor_proxy.py. */
const ESIP_SIGNED=[{"label": "dura indoor proxy (nombre)", "surface": "Hard", "category": "indoor proxy (nombre)", "period": "validación 2018-2021", "n": 1485, "brier": 0.214394, "fav_win_rate": 0.6626, "mean_p_fav": 0.6349, "gap": 0.0277}, {"label": "dura resto (proxy outdoor/no clasificado)", "surface": "Hard", "category": "resto (proxy outdoor/no clasificado)", "period": "validación 2018-2021", "n": 3667, "brier": 0.21158, "fav_win_rate": 0.6553, "mean_p_fav": 0.6481, "gap": 0.0072}, {"label": "arcilla indoor proxy (nombre)", "surface": "Clay", "category": "indoor proxy (nombre)", "period": "validación 2018-2021", "n": 15, "brier": 0.245837, "fav_win_rate": 0.5333, "mean_p_fav": 0.6312, "gap": -0.0979}, {"label": "arcilla resto (proxy outdoor/no clasificado)", "surface": "Clay", "category": "resto (proxy outdoor/no clasificado)", "period": "validación 2018-2021", "n": 2422, "brier": 0.218056, "fav_win_rate": 0.6412, "mean_p_fav": 0.6311, "gap": 0.0101}, {"label": "hierba resto (proxy outdoor/no clasificado)", "surface": "Grass", "category": "resto (proxy outdoor/no clasificado)", "period": "validación 2018-2021", "n": 856, "brier": 0.211801, "fav_win_rate": 0.6647, "mean_p_fav": 0.6347, "gap": 0.03}, {"label": "dura indoor proxy (nombre)", "surface": "Hard", "category": "indoor proxy (nombre)", "period": "test 2022-2026", "n": 1531, "brier": 0.212948, "fav_win_rate": 0.6617, "mean_p_fav": 0.6449, "gap": 0.0168}, {"label": "dura resto (proxy outdoor/no clasificado)", "surface": "Hard", "category": "resto (proxy outdoor/no clasificado)", "period": "test 2022-2026", "n": 5113, "brier": 0.212778, "fav_win_rate": 0.6538, "mean_p_fav": 0.6492, "gap": 0.0046}, {"label": "arcilla resto (proxy outdoor/no clasificado)", "surface": "Clay", "category": "resto (proxy outdoor/no clasificado)", "period": "test 2022-2026", "n": 3530, "brier": 0.217372, "fav_win_rate": 0.6385, "mean_p_fav": 0.6371, "gap": 0.0014}, {"label": "hierba resto (proxy outdoor/no clasificado)", "surface": "Grass", "category": "resto (proxy outdoor/no clasificado)", "period": "test 2022-2026", "n": 1113, "brier": 0.208834, "fav_win_rate": 0.6748, "mean_p_fav": 0.6345, "gap": 0.0403}];
const ESIP_BINS=[{"label": "dura indoor proxy (nombre)", "surface": "Hard", "category": "indoor proxy (nombre)", "period": "validación 2018-2021", "n": 1485, "brier": 0.214394, "fav_win_rate": 0.6626, "mean_p_fav": 0.6349, "gap": 0.0277}, {"label": "arcilla indoor proxy (nombre)", "surface": "Clay", "category": "indoor proxy (nombre)", "period": "validación 2018-2021", "n": 15, "brier": 0.245837, "fav_win_rate": 0.5333, "mean_p_fav": 0.6312, "gap": -0.0979}, {"label": "dura indoor proxy (nombre)", "surface": "Hard", "category": "indoor proxy (nombre)", "period": "test 2022-2026", "n": 1531, "brier": 0.212948, "fav_win_rate": 0.6617, "mean_p_fav": 0.6449, "gap": 0.0168}];
const ESIP_HEADLINE=[{"label": "dura indoor proxy (nombre)", "surface": "Hard", "category": "indoor proxy (nombre)", "period": "test 2022-2026", "n": 1531, "brier": 0.212948, "fav_win_rate": 0.6617, "mean_p_fav": 0.6449, "gap": 0.0168}, {"label": "dura resto (proxy outdoor/no clasificado)", "surface": "Hard", "category": "resto (proxy outdoor/no clasificado)", "period": "test 2022-2026", "n": 5113, "brier": 0.212778, "fav_win_rate": 0.6538, "mean_p_fav": 0.6492, "gap": 0.0046}, {"label": "arcilla resto (proxy outdoor/no clasificado)", "surface": "Clay", "category": "resto (proxy outdoor/no clasificado)", "period": "test 2022-2026", "n": 3530, "brier": 0.217372, "fav_win_rate": 0.6385, "mean_p_fav": 0.6371, "gap": 0.0014}, {"label": "hierba resto (proxy outdoor/no clasificado)", "surface": "Grass", "category": "resto (proxy outdoor/no clasificado)", "period": "test 2022-2026", "n": 1113, "brier": 0.208834, "fav_win_rate": 0.6748, "mean_p_fav": 0.6345, "gap": 0.0403}];
const ESIP_LABELS=["dura indoor proxy (nombre)", "dura resto (proxy outdoor/no clasificado)", "arcilla indoor proxy (nombre)", "arcilla resto (proxy outdoor/no clasificado)", "hierba indoor proxy (nombre)", "hierba resto (proxy outdoor/no clasificado)"];
function analyzeEnsembleSurfaceIndoorProxy(index=0){
  if(!Number.isInteger(index)||index<0||index>=6)
    throw new Error("celda fuera de la tabla");
  const label=ESIP_LABELS[index];
  return {index,label,
    rows:ESIP_SIGNED.filter((r)=>r.label===label),
    headline:ESIP_HEADLINE,bins:ESIP_BINS,
    signed:ESIP_SIGNED};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeEnsembleSurfaceIndoorProxy,
    ESIP_SIGNED,ESIP_BINS,ESIP_HEADLINE};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,dec=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:dec,maximumFractionDigits:dec});
  const signed=(x)=>((x>=0?"+":"")+fmt(x*100)+" pp");
  function render(){
    const a=analyzeEnsembleSurfaceIndoorProxy(
      Number($("esip-bin").value));
    const val=a.rows.find((r)=>r.period.startsWith("val"));
    const test=a.rows.find((r)=>r.period.startsWith("test"));
    $("val-esip-bin").textContent=a.label;
    $("out-esip-main").textContent=a.label+": brecha "
      +(val?"validacion "+signed(val.gap)+" (n="
        +val.n.toLocaleString("es-MX")+")"
        :"validacion sin partidos (n=0, celda vacia)")
      +(test?", test "+signed(test.gap)+" (n="
        +test.n.toLocaleString("es-MX")+", Brier "
        +fmt(test.brier,6)+")"
        :", test sin partidos (n=0, celda vacia)");
    $("out-esip-headline").textContent="indoor proxy (nombre): "
      +ESIP_BINS.map((r)=>
      r.period.split(" ")[0]+" "+r.label.split(" ")[0]+" "
      +signed(r.gap)+" (n="+r.n+")").join(" \u00b7 ");
    $("out-esip-bins").textContent="test por celda: "
      +ESIP_HEADLINE.map((r)=>r.label+" "
      +signed(r.gap)+" (n="+r.n+")").join(" \u00b7 ");
    $("out-esip-ladder").textContent=ESIP_SIGNED.map((r)=>
      r.period.split(" ")[0]+" "+r.label+": "
      +signed(r.gap)).join(" \u00b7 ");
  }
  $("esip-bin").addEventListener("input",render);
  render();
}
