"use strict";
/* Error del ensamble por superficie x tamano de cuadro (ola 66).
   DATOS REALES: muestra comun ATP n=19.732, pesos congelados,
   superficie y draw_size reales, sin proxy. Celdas vacias:
   hierba cuadro mediano (sin partidos) y hierba resto en test.
   Identico a crossover/ensemble_surface_draw_size.py. */
const ESD_SIGNED=[{"label": "dura cuadro grande (96+128)", "surface": "Hard", "category": "cuadro grande (96+128)", "period": "validación 2018-2021", "n": 1436, "brier": 0.201963, "fav_win_rate": 0.6741, "mean_p_fav": 0.6662, "gap": 0.0079}, {"label": "dura cuadro mediano (48-64)", "surface": "Hard", "category": "cuadro mediano (48-64)", "period": "validación 2018-2021", "n": 1097, "brier": 0.214375, "fav_win_rate": 0.6545, "mean_p_fav": 0.6414, "gap": 0.0131}, {"label": "dura cuadro chico (28+32)", "surface": "Hard", "category": "cuadro chico (28+32)", "period": "validación 2018-2021", "n": 2229, "brier": 0.21955, "fav_win_rate": 0.6433, "mean_p_fav": 0.6298, "gap": 0.0135}, {"label": "dura resto (24 o menos)", "surface": "Hard", "category": "resto (24 o menos)", "period": "validación 2018-2021", "n": 390, "brier": 0.204296, "fav_win_rate": 0.6846, "mean_p_fav": 0.6541, "gap": 0.0305}, {"label": "arcilla cuadro grande (96+128)", "surface": "Clay", "category": "cuadro grande (96+128)", "period": "validación 2018-2021", "n": 436, "brier": 0.172287, "fav_win_rate": 0.7615, "mean_p_fav": 0.6686, "gap": 0.0929}, {"label": "arcilla cuadro mediano (48-64)", "surface": "Clay", "category": "cuadro mediano (48-64)", "period": "validación 2018-2021", "n": 656, "brier": 0.212693, "fav_win_rate": 0.6524, "mean_p_fav": 0.6525, "gap": -0.0001}, {"label": "arcilla cuadro chico (28+32)", "surface": "Clay", "category": "cuadro chico (28+32)", "period": "validación 2018-2021", "n": 1267, "brier": 0.237774, "fav_win_rate": 0.5904, "mean_p_fav": 0.6074, "gap": -0.017}, {"label": "arcilla resto (24 o menos)", "surface": "Clay", "category": "resto (24 o menos)", "period": "validación 2018-2021", "n": 78, "brier": 0.204026, "fav_win_rate": 0.6795, "mean_p_fav": 0.6264, "gap": 0.0531}, {"label": "hierba cuadro grande (96+128)", "surface": "Grass", "category": "cuadro grande (96+128)", "period": "validación 2018-2021", "n": 355, "brier": 0.196046, "fav_win_rate": 0.707, "mean_p_fav": 0.6607, "gap": 0.0463}, {"label": "hierba cuadro chico (28+32)", "surface": "Grass", "category": "cuadro chico (28+32)", "period": "validación 2018-2021", "n": 497, "brier": 0.223716, "fav_win_rate": 0.6318, "mean_p_fav": 0.6161, "gap": 0.0157}, {"label": "hierba resto (24 o menos)", "surface": "Grass", "category": "resto (24 o menos)", "period": "validación 2018-2021", "n": 4, "brier": 0.129549, "fav_win_rate": 1.0, "mean_p_fav": 0.6471, "gap": 0.3529}, {"label": "dura cuadro grande (96+128)", "surface": "Hard", "category": "cuadro grande (96+128)", "period": "test 2022-2026", "n": 2321, "brier": 0.20192, "fav_win_rate": 0.682, "mean_p_fav": 0.6648, "gap": 0.0172}, {"label": "dura cuadro mediano (48-64)", "surface": "Hard", "category": "cuadro mediano (48-64)", "period": "test 2022-2026", "n": 867, "brier": 0.226245, "fav_win_rate": 0.6228, "mean_p_fav": 0.6335, "gap": -0.0107}, {"label": "dura cuadro chico (28+32)", "surface": "Hard", "category": "cuadro chico (28+32)", "period": "test 2022-2026", "n": 2841, "brier": 0.216764, "fav_win_rate": 0.6473, "mean_p_fav": 0.6395, "gap": 0.0078}, {"label": "dura resto (24 o menos)", "surface": "Hard", "category": "resto (24 o menos)", "period": "test 2022-2026", "n": 615, "brier": 0.216776, "fav_win_rate": 0.6407, "mean_p_fav": 0.6459, "gap": -0.0052}, {"label": "arcilla cuadro grande (96+128)", "surface": "Clay", "category": "cuadro grande (96+128)", "period": "test 2022-2026", "n": 1261, "brier": 0.207585, "fav_win_rate": 0.6646, "mean_p_fav": 0.6546, "gap": 0.01}, {"label": "arcilla cuadro mediano (48-64)", "surface": "Clay", "category": "cuadro mediano (48-64)", "period": "test 2022-2026", "n": 550, "brier": 0.200152, "fav_win_rate": 0.6836, "mean_p_fav": 0.6505, "gap": 0.0331}, {"label": "arcilla cuadro chico (28+32)", "surface": "Clay", "category": "cuadro chico (28+32)", "period": "test 2022-2026", "n": 1669, "brier": 0.230464, "fav_win_rate": 0.604, "mean_p_fav": 0.6194, "gap": -0.0154}, {"label": "arcilla resto (24 o menos)", "surface": "Clay", "category": "resto (24 o menos)", "period": "test 2022-2026", "n": 50, "brier": 0.216622, "fav_win_rate": 0.64, "mean_p_fav": 0.6378, "gap": 0.0022}, {"label": "hierba cuadro grande (96+128)", "surface": "Grass", "category": "cuadro grande (96+128)", "period": "test 2022-2026", "n": 444, "brier": 0.187558, "fav_win_rate": 0.7275, "mean_p_fav": 0.6528, "gap": 0.0747}, {"label": "hierba cuadro chico (28+32)", "surface": "Grass", "category": "cuadro chico (28+32)", "period": "test 2022-2026", "n": 669, "brier": 0.222955, "fav_win_rate": 0.6398, "mean_p_fav": 0.6223, "gap": 0.0175}];
const ESD_BINS=[{"label": "dura cuadro grande (96+128)", "surface": "Hard", "category": "cuadro grande (96+128)", "period": "validación 2018-2021", "n": 1436, "brier": 0.201963, "fav_win_rate": 0.6741, "mean_p_fav": 0.6662, "gap": 0.0079}, {"label": "arcilla cuadro grande (96+128)", "surface": "Clay", "category": "cuadro grande (96+128)", "period": "validación 2018-2021", "n": 436, "brier": 0.172287, "fav_win_rate": 0.7615, "mean_p_fav": 0.6686, "gap": 0.0929}, {"label": "hierba cuadro grande (96+128)", "surface": "Grass", "category": "cuadro grande (96+128)", "period": "validación 2018-2021", "n": 355, "brier": 0.196046, "fav_win_rate": 0.707, "mean_p_fav": 0.6607, "gap": 0.0463}, {"label": "dura cuadro grande (96+128)", "surface": "Hard", "category": "cuadro grande (96+128)", "period": "test 2022-2026", "n": 2321, "brier": 0.20192, "fav_win_rate": 0.682, "mean_p_fav": 0.6648, "gap": 0.0172}, {"label": "arcilla cuadro grande (96+128)", "surface": "Clay", "category": "cuadro grande (96+128)", "period": "test 2022-2026", "n": 1261, "brier": 0.207585, "fav_win_rate": 0.6646, "mean_p_fav": 0.6546, "gap": 0.01}, {"label": "hierba cuadro grande (96+128)", "surface": "Grass", "category": "cuadro grande (96+128)", "period": "test 2022-2026", "n": 444, "brier": 0.187558, "fav_win_rate": 0.7275, "mean_p_fav": 0.6528, "gap": 0.0747}];
const ESD_HEADLINE=[{"label": "dura cuadro grande (96+128)", "surface": "Hard", "category": "cuadro grande (96+128)", "period": "test 2022-2026", "n": 2321, "brier": 0.20192, "fav_win_rate": 0.682, "mean_p_fav": 0.6648, "gap": 0.0172}, {"label": "dura cuadro mediano (48-64)", "surface": "Hard", "category": "cuadro mediano (48-64)", "period": "test 2022-2026", "n": 867, "brier": 0.226245, "fav_win_rate": 0.6228, "mean_p_fav": 0.6335, "gap": -0.0107}, {"label": "dura cuadro chico (28+32)", "surface": "Hard", "category": "cuadro chico (28+32)", "period": "test 2022-2026", "n": 2841, "brier": 0.216764, "fav_win_rate": 0.6473, "mean_p_fav": 0.6395, "gap": 0.0078}, {"label": "dura resto (24 o menos)", "surface": "Hard", "category": "resto (24 o menos)", "period": "test 2022-2026", "n": 615, "brier": 0.216776, "fav_win_rate": 0.6407, "mean_p_fav": 0.6459, "gap": -0.0052}, {"label": "arcilla cuadro grande (96+128)", "surface": "Clay", "category": "cuadro grande (96+128)", "period": "test 2022-2026", "n": 1261, "brier": 0.207585, "fav_win_rate": 0.6646, "mean_p_fav": 0.6546, "gap": 0.01}, {"label": "arcilla cuadro mediano (48-64)", "surface": "Clay", "category": "cuadro mediano (48-64)", "period": "test 2022-2026", "n": 550, "brier": 0.200152, "fav_win_rate": 0.6836, "mean_p_fav": 0.6505, "gap": 0.0331}, {"label": "arcilla cuadro chico (28+32)", "surface": "Clay", "category": "cuadro chico (28+32)", "period": "test 2022-2026", "n": 1669, "brier": 0.230464, "fav_win_rate": 0.604, "mean_p_fav": 0.6194, "gap": -0.0154}, {"label": "arcilla resto (24 o menos)", "surface": "Clay", "category": "resto (24 o menos)", "period": "test 2022-2026", "n": 50, "brier": 0.216622, "fav_win_rate": 0.64, "mean_p_fav": 0.6378, "gap": 0.0022}, {"label": "hierba cuadro grande (96+128)", "surface": "Grass", "category": "cuadro grande (96+128)", "period": "test 2022-2026", "n": 444, "brier": 0.187558, "fav_win_rate": 0.7275, "mean_p_fav": 0.6528, "gap": 0.0747}, {"label": "hierba cuadro chico (28+32)", "surface": "Grass", "category": "cuadro chico (28+32)", "period": "test 2022-2026", "n": 669, "brier": 0.222955, "fav_win_rate": 0.6398, "mean_p_fav": 0.6223, "gap": 0.0175}];
const ESD_LABELS=["dura cuadro grande (96+128)", "dura cuadro mediano (48-64)", "dura cuadro chico (28+32)", "dura resto (24 o menos)", "arcilla cuadro grande (96+128)", "arcilla cuadro mediano (48-64)", "arcilla cuadro chico (28+32)", "arcilla resto (24 o menos)", "hierba cuadro grande (96+128)", "hierba cuadro mediano (48-64)", "hierba cuadro chico (28+32)", "hierba resto (24 o menos)"];
function analyzeEnsembleSurfaceDrawSize(index=8){
  if(!Number.isInteger(index)||index<0||index>=12)
    throw new Error("celda fuera de la tabla");
  const label=ESD_LABELS[index];
  return {index,label,
    rows:ESD_SIGNED.filter((r)=>r.label===label),
    headline:ESD_HEADLINE,bins:ESD_BINS,
    signed:ESD_SIGNED};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeEnsembleSurfaceDrawSize,
    ESD_SIGNED,ESD_BINS,ESD_HEADLINE};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,dec=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:dec,maximumFractionDigits:dec});
  const signed=(x)=>((x>=0?"+":"")+fmt(x*100)+" pp");
  function render(){
    const a=analyzeEnsembleSurfaceDrawSize(
      Number($("esdz-bin").value));
    const val=a.rows.find((r)=>r.period.startsWith("val"));
    const test=a.rows.find((r)=>r.period.startsWith("test"));
    $("val-esdz-bin").textContent=a.label;
    $("out-esdz-main").textContent=a.label+": brecha "
      +(val?"validacion "+signed(val.gap)+" (n="
        +val.n.toLocaleString("es-MX")+")"
        :"validacion sin partidos (n=0, celda vacia)")
      +(test?", test "+signed(test.gap)+" (n="
        +test.n.toLocaleString("es-MX")+", Brier "
        +fmt(test.brier,6)+")"
        :", test sin partidos (n=0, celda vacia)");
    $("out-esdz-headline").textContent="cuadro grande (96+128): "
      +ESD_BINS.map((r)=>
      r.period.split(" ")[0]+" "+r.label.split(" ")[0]+" "
      +signed(r.gap)+" (n="+r.n+")").join(" \u00b7 ");
    $("out-esdz-bins").textContent="cuadro chico (28+32) test: "
      +ESD_HEADLINE.filter((r)=>r.category==="cuadro chico (28+32)")
      .map((r)=>r.label.split(" ")[0]+" "
      +signed(r.gap)+" (n="+r.n+")").join(" \u00b7 ")
      +" \u00b7 hierba grande test +7,47 pp (n=444)";
    $("out-esdz-ladder").textContent=ESD_SIGNED.map((r)=>
      r.period.split(" ")[0]+" "+r.label+": "
      +signed(r.gap)).join(" \u00b7 ");
  }
  $("esdz-bin").addEventListener("input",render);
  render();
}
