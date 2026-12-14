"use strict";
/* Deriva del ensamble por superficie x año (ola 37).
   DATOS REALES: muestra comun ATP, pesos congelados,
   brecha del favorito por superficie x año. Identico a
   crossover/ensemble_drift_surface_year.py. */
const EDSY_ROWS=[{"brier": 0.213414, "ece_fav": 0.030632, "fav_win_rate": 0.6516, "gap": 0.0075, "label": "Dura", "mean_p_fav": 0.6441, "n": 1487, "surface": "Hard", "year": 2018}, {"brier": 0.216009, "ece_fav": 0.019563, "fav_win_rate": 0.6464, "gap": 0.0037, "label": "Dura", "mean_p_fav": 0.6427, "n": 1397, "surface": "Hard", "year": 2019}, {"brier": 0.205746, "ece_fav": 0.034429, "fav_win_rate": 0.6817, "gap": 0.0344, "label": "Dura", "mean_p_fav": 0.6473, "n": 886, "surface": "Hard", "year": 2020}, {"brier": 0.211894, "ece_fav": 0.016104, "fav_win_rate": 0.6592, "gap": 0.0151, "label": "Dura", "mean_p_fav": 0.6441, "n": 1382, "surface": "Hard", "year": 2021}, {"brier": 0.209682, "ece_fav": 0.022205, "fav_win_rate": 0.6638, "gap": 0.0181, "label": "Dura", "mean_p_fav": 0.6457, "n": 1532, "surface": "Hard", "year": 2022}, {"brier": 0.214292, "ece_fav": 0.008768, "fav_win_rate": 0.6518, "gap": 0.0029, "label": "Dura", "mean_p_fav": 0.6489, "n": 1433, "surface": "Hard", "year": 2023}, {"brier": 0.212756, "ece_fav": 0.018862, "fav_win_rate": 0.6479, "gap": -0.0007, "label": "Dura", "mean_p_fav": 0.6486, "n": 1579, "surface": "Hard", "year": 2024}, {"brier": 0.216122, "ece_fav": 0.006817, "fav_win_rate": 0.6492, "gap": 0.0017, "label": "Dura", "mean_p_fav": 0.6475, "n": 1468, "surface": "Hard", "year": 2025}, {"brier": 0.209546, "ece_fav": 0.029876, "fav_win_rate": 0.6788, "gap": 0.0258, "label": "Dura", "mean_p_fav": 0.653, "n": 632, "surface": "Hard", "year": 2026}, {"brier": 0.220365, "ece_fav": 0.030049, "fav_win_rate": 0.6329, "gap": 0.0008, "label": "Arcilla", "mean_p_fav": 0.6321, "n": 741, "surface": "Clay", "year": 2018}, {"brier": 0.219569, "ece_fav": 0.011309, "fav_win_rate": 0.6338, "gap": 0.0084, "label": "Arcilla", "mean_p_fav": 0.6254, "n": 699, "surface": "Clay", "year": 2019}, {"brier": 0.217732, "ece_fav": 0.057225, "fav_win_rate": 0.6461, "gap": 0.0105, "label": "Arcilla", "mean_p_fav": 0.6356, "n": 308, "surface": "Clay", "year": 2020}, {"brier": 0.214786, "ece_fav": 0.025399, "fav_win_rate": 0.6531, "gap": 0.0193, "label": "Arcilla", "mean_p_fav": 0.6338, "n": 689, "surface": "Clay", "year": 2021}, {"brier": 0.215776, "ece_fav": 0.029272, "fav_win_rate": 0.6444, "gap": 0.0107, "label": "Arcilla", "mean_p_fav": 0.6337, "n": 703, "surface": "Clay", "year": 2022}, {"brier": 0.217899, "ece_fav": 0.032521, "fav_win_rate": 0.626, "gap": -0.0099, "label": "Arcilla", "mean_p_fav": 0.6359, "n": 746, "surface": "Clay", "year": 2023}, {"brier": 0.213515, "ece_fav": 0.019308, "fav_win_rate": 0.648, "gap": 0.0089, "label": "Arcilla", "mean_p_fav": 0.6391, "n": 804, "surface": "Clay", "year": 2024}, {"brier": 0.219912, "ece_fav": 0.020176, "fav_win_rate": 0.6406, "gap": 0.0037, "label": "Arcilla", "mean_p_fav": 0.6369, "n": 690, "surface": "Clay", "year": 2025}, {"brier": 0.220913, "ece_fav": 0.026522, "fav_win_rate": 0.632, "gap": -0.0081, "label": "Arcilla", "mean_p_fav": 0.6401, "n": 587, "surface": "Clay", "year": 2026}, {"brier": 0.218803, "ece_fav": 0.029883, "fav_win_rate": 0.6379, "gap": 0.0019, "label": "Hierba", "mean_p_fav": 0.636, "n": 290, "surface": "Grass", "year": 2018}, {"brier": 0.211528, "ece_fav": 0.027944, "fav_win_rate": 0.6623, "gap": 0.0258, "label": "Hierba", "mean_p_fav": 0.6365, "n": 302, "surface": "Grass", "year": 2019}, {"brier": 0.204421, "ece_fav": 0.065671, "fav_win_rate": 0.697, "gap": 0.0657, "label": "Hierba", "mean_p_fav": 0.6313, "n": 264, "surface": "Grass", "year": 2021}, {"brier": 0.204031, "ece_fav": 0.057655, "fav_win_rate": 0.675, "gap": 0.0437, "label": "Hierba", "mean_p_fav": 0.6313, "n": 280, "surface": "Grass", "year": 2022}, {"brier": 0.214461, "ece_fav": 0.045126, "fav_win_rate": 0.6761, "gap": 0.0452, "label": "Hierba", "mean_p_fav": 0.6309, "n": 284, "surface": "Grass", "year": 2023}, {"brier": 0.206774, "ece_fav": 0.024353, "fav_win_rate": 0.6595, "gap": 0.0244, "label": "Hierba", "mean_p_fav": 0.6351, "n": 279, "surface": "Grass", "year": 2024}, {"brier": 0.210025, "ece_fav": 0.051825, "fav_win_rate": 0.6889, "gap": 0.0481, "label": "Hierba", "mean_p_fav": 0.6408, "n": 270, "surface": "Grass", "year": 2025}];
const EDSY_POOLED=[{"brier": 0.212391, "fav_win_rate": 0.6574, "gap": 0.0131, "label": "Dura", "mean_p_fav": 0.6443, "n": 5152, "period": "validación 2018-2021", "surface": "Hard"}, {"brier": 0.212817, "fav_win_rate": 0.6556, "gap": 0.0074, "label": "Dura", "mean_p_fav": 0.6482, "n": 6644, "period": "test 2022-2026", "surface": "Hard"}, {"brier": 0.218227, "fav_win_rate": 0.6405, "gap": 0.0094, "label": "Arcilla", "mean_p_fav": 0.6311, "n": 2437, "period": "validación 2018-2021", "surface": "Clay"}, {"brier": 0.217372, "fav_win_rate": 0.6385, "gap": 0.0014, "label": "Arcilla", "mean_p_fav": 0.6371, "n": 3530, "period": "test 2022-2026", "surface": "Clay"}, {"brier": 0.211801, "fav_win_rate": 0.6647, "gap": 0.03, "label": "Hierba", "mean_p_fav": 0.6347, "n": 856, "period": "validación 2018-2021", "surface": "Grass"}, {"brier": 0.208834, "fav_win_rate": 0.6748, "gap": 0.0403, "label": "Hierba", "mean_p_fav": 0.6345, "n": 1113, "period": "test 2022-2026", "surface": "Grass"}];
const EDSY_DRIFTS={"Clay": {"mean_gap": 0.00655, "n_years": 8, "r": -0.1596, "se_pp": 0.141277, "slope_pp_per_year": -0.055952, "t": -0.396, "weighted_mean_gap": 0.006104, "weighted_slope_pp_per_year": -0.045067, "years": "2018-2025"}, "Grass": {"mean_gap": 0.0364, "n_years": 7, "r": 0.5036, "se_pp": 0.312092, "slope_pp_per_year": 0.406812, "t": 1.3035, "weighted_mean_gap": 0.035833, "weighted_slope_pp_per_year": 0.417024, "years": "2018-2025"}, "Hard": {"mean_gap": 0.010337, "n_years": 8, "r": -0.3826, "se_pp": 0.180876, "slope_pp_per_year": -0.183452, "t": -1.0142, "weighted_mean_gap": 0.009042, "weighted_slope_pp_per_year": -0.154541, "years": "2018-2025"}};
const EDSY_SURFACES=[["Hard","Dura"],["Clay","Arcilla"],
  ["Grass","Hierba"]];
