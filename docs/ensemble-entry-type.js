"use strict";
/* Error del ensamble por tipo de entrada (ola 42).
   DATOS REALES: muestra comun ATP, pesos congelados,
   winner_entry/loser_entry verificados (vacio = directo,
   Q qualifier, WC wildcard). Identico a
   crossover/ensemble_entry_type.py. */
const EET_SIGNED=[{"label": "ambos directos", "period": "validación 2018-2021", "n": 5944, "brier": 0.212174, "fav_win_rate": 0.6578, "mean_p_fav": 0.6384, "gap": 0.0194}, {"label": "favorito directo, rival Q", "period": "validación 2018-2021", "n": 1052, "brier": 0.215266, "fav_win_rate": 0.6445, "mean_p_fav": 0.6655, "gap": -0.021}, {"label": "favorito directo, rival WC", "period": "validación 2018-2021", "n": 446, "brier": 0.211157, "fav_win_rate": 0.6682, "mean_p_fav": 0.6631, "gap": 0.0051}, {"label": "favorito Q, rival directo", "period": "validación 2018-2021", "n": 167, "brier": 0.231247, "fav_win_rate": 0.6228, "mean_p_fav": 0.5593, "gap": 0.0635}, {"label": "favorito WC, rival directo", "period": "validación 2018-2021", "n": 134, "brier": 0.239434, "fav_win_rate": 0.5597, "mean_p_fav": 0.576, "gap": -0.0163}, {"label": "resto de combinaciones", "period": "validación 2018-2021", "n": 702, "brier": 0.220594, "fav_win_rate": 0.6439, "mean_p_fav": 0.6263, "gap": 0.0176}, {"label": "ambos directos", "period": "test 2022-2026", "n": 7839, "brier": 0.210528, "fav_win_rate": 0.6576, "mean_p_fav": 0.6428, "gap": 0.0148}, {"label": "favorito directo, rival Q", "period": "test 2022-2026", "n": 1365, "brier": 0.21785, "fav_win_rate": 0.6425, "mean_p_fav": 0.6727, "gap": -0.0302}, {"label": "favorito directo, rival WC", "period": "test 2022-2026", "n": 642, "brier": 0.209903, "fav_win_rate": 0.6682, "mean_p_fav": 0.6614, "gap": 0.0068}, {"label": "favorito Q, rival directo", "period": "test 2022-2026", "n": 226, "brier": 0.238915, "fav_win_rate": 0.6504, "mean_p_fav": 0.5526, "gap": 0.0978}, {"label": "favorito WC, rival directo", "period": "test 2022-2026", "n": 193, "brier": 0.244722, "fav_win_rate": 0.5492, "mean_p_fav": 0.5875, "gap": -0.0383}, {"label": "resto de combinaciones", "period": "test 2022-2026", "n": 1022, "brier": 0.225077, "fav_win_rate": 0.6331, "mean_p_fav": 0.6274, "gap": 0.0057}];
const EET_BINS=[{"label": "rival directo", "period": "validación 2018-2021", "n": 6326, "brier": 0.213705, "fav_win_rate": 0.654, "mean_p_fav": 0.6341, "gap": 0.0199}, {"label": "rival Q", "period": "validación 2018-2021", "n": 1174, "brier": 0.217184, "fav_win_rate": 0.6388, "mean_p_fav": 0.6573, "gap": -0.0185}, {"label": "rival WC", "period": "validación 2018-2021", "n": 497, "brier": 0.211932, "fav_win_rate": 0.66, "mean_p_fav": 0.657, "gap": 0.003}, {"label": "rival otro", "period": "validación 2018-2021", "n": 448, "brier": 0.212412, "fav_win_rate": 0.6741, "mean_p_fav": 0.6501, "gap": 0.024}, {"label": "rival directo", "period": "test 2022-2026", "n": 8429, "brier": 0.212691, "fav_win_rate": 0.6532, "mean_p_fav": 0.6381, "gap": 0.0151}, {"label": "rival Q", "period": "test 2022-2026", "n": 1529, "brier": 0.220026, "fav_win_rate": 0.6357, "mean_p_fav": 0.6658, "gap": -0.0301}, {"label": "rival WC", "period": "test 2022-2026", "n": 731, "brier": 0.212298, "fav_win_rate": 0.6607, "mean_p_fav": 0.6513, "gap": 0.0094}, {"label": "rival otro", "period": "test 2022-2026", "n": 598, "brier": 0.216265, "fav_win_rate": 0.6689, "mean_p_fav": 0.6506, "gap": 0.0183}];
const EET_HEADLINE=[{"label": "favorito Q, rival directo", "period": "validación 2018-2021", "n": 167, "brier": 0.231247, "fav_win_rate": 0.6228, "mean_p_fav": 0.5593, "gap": 0.0635}, {"label": "favorito directo, rival Q", "period": "validación 2018-2021", "n": 1052, "brier": 0.215266, "fav_win_rate": 0.6445, "mean_p_fav": 0.6655, "gap": -0.021}, {"label": "favorito WC, rival directo", "period": "validación 2018-2021", "n": 134, "brier": 0.239434, "fav_win_rate": 0.5597, "mean_p_fav": 0.576, "gap": -0.0163}, {"label": "favorito directo, rival WC", "period": "validación 2018-2021", "n": 446, "brier": 0.211157, "fav_win_rate": 0.6682, "mean_p_fav": 0.6631, "gap": 0.0051}, {"label": "favorito Q, rival directo", "period": "test 2022-2026", "n": 226, "brier": 0.238915, "fav_win_rate": 0.6504, "mean_p_fav": 0.5526, "gap": 0.0978}, {"label": "favorito directo, rival Q", "period": "test 2022-2026", "n": 1365, "brier": 0.21785, "fav_win_rate": 0.6425, "mean_p_fav": 0.6727, "gap": -0.0302}, {"label": "favorito WC, rival directo", "period": "test 2022-2026", "n": 193, "brier": 0.244722, "fav_win_rate": 0.5492, "mean_p_fav": 0.5875, "gap": -0.0383}, {"label": "favorito directo, rival WC", "period": "test 2022-2026", "n": 642, "brier": 0.209903, "fav_win_rate": 0.6682, "mean_p_fav": 0.6614, "gap": 0.0068}];
const EET_LABELS=["ambos directos", "favorito directo, rival Q", "favorito directo, rival WC", "favorito Q, rival directo", "favorito WC, rival directo", "resto de combinaciones"];
function analyzeEnsembleEntryType(index=3){
  if(!Number.isInteger(index)||index<0||index>=6)
    throw new Error("categoria fuera de la tabla");
  const label=EET_LABELS[index];
  return {index,label,
    rows:EET_SIGNED.filter((r)=>r.label===label),
    headline:EET_HEADLINE,entryBins:EET_BINS};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeEnsembleEntryType,EET_SIGNED,
    EET_BINS,EET_HEADLINE};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  const signed=(x)=>((x>=0?"+":"")+fmt(x*100)+" pp");
  function render(){
    const a=analyzeEnsembleEntryType(
      Number($("eet-bin").value));
    const val=a.rows[0],test=a.rows[1];
    const favQ=EET_HEADLINE[4],dogQ=EET_HEADLINE[5];
    $("val-eet-bin").textContent=a.label;
    $("out-eet-main").textContent=a.label+": brecha "
      +"validacion "+signed(val.gap)+" (n="
      +val.n.toLocaleString("es-MX") +"), test "
      +signed(test.gap)+" (n="
      +test.n.toLocaleString("es-MX")+", Brier "
      +fmt(test.brier,6)+")";
    $("out-eet-headline").textContent="test: favorito Q "
      +"contra rival directo "+signed(favQ.gap)+" (n="
      +favQ.n.toLocaleString("es-MX")+", Brier "
      +fmt(favQ.brier,6)+"); favorito directo contra "
      +"rival Q "+signed(dogQ.gap)+" (n="
      +dogQ.n.toLocaleString("es-MX")+")";
    const bins=EET_BINS.filter(
      (r)=>r.period.startsWith("test"));
    $("out-eet-bins").textContent="por entrada del rival, "
      +"test: "+bins.map((r)=>r.label+" "
      +signed(r.gap)).join(" \u00b7 ");
    $("out-eet-ladder").textContent=EET_SIGNED.filter(
      (r)=>r.period.startsWith("test")).map((r)=>
      r.label+": "+signed(r.gap)).join(" \u00b7 ");
  }
  $("eet-bin").addEventListener("input",render);
  render();
}
