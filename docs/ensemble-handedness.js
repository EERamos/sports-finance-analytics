"use strict";
/* Error del ensamble por cruce de manos (ola 43).
   DATOS REALES: muestra comun ATP, pesos congelados,
   winner_hand/loser_hand verificados (R/L/U). Identico a
   crossover/ensemble_handedness.py. */
const EH_SIGNED=[{"brier": 0.214176, "fav_win_rate": 0.6558, "gap": 0.0152, "label": "favorito R, rival R", "mean_p_fav": 0.6406, "n": 6258, "period": "validación 2018-2021"}, {"brier": 0.2132, "fav_win_rate": 0.6616, "gap": 0.0202, "label": "favorito R, rival L", "mean_p_fav": 0.6414, "n": 1111, "period": "validación 2018-2021"}, {"brier": 0.211603, "fav_win_rate": 0.6375, "gap": 0.0057, "label": "favorito L, rival R", "mean_p_fav": 0.6318, "n": 902, "period": "validación 2018-2021"}, {"brier": 0.225958, "fav_win_rate": 0.592, "gap": -0.0365, "label": "favorito L, rival L", "mean_p_fav": 0.6285, "n": 174, "period": "validación 2018-2021"}, {"brier": 0.211916, "fav_win_rate": 0.6559, "gap": 0.0097, "label": "favorito R, rival R", "mean_p_fav": 0.6462, "n": 8509, "period": "test 2022-2026"}, {"brier": 0.216057, "fav_win_rate": 0.657, "gap": 0.0102, "label": "favorito R, rival L", "mean_p_fav": 0.6468, "n": 1379, "period": "test 2022-2026"}, {"brier": 0.224627, "fav_win_rate": 0.6263, "gap": 0.0045, "label": "favorito L, rival R", "mean_p_fav": 0.6218, "n": 1196, "period": "test 2022-2026"}, {"brier": 0.224095, "fav_win_rate": 0.5906, "gap": -0.0376, "label": "favorito L, rival L", "mean_p_fav": 0.6282, "n": 171, "period": "test 2022-2026"}, {"brier": 0.175122, "fav_win_rate": 0.75, "gap": 0.1164, "label": "resto (U o vacío)", "mean_p_fav": 0.6336, "n": 32, "period": "test 2022-2026"}];
const EH_BINS=[{"brier": 0.213852, "fav_win_rate": 0.6535, "gap": 0.014, "label": "rival R", "mean_p_fav": 0.6395, "n": 7160, "period": "validación 2018-2021"}, {"brier": 0.214928, "fav_win_rate": 0.6521, "gap": 0.0125, "label": "rival L", "mean_p_fav": 0.6396, "n": 1285, "period": "validación 2018-2021"}, {"brier": 0.213356, "fav_win_rate": 0.6526, "gap": 0.0094, "label": "rival R", "mean_p_fav": 0.6432, "n": 9719, "period": "test 2022-2026"}, {"brier": 0.216899, "fav_win_rate": 0.6499, "gap": 0.0052, "label": "rival L", "mean_p_fav": 0.6447, "n": 1551, "period": "test 2022-2026"}, {"brier": 0.217241, "fav_win_rate": 0.5882, "gap": -0.0182, "label": "rival otro", "mean_p_fav": 0.6064, "n": 17, "period": "test 2022-2026"}];
const EH_HEADLINE=[{"brier": 0.211603, "fav_win_rate": 0.6375, "gap": 0.0057, "label": "favorito L, rival R", "mean_p_fav": 0.6318, "n": 902, "period": "validación 2018-2021"}, {"brier": 0.2132, "fav_win_rate": 0.6616, "gap": 0.0202, "label": "favorito R, rival L", "mean_p_fav": 0.6414, "n": 1111, "period": "validación 2018-2021"}, {"brier": 0.225958, "fav_win_rate": 0.592, "gap": -0.0365, "label": "favorito L, rival L", "mean_p_fav": 0.6285, "n": 174, "period": "validación 2018-2021"}, {"brier": 0.214176, "fav_win_rate": 0.6558, "gap": 0.0152, "label": "favorito R, rival R", "mean_p_fav": 0.6406, "n": 6258, "period": "validación 2018-2021"}, {"brier": 0.224627, "fav_win_rate": 0.6263, "gap": 0.0045, "label": "favorito L, rival R", "mean_p_fav": 0.6218, "n": 1196, "period": "test 2022-2026"}, {"brier": 0.216057, "fav_win_rate": 0.657, "gap": 0.0102, "label": "favorito R, rival L", "mean_p_fav": 0.6468, "n": 1379, "period": "test 2022-2026"}, {"brier": 0.224095, "fav_win_rate": 0.5906, "gap": -0.0376, "label": "favorito L, rival L", "mean_p_fav": 0.6282, "n": 171, "period": "test 2022-2026"}, {"brier": 0.211916, "fav_win_rate": 0.6559, "gap": 0.0097, "label": "favorito R, rival R", "mean_p_fav": 0.6462, "n": 8509, "period": "test 2022-2026"}];
const EH_LABELS=["favorito R, rival R","favorito R, rival L","favorito L, rival R","favorito L, rival L","resto (U o vacío)"];
function analyzeEnsembleHandedness(index=3){
  if(!Number.isInteger(index)||index<0||index>=5)
    throw new Error("categoria fuera de la tabla");
  const label=EH_LABELS[index];
  return {index,label,
    rows:EH_SIGNED.filter((r)=>r.label===label),
    headline:EH_HEADLINE,handBins:EH_BINS};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeEnsembleHandedness,EH_SIGNED,
    EH_BINS,EH_HEADLINE};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  const signed=(x)=>((x>=0?"+":"")+fmt(x*100)+" pp");
  function render(){
    const a=analyzeEnsembleHandedness(
      Number($("eh-bin").value));
    const val=a.rows[0],test=a.rows[1]||a.rows[0];
    const favL=EH_HEADLINE[4],ll=EH_HEADLINE[6];
    $("val-eh-bin").textContent=a.label;
    $("out-eh-main").textContent=a.label+": brecha "
      +(a.rows.length>1?"validacion "+signed(val.gap)
        +" (n="+val.n.toLocaleString("es-MX") +"), test "
        :"solo test ")+signed(test.gap)+" (n="
      +test.n.toLocaleString("es-MX")+", Brier "
      +fmt(test.brier,6)+")";
    $("out-eh-headline").textContent="test: favorito L "
      +"contra rival R "+signed(favL.gap)+" (n="
      +favL.n.toLocaleString("es-MX")+", Brier "
      +fmt(favL.brier,6)+"); favorito L contra rival L "
      +signed(ll.gap)+" (n="
      +ll.n.toLocaleString("es-MX")+")";
    const bins=EH_BINS.filter(
      (r)=>r.period.startsWith("test"));
    $("out-eh-bins").textContent="por mano del rival, "
      +"test: "+bins.map((r)=>r.label+" "
      +signed(r.gap)).join(" \u00b7 ");
    $("out-eh-ladder").textContent=EH_SIGNED.filter(
      (r)=>r.period.startsWith("test")).map((r)=>
      r.label+": "+signed(r.gap)).join(" \u00b7 ");
  }
  $("eh-bin").addEventListener("input",render);
  render();
}
