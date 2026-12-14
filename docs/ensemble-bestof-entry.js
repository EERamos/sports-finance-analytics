"use strict";
/* Error del ensamble por formato x entrada (ola 51).
   DATOS REALES: muestra comun ATP, pesos congelados,
   best_of y entrada del favorito reales, sin proxy.
   Identico a crossover/ensemble_bestof_entry.py. */
const EBE_SIGNED=[{"label": "Bo3 directo", "format": 3, "entry": "directo", "period": "validación 2018-2021", "n": 6152, "brier": 0.220685, "fav_win_rate": 0.6378, "mean_p_fav": 0.6367, "gap": 0.0011}, {"label": "Bo3 Q", "format": 3, "entry": "Q", "period": "validación 2018-2021", "n": 243, "brier": 0.231496, "fav_win_rate": 0.6255, "mean_p_fav": 0.5645, "gap": 0.061}, {"label": "Bo3 WC", "format": 3, "entry": "WC", "period": "validación 2018-2021", "n": 190, "brier": 0.237035, "fav_win_rate": 0.5579, "mean_p_fav": 0.5871, "gap": -0.0292}, {"label": "Bo3 LL", "format": 3, "entry": "LL", "period": "validación 2018-2021", "n": 53, "brier": 0.244972, "fav_win_rate": 0.5472, "mean_p_fav": 0.5584, "gap": -0.0112}, {"label": "Bo5 directo", "format": 5, "entry": "directo", "period": "validación 2018-2021", "n": 1681, "brier": 0.182405, "fav_win_rate": 0.7287, "mean_p_fav": 0.6727, "gap": 0.056}, {"label": "Bo5 Q", "format": 5, "entry": "Q", "period": "validación 2018-2021", "n": 32, "brier": 0.220787, "fav_win_rate": 0.625, "mean_p_fav": 0.5615, "gap": 0.0635}, {"label": "Bo5 WC", "format": 5, "entry": "WC", "period": "validación 2018-2021", "n": 10, "brier": 0.254147, "fav_win_rate": 0.7, "mean_p_fav": 0.6049, "gap": 0.0951}, {"label": "Bo5 LL", "format": 5, "entry": "LL", "period": "validación 2018-2021", "n": 11, "brier": 0.235129, "fav_win_rate": 0.6364, "mean_p_fav": 0.5405, "gap": 0.0959}, {"label": "Bo3 directo", "format": 3, "entry": "directo", "period": "test 2022-2026", "n": 8390, "brier": 0.218513, "fav_win_rate": 0.6408, "mean_p_fav": 0.6437, "gap": -0.0029}, {"label": "Bo3 Q", "format": 3, "entry": "Q", "period": "test 2022-2026", "n": 330, "brier": 0.238865, "fav_win_rate": 0.6394, "mean_p_fav": 0.5616, "gap": 0.0778}, {"label": "Bo3 WC", "format": 3, "entry": "WC", "period": "test 2022-2026", "n": 279, "brier": 0.244302, "fav_win_rate": 0.5448, "mean_p_fav": 0.5979, "gap": -0.0531}, {"label": "Bo3 LL", "format": 3, "entry": "LL", "period": "test 2022-2026", "n": 82, "brier": 0.239633, "fav_win_rate": 0.5732, "mean_p_fav": 0.5749, "gap": -0.0017}, {"label": "Bo5 directo", "format": 5, "entry": "directo", "period": "test 2022-2026", "n": 1972, "brier": 0.181999, "fav_win_rate": 0.7272, "mean_p_fav": 0.6708, "gap": 0.0564}, {"label": "Bo5 Q", "format": 5, "entry": "Q", "period": "test 2022-2026", "n": 33, "brier": 0.237172, "fav_win_rate": 0.6667, "mean_p_fav": 0.5474, "gap": 0.1193}, {"label": "Bo5 WC", "format": 5, "entry": "WC", "period": "test 2022-2026", "n": 24, "brier": 0.247817, "fav_win_rate": 0.5833, "mean_p_fav": 0.5757, "gap": 0.0076}, {"label": "Bo5 LL", "format": 5, "entry": "LL", "period": "test 2022-2026", "n": 13, "brier": 0.256654, "fav_win_rate": 0.3077, "mean_p_fav": 0.5635, "gap": -0.2558}];
const EBE_BINS=[{"label": "Bo5 directo", "format": 5, "entry": "directo", "period": "validación 2018-2021", "n": 1681, "brier": 0.182405, "fav_win_rate": 0.7287, "mean_p_fav": 0.6727, "gap": 0.056}, {"label": "Bo5 Q", "format": 5, "entry": "Q", "period": "validación 2018-2021", "n": 32, "brier": 0.220787, "fav_win_rate": 0.625, "mean_p_fav": 0.5615, "gap": 0.0635}, {"label": "Bo5 WC", "format": 5, "entry": "WC", "period": "validación 2018-2021", "n": 10, "brier": 0.254147, "fav_win_rate": 0.7, "mean_p_fav": 0.6049, "gap": 0.0951}, {"label": "Bo5 LL", "format": 5, "entry": "LL", "period": "validación 2018-2021", "n": 11, "brier": 0.235129, "fav_win_rate": 0.6364, "mean_p_fav": 0.5405, "gap": 0.0959}, {"label": "Bo5 directo", "format": 5, "entry": "directo", "period": "test 2022-2026", "n": 1972, "brier": 0.181999, "fav_win_rate": 0.7272, "mean_p_fav": 0.6708, "gap": 0.0564}, {"label": "Bo5 Q", "format": 5, "entry": "Q", "period": "test 2022-2026", "n": 33, "brier": 0.237172, "fav_win_rate": 0.6667, "mean_p_fav": 0.5474, "gap": 0.1193}, {"label": "Bo5 WC", "format": 5, "entry": "WC", "period": "test 2022-2026", "n": 24, "brier": 0.247817, "fav_win_rate": 0.5833, "mean_p_fav": 0.5757, "gap": 0.0076}, {"label": "Bo5 LL", "format": 5, "entry": "LL", "period": "test 2022-2026", "n": 13, "brier": 0.256654, "fav_win_rate": 0.3077, "mean_p_fav": 0.5635, "gap": -0.2558}];
const EBE_HEADLINE=[{"label": "Bo3 directo", "format": 3, "entry": "directo", "period": "test 2022-2026", "n": 8390, "brier": 0.218513, "fav_win_rate": 0.6408, "mean_p_fav": 0.6437, "gap": -0.0029}, {"label": "Bo3 Q", "format": 3, "entry": "Q", "period": "test 2022-2026", "n": 330, "brier": 0.238865, "fav_win_rate": 0.6394, "mean_p_fav": 0.5616, "gap": 0.0778}, {"label": "Bo3 WC", "format": 3, "entry": "WC", "period": "test 2022-2026", "n": 279, "brier": 0.244302, "fav_win_rate": 0.5448, "mean_p_fav": 0.5979, "gap": -0.0531}, {"label": "Bo3 LL", "format": 3, "entry": "LL", "period": "test 2022-2026", "n": 82, "brier": 0.239633, "fav_win_rate": 0.5732, "mean_p_fav": 0.5749, "gap": -0.0017}, {"label": "Bo5 directo", "format": 5, "entry": "directo", "period": "test 2022-2026", "n": 1972, "brier": 0.181999, "fav_win_rate": 0.7272, "mean_p_fav": 0.6708, "gap": 0.0564}, {"label": "Bo5 Q", "format": 5, "entry": "Q", "period": "test 2022-2026", "n": 33, "brier": 0.237172, "fav_win_rate": 0.6667, "mean_p_fav": 0.5474, "gap": 0.1193}, {"label": "Bo5 WC", "format": 5, "entry": "WC", "period": "test 2022-2026", "n": 24, "brier": 0.247817, "fav_win_rate": 0.5833, "mean_p_fav": 0.5757, "gap": 0.0076}, {"label": "Bo5 LL", "format": 5, "entry": "LL", "period": "test 2022-2026", "n": 13, "brier": 0.256654, "fav_win_rate": 0.3077, "mean_p_fav": 0.5635, "gap": -0.2558}];
const EBE_LABELS=["Bo3 directo", "Bo3 Q", "Bo3 WC", "Bo3 LL", "Bo5 directo", "Bo5 Q", "Bo5 WC", "Bo5 LL"];
function analyzeEnsembleBestofEntry(index=5){
  if(!Number.isInteger(index)||index<0||index>=8)
    throw new Error("celda fuera de la tabla");
  const label=EBE_LABELS[index];
  return {index,label,
    rows:EBE_SIGNED.filter((r)=>r.label===label),
    headline:EBE_HEADLINE,bins:EBE_BINS,
    signed:EBE_SIGNED};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeEnsembleBestofEntry,
    EBE_SIGNED,EBE_BINS,EBE_HEADLINE};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  const signed=(x)=>((x>=0?"+":"")+fmt(x*100)+" pp");
  function render(){
    const a=analyzeEnsembleBestofEntry(
      Number($("ebe-bin").value));
    const val=a.rows.find((r)=>r.period.startsWith("val"));
    const test=a.rows.find((r)=>r.period.startsWith("test"));
    $("val-ebe-bin").textContent=a.label;
    $("out-ebe-main").textContent=a.label+": brecha "
      +"validacion "+signed(val.gap)+" (n="
      +val.n.toLocaleString("es-MX")+"), test "
      +signed(test.gap)+" (n="
      +test.n.toLocaleString("es-MX")+", Brier "
      +fmt(test.brier,6)+")";
    $("out-ebe-headline").textContent="Bo5 en test: "
      +EBE_HEADLINE.filter((r)=>r.format===5).map((r)=>
      r.label+" "+signed(r.gap)+" (n="+r.n+")").join(" \u00b7 ");
    $("out-ebe-bins").textContent="Bo3 en test: "
      +EBE_HEADLINE.filter((r)=>r.format===3).map((r)=>
      r.label+" "+signed(r.gap)+" (n="+r.n+")").join(" \u00b7 ");
    $("out-ebe-ladder").textContent=EBE_SIGNED.map((r)=>
      r.period.split(" ")[0]+" "+r.label+": "
      +signed(r.gap)).join(" \u00b7 ");
  }
  $("ebe-bin").addEventListener("input",render);
  render();
}
