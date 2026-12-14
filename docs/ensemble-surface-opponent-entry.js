"use strict";
/* Error del ensamble por superficie x entrada del rival
   (ola 70). DATOS REALES: muestra comun ATP n=19.732,
   pesos congelados, superficie y entrada del rival (no
   favorito) reales, sin proxy. Ninguna celda vacia; la
   mas chica hierba rival LL validacion n=24, declarada.
   Identico a crossover/ensemble_surface_opponent_entry.py. */
const ESOE_SIGNED=[{"brier": 0.212793, "entry": "directo", "fav_win_rate": 0.6582, "gap": 0.0196, "label": "dura rival directo", "mean_p_fav": 0.6386, "n": 3879, "period": "validación 2018-2021", "surface": "Hard"}, {"brier": 0.211733, "entry": "Q", "fav_win_rate": 0.6441, "gap": -0.0165, "label": "dura rival Q", "mean_p_fav": 0.6606, "n": 694, "period": "validación 2018-2021", "surface": "Hard"}, {"brier": 0.209089, "entry": "WC", "fav_win_rate": 0.6599, "gap": -0.0084, "label": "dura rival WC", "mean_p_fav": 0.6683, "n": 294, "period": "validación 2018-2021", "surface": "Hard"}, {"brier": 0.200126, "entry": "LL", "fav_win_rate": 0.7178, "gap": 0.042, "label": "dura rival LL", "mean_p_fav": 0.6758, "n": 163, "period": "validación 2018-2021", "surface": "Hard"}, {"brier": 0.216419, "entry": "directo", "fav_win_rate": 0.6429, "gap": 0.0169, "label": "arcilla rival directo", "mean_p_fav": 0.626, "n": 1798, "period": "validación 2018-2021", "surface": "Clay"}, {"brier": 0.228308, "entry": "Q", "fav_win_rate": 0.6165, "gap": -0.0326, "label": "arcilla rival Q", "mean_p_fav": 0.6491, "n": 352, "period": "validación 2018-2021", "surface": "Clay"}, {"brier": 0.213784, "entry": "WC", "fav_win_rate": 0.6645, "gap": 0.0233, "label": "arcilla rival WC", "mean_p_fav": 0.6412, "n": 155, "period": "validación 2018-2021", "surface": "Clay"}, {"brier": 0.223829, "entry": "LL", "fav_win_rate": 0.6628, "gap": 0.0229, "label": "arcilla rival LL", "mean_p_fav": 0.6399, "n": 86, "period": "validación 2018-2021", "surface": "Clay"}, {"brier": 0.211631, "entry": "directo", "fav_win_rate": 0.6595, "gap": 0.03, "label": "hierba rival directo", "mean_p_fav": 0.6295, "n": 649, "period": "validación 2018-2021", "surface": "Grass"}, {"brier": 0.216143, "entry": "Q", "fav_win_rate": 0.6719, "gap": 0.0103, "label": "hierba rival Q", "mean_p_fav": 0.6616, "n": 128, "period": "validación 2018-2021", "surface": "Grass"}, {"brier": 0.223369, "entry": "WC", "fav_win_rate": 0.6458, "gap": 0.0072, "label": "hierba rival WC", "mean_p_fav": 0.6386, "n": 48, "period": "validación 2018-2021", "surface": "Grass"}, {"brier": 0.180266, "entry": "LL", "fav_win_rate": 0.7917, "gap": 0.1706, "label": "hierba rival LL", "mean_p_fav": 0.6211, "n": 24, "period": "validación 2018-2021", "surface": "Grass"}, {"brier": 0.211169, "entry": "directo", "fav_win_rate": 0.6592, "gap": 0.0168, "label": "dura rival directo", "mean_p_fav": 0.6424, "n": 4979, "period": "test 2022-2026", "surface": "Hard"}, {"brier": 0.218412, "entry": "Q", "fav_win_rate": 0.6356, "gap": -0.0366, "label": "dura rival Q", "mean_p_fav": 0.6722, "n": 881, "period": "test 2022-2026", "surface": "Hard"}, {"brier": 0.212916, "entry": "WC", "fav_win_rate": 0.6433, "gap": -0.011, "label": "dura rival WC", "mean_p_fav": 0.6543, "n": 457, "period": "test 2022-2026", "surface": "Hard"}, {"brier": 0.217837, "entry": "LL", "fav_win_rate": 0.684, "gap": 0.0104, "label": "dura rival LL", "mean_p_fav": 0.6736, "n": 212, "period": "test 2022-2026", "surface": "Hard"}, {"brier": 0.217021, "entry": "directo", "fav_win_rate": 0.6336, "gap": 0.0015, "label": "arcilla rival directo", "mean_p_fav": 0.6321, "n": 2604, "period": "test 2022-2026", "surface": "Clay"}, {"brier": 0.227192, "entry": "Q", "fav_win_rate": 0.6273, "gap": -0.0312, "label": "arcilla rival Q", "mean_p_fav": 0.6585, "n": 499, "period": "test 2022-2026", "surface": "Clay"}, {"brier": 0.211223, "entry": "WC", "fav_win_rate": 0.6822, "gap": 0.0304, "label": "arcilla rival WC", "mean_p_fav": 0.6518, "n": 214, "period": "test 2022-2026", "surface": "Clay"}, {"brier": 0.208837, "entry": "LL", "fav_win_rate": 0.6788, "gap": 0.0336, "label": "arcilla rival LL", "mean_p_fav": 0.6452, "n": 137, "period": "test 2022-2026", "surface": "Clay"}, {"brier": 0.208324, "entry": "directo", "fav_win_rate": 0.6785, "gap": 0.0478, "label": "hierba rival directo", "mean_p_fav": 0.6307, "n": 846, "period": "test 2022-2026", "surface": "Grass"}, {"brier": 0.205568, "entry": "Q", "fav_win_rate": 0.6644, "gap": 0.0122, "label": "hierba rival Q", "mean_p_fav": 0.6522, "n": 149, "period": "test 2022-2026", "surface": "Grass"}, {"brier": 0.211426, "entry": "WC", "fav_win_rate": 0.7167, "gap": 0.0899, "label": "hierba rival WC", "mean_p_fav": 0.6268, "n": 60, "period": "test 2022-2026", "surface": "Grass"}, {"brier": 0.231297, "entry": "LL", "fav_win_rate": 0.5455, "gap": -0.1132, "label": "hierba rival LL", "mean_p_fav": 0.6587, "n": 44, "period": "test 2022-2026", "surface": "Grass"}];
const ESOE_BINS=[{"brier": 0.211733, "entry": "Q", "fav_win_rate": 0.6441, "gap": -0.0165, "label": "dura rival Q", "mean_p_fav": 0.6606, "n": 694, "period": "validación 2018-2021", "surface": "Hard"}, {"brier": 0.228308, "entry": "Q", "fav_win_rate": 0.6165, "gap": -0.0326, "label": "arcilla rival Q", "mean_p_fav": 0.6491, "n": 352, "period": "validación 2018-2021", "surface": "Clay"}, {"brier": 0.216143, "entry": "Q", "fav_win_rate": 0.6719, "gap": 0.0103, "label": "hierba rival Q", "mean_p_fav": 0.6616, "n": 128, "period": "validación 2018-2021", "surface": "Grass"}, {"brier": 0.218412, "entry": "Q", "fav_win_rate": 0.6356, "gap": -0.0366, "label": "dura rival Q", "mean_p_fav": 0.6722, "n": 881, "period": "test 2022-2026", "surface": "Hard"}, {"brier": 0.227192, "entry": "Q", "fav_win_rate": 0.6273, "gap": -0.0312, "label": "arcilla rival Q", "mean_p_fav": 0.6585, "n": 499, "period": "test 2022-2026", "surface": "Clay"}, {"brier": 0.205568, "entry": "Q", "fav_win_rate": 0.6644, "gap": 0.0122, "label": "hierba rival Q", "mean_p_fav": 0.6522, "n": 149, "period": "test 2022-2026", "surface": "Grass"}];
const ESOE_HEADLINE=[{"brier": 0.211169, "entry": "directo", "fav_win_rate": 0.6592, "gap": 0.0168, "label": "dura rival directo", "mean_p_fav": 0.6424, "n": 4979, "period": "test 2022-2026", "surface": "Hard"}, {"brier": 0.218412, "entry": "Q", "fav_win_rate": 0.6356, "gap": -0.0366, "label": "dura rival Q", "mean_p_fav": 0.6722, "n": 881, "period": "test 2022-2026", "surface": "Hard"}, {"brier": 0.212916, "entry": "WC", "fav_win_rate": 0.6433, "gap": -0.011, "label": "dura rival WC", "mean_p_fav": 0.6543, "n": 457, "period": "test 2022-2026", "surface": "Hard"}, {"brier": 0.217837, "entry": "LL", "fav_win_rate": 0.684, "gap": 0.0104, "label": "dura rival LL", "mean_p_fav": 0.6736, "n": 212, "period": "test 2022-2026", "surface": "Hard"}, {"brier": 0.217021, "entry": "directo", "fav_win_rate": 0.6336, "gap": 0.0015, "label": "arcilla rival directo", "mean_p_fav": 0.6321, "n": 2604, "period": "test 2022-2026", "surface": "Clay"}, {"brier": 0.227192, "entry": "Q", "fav_win_rate": 0.6273, "gap": -0.0312, "label": "arcilla rival Q", "mean_p_fav": 0.6585, "n": 499, "period": "test 2022-2026", "surface": "Clay"}, {"brier": 0.211223, "entry": "WC", "fav_win_rate": 0.6822, "gap": 0.0304, "label": "arcilla rival WC", "mean_p_fav": 0.6518, "n": 214, "period": "test 2022-2026", "surface": "Clay"}, {"brier": 0.208837, "entry": "LL", "fav_win_rate": 0.6788, "gap": 0.0336, "label": "arcilla rival LL", "mean_p_fav": 0.6452, "n": 137, "period": "test 2022-2026", "surface": "Clay"}, {"brier": 0.208324, "entry": "directo", "fav_win_rate": 0.6785, "gap": 0.0478, "label": "hierba rival directo", "mean_p_fav": 0.6307, "n": 846, "period": "test 2022-2026", "surface": "Grass"}, {"brier": 0.205568, "entry": "Q", "fav_win_rate": 0.6644, "gap": 0.0122, "label": "hierba rival Q", "mean_p_fav": 0.6522, "n": 149, "period": "test 2022-2026", "surface": "Grass"}, {"brier": 0.211426, "entry": "WC", "fav_win_rate": 0.7167, "gap": 0.0899, "label": "hierba rival WC", "mean_p_fav": 0.6268, "n": 60, "period": "test 2022-2026", "surface": "Grass"}, {"brier": 0.231297, "entry": "LL", "fav_win_rate": 0.5455, "gap": -0.1132, "label": "hierba rival LL", "mean_p_fav": 0.6587, "n": 44, "period": "test 2022-2026", "surface": "Grass"}];
const ESOE_LABELS=["dura rival directo", "dura rival Q", "dura rival WC", "dura rival LL", "arcilla rival directo", "arcilla rival Q", "arcilla rival WC", "arcilla rival LL", "hierba rival directo", "hierba rival Q", "hierba rival WC", "hierba rival LL"];
function analyzeEnsembleSurfaceOpponentEntry(index=5){
  if(!Number.isInteger(index)||index<0||index>=12)
    throw new Error("celda fuera de la tabla");
  const label=ESOE_LABELS[index];
  return {index,label,
    rows:ESOE_SIGNED.filter((r)=>r.label===label),
    headline:ESOE_HEADLINE,bins:ESOE_BINS,
    signed:ESOE_SIGNED};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeEnsembleSurfaceOpponentEntry,
    ESOE_SIGNED,ESOE_BINS,ESOE_HEADLINE};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,dec=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:dec,maximumFractionDigits:dec});
  const signed=(x)=>((x>=0?"+":"")+fmt(x*100)+" pp");
  function render(){
    const a=analyzeEnsembleSurfaceOpponentEntry(
      Number($("esoe-bin").value));
    const val=a.rows.find((r)=>r.period.startsWith("val"));
    const test=a.rows.find((r)=>r.period.startsWith("test"));
    $("val-esoe-bin").textContent=a.label;
    $("out-esoe-main").textContent=a.label+": brecha "
      +(val?"validacion "+signed(val.gap)+" (n="
        +val.n.toLocaleString("es-MX")+")"
        :"validacion sin partidos (n=0, celda vacia)")
      +(test?", test "+signed(test.gap)+" (n="
        +test.n.toLocaleString("es-MX")+", Brier "
        +fmt(test.brier,6)+")"
        :", test sin partidos (n=0, celda vacia)");
    $("out-esoe-headline").textContent="rival Q replica "
      +"negativo en dura y arcilla: "+ESOE_BINS.map((r)=>
      r.label+" "+r.period.split(" ")[0]+" "
      +signed(r.gap)+" (n="+r.n+")").join(" \u00b7 ")
      +"; hierba rival LL chica (n=24 a n=44) voltea";
    $("out-esoe-bins").textContent="test rival directo: "
      +ESOE_HEADLINE.filter((r)=>r.entry==="directo")
      .map((r)=>r.label+" "+signed(r.gap)
      +" (n="+r.n+")").join(" \u00b7 ");
    $("out-esoe-ladder").textContent=ESOE_SIGNED.map((r)=>
      r.period.split(" ")[0]+" "+r.label+": "
      +signed(r.gap)).join(" \u00b7 ");
  }
  $("esoe-bin").addEventListener("input",render);
  render();
}
