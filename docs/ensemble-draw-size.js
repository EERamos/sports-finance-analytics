"use strict";
/* Error del ensamble por tamano del cuadro (ola 45).
   DATOS REALES: muestra comun ATP, pesos congelados,
   campo draw_size verificado (128/96/64/48-56/32/28,
   resto 24 o menos; 96, 48-56 y 28 solo en test).
   Identico a crossover/ensemble_draw_size.py. */
const EDS_SIGNED=[{"label": "128", "period": "validación 2018-2021", "n": 2227, "brier": 0.19521, "fav_win_rate": 0.6965, "mean_p_fav": 0.6658, "gap": 0.0307}, {"label": "64", "period": "validación 2018-2021", "n": 1753, "brier": 0.213746, "fav_win_rate": 0.6537, "mean_p_fav": 0.6456, "gap": 0.0081}, {"label": "32", "period": "validación 2018-2021", "n": 3993, "brier": 0.225851, "fav_win_rate": 0.6251, "mean_p_fav": 0.621, "gap": 0.0041}, {"label": "resto (24 o menos)", "period": "validación 2018-2021", "n": 472, "brier": 0.203618, "fav_win_rate": 0.6864, "mean_p_fav": 0.6494, "gap": 0.037}, {"label": "128", "period": "test 2022-2026", "n": 2967, "brier": 0.194074, "fav_win_rate": 0.7014, "mean_p_fav": 0.6627, "gap": 0.0387}, {"label": "96", "period": "test 2022-2026", "n": 1059, "brier": 0.224627, "fav_win_rate": 0.6261, "mean_p_fav": 0.6536, "gap": -0.0275}, {"label": "64", "period": "test 2022-2026", "n": 1114, "brier": 0.217506, "fav_win_rate": 0.6364, "mean_p_fav": 0.6404, "gap": -0.004}, {"label": "48-56", "period": "test 2022-2026", "n": 303, "brier": 0.211008, "fav_win_rate": 0.6832, "mean_p_fav": 0.6388, "gap": 0.0444}, {"label": "32", "period": "test 2022-2026", "n": 4130, "brier": 0.220062, "fav_win_rate": 0.6346, "mean_p_fav": 0.6348, "gap": -0.0002}, {"label": "28", "period": "test 2022-2026", "n": 1049, "brier": 0.229524, "fav_win_rate": 0.6235, "mean_p_fav": 0.6151, "gap": 0.0084}, {"label": "resto (24 o menos)", "period": "test 2022-2026", "n": 665, "brier": 0.216764, "fav_win_rate": 0.6406, "mean_p_fav": 0.6453, "gap": -0.0047}];
const EDS_BINS=[{"label": "grande (96+128)", "period": "validación 2018-2021", "n": 2227, "brier": 0.19521, "fav_win_rate": 0.6965, "mean_p_fav": 0.6658, "gap": 0.0307}, {"label": "mediano (48-64)", "period": "validación 2018-2021", "n": 1753, "brier": 0.213746, "fav_win_rate": 0.6537, "mean_p_fav": 0.6456, "gap": 0.0081}, {"label": "chico (28+32)", "period": "validación 2018-2021", "n": 3993, "brier": 0.225851, "fav_win_rate": 0.6251, "mean_p_fav": 0.621, "gap": 0.0041}, {"label": "resto (24 o menos)", "period": "validación 2018-2021", "n": 472, "brier": 0.203618, "fav_win_rate": 0.6864, "mean_p_fav": 0.6494, "gap": 0.037}, {"label": "grande (96+128)", "period": "test 2022-2026", "n": 4026, "brier": 0.202111, "fav_win_rate": 0.6816, "mean_p_fav": 0.6603, "gap": 0.0213}, {"label": "mediano (48-64)", "period": "test 2022-2026", "n": 1417, "brier": 0.216117, "fav_win_rate": 0.6464, "mean_p_fav": 0.6401, "gap": 0.0063}, {"label": "chico (28+32)", "period": "test 2022-2026", "n": 5179, "brier": 0.221979, "fav_win_rate": 0.6324, "mean_p_fav": 0.6308, "gap": 0.0016}, {"label": "resto (24 o menos)", "period": "test 2022-2026", "n": 665, "brier": 0.216764, "fav_win_rate": 0.6406, "mean_p_fav": 0.6453, "gap": -0.0047}];
const EDS_HEADLINE=[{"label": "grande (96+128)", "period": "validación 2018-2021", "n": 2227, "brier": 0.19521, "fav_win_rate": 0.6965, "mean_p_fav": 0.6658, "gap": 0.0307}, {"label": "chico (28+32)", "period": "validación 2018-2021", "n": 3993, "brier": 0.225851, "fav_win_rate": 0.6251, "mean_p_fav": 0.621, "gap": 0.0041}, {"label": "mediano (48-64)", "period": "validación 2018-2021", "n": 1753, "brier": 0.213746, "fav_win_rate": 0.6537, "mean_p_fav": 0.6456, "gap": 0.0081}, {"label": "resto (24 o menos)", "period": "validación 2018-2021", "n": 472, "brier": 0.203618, "fav_win_rate": 0.6864, "mean_p_fav": 0.6494, "gap": 0.037}, {"label": "grande (96+128)", "period": "test 2022-2026", "n": 4026, "brier": 0.202111, "fav_win_rate": 0.6816, "mean_p_fav": 0.6603, "gap": 0.0213}, {"label": "chico (28+32)", "period": "test 2022-2026", "n": 5179, "brier": 0.221979, "fav_win_rate": 0.6324, "mean_p_fav": 0.6308, "gap": 0.0016}, {"label": "mediano (48-64)", "period": "test 2022-2026", "n": 1417, "brier": 0.216117, "fav_win_rate": 0.6464, "mean_p_fav": 0.6401, "gap": 0.0063}, {"label": "resto (24 o menos)", "period": "test 2022-2026", "n": 665, "brier": 0.216764, "fav_win_rate": 0.6406, "mean_p_fav": 0.6453, "gap": -0.0047}];
const EDS_LABELS=["128","96","64","48-56","32","28",
  "resto (24 o menos)"];
