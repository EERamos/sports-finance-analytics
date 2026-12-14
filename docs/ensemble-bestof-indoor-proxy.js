"use strict";
/* Error del ensamble por formato x indoor proxy (ola 57).
   DATOS REALES, proxy declarado por nombre de torneo:
   muestra comun ATP n=19.732, pesos congelados, best_of
   real. Bo5 indoor proxy: validacion n=0, test n=44
   (NextGen Finals). Identico a
   crossover/ensemble_bestof_indoor_proxy.py. */
const EBIP_SIGNED=[{"label": "Bo3 indoor proxy (nombre)", "format": 3, "indoor_proxy": true, "period": "validación 2018-2021", "n": 1500, "brier": 0.214709, "fav_win_rate": 0.6613, "mean_p_fav": 0.6349, "gap": 0.0264}, {"label": "Bo3 resto (proxy outdoor/no clasificado)", "format": 3, "indoor_proxy": false, "period": "validación 2018-2021", "n": 5211, "brier": 0.22385, "fav_win_rate": 0.6268, "mean_p_fav": 0.6309, "gap": -0.0041}, {"label": "Bo5 resto (proxy outdoor/no clasificado)", "format": 5, "indoor_proxy": false, "period": "validación 2018-2021", "n": 1734, "brier": 0.183862, "fav_win_rate": 0.7261, "mean_p_fav": 0.6694, "gap": 0.0567}, {"label": "Bo3 indoor proxy (nombre)", "format": 3, "indoor_proxy": true, "period": "test 2022-2026", "n": 1487, "brier": 0.212524, "fav_win_rate": 0.6624, "mean_p_fav": 0.6455, "gap": 0.0169}, {"label": "Bo3 resto (proxy outdoor/no clasificado)", "format": 3, "indoor_proxy": false, "period": "test 2022-2026", "n": 7758, "brier": 0.221923, "fav_win_rate": 0.6319, "mean_p_fav": 0.6367, "gap": -0.0048}, {"label": "Bo5 indoor proxy (nombre)", "format": 5, "indoor_proxy": true, "period": "test 2022-2026", "n": 44, "brier": 0.227271, "fav_win_rate": 0.6364, "mean_p_fav": 0.6221, "gap": 0.0143}, {"label": "Bo5 resto (proxy outdoor/no clasificado)", "format": 5, "indoor_proxy": false, "period": "test 2022-2026", "n": 1998, "brier": 0.183189, "fav_win_rate": 0.7237, "mean_p_fav": 0.668, "gap": 0.0557}];
const EBIP_BINS=[{"label": "Bo3 indoor proxy (nombre)", "format": 3, "indoor_proxy": true, "period": "validación 2018-2021", "n": 1500, "brier": 0.214709, "fav_win_rate": 0.6613, "mean_p_fav": 0.6349, "gap": 0.0264}, {"label": "Bo3 indoor proxy (nombre)", "format": 3, "indoor_proxy": true, "period": "test 2022-2026", "n": 1487, "brier": 0.212524, "fav_win_rate": 0.6624, "mean_p_fav": 0.6455, "gap": 0.0169}, {"label": "Bo5 indoor proxy (nombre)", "format": 5, "indoor_proxy": true, "period": "test 2022-2026", "n": 44, "brier": 0.227271, "fav_win_rate": 0.6364, "mean_p_fav": 0.6221, "gap": 0.0143}];
const EBIP_HEADLINE=[{"label": "Bo3 indoor proxy (nombre)", "format": 3, "indoor_proxy": true, "period": "test 2022-2026", "n": 1487, "brier": 0.212524, "fav_win_rate": 0.6624, "mean_p_fav": 0.6455, "gap": 0.0169}, {"label": "Bo3 resto (proxy outdoor/no clasificado)", "format": 3, "indoor_proxy": false, "period": "test 2022-2026", "n": 7758, "brier": 0.221923, "fav_win_rate": 0.6319, "mean_p_fav": 0.6367, "gap": -0.0048}, {"label": "Bo5 indoor proxy (nombre)", "format": 5, "indoor_proxy": true, "period": "test 2022-2026", "n": 44, "brier": 0.227271, "fav_win_rate": 0.6364, "mean_p_fav": 0.6221, "gap": 0.0143}, {"label": "Bo5 resto (proxy outdoor/no clasificado)", "format": 5, "indoor_proxy": false, "period": "test 2022-2026", "n": 1998, "brier": 0.183189, "fav_win_rate": 0.7237, "mean_p_fav": 0.668, "gap": 0.0557}];
const EBIP_LABELS=["Bo3 indoor proxy (nombre)", "Bo3 resto (proxy outdoor/no clasificado)", "Bo5 indoor proxy (nombre)", "Bo5 resto (proxy outdoor/no clasificado)"];
function analyzeEnsembleBestofIndoorProxy(index=0){
  if(!Number.isInteger(index)||index<0||index>=4)
    throw new Error("celda fuera de la tabla");
  const label=EBIP_LABELS[index];
  return {index,label,
    rows:EBIP_SIGNED.filter((r)=>r.label===label),
    headline:EBIP_HEADLINE,bins:EBIP_BINS,
    signed:EBIP_SIGNED};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeEnsembleBestofIndoorProxy,
    EBIP_SIGNED,EBIP_BINS,EBIP_HEADLINE};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,dec=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:dec,maximumFractionDigits:dec});
  const signed=(x)=>((x>=0?"+":"")+fmt(x*100)+" pp");
  function render(){
    const a=analyzeEnsembleBestofIndoorProxy(
      Number($("ebip-bin").value));
    const val=a.rows.find((r)=>r.period.startsWith("val"));
    const test=a.rows.find((r)=>r.period.startsWith("test"));
    $("val-ebip-bin").textContent=a.label;
    $("out-ebip-main").textContent=a.label+": brecha "
      +(val?"validacion "+signed(val.gap)+" (n="
        +val.n.toLocaleString("es-MX")+")"
        :"validacion sin partidos (n=0, celda vacia)")
      +", test "+signed(test.gap)+" (n="
      +test.n.toLocaleString("es-MX")+", Brier "
      +fmt(test.brier,6)+")";
    $("out-ebip-headline").textContent="Bo3 en test: "
      +EBIP_HEADLINE.filter((r)=>r.format===3).map((r)=>
      r.label+" "+signed(r.gap)+" (n="+r.n+")").join(" \u00b7 ");
    $("out-ebip-bins").textContent="Bo5 en test: "
      +EBIP_HEADLINE.filter((r)=>r.format===5).map((r)=>
      r.label+" "+signed(r.gap)+" (n="+r.n+")").join(" \u00b7 ");
    $("out-ebip-ladder").textContent=EBIP_SIGNED.map((r)=>
      r.period.split(" ")[0]+" "+r.label+": "
      +signed(r.gap)).join(" \u00b7 ");
  }
  $("ebip-bin").addEventListener("input",render);
  render();
}
