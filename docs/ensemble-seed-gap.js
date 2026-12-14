"use strict";
/* Error del ensamble por brecha de siembra (ola 41).
   DATOS REALES: muestra comun ATP, pesos congelados,
   winner_seed/loser_seed verificados (vacio = sin
   semilla). Identico a crossover/ensemble_seed_gap.py. */
const ESG_SIGNED=[{"brier": 0.196988, "fav_win_rate": 0.693, "gap": 0.0099, "label": "favorito sembrado, rival sin semilla", "mean_p_fav": 0.6831, "n": 3765, "period": "validación 2018-2021"}, {"brier": 0.204684, "fav_win_rate": 0.6993, "gap": 0.0329, "label": "ambos sembrados, favorito mejor semilla", "mean_p_fav": 0.6664, "n": 725, "period": "validación 2018-2021"}, {"brier": 0.229776, "fav_win_rate": 0.6147, "gap": 0.0147, "label": "ninguno sembrado", "mean_p_fav": 0.6, "n": 3309, "period": "validación 2018-2021"}, {"brier": 0.244469, "fav_win_rate": 0.5659, "gap": 0.0088, "label": "favorito sin semilla, rival sembrado", "mean_p_fav": 0.5571, "n": 493, "period": "validación 2018-2021"}, {"brier": 0.238237, "fav_win_rate": 0.5752, "gap": 0.0159, "label": "ambos sembrados, favorito peor semilla", "mean_p_fav": 0.5593, "n": 153, "period": "validación 2018-2021"}, {"brier": 0.194531, "fav_win_rate": 0.7064, "gap": 0.0163, "label": "favorito sembrado, rival sin semilla", "mean_p_fav": 0.6901, "n": 5028, "period": "test 2022-2026"}, {"brier": 0.203003, "fav_win_rate": 0.6813, "gap": 0.0207, "label": "ambos sembrados, favorito mejor semilla", "mean_p_fav": 0.6606, "n": 1142, "period": "test 2022-2026"}, {"brier": 0.233764, "fav_win_rate": 0.6046, "gap": 0.0055, "label": "ninguno sembrado", "mean_p_fav": 0.5991, "n": 4292, "period": "test 2022-2026"}, {"brier": 0.245832, "fav_win_rate": 0.525, "gap": -0.0377, "label": "favorito sin semilla, rival sembrado", "mean_p_fav": 0.5627, "n": 581, "period": "test 2022-2026"}, {"brier": 0.236221, "fav_win_rate": 0.5369, "gap": -0.0336, "label": "ambos sembrados, favorito peor semilla", "mean_p_fav": 0.5705, "n": 244, "period": "test 2022-2026"}];
const ESG_GAP=[{"brier": 0.238237, "fav_win_rate": 0.5752, "gap": 0.0159, "label": "ambos sembrados, favorito peor", "mean_p_fav": 0.5593, "n": 153, "period": "validación 2018-2021"}, {"brier": 0.219647, "fav_win_rate": 0.6869, "gap": 0.0602, "label": "ambos sembrados, brecha 1-4", "mean_p_fav": 0.6267, "n": 297, "period": "validación 2018-2021"}, {"brier": 0.210855, "fav_win_rate": 0.6643, "gap": -0.0109, "label": "ambos sembrados, brecha 5-12", "mean_p_fav": 0.6752, "n": 286, "period": "validación 2018-2021"}, {"brier": 0.16096, "fav_win_rate": 0.7958, "gap": 0.0641, "label": "ambos sembrados, brecha 13+", "mean_p_fav": 0.7317, "n": 142, "period": "validación 2018-2021"}, {"brier": 0.236221, "fav_win_rate": 0.5369, "gap": -0.0336, "label": "ambos sembrados, favorito peor", "mean_p_fav": 0.5705, "n": 244, "period": "test 2022-2026"}, {"brier": 0.228822, "fav_win_rate": 0.6111, "gap": -0.0048, "label": "ambos sembrados, brecha 1-4", "mean_p_fav": 0.6159, "n": 432, "period": "test 2022-2026"}, {"brier": 0.200394, "fav_win_rate": 0.6882, "gap": 0.0246, "label": "ambos sembrados, brecha 5-12", "mean_p_fav": 0.6636, "n": 433, "period": "test 2022-2026"}, {"brier": 0.166814, "fav_win_rate": 0.7798, "gap": 0.0544, "label": "ambos sembrados, brecha 13+", "mean_p_fav": 0.7254, "n": 277, "period": "test 2022-2026"}];
const ESG_HEADLINE=[{"brier": 0.196988, "fav_win_rate": 0.693, "gap": 0.0099, "label": "favorito sembrado, rival sin semilla", "mean_p_fav": 0.6831, "n": 3765, "period": "validación 2018-2021"}, {"brier": 0.204684, "fav_win_rate": 0.6993, "gap": 0.0329, "label": "ambos sembrados, favorito mejor semilla", "mean_p_fav": 0.6664, "n": 725, "period": "validación 2018-2021"}, {"brier": 0.244469, "fav_win_rate": 0.5659, "gap": 0.0088, "label": "favorito sin semilla, rival sembrado", "mean_p_fav": 0.5571, "n": 493, "period": "validación 2018-2021"}, {"brier": 0.194531, "fav_win_rate": 0.7064, "gap": 0.0163, "label": "favorito sembrado, rival sin semilla", "mean_p_fav": 0.6901, "n": 5028, "period": "test 2022-2026"}, {"brier": 0.203003, "fav_win_rate": 0.6813, "gap": 0.0207, "label": "ambos sembrados, favorito mejor semilla", "mean_p_fav": 0.6606, "n": 1142, "period": "test 2022-2026"}, {"brier": 0.245832, "fav_win_rate": 0.525, "gap": -0.0377, "label": "favorito sin semilla, rival sembrado", "mean_p_fav": 0.5627, "n": 581, "period": "test 2022-2026"}];
const ESG_LABELS=["favorito sembrado, rival sin semilla", "ambos sembrados, favorito mejor semilla", "ninguno sembrado", "favorito sin semilla, rival sembrado", "ambos sembrados, favorito peor semilla"];
function analyzeEnsembleSeedGap(index=0){
  if(!Number.isInteger(index)||index<0||index>=5)
    throw new Error("categoria fuera de la tabla");
  const label=ESG_LABELS[index];
  return {index,label,
    rows:ESG_SIGNED.filter((r)=>r.label===label),
    headline:ESG_HEADLINE,gapBins:ESG_GAP};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeEnsembleSeedGap,ESG_SIGNED,
    ESG_GAP,ESG_HEADLINE};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  const signed=(x)=>((x>=0?"+":"")+fmt(x*100)+" pp");
  function render(){
    const a=analyzeEnsembleSeedGap(
      Number($("esdg-bin").value));
    const val=a.rows[0],test=a.rows[1];
    const seeded=ESG_HEADLINE[3],unseeded=ESG_HEADLINE[5];
    $("val-esdg-bin").textContent=a.label;
    $("out-esdg-main").textContent=a.label+": brecha "
      +"validacion "+signed(val.gap)+" (n="
      +val.n.toLocaleString("es-MX")+"), test "
      +signed(test.gap)+" (n="
      +test.n.toLocaleString("es-MX")+", Brier "
      +fmt(test.brier,6)+")";
    $("out-esdg-headline").textContent="test: favorito "
      +"sembrado contra rival sin semilla "
      +signed(seeded.gap)+" (n="
      +seeded.n.toLocaleString("es-MX")+", Brier "
      +fmt(seeded.brier,6)+"); favorito sin semilla "
      +"contra rival sembrado "+signed(unseeded.gap)
      +" (n="+unseeded.n.toLocaleString("es-MX")+")";
    const gap=ESG_GAP.filter(
      (r)=>r.period.startsWith("test"));
    $("out-esdg-gap").textContent="ambos sembrados, test "
      +"(brecha rival menos favorito): "
      +gap.map((r)=>r.label.replace(
        "ambos sembrados, ","")+" "
        +signed(r.gap)).join(" \u00b7 ");
    $("out-esdg-ladder").textContent=ESG_SIGNED.filter(
      (r)=>r.period.startsWith("test")).map((r)=>
      r.label+": "+signed(r.gap)).join(" \u00b7 ");
  }
  $("esdg-bin").addEventListener("input",render);
  render();
}
