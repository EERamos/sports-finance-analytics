"use strict";
/* Ensamble por superficie x brecha Elo (ola 32). DATOS REALES:
   test 2022-2026, pesos congelados. Identico a
   crossover/ensemble_surface_gap.py. */
const ESG_ROWS=[{"bin": "0–100", "brier_elo": 0.24576, "brier_ens": 0.24279, "fav_win_rate": 0.5658, "gain_brier": 0.002971, "hi": 100.0, "label": "Dura", "lo": 0.0, "mean_gap": 47.9, "mean_p_fav": 0.5679, "n": 3261, "period": "test 2022-2026", "share": 0.2889, "surface": "Hard"}, {"bin": "100–200", "brier_elo": 0.21175, "brier_ens": 0.21096, "fav_win_rate": 0.6909, "gain_brier": 0.000793, "hi": 200.0, "label": "Dura", "lo": 100.0, "mean_gap": 145.1, "mean_p_fav": 0.674, "n": 1977, "period": "test 2022-2026", "share": 0.1752, "surface": "Hard"}, {"bin": "200+", "brier_elo": 0.14717, "brier_ens": 0.14592, "fav_win_rate": 0.8144, "gain_brier": 0.001254, "hi": null, "label": "Dura", "lo": 200.0, "mean_gap": 293.8, "mean_p_fav": 0.7978, "n": 1406, "period": "test 2022-2026", "share": 0.1246, "surface": "Hard"}, {"bin": "0–100", "brier_elo": 0.24422, "brier_ens": 0.24211, "fav_win_rate": 0.5631, "gain_brier": 0.002109, "hi": 100.0, "label": "Arcilla", "lo": 0.0, "mean_gap": 46.2, "mean_p_fav": 0.574, "n": 2028, "period": "test 2022-2026", "share": 0.1797, "surface": "Clay"}, {"bin": "100–200", "brier_elo": 0.21655, "brier_ens": 0.21376, "fav_win_rate": 0.6801, "gain_brier": 0.002791, "hi": 200.0, "label": "Arcilla", "lo": 100.0, "mean_gap": 141.4, "mean_p_fav": 0.6759, "n": 944, "period": "test 2022-2026", "share": 0.0836, "surface": "Clay"}, {"bin": "200+", "brier_elo": 0.1316, "brier_ens": 0.13356, "fav_win_rate": 0.8423, "gain_brier": -0.001954, "hi": null, "label": "Arcilla", "lo": 200.0, "mean_gap": 285.6, "mean_p_fav": 0.8008, "n": 558, "period": "test 2022-2026", "share": 0.0494, "surface": "Clay"}, {"bin": "0–100", "brier_elo": 0.24141, "brier_ens": 0.23843, "fav_win_rate": 0.5948, "gain_brier": 0.002973, "hi": 100.0, "label": "Hierba", "lo": 0.0, "mean_gap": 47.4, "mean_p_fav": 0.5731, "n": 654, "period": "test 2022-2026", "share": 0.0579, "surface": "Grass"}, {"bin": "100–200", "brier_elo": 0.19025, "brier_ens": 0.19453, "fav_win_rate": 0.7476, "gain_brier": -0.004285, "hi": 200.0, "label": "Hierba", "lo": 100.0, "mean_gap": 142.3, "mean_p_fav": 0.6815, "n": 309, "period": "test 2022-2026", "share": 0.0274, "surface": "Grass"}, {"bin": "200+", "brier_elo": 0.10769, "brier_ens": 0.10925, "fav_win_rate": 0.8733, "gain_brier": -0.001551, "hi": null, "label": "Hierba", "lo": 200.0, "mean_gap": 275.9, "mean_p_fav": 0.8054, "n": 150, "period": "test 2022-2026", "share": 0.0133, "surface": "Grass"}];
function analyzeEnsembleSurfaceGap(index=7){
  if(!Number.isInteger(index)||index<0||index>=ESG_ROWS.length)
    throw new Error("celda fuera de la tabla");
  return {index,row:ESG_ROWS[index],rows:ESG_ROWS};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeEnsembleSurfaceGap,ESG_ROWS};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  const signed=(x,d=6)=>(x>0?"+":"")+fmt(x,d);
  function render(){
    const idx=Number($("esg-cell").value);
    const a=analyzeEnsembleSurfaceGap(idx),r=a.row;
    $("val-esg-cell").textContent=r.label+", brecha "+r.bin
      +" puntos Elo (n="+r.n.toLocaleString("es-MX")+", "
      +fmt(r.share*100,1)+" % del test, brecha media "
      +fmt(r.mean_gap,1)+")";
    $("out-esg-main").textContent="favorito gana "
      +fmt(r.fav_win_rate*100,1)+" %; ensamble predice "
      +fmt(r.mean_p_fav*100,1)+" %";
    $("out-esg-brier").textContent="Brier ensamble "
      +fmt(r.brier_ens,5)+" contra Elo "+fmt(r.brier_elo,5)
      +": ganancia "+signed(r.gain_brier);
    const g=ESG_ROWS[7],h=ESG_ROWS[0];
    $("out-esg-contrast").textContent="la dura gana en sus "
      +"seis celdas (0-100: "+signed(h.gain_brier)+"); "
      +"hierba 100-200 pierde "+signed(g.gain_brier)
      +" (n="+g.n.toLocaleString("es-MX")
      +") y en validacion -0,002942; arcilla 200+ -0,001954";
    $("out-esg-ladder").textContent=ESG_ROWS.map((x)=>
      x.label+" "+x.bin+": "+signed(x.gain_brier)).join(" \u00b7 ");
  }
  $("esg-cell").addEventListener("input",render);
  render();
}
