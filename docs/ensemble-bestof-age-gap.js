"use strict";
/* Error del ensamble por formato x brecha de edad (ola 53).
   DATOS REALES: muestra comun ATP, pesos congelados,
   best_of y edades favorito-rival reales, sin proxy.
   Identico a crossover/ensemble_bestof_age_gap.py. */
const EBA_SIGNED=[{"age_bin": "fav 4+ joven", "brier": 0.215964, "fav_win_rate": 0.673, "format": 3, "gap": 0.0438, "label": "Bo3 fav 4+ joven", "mean_p_fav": 0.6292, "n": 1853, "period": "validación 2018-2021"}, {"age_bin": "fav 0-4 joven", "brier": 0.219786, "fav_win_rate": 0.6488, "format": 3, "gap": 0.0219, "label": "Bo3 fav 0-4 joven", "mean_p_fav": 0.6269, "n": 1495, "period": "validación 2018-2021"}, {"age_bin": "fav 0-4 viejo", "brier": 0.219981, "fav_win_rate": 0.6361, "format": 3, "gap": 0.0033, "label": "Bo3 fav 0-4 viejo", "mean_p_fav": 0.6328, "n": 1506, "period": "validación 2018-2021"}, {"age_bin": "fav 4+ viejo", "brier": 0.230745, "fav_win_rate": 0.5832, "format": 3, "gap": -0.0543, "label": "Bo3 fav 4+ viejo", "mean_p_fav": 0.6375, "n": 1857, "period": "validación 2018-2021"}, {"age_bin": "fav 4+ joven", "brier": 0.193811, "fav_win_rate": 0.7186, "format": 5, "gap": 0.0579, "label": "Bo5 fav 4+ joven", "mean_p_fav": 0.6607, "n": 462, "period": "validación 2018-2021"}, {"age_bin": "fav 0-4 joven", "brier": 0.187555, "fav_win_rate": 0.739, "format": 5, "gap": 0.0794, "label": "Bo5 fav 0-4 joven", "mean_p_fav": 0.6596, "n": 364, "period": "validación 2018-2021"}, {"age_bin": "fav 0-4 viejo", "brier": 0.178001, "fav_win_rate": 0.7481, "format": 5, "gap": 0.0815, "label": "Bo5 fav 0-4 viejo", "mean_p_fav": 0.6666, "n": 397, "period": "validación 2018-2021"}, {"age_bin": "fav 4+ viejo", "brier": 0.176789, "fav_win_rate": 0.7065, "format": 5, "gap": 0.0201, "label": "Bo5 fav 4+ viejo", "mean_p_fav": 0.6864, "n": 511, "period": "validación 2018-2021"}, {"age_bin": "fav 4+ joven", "brier": 0.204586, "fav_win_rate": 0.6884, "format": 3, "gap": 0.0413, "label": "Bo3 fav 4+ joven", "mean_p_fav": 0.6471, "n": 2481, "period": "test 2022-2026"}, {"age_bin": "fav 0-4 joven", "brier": 0.215138, "fav_win_rate": 0.6558, "format": 3, "gap": 0.0175, "label": "Bo3 fav 0-4 joven", "mean_p_fav": 0.6383, "n": 2382, "period": "test 2022-2026"}, {"age_bin": "fav 0-4 viejo", "brier": 0.228781, "fav_win_rate": 0.615, "format": 3, "gap": -0.0172, "label": "Bo3 fav 0-4 viejo", "mean_p_fav": 0.6322, "n": 2322, "period": "test 2022-2026"}, {"age_bin": "fav 4+ viejo", "brier": 0.236132, "fav_win_rate": 0.5772, "format": 3, "gap": -0.0566, "label": "Bo3 fav 4+ viejo", "mean_p_fav": 0.6338, "n": 2060, "period": "test 2022-2026"}, {"age_bin": "fav 4+ joven", "brier": 0.165575, "fav_win_rate": 0.7726, "format": 5, "gap": 0.0948, "label": "Bo5 fav 4+ joven", "mean_p_fav": 0.6778, "n": 563, "period": "test 2022-2026"}, {"age_bin": "fav 0-4 joven", "brier": 0.18506, "fav_win_rate": 0.739, "format": 5, "gap": 0.0772, "label": "Bo5 fav 0-4 joven", "mean_p_fav": 0.6618, "n": 525, "period": "test 2022-2026"}, {"age_bin": "fav 0-4 viejo", "brier": 0.192038, "fav_win_rate": 0.7006, "format": 5, "gap": 0.0351, "label": "Bo5 fav 0-4 viejo", "mean_p_fav": 0.6655, "n": 471, "period": "test 2022-2026"}, {"age_bin": "fav 4+ viejo", "brier": 0.197075, "fav_win_rate": 0.6646, "format": 5, "gap": 0.0031, "label": "Bo5 fav 4+ viejo", "mean_p_fav": 0.6615, "n": 483, "period": "test 2022-2026"}];
const EBA_BINS=[{"age_bin": "fav 4+ joven", "brier": 0.193811, "fav_win_rate": 0.7186, "format": 5, "gap": 0.0579, "label": "Bo5 fav 4+ joven", "mean_p_fav": 0.6607, "n": 462, "period": "validación 2018-2021"}, {"age_bin": "fav 0-4 joven", "brier": 0.187555, "fav_win_rate": 0.739, "format": 5, "gap": 0.0794, "label": "Bo5 fav 0-4 joven", "mean_p_fav": 0.6596, "n": 364, "period": "validación 2018-2021"}, {"age_bin": "fav 0-4 viejo", "brier": 0.178001, "fav_win_rate": 0.7481, "format": 5, "gap": 0.0815, "label": "Bo5 fav 0-4 viejo", "mean_p_fav": 0.6666, "n": 397, "period": "validación 2018-2021"}, {"age_bin": "fav 4+ viejo", "brier": 0.176789, "fav_win_rate": 0.7065, "format": 5, "gap": 0.0201, "label": "Bo5 fav 4+ viejo", "mean_p_fav": 0.6864, "n": 511, "period": "validación 2018-2021"}, {"age_bin": "fav 4+ joven", "brier": 0.165575, "fav_win_rate": 0.7726, "format": 5, "gap": 0.0948, "label": "Bo5 fav 4+ joven", "mean_p_fav": 0.6778, "n": 563, "period": "test 2022-2026"}, {"age_bin": "fav 0-4 joven", "brier": 0.18506, "fav_win_rate": 0.739, "format": 5, "gap": 0.0772, "label": "Bo5 fav 0-4 joven", "mean_p_fav": 0.6618, "n": 525, "period": "test 2022-2026"}, {"age_bin": "fav 0-4 viejo", "brier": 0.192038, "fav_win_rate": 0.7006, "format": 5, "gap": 0.0351, "label": "Bo5 fav 0-4 viejo", "mean_p_fav": 0.6655, "n": 471, "period": "test 2022-2026"}, {"age_bin": "fav 4+ viejo", "brier": 0.197075, "fav_win_rate": 0.6646, "format": 5, "gap": 0.0031, "label": "Bo5 fav 4+ viejo", "mean_p_fav": 0.6615, "n": 483, "period": "test 2022-2026"}];
const EBA_HEADLINE=[{"age_bin": "fav 4+ joven", "brier": 0.204586, "fav_win_rate": 0.6884, "format": 3, "gap": 0.0413, "label": "Bo3 fav 4+ joven", "mean_p_fav": 0.6471, "n": 2481, "period": "test 2022-2026"}, {"age_bin": "fav 0-4 joven", "brier": 0.215138, "fav_win_rate": 0.6558, "format": 3, "gap": 0.0175, "label": "Bo3 fav 0-4 joven", "mean_p_fav": 0.6383, "n": 2382, "period": "test 2022-2026"}, {"age_bin": "fav 0-4 viejo", "brier": 0.228781, "fav_win_rate": 0.615, "format": 3, "gap": -0.0172, "label": "Bo3 fav 0-4 viejo", "mean_p_fav": 0.6322, "n": 2322, "period": "test 2022-2026"}, {"age_bin": "fav 4+ viejo", "brier": 0.236132, "fav_win_rate": 0.5772, "format": 3, "gap": -0.0566, "label": "Bo3 fav 4+ viejo", "mean_p_fav": 0.6338, "n": 2060, "period": "test 2022-2026"}, {"age_bin": "fav 4+ joven", "brier": 0.165575, "fav_win_rate": 0.7726, "format": 5, "gap": 0.0948, "label": "Bo5 fav 4+ joven", "mean_p_fav": 0.6778, "n": 563, "period": "test 2022-2026"}, {"age_bin": "fav 0-4 joven", "brier": 0.18506, "fav_win_rate": 0.739, "format": 5, "gap": 0.0772, "label": "Bo5 fav 0-4 joven", "mean_p_fav": 0.6618, "n": 525, "period": "test 2022-2026"}, {"age_bin": "fav 0-4 viejo", "brier": 0.192038, "fav_win_rate": 0.7006, "format": 5, "gap": 0.0351, "label": "Bo5 fav 0-4 viejo", "mean_p_fav": 0.6655, "n": 471, "period": "test 2022-2026"}, {"age_bin": "fav 4+ viejo", "brier": 0.197075, "fav_win_rate": 0.6646, "format": 5, "gap": 0.0031, "label": "Bo5 fav 4+ viejo", "mean_p_fav": 0.6615, "n": 483, "period": "test 2022-2026"}];
const EBA_LABELS=["Bo3 fav 4+ joven", "Bo3 fav 0-4 joven", "Bo3 fav 0-4 viejo", "Bo3 fav 4+ viejo", "Bo5 fav 4+ joven", "Bo5 fav 0-4 joven", "Bo5 fav 0-4 viejo", "Bo5 fav 4+ viejo"];
function analyzeEnsembleBestofAgeGap(index=3){
  if(!Number.isInteger(index)||index<0||index>=8)
    throw new Error("celda fuera de la tabla");
  const label=EBA_LABELS[index];
  return {index,label,
    rows:EBA_SIGNED.filter((r)=>r.label===label),
    headline:EBA_HEADLINE,bins:EBA_BINS,
    signed:EBA_SIGNED};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeEnsembleBestofAgeGap,
    EBA_SIGNED,EBA_BINS,EBA_HEADLINE};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  const signed=(x)=>((x>=0?"+":"")+fmt(x*100)+" pp");
  function render(){
    const a=analyzeEnsembleBestofAgeGap(
      Number($("eba-bin").value));
    const val=a.rows.find((r)=>r.period.startsWith("val"));
    const test=a.rows.find((r)=>r.period.startsWith("test"));
    $("val-eba-bin").textContent=a.label;
    $("out-eba-main").textContent=a.label+": brecha "
      +"validacion "+signed(val.gap)+" (n="
      +val.n.toLocaleString("es-MX")+"), test "
      +signed(test.gap)+" (n="
      +test.n.toLocaleString("es-MX")+", Brier "
      +fmt(test.brier,6)+")";
    $("out-eba-headline").textContent="Bo5 en test: "
      +EBA_HEADLINE.filter((r)=>r.format===5).map((r)=>
      r.label+" "+signed(r.gap)+" (n="+r.n+")").join(" \u00b7 ");
    $("out-eba-bins").textContent="Bo3 en test: "
      +EBA_HEADLINE.filter((r)=>r.format===3).map((r)=>
      r.label+" "+signed(r.gap)+" (n="+r.n+")").join(" \u00b7 ");
    $("out-eba-ladder").textContent=EBA_SIGNED.map((r)=>
      r.period.split(" ")[0]+" "+r.label+": "
      +signed(r.gap)).join(" \u00b7 ");
  }
  $("eba-bin").addEventListener("input",render);
  render();
}
