"use strict";
/* Error del ensamble por superficie x brecha de altura (ola 63).
   DATOS REALES: muestra comun ATP con altura plausible
   n=19.695, pesos congelados, superficie y brecha de
   altura firmada del favorito reales (dura/arcilla/
   hierba x 7+ cm mas alto / brecha menor de 7 cm /
   7+ cm mas bajo), sin proxy. Identico a
   crossover/ensemble_surface_height_gap.py. */
const ESHG_SIGNED=[{"label": "dura favorito 7+ cm más alto", "surface": "Hard", "height_cat": "alto7", "period": "validación 2018-2021", "n": 1640, "brier": 0.197627, "fav_win_rate": 0.7018, "mean_p_fav": 0.6603, "gap": 0.0415}, {"label": "dura brecha menor de 7 cm", "surface": "Hard", "height_cat": "media", "period": "validación 2018-2021", "n": 2440, "brier": 0.217255, "fav_win_rate": 0.6426, "mean_p_fav": 0.6412, "gap": 0.0014}, {"label": "dura favorito 7+ cm más bajo", "surface": "Hard", "height_cat": "bajo7", "period": "validación 2018-2021", "n": 1071, "brier": 0.223949, "fav_win_rate": 0.6228, "mean_p_fav": 0.6268, "gap": -0.004}, {"label": "arcilla favorito 7+ cm más alto", "surface": "Clay", "height_cat": "alto7", "period": "validación 2018-2021", "n": 634, "brier": 0.216129, "fav_win_rate": 0.6467, "mean_p_fav": 0.6421, "gap": 0.0046}, {"label": "arcilla brecha menor de 7 cm", "surface": "Clay", "height_cat": "media", "period": "validación 2018-2021", "n": 1320, "brier": 0.216723, "fav_win_rate": 0.6515, "mean_p_fav": 0.6273, "gap": 0.0242}, {"label": "arcilla favorito 7+ cm más bajo", "surface": "Clay", "height_cat": "bajo7", "period": "validación 2018-2021", "n": 482, "brier": 0.225525, "fav_win_rate": 0.6017, "mean_p_fav": 0.6265, "gap": -0.0248}, {"label": "hierba favorito 7+ cm más alto", "surface": "Grass", "height_cat": "alto7", "period": "validación 2018-2021", "n": 269, "brier": 0.199156, "fav_win_rate": 0.7138, "mean_p_fav": 0.6523, "gap": 0.0615}, {"label": "hierba brecha menor de 7 cm", "surface": "Grass", "height_cat": "media", "period": "validación 2018-2021", "n": 406, "brier": 0.208457, "fav_win_rate": 0.6773, "mean_p_fav": 0.6294, "gap": 0.0479}, {"label": "hierba favorito 7+ cm más bajo", "surface": "Grass", "height_cat": "bajo7", "period": "validación 2018-2021", "n": 180, "brier": 0.238332, "fav_win_rate": 0.5611, "mean_p_fav": 0.621, "gap": -0.0599}, {"label": "dura favorito 7+ cm más alto", "surface": "Hard", "height_cat": "alto7", "period": "test 2022-2026", "n": 2088, "brier": 0.204308, "fav_win_rate": 0.6863, "mean_p_fav": 0.6663, "gap": 0.02}, {"label": "dura brecha menor de 7 cm", "surface": "Hard", "height_cat": "media", "period": "test 2022-2026", "n": 3454, "brier": 0.214079, "fav_win_rate": 0.6465, "mean_p_fav": 0.6441, "gap": 0.0024}, {"label": "dura favorito 7+ cm más bajo", "surface": "Hard", "height_cat": "bajo7", "period": "test 2022-2026", "n": 1093, "brier": 0.225211, "fav_win_rate": 0.624, "mean_p_fav": 0.6267, "gap": -0.0027}, {"label": "arcilla favorito 7+ cm más alto", "surface": "Clay", "height_cat": "alto7", "period": "test 2022-2026", "n": 1024, "brier": 0.209378, "fav_win_rate": 0.6543, "mean_p_fav": 0.655, "gap": -0.0007}, {"label": "arcilla brecha menor de 7 cm", "surface": "Clay", "height_cat": "media", "period": "test 2022-2026", "n": 1827, "brier": 0.223951, "fav_win_rate": 0.6218, "mean_p_fav": 0.6342, "gap": -0.0124}, {"label": "arcilla favorito 7+ cm más bajo", "surface": "Clay", "height_cat": "bajo7", "period": "test 2022-2026", "n": 654, "brier": 0.213634, "fav_win_rate": 0.6575, "mean_p_fav": 0.6168, "gap": 0.0407}, {"label": "hierba favorito 7+ cm más alto", "surface": "Grass", "height_cat": "alto7", "period": "test 2022-2026", "n": 358, "brier": 0.196953, "fav_win_rate": 0.7263, "mean_p_fav": 0.6479, "gap": 0.0784}, {"label": "hierba brecha menor de 7 cm", "surface": "Grass", "height_cat": "media", "period": "test 2022-2026", "n": 553, "brier": 0.205782, "fav_win_rate": 0.6835, "mean_p_fav": 0.6359, "gap": 0.0476}, {"label": "hierba favorito 7+ cm más bajo", "surface": "Grass", "height_cat": "bajo7", "period": "test 2022-2026", "n": 202, "brier": 0.238244, "fav_win_rate": 0.5594, "mean_p_fav": 0.6068, "gap": -0.0474}];
const ESHG_BINS=[{"label": "dura favorito 7+ cm más alto", "surface": "Hard", "height_cat": "alto7", "period": "validación 2018-2021", "n": 1640, "brier": 0.197627, "fav_win_rate": 0.7018, "mean_p_fav": 0.6603, "gap": 0.0415}, {"label": "arcilla favorito 7+ cm más alto", "surface": "Clay", "height_cat": "alto7", "period": "validación 2018-2021", "n": 634, "brier": 0.216129, "fav_win_rate": 0.6467, "mean_p_fav": 0.6421, "gap": 0.0046}, {"label": "hierba favorito 7+ cm más alto", "surface": "Grass", "height_cat": "alto7", "period": "validación 2018-2021", "n": 269, "brier": 0.199156, "fav_win_rate": 0.7138, "mean_p_fav": 0.6523, "gap": 0.0615}, {"label": "dura favorito 7+ cm más alto", "surface": "Hard", "height_cat": "alto7", "period": "test 2022-2026", "n": 2088, "brier": 0.204308, "fav_win_rate": 0.6863, "mean_p_fav": 0.6663, "gap": 0.02}, {"label": "arcilla favorito 7+ cm más alto", "surface": "Clay", "height_cat": "alto7", "period": "test 2022-2026", "n": 1024, "brier": 0.209378, "fav_win_rate": 0.6543, "mean_p_fav": 0.655, "gap": -0.0007}, {"label": "hierba favorito 7+ cm más alto", "surface": "Grass", "height_cat": "alto7", "period": "test 2022-2026", "n": 358, "brier": 0.196953, "fav_win_rate": 0.7263, "mean_p_fav": 0.6479, "gap": 0.0784}];
const ESHG_HEADLINE=[{"label": "dura favorito 7+ cm más alto", "surface": "Hard", "height_cat": "alto7", "period": "test 2022-2026", "n": 2088, "brier": 0.204308, "fav_win_rate": 0.6863, "mean_p_fav": 0.6663, "gap": 0.02}, {"label": "dura brecha menor de 7 cm", "surface": "Hard", "height_cat": "media", "period": "test 2022-2026", "n": 3454, "brier": 0.214079, "fav_win_rate": 0.6465, "mean_p_fav": 0.6441, "gap": 0.0024}, {"label": "dura favorito 7+ cm más bajo", "surface": "Hard", "height_cat": "bajo7", "period": "test 2022-2026", "n": 1093, "brier": 0.225211, "fav_win_rate": 0.624, "mean_p_fav": 0.6267, "gap": -0.0027}, {"label": "arcilla favorito 7+ cm más alto", "surface": "Clay", "height_cat": "alto7", "period": "test 2022-2026", "n": 1024, "brier": 0.209378, "fav_win_rate": 0.6543, "mean_p_fav": 0.655, "gap": -0.0007}, {"label": "arcilla brecha menor de 7 cm", "surface": "Clay", "height_cat": "media", "period": "test 2022-2026", "n": 1827, "brier": 0.223951, "fav_win_rate": 0.6218, "mean_p_fav": 0.6342, "gap": -0.0124}, {"label": "arcilla favorito 7+ cm más bajo", "surface": "Clay", "height_cat": "bajo7", "period": "test 2022-2026", "n": 654, "brier": 0.213634, "fav_win_rate": 0.6575, "mean_p_fav": 0.6168, "gap": 0.0407}, {"label": "hierba favorito 7+ cm más alto", "surface": "Grass", "height_cat": "alto7", "period": "test 2022-2026", "n": 358, "brier": 0.196953, "fav_win_rate": 0.7263, "mean_p_fav": 0.6479, "gap": 0.0784}, {"label": "hierba brecha menor de 7 cm", "surface": "Grass", "height_cat": "media", "period": "test 2022-2026", "n": 553, "brier": 0.205782, "fav_win_rate": 0.6835, "mean_p_fav": 0.6359, "gap": 0.0476}, {"label": "hierba favorito 7+ cm más bajo", "surface": "Grass", "height_cat": "bajo7", "period": "test 2022-2026", "n": 202, "brier": 0.238244, "fav_win_rate": 0.5594, "mean_p_fav": 0.6068, "gap": -0.0474}];
const ESHG_LABELS=["dura favorito 7+ cm más alto", "dura brecha menor de 7 cm", "dura favorito 7+ cm más bajo", "arcilla favorito 7+ cm más alto", "arcilla brecha menor de 7 cm", "arcilla favorito 7+ cm más bajo", "hierba favorito 7+ cm más alto", "hierba brecha menor de 7 cm", "hierba favorito 7+ cm más bajo"];
function analyzeEnsembleSurfaceHeightGap(index=6){
  if(!Number.isInteger(index)||index<0||index>=9)
    throw new Error("celda fuera de la tabla");
  const label=ESHG_LABELS[index];
  return {index,label,
    rows:ESHG_SIGNED.filter((r)=>r.label===label),
    headline:ESHG_HEADLINE,bins:ESHG_BINS,
    signed:ESHG_SIGNED};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeEnsembleSurfaceHeightGap,
    ESH_SIGNED:ESHG_SIGNED,ESH_BINS:ESHG_BINS,ESH_HEADLINE:ESHG_HEADLINE};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,dec=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:dec,maximumFractionDigits:dec});
  const signed=(x)=>((x>=0?"+":"")+fmt(x*100)+" pp");
  function render(){
    const a=analyzeEnsembleSurfaceHeightGap(
      Number($("esht-bin").value));
    const val=a.rows.find((r)=>r.period.startsWith("val"));
    const test=a.rows.find((r)=>r.period.startsWith("test"));
    $("val-esht-bin").textContent=a.label;
    $("out-esht-main").textContent=a.label+": brecha "
      +(val?"validacion "+signed(val.gap)+" (n="
        +val.n.toLocaleString("es-MX")+")"
        :"validacion sin partidos (n=0, celda vacia)")
      +(test?", test "+signed(test.gap)+" (n="
        +test.n.toLocaleString("es-MX")+", Brier "
        +fmt(test.brier,6)+")"
        :", test sin partidos (n=0, celda vacia)");
    $("out-esht-headline").textContent="favorito 7+ cm mas alto: "
      +ESHG_SIGNED.filter((r)=>r.height_cat==="alto7").map((r)=>
      r.period.split(" ")[0]+" "+r.label.split(" ")[0]+" "
      +signed(r.gap)+" (n="+r.n+")").join(" \u00b7 ");
    $("out-esht-bins").textContent="favorito 7+ cm mas bajo test: "
      +ESHG_HEADLINE.filter((r)=>r.height_cat==="bajo7")
      .map((r)=>r.label.split(" ")[0]+" "
      +signed(r.gap)+" (n="+r.n+")").join(" \u00b7 ")
      +" \u00b7 hierba alto test +7,84 pp (n=358)";
    $("out-esht-ladder").textContent=ESHG_SIGNED.map((r)=>
      r.period.split(" ")[0]+" "+r.label+": "
      +signed(r.gap)).join(" \u00b7 ");
  }
  $("esht-bin").addEventListener("input",render);
  render();
}
