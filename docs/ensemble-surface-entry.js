"use strict";
/* Error del ensamble por superficie x entrada (ola 60).
   DATOS REALES: muestra comun ATP n=19.732, pesos
   congelados, superficie y entrada del favorito reales
   (dura/arcilla/hierba x directo/Q/WC/LL), sin proxy.
   Identico a crossover/ensemble_surface_entry.py. */
const ESE_SIGNED=[{"brier": 0.210955, "entry": "directo", "fav_win_rate": 0.6604, "gap": 0.011, "label": "dura directo", "mean_p_fav": 0.6494, "n": 4765, "period": "validación 2018-2021", "surface": "Hard"}, {"brier": 0.223567, "entry": "Q", "fav_win_rate": 0.6625, "gap": 0.0945, "label": "dura Q", "mean_p_fav": 0.568, "n": 160, "period": "validación 2018-2021", "surface": "Hard"}, {"brier": 0.238821, "entry": "WC", "fav_win_rate": 0.5797, "gap": -0.0091, "label": "dura WC", "mean_p_fav": 0.5888, "n": 138, "period": "validación 2018-2021", "surface": "Hard"}, {"brier": 0.244751, "entry": "LL", "fav_win_rate": 0.5128, "gap": -0.0501, "label": "dura LL", "mean_p_fav": 0.5629, "n": 39, "period": "validación 2018-2021", "surface": "Hard"}, {"brier": 0.216139, "entry": "directo", "fav_win_rate": 0.6468, "gap": 0.0108, "label": "arcilla directo", "mean_p_fav": 0.636, "n": 2265, "period": "validación 2018-2021", "surface": "Clay"}, {"brier": 0.237704, "entry": "Q", "fav_win_rate": 0.5851, "gap": 0.0218, "label": "arcilla Q", "mean_p_fav": 0.5633, "n": 94, "period": "validación 2018-2021", "surface": "Clay"}, {"brier": 0.259667, "entry": "WC", "fav_win_rate": 0.425, "gap": -0.1503, "label": "arcilla WC", "mean_p_fav": 0.5753, "n": 40, "period": "validación 2018-2021", "surface": "Clay"}, {"brier": 0.235436, "entry": "LL", "fav_win_rate": 0.6818, "gap": 0.1409, "label": "arcilla LL", "mean_p_fav": 0.5409, "n": 22, "period": "validación 2018-2021", "surface": "Clay"}, {"brier": 0.211111, "entry": "directo", "fav_win_rate": 0.6687, "gap": 0.0303, "label": "hierba directo", "mean_p_fav": 0.6384, "n": 803, "period": "validación 2018-2021", "surface": "Grass"}, {"brier": 0.247803, "entry": "Q", "fav_win_rate": 0.5238, "gap": -0.0144, "label": "hierba Q", "mean_p_fav": 0.5382, "n": 21, "period": "validación 2018-2021", "surface": "Grass"}, {"brier": 0.192459, "entry": "WC", "fav_win_rate": 0.7273, "gap": 0.1212, "label": "hierba WC", "mean_p_fav": 0.6061, "n": 22, "period": "validación 2018-2021", "surface": "Grass"}, {"brier": 0.281683, "entry": "LL", "fav_win_rate": 0.3333, "gap": -0.2291, "label": "hierba LL", "mean_p_fav": 0.5624, "n": 3, "period": "validación 2018-2021", "surface": "Grass"}, {"brier": 0.210794, "entry": "directo", "fav_win_rate": 0.6596, "gap": 0.0062, "label": "dura directo", "mean_p_fav": 0.6534, "n": 6131, "period": "test 2022-2026", "surface": "Hard"}, {"brier": 0.23702, "entry": "Q", "fav_win_rate": 0.6458, "gap": 0.0814, "label": "dura Q", "mean_p_fav": 0.5644, "n": 192, "period": "test 2022-2026", "surface": "Hard"}, {"brier": 0.237785, "entry": "WC", "fav_win_rate": 0.5856, "gap": -0.0164, "label": "dura WC", "mean_p_fav": 0.602, "n": 181, "period": "test 2022-2026", "surface": "Hard"}, {"brier": 0.238628, "entry": "LL", "fav_win_rate": 0.5556, "gap": -0.0187, "label": "dura LL", "mean_p_fav": 0.5743, "n": 54, "period": "test 2022-2026", "surface": "Hard"}, {"brier": 0.214659, "entry": "directo", "fav_win_rate": 0.6437, "gap": 0.0007, "label": "arcilla directo", "mean_p_fav": 0.643, "n": 3211, "period": "test 2022-2026", "surface": "Clay"}, {"brier": 0.239818, "entry": "Q", "fav_win_rate": 0.6444, "gap": 0.089, "label": "arcilla Q", "mean_p_fav": 0.5554, "n": 135, "period": "test 2022-2026", "surface": "Clay"}, {"brier": 0.253762, "entry": "WC", "fav_win_rate": 0.52, "gap": -0.0694, "label": "arcilla WC", "mean_p_fav": 0.5894, "n": 100, "period": "test 2022-2026", "surface": "Clay"}, {"brier": 0.252192, "entry": "LL", "fav_win_rate": 0.52, "gap": -0.0578, "label": "arcilla LL", "mean_p_fav": 0.5778, "n": 25, "period": "test 2022-2026", "surface": "Clay"}, {"brier": 0.206453, "entry": "directo", "fav_win_rate": 0.6853, "gap": 0.0453, "label": "hierba directo", "mean_p_fav": 0.64, "n": 1020, "period": "test 2022-2026", "surface": "Grass"}, {"brier": 0.243575, "entry": "Q", "fav_win_rate": 0.6111, "gap": 0.0543, "label": "hierba Q", "mean_p_fav": 0.5568, "n": 36, "period": "test 2022-2026", "surface": "Grass"}, {"brier": 0.258754, "entry": "WC", "fav_win_rate": 0.3636, "gap": -0.2151, "label": "hierba WC", "mean_p_fav": 0.5787, "n": 22, "period": "test 2022-2026", "surface": "Grass"}, {"brier": 0.237234, "entry": "LL", "fav_win_rate": 0.5, "gap": -0.0632, "label": "hierba LL", "mean_p_fav": 0.5632, "n": 16, "period": "test 2022-2026", "surface": "Grass"}];
const ESE_BINS=[{"brier": 0.223567, "entry": "Q", "fav_win_rate": 0.6625, "gap": 0.0945, "label": "dura Q", "mean_p_fav": 0.568, "n": 160, "period": "validación 2018-2021", "surface": "Hard"}, {"brier": 0.237704, "entry": "Q", "fav_win_rate": 0.5851, "gap": 0.0218, "label": "arcilla Q", "mean_p_fav": 0.5633, "n": 94, "period": "validación 2018-2021", "surface": "Clay"}, {"brier": 0.247803, "entry": "Q", "fav_win_rate": 0.5238, "gap": -0.0144, "label": "hierba Q", "mean_p_fav": 0.5382, "n": 21, "period": "validación 2018-2021", "surface": "Grass"}, {"brier": 0.23702, "entry": "Q", "fav_win_rate": 0.6458, "gap": 0.0814, "label": "dura Q", "mean_p_fav": 0.5644, "n": 192, "period": "test 2022-2026", "surface": "Hard"}, {"brier": 0.239818, "entry": "Q", "fav_win_rate": 0.6444, "gap": 0.089, "label": "arcilla Q", "mean_p_fav": 0.5554, "n": 135, "period": "test 2022-2026", "surface": "Clay"}, {"brier": 0.243575, "entry": "Q", "fav_win_rate": 0.6111, "gap": 0.0543, "label": "hierba Q", "mean_p_fav": 0.5568, "n": 36, "period": "test 2022-2026", "surface": "Grass"}];
const ESE_HEADLINE=[{"brier": 0.210794, "entry": "directo", "fav_win_rate": 0.6596, "gap": 0.0062, "label": "dura directo", "mean_p_fav": 0.6534, "n": 6131, "period": "test 2022-2026", "surface": "Hard"}, {"brier": 0.23702, "entry": "Q", "fav_win_rate": 0.6458, "gap": 0.0814, "label": "dura Q", "mean_p_fav": 0.5644, "n": 192, "period": "test 2022-2026", "surface": "Hard"}, {"brier": 0.237785, "entry": "WC", "fav_win_rate": 0.5856, "gap": -0.0164, "label": "dura WC", "mean_p_fav": 0.602, "n": 181, "period": "test 2022-2026", "surface": "Hard"}, {"brier": 0.238628, "entry": "LL", "fav_win_rate": 0.5556, "gap": -0.0187, "label": "dura LL", "mean_p_fav": 0.5743, "n": 54, "period": "test 2022-2026", "surface": "Hard"}, {"brier": 0.214659, "entry": "directo", "fav_win_rate": 0.6437, "gap": 0.0007, "label": "arcilla directo", "mean_p_fav": 0.643, "n": 3211, "period": "test 2022-2026", "surface": "Clay"}, {"brier": 0.239818, "entry": "Q", "fav_win_rate": 0.6444, "gap": 0.089, "label": "arcilla Q", "mean_p_fav": 0.5554, "n": 135, "period": "test 2022-2026", "surface": "Clay"}, {"brier": 0.253762, "entry": "WC", "fav_win_rate": 0.52, "gap": -0.0694, "label": "arcilla WC", "mean_p_fav": 0.5894, "n": 100, "period": "test 2022-2026", "surface": "Clay"}, {"brier": 0.252192, "entry": "LL", "fav_win_rate": 0.52, "gap": -0.0578, "label": "arcilla LL", "mean_p_fav": 0.5778, "n": 25, "period": "test 2022-2026", "surface": "Clay"}, {"brier": 0.206453, "entry": "directo", "fav_win_rate": 0.6853, "gap": 0.0453, "label": "hierba directo", "mean_p_fav": 0.64, "n": 1020, "period": "test 2022-2026", "surface": "Grass"}, {"brier": 0.243575, "entry": "Q", "fav_win_rate": 0.6111, "gap": 0.0543, "label": "hierba Q", "mean_p_fav": 0.5568, "n": 36, "period": "test 2022-2026", "surface": "Grass"}, {"brier": 0.258754, "entry": "WC", "fav_win_rate": 0.3636, "gap": -0.2151, "label": "hierba WC", "mean_p_fav": 0.5787, "n": 22, "period": "test 2022-2026", "surface": "Grass"}, {"brier": 0.237234, "entry": "LL", "fav_win_rate": 0.5, "gap": -0.0632, "label": "hierba LL", "mean_p_fav": 0.5632, "n": 16, "period": "test 2022-2026", "surface": "Grass"}];
const ESE_LABELS=["dura directo", "dura Q", "dura WC", "dura LL", "arcilla directo", "arcilla Q", "arcilla WC", "arcilla LL", "hierba directo", "hierba Q", "hierba WC", "hierba LL"];
function analyzeEnsembleSurfaceEntry(index=5){
  if(!Number.isInteger(index)||index<0||index>=12)
    throw new Error("celda fuera de la tabla");
  const label=ESE_LABELS[index];
  return {index,label,
    rows:ESE_SIGNED.filter((r)=>r.label===label),
    headline:ESE_HEADLINE,bins:ESE_BINS,
    signed:ESE_SIGNED};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeEnsembleSurfaceEntry,
    ESE_SIGNED,ESE_BINS,ESE_HEADLINE};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,dec=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:dec,maximumFractionDigits:dec});
  const signed=(x)=>((x>=0?"+":"")+fmt(x*100)+" pp");
  function render(){
    const a=analyzeEnsembleSurfaceEntry(
      Number($("ese-bin").value));
    const val=a.rows.find((r)=>r.period.startsWith("val"));
    const test=a.rows.find((r)=>r.period.startsWith("test"));
    $("val-ese-bin").textContent=a.label;
    $("out-ese-main").textContent=a.label+": brecha "
      +(val?"validacion "+signed(val.gap)+" (n="
        +val.n.toLocaleString("es-MX")+")"
        :"validacion sin partidos (n=0, celda vacia)")
      +(test?", test "+signed(test.gap)+" (n="
        +test.n.toLocaleString("es-MX")+", Brier "
        +fmt(test.brier,6)+")"
        :", test sin partidos (n=0, celda vacia)");
    $("out-ese-headline").textContent="Q en test: "
      +ESE_HEADLINE.filter((r)=>r.entry==="Q").map((r)=>
      r.label+" "+signed(r.gap)+" (n="+r.n+")").join(" \u00b7 ");
    $("out-ese-bins").textContent="WC en test: "
      +ESE_HEADLINE.filter((r)=>r.entry==="WC").map((r)=>
      r.label+" "+signed(r.gap)+" (n="+r.n+")").join(" \u00b7 ")
      +" \u00b7 hierba WC validacion +12,12 pp (n=22): volteo de celda chica";
    $("out-ese-ladder").textContent=ESE_SIGNED.map((r)=>
      r.period.split(" ")[0]+" "+r.label+": "
      +signed(r.gap)).join(" \u00b7 ");
  }
  $("ese-bin").addEventListener("input",render);
  render();
}
