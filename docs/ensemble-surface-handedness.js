"use strict";
/* Error del ensamble por superficie x manos (ola 61).
   DATOS REALES: muestra comun ATP n=19.732, pesos
   congelados, superficie y cruce de manos favorito-rival
   reales (dura/arcilla/hierba x L-R/R-L/L-L/R-R), sin
   proxy. Identico a
   crossover/ensemble_surface_handedness.py. */
const ESH_SIGNED=[{"label": "dura L-R", "surface": "Hard", "matchup": "L-R", "period": "validación 2018-2021", "n": 494, "brier": 0.212195, "fav_win_rate": 0.6235, "mean_p_fav": 0.6306, "gap": -0.0071}, {"label": "dura R-L", "surface": "Hard", "matchup": "R-L", "period": "validación 2018-2021", "n": 635, "brier": 0.205041, "fav_win_rate": 0.6819, "mean_p_fav": 0.6503, "gap": 0.0316}, {"label": "dura L-L", "surface": "Hard", "matchup": "L-L", "period": "validación 2018-2021", "n": 65, "brier": 0.237518, "fav_win_rate": 0.5385, "mean_p_fav": 0.6444, "gap": -0.1059}, {"label": "dura R-R", "surface": "Hard", "matchup": "R-R", "period": "validación 2018-2021", "n": 3958, "brier": 0.213182, "fav_win_rate": 0.6597, "mean_p_fav": 0.645, "gap": 0.0147}, {"label": "arcilla L-R", "surface": "Clay", "matchup": "L-R", "period": "validación 2018-2021", "n": 330, "brier": 0.208725, "fav_win_rate": 0.6576, "mean_p_fav": 0.6383, "gap": 0.0193}, {"label": "arcilla R-L", "surface": "Clay", "matchup": "R-L", "period": "validación 2018-2021", "n": 326, "brier": 0.224947, "fav_win_rate": 0.6319, "mean_p_fav": 0.6231, "gap": 0.0088}, {"label": "arcilla L-L", "surface": "Clay", "matchup": "L-L", "period": "validación 2018-2021", "n": 94, "brier": 0.218434, "fav_win_rate": 0.6277, "mean_p_fav": 0.6216, "gap": 0.0061}, {"label": "arcilla R-R", "surface": "Clay", "matchup": "R-R", "period": "validación 2018-2021", "n": 1687, "brier": 0.218775, "fav_win_rate": 0.6396, "mean_p_fav": 0.6318, "gap": 0.0078}, {"label": "hierba L-R", "surface": "Grass", "matchup": "L-R", "period": "validación 2018-2021", "n": 78, "brier": 0.220031, "fav_win_rate": 0.641, "mean_p_fav": 0.6123, "gap": 0.0287}, {"label": "hierba R-L", "surface": "Grass", "matchup": "R-L", "period": "validación 2018-2021", "n": 150, "brier": 0.222212, "fav_win_rate": 0.64, "mean_p_fav": 0.643, "gap": -0.003}, {"label": "hierba L-L", "surface": "Grass", "matchup": "L-L", "period": "validación 2018-2021", "n": 15, "brier": 0.223009, "fav_win_rate": 0.6, "mean_p_fav": 0.6023, "gap": -0.0023}, {"label": "hierba R-R", "surface": "Grass", "matchup": "R-R", "period": "validación 2018-2021", "n": 613, "brier": 0.207932, "fav_win_rate": 0.6754, "mean_p_fav": 0.6363, "gap": 0.0391}, {"label": "dura L-R", "surface": "Hard", "matchup": "L-R", "period": "test 2022-2026", "n": 723, "brier": 0.224698, "fav_win_rate": 0.6418, "mean_p_fav": 0.6299, "gap": 0.0119}, {"label": "dura R-L", "surface": "Hard", "matchup": "R-L", "period": "test 2022-2026", "n": 785, "brier": 0.221165, "fav_win_rate": 0.6357, "mean_p_fav": 0.6547, "gap": -0.019}, {"label": "dura L-L", "surface": "Hard", "matchup": "L-L", "period": "test 2022-2026", "n": 99, "brier": 0.218281, "fav_win_rate": 0.6162, "mean_p_fav": 0.6392, "gap": -0.023}, {"label": "dura R-R", "surface": "Hard", "matchup": "R-R", "period": "test 2022-2026", "n": 5030, "brier": 0.209685, "fav_win_rate": 0.6612, "mean_p_fav": 0.65, "gap": 0.0112}, {"label": "arcilla L-R", "surface": "Clay", "matchup": "L-R", "period": "test 2022-2026", "n": 352, "brier": 0.226881, "fav_win_rate": 0.5994, "mean_p_fav": 0.608, "gap": -0.0086}, {"label": "arcilla R-L", "surface": "Clay", "matchup": "R-L", "period": "test 2022-2026", "n": 445, "brier": 0.20686, "fav_win_rate": 0.6921, "mean_p_fav": 0.6376, "gap": 0.0545}, {"label": "arcilla L-L", "surface": "Clay", "matchup": "L-L", "period": "test 2022-2026", "n": 52, "brier": 0.235733, "fav_win_rate": 0.5192, "mean_p_fav": 0.6234, "gap": -0.1042}, {"label": "arcilla R-R", "surface": "Clay", "matchup": "R-R", "period": "test 2022-2026", "n": 2656, "brier": 0.218037, "fav_win_rate": 0.6363, "mean_p_fav": 0.641, "gap": -0.0047}, {"label": "hierba L-R", "surface": "Grass", "matchup": "L-R", "period": "test 2022-2026", "n": 121, "brier": 0.217651, "fav_win_rate": 0.6116, "mean_p_fav": 0.6133, "gap": -0.0017}, {"label": "hierba R-L", "surface": "Grass", "matchup": "R-L", "period": "test 2022-2026", "n": 149, "brier": 0.216613, "fav_win_rate": 0.6644, "mean_p_fav": 0.6325, "gap": 0.0319}, {"label": "hierba L-L", "surface": "Grass", "matchup": "L-L", "period": "test 2022-2026", "n": 20, "brier": 0.222614, "fav_win_rate": 0.65, "mean_p_fav": 0.5858, "gap": 0.0642}, {"label": "hierba R-R", "surface": "Grass", "matchup": "R-R", "period": "test 2022-2026", "n": 823, "brier": 0.205795, "fav_win_rate": 0.6865, "mean_p_fav": 0.6391, "gap": 0.0474}];
const ESH_BINS=[{"label": "dura L-L", "surface": "Hard", "matchup": "L-L", "period": "validación 2018-2021", "n": 65, "brier": 0.237518, "fav_win_rate": 0.5385, "mean_p_fav": 0.6444, "gap": -0.1059}, {"label": "arcilla L-L", "surface": "Clay", "matchup": "L-L", "period": "validación 2018-2021", "n": 94, "brier": 0.218434, "fav_win_rate": 0.6277, "mean_p_fav": 0.6216, "gap": 0.0061}, {"label": "hierba L-L", "surface": "Grass", "matchup": "L-L", "period": "validación 2018-2021", "n": 15, "brier": 0.223009, "fav_win_rate": 0.6, "mean_p_fav": 0.6023, "gap": -0.0023}, {"label": "dura L-L", "surface": "Hard", "matchup": "L-L", "period": "test 2022-2026", "n": 99, "brier": 0.218281, "fav_win_rate": 0.6162, "mean_p_fav": 0.6392, "gap": -0.023}, {"label": "arcilla L-L", "surface": "Clay", "matchup": "L-L", "period": "test 2022-2026", "n": 52, "brier": 0.235733, "fav_win_rate": 0.5192, "mean_p_fav": 0.6234, "gap": -0.1042}, {"label": "hierba L-L", "surface": "Grass", "matchup": "L-L", "period": "test 2022-2026", "n": 20, "brier": 0.222614, "fav_win_rate": 0.65, "mean_p_fav": 0.5858, "gap": 0.0642}];
const ESH_HEADLINE=[{"label": "dura L-R", "surface": "Hard", "matchup": "L-R", "period": "test 2022-2026", "n": 723, "brier": 0.224698, "fav_win_rate": 0.6418, "mean_p_fav": 0.6299, "gap": 0.0119}, {"label": "dura R-L", "surface": "Hard", "matchup": "R-L", "period": "test 2022-2026", "n": 785, "brier": 0.221165, "fav_win_rate": 0.6357, "mean_p_fav": 0.6547, "gap": -0.019}, {"label": "dura L-L", "surface": "Hard", "matchup": "L-L", "period": "test 2022-2026", "n": 99, "brier": 0.218281, "fav_win_rate": 0.6162, "mean_p_fav": 0.6392, "gap": -0.023}, {"label": "dura R-R", "surface": "Hard", "matchup": "R-R", "period": "test 2022-2026", "n": 5030, "brier": 0.209685, "fav_win_rate": 0.6612, "mean_p_fav": 0.65, "gap": 0.0112}, {"label": "arcilla L-R", "surface": "Clay", "matchup": "L-R", "period": "test 2022-2026", "n": 352, "brier": 0.226881, "fav_win_rate": 0.5994, "mean_p_fav": 0.608, "gap": -0.0086}, {"label": "arcilla R-L", "surface": "Clay", "matchup": "R-L", "period": "test 2022-2026", "n": 445, "brier": 0.20686, "fav_win_rate": 0.6921, "mean_p_fav": 0.6376, "gap": 0.0545}, {"label": "arcilla L-L", "surface": "Clay", "matchup": "L-L", "period": "test 2022-2026", "n": 52, "brier": 0.235733, "fav_win_rate": 0.5192, "mean_p_fav": 0.6234, "gap": -0.1042}, {"label": "arcilla R-R", "surface": "Clay", "matchup": "R-R", "period": "test 2022-2026", "n": 2656, "brier": 0.218037, "fav_win_rate": 0.6363, "mean_p_fav": 0.641, "gap": -0.0047}, {"label": "hierba L-R", "surface": "Grass", "matchup": "L-R", "period": "test 2022-2026", "n": 121, "brier": 0.217651, "fav_win_rate": 0.6116, "mean_p_fav": 0.6133, "gap": -0.0017}, {"label": "hierba R-L", "surface": "Grass", "matchup": "R-L", "period": "test 2022-2026", "n": 149, "brier": 0.216613, "fav_win_rate": 0.6644, "mean_p_fav": 0.6325, "gap": 0.0319}, {"label": "hierba L-L", "surface": "Grass", "matchup": "L-L", "period": "test 2022-2026", "n": 20, "brier": 0.222614, "fav_win_rate": 0.65, "mean_p_fav": 0.5858, "gap": 0.0642}, {"label": "hierba R-R", "surface": "Grass", "matchup": "R-R", "period": "test 2022-2026", "n": 823, "brier": 0.205795, "fav_win_rate": 0.6865, "mean_p_fav": 0.6391, "gap": 0.0474}];
const ESH_LABELS=["dura L-R", "dura R-L", "dura L-L", "dura R-R", "arcilla L-R", "arcilla R-L", "arcilla L-L", "arcilla R-R", "hierba L-R", "hierba R-L", "hierba L-L", "hierba R-R"];
function analyzeEnsembleSurfaceHandedness(index=6){
  if(!Number.isInteger(index)||index<0||index>=12)
    throw new Error("celda fuera de la tabla");
  const label=ESH_LABELS[index];
  return {index,label,
    rows:ESH_SIGNED.filter((r)=>r.label===label),
    headline:ESH_HEADLINE,bins:ESH_BINS,
    signed:ESH_SIGNED};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeEnsembleSurfaceHandedness,
    ESH_SIGNED,ESH_BINS,ESH_HEADLINE};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,dec=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:dec,maximumFractionDigits:dec});
  const signed=(x)=>((x>=0?"+":"")+fmt(x*100)+" pp");
  function render(){
    const a=analyzeEnsembleSurfaceHandedness(
      Number($("esh-bin").value));
    const val=a.rows.find((r)=>r.period.startsWith("val"));
    const test=a.rows.find((r)=>r.period.startsWith("test"));
    $("val-esh-bin").textContent=a.label;
    $("out-esh-main").textContent=a.label+": brecha "
      +(val?"validacion "+signed(val.gap)+" (n="
        +val.n.toLocaleString("es-MX")+")"
        :"validacion sin partidos (n=0, celda vacia)")
      +(test?", test "+signed(test.gap)+" (n="
        +test.n.toLocaleString("es-MX")+", Brier "
        +fmt(test.brier,6)+")"
        :", test sin partidos (n=0, celda vacia)");
    $("out-esh-headline").textContent="L-L: "
      +ESH_SIGNED.filter((r)=>r.matchup==="L-L").map((r)=>
      r.period.split(" ")[0]+" "+r.label+" "
      +signed(r.gap)+" (n="+r.n+")").join(" \u00b7 ");
    $("out-esh-bins").textContent="hierba R-R replica: "
      +ESH_SIGNED.filter((r)=>r.label==="hierba R-R")
      .map((r)=>r.period.split(" ")[0]+" "
      +signed(r.gap)+" (n="+r.n+")").join(" \u00b7 ")
      +" \u00b7 arcilla R-L test +5,45 pp (n=445)";
    $("out-esh-ladder").textContent=ESH_SIGNED.map((r)=>
      r.period.split(" ")[0]+" "+r.label+": "
      +signed(r.gap)).join(" \u00b7 ");
  }
  $("esh-bin").addEventListener("input",render);
  render();
}
