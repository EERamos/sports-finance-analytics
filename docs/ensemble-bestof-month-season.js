"use strict";
/* Error del ensamble por formato x mes/temporada (ola 58).
   DATOS REALES: muestra comun ATP n=19.732, pesos
   congelados, best_of real, temporada = trimestre del
   inicio del torneo (tourney_date). Bo5 oct-dic:
   validacion n=0, test n=44 (NextGen). Identico a
   crossover/ensemble_bestof_month_season.py. */
const EBMS_SIGNED=[{"brier": 0.224783, "fav_win_rate": 0.6282, "format": 3, "gap": -0.0065, "label": "Bo3 ene-mar", "mean_p_fav": 0.6347, "n": 2071, "period": "validación 2018-2021", "season": "ene-mar"}, {"brier": 0.222469, "fav_win_rate": 0.6311, "format": 3, "gap": 0.0035, "label": "Bo3 abr-jun", "mean_p_fav": 0.6276, "n": 1610, "period": "validación 2018-2021", "season": "abr-jun"}, {"brier": 0.227473, "fav_win_rate": 0.6145, "format": 3, "gap": -0.0103, "label": "Bo3 jul-sep", "mean_p_fav": 0.6248, "n": 1743, "period": "validación 2018-2021", "season": "jul-sep"}, {"brier": 0.208514, "fav_win_rate": 0.676, "format": 3, "gap": 0.0342, "label": "Bo3 oct-dic", "mean_p_fav": 0.6418, "n": 1287, "period": "validación 2018-2021", "season": "oct-dic"}, {"brier": 0.179585, "fav_win_rate": 0.719, "format": 5, "gap": 0.0393, "label": "Bo5 ene-mar", "mean_p_fav": 0.6797, "n": 459, "period": "validación 2018-2021", "season": "ene-mar"}, {"brier": 0.175618, "fav_win_rate": 0.7575, "format": 5, "gap": 0.093, "label": "Bo5 abr-jun", "mean_p_fav": 0.6645, "n": 466, "period": "validación 2018-2021", "season": "abr-jun"}, {"brier": 0.191037, "fav_win_rate": 0.712, "format": 5, "gap": 0.0456, "label": "Bo5 jul-sep", "mean_p_fav": 0.6664, "n": 809, "period": "validación 2018-2021", "season": "jul-sep"}, {"brier": 0.218124, "fav_win_rate": 0.6445, "format": 3, "gap": 0.0023, "label": "Bo3 ene-mar", "mean_p_fav": 0.6422, "n": 3215, "period": "test 2022-2026", "season": "ene-mar"}, {"brier": 0.220153, "fav_win_rate": 0.6393, "format": 3, "gap": 0.0045, "label": "Bo3 abr-jun", "mean_p_fav": 0.6348, "n": 2498, "period": "test 2022-2026", "season": "abr-jun"}, {"brier": 0.226756, "fav_win_rate": 0.6139, "format": 3, "gap": -0.017, "label": "Bo3 jul-sep", "mean_p_fav": 0.6309, "n": 2111, "period": "test 2022-2026", "season": "jul-sep"}, {"brier": 0.216612, "fav_win_rate": 0.6488, "format": 3, "gap": 0.0032, "label": "Bo3 oct-dic", "mean_p_fav": 0.6456, "n": 1421, "period": "test 2022-2026", "season": "oct-dic"}, {"brier": 0.178289, "fav_win_rate": 0.7396, "format": 5, "gap": 0.0622, "label": "Bo5 ene-mar", "mean_p_fav": 0.6774, "n": 553, "period": "test 2022-2026", "season": "ene-mar"}, {"brier": 0.186051, "fav_win_rate": 0.7213, "format": 5, "gap": 0.0603, "label": "Bo5 abr-jun", "mean_p_fav": 0.661, "n": 775, "period": "test 2022-2026", "season": "abr-jun"}, {"brier": 0.183925, "fav_win_rate": 0.7134, "format": 5, "gap": 0.0451, "label": "Bo5 jul-sep", "mean_p_fav": 0.6683, "n": 670, "period": "test 2022-2026", "season": "jul-sep"}, {"brier": 0.227271, "fav_win_rate": 0.6364, "format": 5, "gap": 0.0143, "label": "Bo5 oct-dic", "mean_p_fav": 0.6221, "n": 44, "period": "test 2022-2026", "season": "oct-dic"}];
const EBMS_BINS=[{"brier": 0.179585, "fav_win_rate": 0.719, "format": 5, "gap": 0.0393, "label": "Bo5 ene-mar", "mean_p_fav": 0.6797, "n": 459, "period": "validación 2018-2021", "season": "ene-mar"}, {"brier": 0.175618, "fav_win_rate": 0.7575, "format": 5, "gap": 0.093, "label": "Bo5 abr-jun", "mean_p_fav": 0.6645, "n": 466, "period": "validación 2018-2021", "season": "abr-jun"}, {"brier": 0.191037, "fav_win_rate": 0.712, "format": 5, "gap": 0.0456, "label": "Bo5 jul-sep", "mean_p_fav": 0.6664, "n": 809, "period": "validación 2018-2021", "season": "jul-sep"}, {"brier": 0.178289, "fav_win_rate": 0.7396, "format": 5, "gap": 0.0622, "label": "Bo5 ene-mar", "mean_p_fav": 0.6774, "n": 553, "period": "test 2022-2026", "season": "ene-mar"}, {"brier": 0.186051, "fav_win_rate": 0.7213, "format": 5, "gap": 0.0603, "label": "Bo5 abr-jun", "mean_p_fav": 0.661, "n": 775, "period": "test 2022-2026", "season": "abr-jun"}, {"brier": 0.183925, "fav_win_rate": 0.7134, "format": 5, "gap": 0.0451, "label": "Bo5 jul-sep", "mean_p_fav": 0.6683, "n": 670, "period": "test 2022-2026", "season": "jul-sep"}, {"brier": 0.227271, "fav_win_rate": 0.6364, "format": 5, "gap": 0.0143, "label": "Bo5 oct-dic", "mean_p_fav": 0.6221, "n": 44, "period": "test 2022-2026", "season": "oct-dic"}];
const EBMS_HEADLINE=[{"brier": 0.218124, "fav_win_rate": 0.6445, "format": 3, "gap": 0.0023, "label": "Bo3 ene-mar", "mean_p_fav": 0.6422, "n": 3215, "period": "test 2022-2026", "season": "ene-mar"}, {"brier": 0.220153, "fav_win_rate": 0.6393, "format": 3, "gap": 0.0045, "label": "Bo3 abr-jun", "mean_p_fav": 0.6348, "n": 2498, "period": "test 2022-2026", "season": "abr-jun"}, {"brier": 0.226756, "fav_win_rate": 0.6139, "format": 3, "gap": -0.017, "label": "Bo3 jul-sep", "mean_p_fav": 0.6309, "n": 2111, "period": "test 2022-2026", "season": "jul-sep"}, {"brier": 0.216612, "fav_win_rate": 0.6488, "format": 3, "gap": 0.0032, "label": "Bo3 oct-dic", "mean_p_fav": 0.6456, "n": 1421, "period": "test 2022-2026", "season": "oct-dic"}, {"brier": 0.178289, "fav_win_rate": 0.7396, "format": 5, "gap": 0.0622, "label": "Bo5 ene-mar", "mean_p_fav": 0.6774, "n": 553, "period": "test 2022-2026", "season": "ene-mar"}, {"brier": 0.186051, "fav_win_rate": 0.7213, "format": 5, "gap": 0.0603, "label": "Bo5 abr-jun", "mean_p_fav": 0.661, "n": 775, "period": "test 2022-2026", "season": "abr-jun"}, {"brier": 0.183925, "fav_win_rate": 0.7134, "format": 5, "gap": 0.0451, "label": "Bo5 jul-sep", "mean_p_fav": 0.6683, "n": 670, "period": "test 2022-2026", "season": "jul-sep"}, {"brier": 0.227271, "fav_win_rate": 0.6364, "format": 5, "gap": 0.0143, "label": "Bo5 oct-dic", "mean_p_fav": 0.6221, "n": 44, "period": "test 2022-2026", "season": "oct-dic"}];
const EBMS_LABELS=["Bo3 ene-mar", "Bo3 abr-jun", "Bo3 jul-sep", "Bo3 oct-dic", "Bo5 ene-mar", "Bo5 abr-jun", "Bo5 jul-sep", "Bo5 oct-dic"];
function analyzeEnsembleBestofMonthSeason(index=0){
  if(!Number.isInteger(index)||index<0||index>=8)
    throw new Error("celda fuera de la tabla");
  const label=EBMS_LABELS[index];
  return {index,label,
    rows:EBMS_SIGNED.filter((r)=>r.label===label),
    headline:EBMS_HEADLINE,bins:EBMS_BINS,
    signed:EBMS_SIGNED};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeEnsembleBestofMonthSeason,
    EBMS_SIGNED,EBMS_BINS,EBMS_HEADLINE};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,dec=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:dec,maximumFractionDigits:dec});
  const signed=(x)=>((x>=0?"+":"")+fmt(x*100)+" pp");
  function render(){
    const a=analyzeEnsembleBestofMonthSeason(
      Number($("ebms-bin").value));
    const val=a.rows.find((r)=>r.period.startsWith("val"));
    const test=a.rows.find((r)=>r.period.startsWith("test"));
    $("val-ebms-bin").textContent=a.label;
    $("out-ebms-main").textContent=a.label+": brecha "
      +(val?"validacion "+signed(val.gap)+" (n="
        +val.n.toLocaleString("es-MX")+")"
        :"validacion sin partidos (n=0, celda vacia)")
      +", test "+signed(test.gap)+" (n="
      +test.n.toLocaleString("es-MX")+", Brier "
      +fmt(test.brier,6)+")";
    $("out-ebms-headline").textContent="Bo5 en test: "
      +EBMS_HEADLINE.filter((r)=>r.format===5).map((r)=>
      r.label+" "+signed(r.gap)+" (n="+r.n+")").join(" \u00b7 ");
    $("out-ebms-bins").textContent="Bo3 en test: "
      +EBMS_HEADLINE.filter((r)=>r.format===3).map((r)=>
      r.label+" "+signed(r.gap)+" (n="+r.n+")").join(" \u00b7 ");
    $("out-ebms-ladder").textContent=EBMS_SIGNED.map((r)=>
      r.period.split(" ")[0]+" "+r.label+": "
      +signed(r.gap)).join(" \u00b7 ");
  }
  $("ebms-bin").addEventListener("input",render);
  render();
}
