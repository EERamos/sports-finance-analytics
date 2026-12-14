"use strict";
/* Error del ensamble por brecha de edad (ola 38).
   DATOS REALES: muestra comun ATP, pesos congelados,
   brecha firmada favorito-no favorito. Identico a
   crossover/ensemble_age_gap.py. */
const EAG_SIGNED=[{"brier": 0.215472, "fav_win_rate": 0.6919, "gap": 0.0577, "label": "favorito 9+ años más joven", "mean_p_fav": 0.6342, "n": 740, "period": "validación 2018-2021"}, {"brier": 0.21096, "fav_win_rate": 0.681, "gap": 0.0488, "label": "favorito 6-9 años más joven", "mean_p_fav": 0.6322, "n": 837, "period": "validación 2018-2021"}, {"brier": 0.208263, "fav_win_rate": 0.6734, "gap": 0.033, "label": "favorito 4-6 años más joven", "mean_p_fav": 0.6404, "n": 738, "period": "validación 2018-2021"}, {"brier": 0.217709, "fav_win_rate": 0.6637, "gap": 0.0326, "label": "favorito 2-4 años más joven", "mean_p_fav": 0.6311, "n": 907, "period": "validación 2018-2021"}, {"brier": 0.20944, "fav_win_rate": 0.6691, "gap": 0.0338, "label": "favorito 0-2 años más joven", "mean_p_fav": 0.6353, "n": 952, "period": "validación 2018-2021"}, {"brier": 0.21154, "fav_win_rate": 0.6639, "gap": 0.0256, "label": "favorito 0-2 años más viejo", "mean_p_fav": 0.6383, "n": 979, "period": "validación 2018-2021"}, {"brier": 0.210886, "fav_win_rate": 0.6548, "gap": 0.0133, "label": "favorito 2-4 años más viejo", "mean_p_fav": 0.6415, "n": 924, "period": "validación 2018-2021"}, {"brier": 0.212603, "fav_win_rate": 0.6306, "gap": -0.0168, "label": "favorito 4-6 años más viejo", "mean_p_fav": 0.6474, "n": 731, "period": "validación 2018-2021"}, {"brier": 0.218784, "fav_win_rate": 0.6244, "gap": -0.0205, "label": "favorito 6-9 años más viejo", "mean_p_fav": 0.6449, "n": 828, "period": "validación 2018-2021"}, {"brier": 0.225298, "fav_win_rate": 0.576, "gap": -0.0759, "label": "favorito 9+ años más viejo", "mean_p_fav": 0.6519, "n": 809, "period": "validación 2018-2021"}, {"brier": 0.196057, "fav_win_rate": 0.7166, "gap": 0.0622, "label": "favorito 9+ años más joven", "mean_p_fav": 0.6544, "n": 875, "period": "test 2022-2026"}, {"brier": 0.198419, "fav_win_rate": 0.7088, "gap": 0.0565, "label": "favorito 6-9 años más joven", "mean_p_fav": 0.6523, "n": 1061, "period": "test 2022-2026"}, {"brier": 0.197404, "fav_win_rate": 0.6895, "gap": 0.0376, "label": "favorito 4-6 años más joven", "mean_p_fav": 0.6519, "n": 1108, "period": "test 2022-2026"}, {"brier": 0.208487, "fav_win_rate": 0.6776, "gap": 0.0317, "label": "favorito 2-4 años más joven", "mean_p_fav": 0.6459, "n": 1368, "period": "test 2022-2026"}, {"brier": 0.21079, "fav_win_rate": 0.6647, "gap": 0.0252, "label": "favorito 0-2 años más joven", "mean_p_fav": 0.6395, "n": 1539, "period": "test 2022-2026"}, {"brier": 0.220876, "fav_win_rate": 0.6398, "gap": 0.0002, "label": "favorito 0-2 años más viejo", "mean_p_fav": 0.6396, "n": 1477, "period": "test 2022-2026"}, {"brier": 0.224502, "fav_win_rate": 0.6178, "gap": -0.018, "label": "favorito 2-4 años más viejo", "mean_p_fav": 0.6358, "n": 1316, "period": "test 2022-2026"}, {"brier": 0.224572, "fav_win_rate": 0.6222, "gap": -0.0132, "label": "favorito 4-6 años más viejo", "mean_p_fav": 0.6354, "n": 982, "period": "test 2022-2026"}, {"brier": 0.231943, "fav_win_rate": 0.5695, "gap": -0.0622, "label": "favorito 6-9 años más viejo", "mean_p_fav": 0.6317, "n": 799, "period": "test 2022-2026"}, {"brier": 0.230666, "fav_win_rate": 0.5827, "gap": -0.0689, "label": "favorito 9+ años más viejo", "mean_p_fav": 0.6516, "n": 762, "period": "test 2022-2026"}];
const EAG_ABSOLUTE=[{"brier": 0.210505, "fav_win_rate": 0.6665, "gap": 0.0297, "label": "0-2 años", "mean_p_fav": 0.6368, "n": 1931, "period": "validación 2018-2021"}, {"brier": 0.214266, "fav_win_rate": 0.6592, "gap": 0.0228, "label": "2-4 años", "mean_p_fav": 0.6364, "n": 1831, "period": "validación 2018-2021"}, {"brier": 0.210423, "fav_win_rate": 0.6521, "gap": 0.0082, "label": "4-6 años", "mean_p_fav": 0.6439, "n": 1469, "period": "validación 2018-2021"}, {"brier": 0.214851, "fav_win_rate": 0.6529, "gap": 0.0144, "label": "6-9 años", "mean_p_fav": 0.6385, "n": 1665, "period": "validación 2018-2021"}, {"brier": 0.220604, "fav_win_rate": 0.6314, "gap": -0.0121, "label": "9+ años", "mean_p_fav": 0.6435, "n": 1549, "period": "validación 2018-2021"}, {"brier": 0.215729, "fav_win_rate": 0.6525, "gap": 0.0129, "label": "0-2 años", "mean_p_fav": 0.6396, "n": 3016, "period": "test 2022-2026"}, {"brier": 0.21634, "fav_win_rate": 0.6483, "gap": 0.0073, "label": "2-4 años", "mean_p_fav": 0.641, "n": 2684, "period": "test 2022-2026"}, {"brier": 0.210169, "fav_win_rate": 0.6579, "gap": 0.0137, "label": "4-6 años", "mean_p_fav": 0.6442, "n": 2090, "period": "test 2022-2026"}, {"brier": 0.21282, "fav_win_rate": 0.6489, "gap": 0.0054, "label": "6-9 años", "mean_p_fav": 0.6435, "n": 1860, "period": "test 2022-2026"}, {"brier": 0.212167, "fav_win_rate": 0.6542, "gap": 0.0011, "label": "9+ años", "mean_p_fav": 0.6531, "n": 1637, "period": "test 2022-2026"}];
const EAG_HEADLINE=[{"brier": 0.219101, "fav_win_rate": 0.6098, "gap": -0.0383, "label": "favorito 4+ años más viejo", "mean_p_fav": 0.6481, "n": 2368, "period": "validación 2018-2021"}, {"brier": 0.211543, "fav_win_rate": 0.6821, "gap": 0.0466, "label": "favorito 4+ años más joven", "mean_p_fav": 0.6355, "n": 2315, "period": "validación 2018-2021"}, {"brier": 0.210505, "fav_win_rate": 0.6665, "gap": 0.0297, "label": "brecha menor de 2 años", "mean_p_fav": 0.6368, "n": 1931, "period": "validación 2018-2021"}, {"brier": 0.228714, "fav_win_rate": 0.5938, "gap": -0.0453, "label": "favorito 4+ años más viejo", "mean_p_fav": 0.6391, "n": 2543, "period": "test 2022-2026"}, {"brier": 0.197371, "fav_win_rate": 0.704, "gap": 0.0512, "label": "favorito 4+ años más joven", "mean_p_fav": 0.6528, "n": 3044, "period": "test 2022-2026"}, {"brier": 0.215729, "fav_win_rate": 0.6525, "gap": 0.0129, "label": "brecha menor de 2 años", "mean_p_fav": 0.6396, "n": 3016, "period": "test 2022-2026"}];
const EAG_LABELS=["favorito 9+ años más joven", "favorito 6-9 años más joven", "favorito 4-6 años más joven", "favorito 2-4 años más joven", "favorito 0-2 años más joven", "favorito 0-2 años más viejo", "favorito 2-4 años más viejo", "favorito 4-6 años más viejo", "favorito 6-9 años más viejo", "favorito 9+ años más viejo"];
function analyzeEnsembleAgeGap(index=8){
  if(!Number.isInteger(index)||index<0||index>=10)
    throw new Error("tramo fuera de la tabla");
  const label=EAG_LABELS[index];
  return {index,label,
    rows:EAG_SIGNED.filter((r)=>r.label===label),
    headline:EAG_HEADLINE,absolute:EAG_ABSOLUTE};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeEnsembleAgeGap,EAG_SIGNED,
    EAG_ABSOLUTE,EAG_HEADLINE};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  const signed=(x)=>((x>=0?"+":"")+fmt(x*100)+" pp");
  function render(){
    const a=analyzeEnsembleAgeGap(
      Number($("eag-bin").value));
    const val=a.rows[0],test=a.rows[1];
    const old=EAG_HEADLINE[3],young=EAG_HEADLINE[4];
    $("val-eag-bin").textContent=a.label;
    $("out-eag-main").textContent=a.label+": brecha "
      +"validacion "+signed(val.gap)+" (n="
      +val.n.toLocaleString("es-MX")+"), test "
      +signed(test.gap)+" (n="
      +test.n.toLocaleString("es-MX")+", Brier "
      +fmt(test.brier,6)+")";
    $("out-eag-headline").textContent="test: favorito "
      +"4+ anos mas viejo "+signed(old.gap)+" (n="
      +old.n.toLocaleString("es-MX")+", Brier "
      +fmt(old.brier,6)+"); favorito 4+ anos mas "
      +"joven "+signed(young.gap)+" (n="
      +young.n.toLocaleString("es-MX")+", Brier "
      +fmt(young.brier,6)+")";
    const abs=EAG_ABSOLUTE.filter(
      (r)=>r.period.startsWith("test"));
    $("out-eag-absolute").textContent="magnitud test "
      +"(sin signo): "+abs.map((r)=>r.label+" "
      +signed(r.gap)).join(" \u00b7 ");
    $("out-eag-ladder").textContent=EAG_SIGNED.filter(
      (r)=>r.period.startsWith("test")).map((r)=>
      r.label.replace("favorito ","")+": "
      +signed(r.gap)).join(" \u00b7 ");
  }
  $("eag-bin").addEventListener("input",render);
  render();
}
