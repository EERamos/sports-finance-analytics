"use strict";
/* Error del ensamble por formato x superficie (ola 49).
   DATOS REALES: muestra comun ATP, pesos congelados,
   best_of y surface reales de la fuente, sin proxy.
   Identico a crossover/ensemble_bestof_surface.py. */
const EBS_SIGNED=[{"label": "Bo3 dura", "format": 3, "surface": "Hard", "period": "validación 2018-2021", "n": 4230, "brier": 0.218445, "fav_win_rate": 0.6447, "mean_p_fav": 0.638, "gap": 0.0067}, {"label": "Bo3 arcilla", "format": 3, "surface": "Clay", "period": "validación 2018-2021", "n": 1980, "brier": 0.228694, "fav_win_rate": 0.6126, "mean_p_fav": 0.6223, "gap": -0.0097}, {"label": "Bo3 hierba", "format": 3, "surface": "Grass", "period": "validación 2018-2021", "n": 501, "brier": 0.222964, "fav_win_rate": 0.6347, "mean_p_fav": 0.6163, "gap": 0.0184}, {"label": "Bo5 dura", "format": 5, "surface": "Hard", "period": "validación 2018-2021", "n": 922, "brier": 0.184617, "fav_win_rate": 0.7158, "mean_p_fav": 0.6729, "gap": 0.0429}, {"label": "Bo5 arcilla", "format": 5, "surface": "Clay", "period": "validación 2018-2021", "n": 457, "brier": 0.172873, "fav_win_rate": 0.7615, "mean_p_fav": 0.6692, "gap": 0.0923}, {"label": "Bo5 hierba", "format": 5, "surface": "Grass", "period": "validación 2018-2021", "n": 355, "brier": 0.196046, "fav_win_rate": 0.707, "mean_p_fav": 0.6607, "gap": 0.0463}, {"label": "Bo3 dura", "format": 3, "surface": "Hard", "period": "test 2022-2026", "n": 5602, "brier": 0.218473, "fav_win_rate": 0.643, "mean_p_fav": 0.6432, "gap": -0.0002}, {"label": "Bo3 arcilla", "format": 3, "surface": "Clay", "period": "test 2022-2026", "n": 2974, "brier": 0.223489, "fav_win_rate": 0.6244, "mean_p_fav": 0.632, "gap": -0.0076}, {"label": "Bo3 hierba", "format": 3, "surface": "Grass", "period": "test 2022-2026", "n": 669, "brier": 0.222955, "fav_win_rate": 0.6398, "mean_p_fav": 0.6223, "gap": 0.0175}, {"label": "Bo5 dura", "format": 5, "surface": "Hard", "period": "test 2022-2026", "n": 1042, "brier": 0.182407, "fav_win_rate": 0.7236, "mean_p_fav": 0.6746, "gap": 0.049}, {"label": "Bo5 arcilla", "format": 5, "surface": "Clay", "period": "test 2022-2026", "n": 556, "brier": 0.184655, "fav_win_rate": 0.714, "mean_p_fav": 0.6639, "gap": 0.0501}, {"label": "Bo5 hierba", "format": 5, "surface": "Grass", "period": "test 2022-2026", "n": 444, "brier": 0.187558, "fav_win_rate": 0.7275, "mean_p_fav": 0.6528, "gap": 0.0747}];
const EBS_BINS=[{"label": "Bo5 dura", "format": 5, "surface": "Hard", "period": "validación 2018-2021", "n": 922, "brier": 0.184617, "fav_win_rate": 0.7158, "mean_p_fav": 0.6729, "gap": 0.0429}, {"label": "Bo5 arcilla", "format": 5, "surface": "Clay", "period": "validación 2018-2021", "n": 457, "brier": 0.172873, "fav_win_rate": 0.7615, "mean_p_fav": 0.6692, "gap": 0.0923}, {"label": "Bo5 hierba", "format": 5, "surface": "Grass", "period": "validación 2018-2021", "n": 355, "brier": 0.196046, "fav_win_rate": 0.707, "mean_p_fav": 0.6607, "gap": 0.0463}, {"label": "Bo5 dura", "format": 5, "surface": "Hard", "period": "test 2022-2026", "n": 1042, "brier": 0.182407, "fav_win_rate": 0.7236, "mean_p_fav": 0.6746, "gap": 0.049}, {"label": "Bo5 arcilla", "format": 5, "surface": "Clay", "period": "test 2022-2026", "n": 556, "brier": 0.184655, "fav_win_rate": 0.714, "mean_p_fav": 0.6639, "gap": 0.0501}, {"label": "Bo5 hierba", "format": 5, "surface": "Grass", "period": "test 2022-2026", "n": 444, "brier": 0.187558, "fav_win_rate": 0.7275, "mean_p_fav": 0.6528, "gap": 0.0747}];
const EBS_HEADLINE=[{"label": "Bo3 dura", "format": 3, "surface": "Hard", "period": "test 2022-2026", "n": 5602, "brier": 0.218473, "fav_win_rate": 0.643, "mean_p_fav": 0.6432, "gap": -0.0002}, {"label": "Bo3 arcilla", "format": 3, "surface": "Clay", "period": "test 2022-2026", "n": 2974, "brier": 0.223489, "fav_win_rate": 0.6244, "mean_p_fav": 0.632, "gap": -0.0076}, {"label": "Bo3 hierba", "format": 3, "surface": "Grass", "period": "test 2022-2026", "n": 669, "brier": 0.222955, "fav_win_rate": 0.6398, "mean_p_fav": 0.6223, "gap": 0.0175}, {"label": "Bo5 dura", "format": 5, "surface": "Hard", "period": "test 2022-2026", "n": 1042, "brier": 0.182407, "fav_win_rate": 0.7236, "mean_p_fav": 0.6746, "gap": 0.049}, {"label": "Bo5 arcilla", "format": 5, "surface": "Clay", "period": "test 2022-2026", "n": 556, "brier": 0.184655, "fav_win_rate": 0.714, "mean_p_fav": 0.6639, "gap": 0.0501}, {"label": "Bo5 hierba", "format": 5, "surface": "Grass", "period": "test 2022-2026", "n": 444, "brier": 0.187558, "fav_win_rate": 0.7275, "mean_p_fav": 0.6528, "gap": 0.0747}];
const EBS_LABELS=["Bo3 dura","Bo3 arcilla","Bo3 hierba","Bo5 dura","Bo5 arcilla","Bo5 hierba"];
function analyzeEnsembleBestofSurface(index=5){
  if(!Number.isInteger(index)||index<0||index>=6)
    throw new Error("celda fuera de la tabla");
  const label=EBS_LABELS[index];
  return {index,label,
    rows:EBS_SIGNED.filter((r)=>r.label===label),
    headline:EBS_HEADLINE,bins:EBS_BINS,
    signed:EBS_SIGNED};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeEnsembleBestofSurface,
    EBS_SIGNED,EBS_BINS,EBS_HEADLINE};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  const signed=(x)=>((x>=0?"+":"")+fmt(x*100)+" pp");
  function render(){
    const a=analyzeEnsembleBestofSurface(
      Number($("ebsf-bin").value));
    const val=a.rows.find((r)=>r.period.startsWith("val"));
    const test=a.rows.find((r)=>r.period.startsWith("test"));
    $("val-ebsf-bin").textContent=a.label;
    $("out-ebsf-main").textContent=a.label+": brecha "
      +"validacion "+signed(val.gap)+" (n="
      +val.n.toLocaleString("es-MX")+"), test "
      +signed(test.gap)+" (n="
      +test.n.toLocaleString("es-MX")+", Brier "
      +fmt(test.brier,6)+")";
    $("out-ebsf-headline").textContent="Bo5 en test: "
      +EBS_HEADLINE.filter((r)=>r.format===5).map((r)=>
      r.label+" "+signed(r.gap)).join(" \u00b7 ");
    $("out-ebsf-bins").textContent="Bo3 en test: "
      +EBS_HEADLINE.filter((r)=>r.format===3).map((r)=>
      r.label+" "+signed(r.gap)).join(" \u00b7 ");
    $("out-ebsf-ladder").textContent=EBS_SIGNED.map((r)=>
      r.period.split(" ")[0]+" "+r.label+": "
      +signed(r.gap)).join(" \u00b7 ");
  }
  $("ebsf-bin").addEventListener("input",render);
  render();
}