function analyzeEnsembleDriftSurfaceYear(index=2){
  if(!Number.isInteger(index)||index<0||index>=3)
    throw new Error("superficie fuera de la tabla");
  const [surface,label]=EDSY_SURFACES[index];
  return {index,surface,label,
    rows:EDSY_ROWS.filter((r)=>r.surface===surface),
    drift:EDSY_DRIFTS[surface],
    pooled:EDSY_POOLED.filter((r)=>r.surface===surface)};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeEnsembleDriftSurfaceYear,EDSY_ROWS,
    EDSY_POOLED,EDSY_DRIFTS};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  const signed=(x)=>((x>=0?"+":"")+fmt(x*100)+" pp");
  function render(){
    const a=analyzeEnsembleDriftSurfaceYear(
      Number($("edsy-surface").value));
    const last=a.rows[a.rows.length-1];
    $("val-edsy-surface").textContent=a.label
      +" (último año "+last.year+", n="
      +last.n.toLocaleString("es-MX")+")";
    $("out-edsy-main").textContent=a.label+": brecha "
      +"validación "+signed(a.pooled[0].gap)+" (n="
      +a.pooled[0].n.toLocaleString("es-MX")
      +"), test "+signed(a.pooled[1].gap)+" (n="
      +a.pooled[1].n.toLocaleString("es-MX")+")";
    $("out-edsy-drift").textContent="deriva 2018-2025: "
      +fmt(a.drift.slope_pp_per_year,3)+" pp/año (EE "
      +fmt(a.drift.se_pp,3)+", t="+fmt(a.drift.t)+", "
      +a.drift.n_years+" años); dura "
      +fmt(EDSY_DRIFTS.Hard.slope_pp_per_year,3)
      +", arcilla "+fmt(EDSY_DRIFTS.Clay.slope_pp_per_year,3)
      +", hierba "+fmt(EDSY_DRIFTS.Grass.slope_pp_per_year,3)
      +" pp/año";
    $("out-edsy-last").textContent="último año "+last.year
      +": favorito gana "+fmt(last.fav_win_rate*100,1)
      +" %; predicho "+fmt(last.mean_p_fav*100,1)
      +" %; brecha "+signed(last.gap)+", Brier "
      +fmt(last.brier,6);
    $("out-edsy-ladder").textContent=a.rows.map((x)=>
      x.year+": "+signed(x.gap)).join(" \u00b7 ");
  }
  $("edsy-surface").addEventListener("input",render);
  render();
}