function analyzeEnsembleDrawSize(index=0){
  if(!Number.isInteger(index)||index<0||index>=7)
    throw new Error("cuadro fuera de la tabla");
  const label=EDS_LABELS[index];
  return {index,label,
    rows:EDS_SIGNED.filter((r)=>r.label===label),
    headline:EDS_HEADLINE,drawBins:EDS_BINS};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeEnsembleDrawSize,
    EDS_SIGNED,EDS_BINS,EDS_HEADLINE};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  const signed=(x)=>((x>=0?"+":"")+fmt(x*100)+" pp");
  function render(){
    const a=analyzeEnsembleDrawSize(
      Number($("eds-bin").value));
    const val=a.rows.find((r)=>r.period.startsWith("val"));
    const test=a.rows.find((r)=>r.period.startsWith("test"));
    const grande=EDS_HEADLINE[4],chico=EDS_HEADLINE[5];
    $("val-eds-bin").textContent=a.label;
    $("out-eds-main").textContent=a.label+": brecha "
      +(val?"validacion "+signed(val.gap)
        +" (n="+val.n.toLocaleString("es-MX")+")"
        :"sin validacion en la muestra comun")
      +", test "+signed(test.gap)+" (n="
      +test.n.toLocaleString("es-MX")+", Brier "
      +fmt(test.brier,6)+")";
    $("out-eds-headline").textContent="test: grande "
      +"(96+128) "+signed(grande.gap)+" (n="
      +grande.n.toLocaleString("es-MX")+", Brier "
      +fmt(grande.brier,6)+"); chico (28+32) "
      +signed(chico.gap)+" (n="
      +chico.n.toLocaleString("es-MX")+")";
    const bins=EDS_BINS.filter(
      (r)=>r.period.startsWith("test"));
    $("out-eds-bins").textContent="por tramo, "
      +"test: "+bins.map((r)=>r.label+" "
      +signed(r.gap)).join(" \u00b7 ");
    $("out-eds-ladder").textContent=EDS_SIGNED.filter(
      (r)=>r.period.startsWith("test")).map((r)=>
      r.label+": "+signed(r.gap)).join(" \u00b7 ");
  }
  $("eds-bin").addEventListener("input",render);
  render();
}
