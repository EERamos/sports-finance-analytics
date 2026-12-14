"use strict";
/* Error del ensamble por brecha de altura (ola 39).
   DATOS REALES: muestra comun ATP, pesos congelados,
   brecha firmada favorito-no favorito en cm. Identico a
   crossover/ensemble_height_gap.py. */
const EHG_SIGNED=[{"brier": 0.227767, "fav_win_rate": 0.6058, "gap": -0.0167, "label": "favorito 10+ cm más bajo", "mean_p_fav": 0.6225, "n": 1205, "period": "validación 2018-2021"}, {"brier": 0.221577, "fav_win_rate": 0.6212, "gap": -0.013, "label": "favorito 7-10 cm más bajo", "mean_p_fav": 0.6342, "n": 528, "period": "validación 2018-2021"}, {"brier": 0.222604, "fav_win_rate": 0.6448, "gap": 0.0195, "label": "favorito 4-7 cm más bajo", "mean_p_fav": 0.6253, "n": 715, "period": "validación 2018-2021"}, {"brier": 0.224581, "fav_win_rate": 0.6358, "gap": 0.0103, "label": "favorito 0-4 cm más bajo", "mean_p_fav": 0.6255, "n": 799, "period": "validación 2018-2021"}, {"brier": 0.210721, "fav_win_rate": 0.6546, "gap": 0.014, "label": "favorito 0-4 cm más alto", "mean_p_fav": 0.6406, "n": 1824, "period": "validación 2018-2021"}, {"brier": 0.214799, "fav_win_rate": 0.6522, "gap": 0.0086, "label": "favorito 4-7 cm más alto", "mean_p_fav": 0.6436, "n": 828, "period": "validación 2018-2021"}, {"brier": 0.213465, "fav_win_rate": 0.6773, "gap": 0.035, "label": "favorito 7-10 cm más alto", "mean_p_fav": 0.6423, "n": 657, "period": "validación 2018-2021"}, {"brier": 0.198547, "fav_win_rate": 0.6935, "gap": 0.0342, "label": "favorito 10+ cm más alto", "mean_p_fav": 0.6593, "n": 1886, "period": "validación 2018-2021"}, {"brier": 0.223147, "fav_win_rate": 0.6322, "gap": 0.014, "label": "favorito 10+ cm más bajo", "mean_p_fav": 0.6182, "n": 1267, "period": "test 2022-2026"}, {"brier": 0.221805, "fav_win_rate": 0.6217, "gap": -0.0055, "label": "favorito 7-10 cm más bajo", "mean_p_fav": 0.6272, "n": 682, "period": "test 2022-2026"}, {"brier": 0.215945, "fav_win_rate": 0.6474, "gap": 0.0133, "label": "favorito 4-7 cm más bajo", "mean_p_fav": 0.6341, "n": 848, "period": "test 2022-2026"}, {"brier": 0.218336, "fav_win_rate": 0.634, "gap": -0.0048, "label": "favorito 0-4 cm más bajo", "mean_p_fav": 0.6388, "n": 1101, "period": "test 2022-2026"}, {"brier": 0.217543, "fav_win_rate": 0.6377, "gap": -0.0026, "label": "favorito 0-4 cm más alto", "mean_p_fav": 0.6403, "n": 2655, "period": "test 2022-2026"}, {"brier": 0.212438, "fav_win_rate": 0.6561, "gap": 0.0107, "label": "favorito 4-7 cm más alto", "mean_p_fav": 0.6454, "n": 1230, "period": "test 2022-2026"}, {"brier": 0.20802, "fav_win_rate": 0.6723, "gap": 0.0211, "label": "favorito 7-10 cm más alto", "mean_p_fav": 0.6512, "n": 1004, "period": "test 2022-2026"}, {"brier": 0.203835, "fav_win_rate": 0.6845, "gap": 0.0194, "label": "favorito 10+ cm más alto", "mean_p_fav": 0.6651, "n": 2466, "period": "test 2022-2026"}];
const EHG_ABSOLUTE=[{"brier": 0.211678, "fav_win_rate": 0.655, "gap": 0.0188, "label": "0-3 cm", "mean_p_fav": 0.6362, "n": 1568, "period": "validación 2018-2021"}, {"brier": 0.219413, "fav_win_rate": 0.6433, "gap": 0.0086, "label": "3-6 cm", "mean_p_fav": 0.6347, "n": 2464, "period": "validación 2018-2021"}, {"brier": 0.216454, "fav_win_rate": 0.655, "gap": 0.0156, "label": "6-10 cm", "mean_p_fav": 0.6394, "n": 1319, "period": "validación 2018-2021"}, {"brier": 0.209938, "fav_win_rate": 0.6593, "gap": 0.0143, "label": "10+ cm", "mean_p_fav": 0.645, "n": 3091, "period": "validación 2018-2021"}, {"brier": 0.218678, "fav_win_rate": 0.6327, "gap": -0.0082, "label": "0-3 cm", "mean_p_fav": 0.6409, "n": 2352, "period": "test 2022-2026"}, {"brier": 0.21591, "fav_win_rate": 0.646, "gap": 0.0073, "label": "3-6 cm", "mean_p_fav": 0.6387, "n": 3240, "period": "test 2022-2026"}, {"brier": 0.211944, "fav_win_rate": 0.6561, "gap": 0.0132, "label": "6-10 cm", "mean_p_fav": 0.6429, "n": 1928, "period": "test 2022-2026"}, {"brier": 0.210389, "fav_win_rate": 0.6668, "gap": 0.0176, "label": "10+ cm", "mean_p_fav": 0.6492, "n": 3733, "period": "test 2022-2026"}];
const EHG_HEADLINE=[{"brier": 0.202401, "fav_win_rate": 0.6893, "gap": 0.0344, "label": "favorito 7+ cm más alto", "mean_p_fav": 0.6549, "n": 2543, "period": "validación 2018-2021"}, {"brier": 0.225881, "fav_win_rate": 0.6105, "gap": -0.0156, "label": "favorito 7+ cm más bajo", "mean_p_fav": 0.6261, "n": 1733, "period": "validación 2018-2021"}, {"brier": 0.211678, "fav_win_rate": 0.655, "gap": 0.0188, "label": "brecha menor de 3 cm", "mean_p_fav": 0.6362, "n": 1568, "period": "validación 2018-2021"}, {"brier": 0.205046, "fav_win_rate": 0.681, "gap": 0.0199, "label": "favorito 7+ cm más alto", "mean_p_fav": 0.6611, "n": 3470, "period": "test 2022-2026"}, {"brier": 0.222677, "fav_win_rate": 0.6285, "gap": 0.0071, "label": "favorito 7+ cm más bajo", "mean_p_fav": 0.6214, "n": 1949, "period": "test 2022-2026"}, {"brier": 0.218678, "fav_win_rate": 0.6327, "gap": -0.0082, "label": "brecha menor de 3 cm", "mean_p_fav": 0.6409, "n": 2352, "period": "test 2022-2026"}];
const EHG_LABELS=["favorito 10+ cm más bajo", "favorito 7-10 cm más bajo", "favorito 4-7 cm más bajo", "favorito 0-4 cm más bajo", "favorito 0-4 cm más alto", "favorito 4-7 cm más alto", "favorito 7-10 cm más alto", "favorito 10+ cm más alto"];
function analyzeEnsembleHeightGap(index=6){
  if(!Number.isInteger(index)||index<0||index>=8)
    throw new Error("tramo fuera de la tabla");
  const label=EHG_LABELS[index];
  return {index,label,
    rows:EHG_SIGNED.filter((r)=>r.label===label),
    headline:EHG_HEADLINE,absolute:EHG_ABSOLUTE};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeEnsembleHeightGap,EHG_SIGNED,
    EHG_ABSOLUTE,EHG_HEADLINE};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  const signed=(x)=>((x>=0?"+":"")+fmt(x*100)+" pp");
  function render(){
    const a=analyzeEnsembleHeightGap(
      Number($("ehg-bin").value));
    const val=a.rows[0],test=a.rows[1];
    const tall=EHG_HEADLINE[3],short=EHG_HEADLINE[4];
    $("val-ehg-bin").textContent=a.label;
    $("out-ehg-main").textContent=a.label+": brecha "
      +"validacion "+signed(val.gap)+" (n="
      +val.n.toLocaleString("es-MX")+"), test "
      +signed(test.gap)+" (n="
      +test.n.toLocaleString("es-MX")+", Brier "
      +fmt(test.brier,6)+")";
    $("out-ehg-headline").textContent="test: favorito "
      +"7+ cm mas alto "+signed(tall.gap)+" (n="
      +tall.n.toLocaleString("es-MX")+", Brier "
      +fmt(tall.brier,6)+"); favorito 7+ cm mas "
      +"bajo "+signed(short.gap)+" (n="
      +short.n.toLocaleString("es-MX")+", Brier "
      +fmt(short.brier,6)+")";
    const abs=EHG_ABSOLUTE.filter(
      (r)=>r.period.startsWith("test"));
    $("out-ehg-absolute").textContent="magnitud test "
      +"(sin signo): "+abs.map((r)=>r.label+" "
      +signed(r.gap)).join(" \u00b7 ");
    $("out-ehg-ladder").textContent=EHG_SIGNED.filter(
      (r)=>r.period.startsWith("test")).map((r)=>
      r.label.replace("favorito ","")+": "
      +signed(r.gap)).join(" \u00b7 ");
  }
  $("ehg-bin").addEventListener("input",render);
  render();
}
