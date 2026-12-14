"use strict";
/* Error del ensamble por formato x ronda (ola 50).
   DATOS REALES: muestra comun ATP, pesos congelados,
   best_of y round reales de la fuente, sin proxy.
   Identico a crossover/ensemble_bestof_round.py. */
const EBR_SIGNED=[{"label": "Bo3 temprana", "format": 3, "round_bin": "temprana", "period": "validación 2018-2021", "n": 1042, "brier": 0.228145, "fav_win_rate": 0.6104, "mean_p_fav": 0.6222, "gap": -0.0118}, {"label": "Bo3 media", "format": 3, "round_bin": "media", "period": "validación 2018-2021", "n": 3867, "brier": 0.222036, "fav_win_rate": 0.6333, "mean_p_fav": 0.6328, "gap": 0.0005}, {"label": "Bo3 tardía", "format": 3, "round_bin": "tardía", "period": "validación 2018-2021", "n": 1406, "brier": 0.221934, "fav_win_rate": 0.6394, "mean_p_fav": 0.6319, "gap": 0.0075}, {"label": "Bo3 resto", "format": 3, "round_bin": "resto", "period": "validación 2018-2021", "n": 396, "brier": 0.202431, "fav_win_rate": 0.6919, "mean_p_fav": 0.6464, "gap": 0.0455}, {"label": "Bo5 temprana", "format": 5, "round_bin": "temprana", "period": "validación 2018-2021", "n": 1246, "brier": 0.187711, "fav_win_rate": 0.7191, "mean_p_fav": 0.6627, "gap": 0.0564}, {"label": "Bo5 media", "format": 5, "round_bin": "media", "period": "validación 2018-2021", "n": 346, "brier": 0.172269, "fav_win_rate": 0.7514, "mean_p_fav": 0.6891, "gap": 0.0623}, {"label": "Bo5 tardía", "format": 5, "round_bin": "tardía", "period": "validación 2018-2021", "n": 105, "brier": 0.175366, "fav_win_rate": 0.7333, "mean_p_fav": 0.6845, "gap": 0.0488}, {"label": "Bo5 resto", "format": 5, "round_bin": "resto", "period": "validación 2018-2021", "n": 37, "brier": 0.186748, "fav_win_rate": 0.7027, "mean_p_fav": 0.667, "gap": 0.0357}, {"label": "Bo3 temprana", "format": 3, "round_bin": "temprana", "period": "test 2022-2026", "n": 1889, "brier": 0.22755, "fav_win_rate": 0.6226, "mean_p_fav": 0.6323, "gap": -0.0097}, {"label": "Bo3 media", "format": 3, "round_bin": "media", "period": "test 2022-2026", "n": 4993, "brier": 0.219131, "fav_win_rate": 0.6399, "mean_p_fav": 0.6387, "gap": 0.0012}, {"label": "Bo3 tardía", "format": 3, "round_bin": "tardía", "period": "test 2022-2026", "n": 1782, "brier": 0.217197, "fav_win_rate": 0.6431, "mean_p_fav": 0.64, "gap": 0.0031}, {"label": "Bo3 resto", "format": 3, "round_bin": "resto", "period": "test 2022-2026", "n": 581, "brier": 0.218056, "fav_win_rate": 0.6368, "mean_p_fav": 0.6464, "gap": -0.0096}, {"label": "Bo5 temprana", "format": 5, "round_bin": "temprana", "period": "test 2022-2026", "n": 1458, "brier": 0.190521, "fav_win_rate": 0.7058, "mean_p_fav": 0.6647, "gap": 0.0411}, {"label": "Bo5 media", "format": 5, "round_bin": "media", "period": "test 2022-2026", "n": 418, "brier": 0.161888, "fav_win_rate": 0.7823, "mean_p_fav": 0.6815, "gap": 0.1008}, {"label": "Bo5 tardía", "format": 5, "round_bin": "tardía", "period": "test 2022-2026", "n": 134, "brier": 0.173933, "fav_win_rate": 0.7239, "mean_p_fav": 0.6585, "gap": 0.0654}, {"label": "Bo5 resto", "format": 5, "round_bin": "resto", "period": "test 2022-2026", "n": 32, "brier": 0.22679, "fav_win_rate": 0.6562, "mean_p_fav": 0.6191, "gap": 0.0371}];
const EBR_BINS=[{"label": "Bo5 temprana", "format": 5, "round_bin": "temprana", "period": "validación 2018-2021", "n": 1246, "brier": 0.187711, "fav_win_rate": 0.7191, "mean_p_fav": 0.6627, "gap": 0.0564}, {"label": "Bo5 media", "format": 5, "round_bin": "media", "period": "validación 2018-2021", "n": 346, "brier": 0.172269, "fav_win_rate": 0.7514, "mean_p_fav": 0.6891, "gap": 0.0623}, {"label": "Bo5 tardía", "format": 5, "round_bin": "tardía", "period": "validación 2018-2021", "n": 105, "brier": 0.175366, "fav_win_rate": 0.7333, "mean_p_fav": 0.6845, "gap": 0.0488}, {"label": "Bo5 resto", "format": 5, "round_bin": "resto", "period": "validación 2018-2021", "n": 37, "brier": 0.186748, "fav_win_rate": 0.7027, "mean_p_fav": 0.667, "gap": 0.0357}, {"label": "Bo5 temprana", "format": 5, "round_bin": "temprana", "period": "test 2022-2026", "n": 1458, "brier": 0.190521, "fav_win_rate": 0.7058, "mean_p_fav": 0.6647, "gap": 0.0411}, {"label": "Bo5 media", "format": 5, "round_bin": "media", "period": "test 2022-2026", "n": 418, "brier": 0.161888, "fav_win_rate": 0.7823, "mean_p_fav": 0.6815, "gap": 0.1008}, {"label": "Bo5 tardía", "format": 5, "round_bin": "tardía", "period": "test 2022-2026", "n": 134, "brier": 0.173933, "fav_win_rate": 0.7239, "mean_p_fav": 0.6585, "gap": 0.0654}, {"label": "Bo5 resto", "format": 5, "round_bin": "resto", "period": "test 2022-2026", "n": 32, "brier": 0.22679, "fav_win_rate": 0.6562, "mean_p_fav": 0.6191, "gap": 0.0371}];
const EBR_HEADLINE=[{"label": "Bo3 temprana", "format": 3, "round_bin": "temprana", "period": "test 2022-2026", "n": 1889, "brier": 0.22755, "fav_win_rate": 0.6226, "mean_p_fav": 0.6323, "gap": -0.0097}, {"label": "Bo3 media", "format": 3, "round_bin": "media", "period": "test 2022-2026", "n": 4993, "brier": 0.219131, "fav_win_rate": 0.6399, "mean_p_fav": 0.6387, "gap": 0.0012}, {"label": "Bo3 tardía", "format": 3, "round_bin": "tardía", "period": "test 2022-2026", "n": 1782, "brier": 0.217197, "fav_win_rate": 0.6431, "mean_p_fav": 0.64, "gap": 0.0031}, {"label": "Bo3 resto", "format": 3, "round_bin": "resto", "period": "test 2022-2026", "n": 581, "brier": 0.218056, "fav_win_rate": 0.6368, "mean_p_fav": 0.6464, "gap": -0.0096}, {"label": "Bo5 temprana", "format": 5, "round_bin": "temprana", "period": "test 2022-2026", "n": 1458, "brier": 0.190521, "fav_win_rate": 0.7058, "mean_p_fav": 0.6647, "gap": 0.0411}, {"label": "Bo5 media", "format": 5, "round_bin": "media", "period": "test 2022-2026", "n": 418, "brier": 0.161888, "fav_win_rate": 0.7823, "mean_p_fav": 0.6815, "gap": 0.1008}, {"label": "Bo5 tardía", "format": 5, "round_bin": "tardía", "period": "test 2022-2026", "n": 134, "brier": 0.173933, "fav_win_rate": 0.7239, "mean_p_fav": 0.6585, "gap": 0.0654}, {"label": "Bo5 resto", "format": 5, "round_bin": "resto", "period": "test 2022-2026", "n": 32, "brier": 0.22679, "fav_win_rate": 0.6562, "mean_p_fav": 0.6191, "gap": 0.0371}];
const EBR_LABELS=["Bo3 temprana", "Bo3 media", "Bo3 tardía", "Bo3 resto", "Bo5 temprana", "Bo5 media", "Bo5 tardía", "Bo5 resto"];
function analyzeEnsembleBestofRound(index=5){
  if(!Number.isInteger(index)||index<0||index>=8)
    throw new Error("celda fuera de la tabla");
  const label=EBR_LABELS[index];
  return {index,label,
    rows:EBR_SIGNED.filter((r)=>r.label===label),
    headline:EBR_HEADLINE,bins:EBR_BINS,
    signed:EBR_SIGNED};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeEnsembleBestofRound,
    EBR_SIGNED,EBR_BINS,EBR_HEADLINE};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  const signed=(x)=>((x>=0?"+":"")+fmt(x*100)+" pp");
  function render(){
    const a=analyzeEnsembleBestofRound(
      Number($("ebr-bin").value));
    const val=a.rows.find((r)=>r.period.startsWith("val"));
    const test=a.rows.find((r)=>r.period.startsWith("test"));
    $("val-ebr-bin").textContent=a.label;
    $("out-ebr-main").textContent=a.label+": brecha "
      +"validacion "+signed(val.gap)+" (n="
      +val.n.toLocaleString("es-MX")+"), test "
      +signed(test.gap)+" (n="
      +test.n.toLocaleString("es-MX")+", Brier "
      +fmt(test.brier,6)+")";
    $("out-ebr-headline").textContent="Bo5 en test: "
      +EBR_HEADLINE.filter((r)=>r.format===5).map((r)=>
      r.label+" "+signed(r.gap)).join(" \u00b7 ");
    $("out-ebr-bins").textContent="Bo3 en test: "
      +EBR_HEADLINE.filter((r)=>r.format===3).map((r)=>
      r.label+" "+signed(r.gap)).join(" \u00b7 ");
    $("out-ebr-ladder").textContent=EBR_SIGNED.map((r)=>
      r.period.split(" ")[0]+" "+r.label+": "
      +signed(r.gap)).join(" \u00b7 ");
  }
  $("ebr-bin").addEventListener("input",render);
  render();
}
