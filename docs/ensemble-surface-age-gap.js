"use strict";
/* Error del ensamble por superficie x brecha de edad (ola 62).
   DATOS REALES: muestra comun ATP n=19.732, pesos
   congelados, superficie y brecha de edad firmada del
   favorito reales (dura/arcilla/hierba x 4+ joven /
   brecha menor de 4 / 4+ viejo), sin proxy. Identico a
   crossover/ensemble_surface_age_gap.py. */
const ESA_SIGNED=[{"label": "dura favorito 4+ más joven", "surface": "Hard", "age_cat": "joven4", "period": "validación 2018-2021", "n": 1447, "brier": 0.20948, "fav_win_rate": 0.6849, "mean_p_fav": 0.6403, "gap": 0.0446}, {"label": "dura brecha menor de 4 años", "surface": "Hard", "age_cat": "media", "period": "validación 2018-2021", "n": 2276, "brier": 0.210114, "fav_win_rate": 0.6687, "mean_p_fav": 0.6414, "gap": 0.0273}, {"label": "dura favorito 4+ más viejo", "surface": "Hard", "age_cat": "viejo4", "period": "validación 2018-2021", "n": 1429, "brier": 0.218966, "fav_win_rate": 0.6116, "mean_p_fav": 0.6529, "gap": -0.0413}, {"label": "arcilla favorito 4+ más joven", "surface": "Clay", "age_cat": "joven4", "period": "validación 2018-2021", "n": 647, "brier": 0.211846, "fav_win_rate": 0.6862, "mean_p_fav": 0.6274, "gap": 0.0588}, {"label": "arcilla brecha menor de 4 años", "surface": "Clay", "age_cat": "media", "period": "validación 2018-2021", "n": 1114, "brier": 0.217987, "fav_win_rate": 0.6436, "mean_p_fav": 0.6275, "gap": 0.0161}, {"label": "arcilla favorito 4+ más viejo", "surface": "Clay", "age_cat": "viejo4", "period": "validación 2018-2021", "n": 676, "brier": 0.224728, "fav_win_rate": 0.5917, "mean_p_fav": 0.6405, "gap": -0.0488}, {"label": "hierba favorito 4+ más joven", "surface": "Grass", "age_cat": "joven4", "period": "validación 2018-2021", "n": 221, "brier": 0.224158, "fav_win_rate": 0.6516, "mean_p_fav": 0.6273, "gap": 0.0243}, {"label": "hierba brecha menor de 4 años", "surface": "Grass", "age_cat": "media", "period": "validación 2018-2021", "n": 372, "brier": 0.209004, "fav_win_rate": 0.6855, "mean_p_fav": 0.6344, "gap": 0.0511}, {"label": "hierba favorito 4+ más viejo", "surface": "Grass", "age_cat": "viejo4", "period": "validación 2018-2021", "n": 263, "brier": 0.205372, "fav_win_rate": 0.6464, "mean_p_fav": 0.6415, "gap": 0.0049}, {"label": "dura favorito 4+ más joven", "surface": "Hard", "age_cat": "joven4", "period": "test 2022-2026", "n": 1777, "brier": 0.195966, "fav_win_rate": 0.7085, "mean_p_fav": 0.6551, "gap": 0.0534}, {"label": "dura brecha menor de 4 años", "surface": "Hard", "age_cat": "media", "period": "test 2022-2026", "n": 3373, "brier": 0.21445, "fav_win_rate": 0.6543, "mean_p_fav": 0.6449, "gap": 0.0094}, {"label": "dura favorito 4+ más viejo", "surface": "Hard", "age_cat": "viejo4", "period": "test 2022-2026", "n": 1494, "brier": 0.229174, "fav_win_rate": 0.5957, "mean_p_fav": 0.6472, "gap": -0.0515}, {"label": "arcilla favorito 4+ más joven", "surface": "Clay", "age_cat": "joven4", "period": "test 2022-2026", "n": 934, "brier": 0.19897, "fav_win_rate": 0.6991, "mean_p_fav": 0.6479, "gap": 0.0512}, {"label": "arcilla brecha menor de 4 años", "surface": "Clay", "age_cat": "media", "period": "test 2022-2026", "n": 1789, "brier": 0.21761, "fav_win_rate": 0.6445, "mean_p_fav": 0.6356, "gap": 0.0089}, {"label": "arcilla favorito 4+ más viejo", "surface": "Clay", "age_cat": "viejo4", "period": "test 2022-2026", "n": 807, "brier": 0.238143, "fav_win_rate": 0.5551, "mean_p_fav": 0.6279, "gap": -0.0728}, {"label": "hierba favorito 4+ más joven", "surface": "Grass", "age_cat": "joven4", "period": "test 2022-2026", "n": 333, "brier": 0.200384, "fav_win_rate": 0.6937, "mean_p_fav": 0.6537, "gap": 0.04}, {"label": "hierba brecha menor de 4 años", "surface": "Grass", "age_cat": "media", "period": "test 2022-2026", "n": 538, "brier": 0.220542, "fav_win_rate": 0.6468, "mean_p_fav": 0.6262, "gap": 0.0206}, {"label": "hierba favorito 4+ más viejo", "surface": "Grass", "age_cat": "viejo4", "period": "test 2022-2026", "n": 242, "brier": 0.194434, "fav_win_rate": 0.7107, "mean_p_fav": 0.6265, "gap": 0.0842}];
const ESA_BINS=[{"label": "dura favorito 4+ más viejo", "surface": "Hard", "age_cat": "viejo4", "period": "validación 2018-2021", "n": 1429, "brier": 0.218966, "fav_win_rate": 0.6116, "mean_p_fav": 0.6529, "gap": -0.0413}, {"label": "arcilla favorito 4+ más viejo", "surface": "Clay", "age_cat": "viejo4", "period": "validación 2018-2021", "n": 676, "brier": 0.224728, "fav_win_rate": 0.5917, "mean_p_fav": 0.6405, "gap": -0.0488}, {"label": "hierba favorito 4+ más viejo", "surface": "Grass", "age_cat": "viejo4", "period": "validación 2018-2021", "n": 263, "brier": 0.205372, "fav_win_rate": 0.6464, "mean_p_fav": 0.6415, "gap": 0.0049}, {"label": "dura favorito 4+ más viejo", "surface": "Hard", "age_cat": "viejo4", "period": "test 2022-2026", "n": 1494, "brier": 0.229174, "fav_win_rate": 0.5957, "mean_p_fav": 0.6472, "gap": -0.0515}, {"label": "arcilla favorito 4+ más viejo", "surface": "Clay", "age_cat": "viejo4", "period": "test 2022-2026", "n": 807, "brier": 0.238143, "fav_win_rate": 0.5551, "mean_p_fav": 0.6279, "gap": -0.0728}, {"label": "hierba favorito 4+ más viejo", "surface": "Grass", "age_cat": "viejo4", "period": "test 2022-2026", "n": 242, "brier": 0.194434, "fav_win_rate": 0.7107, "mean_p_fav": 0.6265, "gap": 0.0842}];
const ESA_HEADLINE=[{"label": "dura favorito 4+ más joven", "surface": "Hard", "age_cat": "joven4", "period": "test 2022-2026", "n": 1777, "brier": 0.195966, "fav_win_rate": 0.7085, "mean_p_fav": 0.6551, "gap": 0.0534}, {"label": "dura brecha menor de 4 años", "surface": "Hard", "age_cat": "media", "period": "test 2022-2026", "n": 3373, "brier": 0.21445, "fav_win_rate": 0.6543, "mean_p_fav": 0.6449, "gap": 0.0094}, {"label": "dura favorito 4+ más viejo", "surface": "Hard", "age_cat": "viejo4", "period": "test 2022-2026", "n": 1494, "brier": 0.229174, "fav_win_rate": 0.5957, "mean_p_fav": 0.6472, "gap": -0.0515}, {"label": "arcilla favorito 4+ más joven", "surface": "Clay", "age_cat": "joven4", "period": "test 2022-2026", "n": 934, "brier": 0.19897, "fav_win_rate": 0.6991, "mean_p_fav": 0.6479, "gap": 0.0512}, {"label": "arcilla brecha menor de 4 años", "surface": "Clay", "age_cat": "media", "period": "test 2022-2026", "n": 1789, "brier": 0.21761, "fav_win_rate": 0.6445, "mean_p_fav": 0.6356, "gap": 0.0089}, {"label": "arcilla favorito 4+ más viejo", "surface": "Clay", "age_cat": "viejo4", "period": "test 2022-2026", "n": 807, "brier": 0.238143, "fav_win_rate": 0.5551, "mean_p_fav": 0.6279, "gap": -0.0728}, {"label": "hierba favorito 4+ más joven", "surface": "Grass", "age_cat": "joven4", "period": "test 2022-2026", "n": 333, "brier": 0.200384, "fav_win_rate": 0.6937, "mean_p_fav": 0.6537, "gap": 0.04}, {"label": "hierba brecha menor de 4 años", "surface": "Grass", "age_cat": "media", "period": "test 2022-2026", "n": 538, "brier": 0.220542, "fav_win_rate": 0.6468, "mean_p_fav": 0.6262, "gap": 0.0206}, {"label": "hierba favorito 4+ más viejo", "surface": "Grass", "age_cat": "viejo4", "period": "test 2022-2026", "n": 242, "brier": 0.194434, "fav_win_rate": 0.7107, "mean_p_fav": 0.6265, "gap": 0.0842}];
const ESA_LABELS=["dura favorito 4+ más joven", "dura brecha menor de 4 años", "dura favorito 4+ más viejo", "arcilla favorito 4+ más joven", "arcilla brecha menor de 4 años", "arcilla favorito 4+ más viejo", "hierba favorito 4+ más joven", "hierba brecha menor de 4 años", "hierba favorito 4+ más viejo"];
function analyzeEnsembleSurfaceAgeGap(index=8){
  if(!Number.isInteger(index)||index<0||index>=9)
    throw new Error("celda fuera de la tabla");
  const label=ESA_LABELS[index];
  return {index,label,
    rows:ESA_SIGNED.filter((r)=>r.label===label),
    headline:ESA_HEADLINE,bins:ESA_BINS,
    signed:ESA_SIGNED};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeEnsembleSurfaceAgeGap,
    ESA_SIGNED,ESA_BINS,ESA_HEADLINE};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,dec=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:dec,maximumFractionDigits:dec});
  const signed=(x)=>((x>=0?"+":"")+fmt(x*100)+" pp");
  function render(){
    const a=analyzeEnsembleSurfaceAgeGap(
      Number($("esa-bin").value));
    const val=a.rows.find((r)=>r.period.startsWith("val"));
    const test=a.rows.find((r)=>r.period.startsWith("test"));
    $("val-esa-bin").textContent=a.label;
    $("out-esa-main").textContent=a.label+": brecha "
      +(val?"validacion "+signed(val.gap)+" (n="
        +val.n.toLocaleString("es-MX")+")"
        :"validacion sin partidos (n=0, celda vacia)")
      +(test?", test "+signed(test.gap)+" (n="
        +test.n.toLocaleString("es-MX")+", Brier "
        +fmt(test.brier,6)+")"
        :", test sin partidos (n=0, celda vacia)");
    $("out-esa-headline").textContent="favorito 4+ mas viejo: "
      +ESA_SIGNED.filter((r)=>r.age_cat==="viejo4").map((r)=>
      r.period.split(" ")[0]+" "+r.label.split(" ")[0]+" "
      +signed(r.gap)+" (n="+r.n+")").join(" \u00b7 ");
    $("out-esa-bins").textContent="favorito 4+ mas joven test: "
      +ESA_HEADLINE.filter((r)=>r.age_cat==="joven4")
      .map((r)=>r.label.split(" ")[0]+" "
      +signed(r.gap)+" (n="+r.n+")").join(" \u00b7 ")
      +" \u00b7 hierba viejo test +8,42 pp (n=242)";
    $("out-esa-ladder").textContent=ESA_SIGNED.map((r)=>
      r.period.split(" ")[0]+" "+r.label+": "
      +signed(r.gap)).join(" \u00b7 ");
  }
  $("esa-bin").addEventListener("input",render);
  render();
}
