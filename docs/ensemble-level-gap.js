"use strict";
/* Ensamble por nivel x brecha Elo (ola 31). DATOS REALES:
   test 2022-2026, pesos congelados. Identico a
   crossover/ensemble_level_gap.py. */
const ELG_ROWS=[{"bin": "0–100", "brier_elo": 0.23646, "brier_ens": 0.23412, "fav_win_rate": 0.5954, "gain_brier": 0.002338, "hi": 100.0, "label": "Grand Slam (G)", "level": "G", "lo": 0.0, "mean_gap": 48.1, "mean_p_fav": 0.5737, "n": 907, "period": "test 2022-2026", "share": 0.0804}, {"bin": "100–200", "brier_elo": 0.18195, "brier_ens": 0.18213, "fav_win_rate": 0.7706, "gain_brier": -0.000178, "hi": 200.0, "label": "Grand Slam (G)", "level": "G", "lo": 100.0, "mean_gap": 146.3, "mean_p_fav": 0.6807, "n": 571, "period": "test 2022-2026", "share": 0.0506}, {"bin": "200+", "brier_elo": 0.095, "brier_ens": 0.09744, "fav_win_rate": 0.8912, "gain_brier": -0.002443, "hi": null, "label": "Grand Slam (G)", "level": "G", "lo": 200.0, "mean_gap": 308.6, "mean_p_fav": 0.8169, "n": 524, "period": "test 2022-2026", "share": 0.0464}, {"bin": "0–100", "brier_elo": 0.24639, "brier_ens": 0.24421, "fav_win_rate": 0.569, "gain_brier": 0.002182, "hi": 100.0, "label": "Masters 1000 (M)", "level": "M", "lo": 0.0, "mean_gap": 47.1, "mean_p_fav": 0.5703, "n": 1385, "period": "test 2022-2026", "share": 0.1227}, {"bin": "100–200", "brier_elo": 0.22187, "brier_ens": 0.22061, "fav_win_rate": 0.667, "gain_brier": 0.001254, "hi": 200.0, "label": "Masters 1000 (M)", "level": "M", "lo": 100.0, "mean_gap": 144.4, "mean_p_fav": 0.6719, "n": 892, "period": "test 2022-2026", "share": 0.079}, {"bin": "200+", "brier_elo": 0.16636, "brier_ens": 0.16342, "fav_win_rate": 0.7855, "gain_brier": 0.002939, "hi": null, "label": "Masters 1000 (M)", "level": "M", "lo": 200.0, "mean_gap": 293.2, "mean_p_fav": 0.7959, "n": 648, "period": "test 2022-2026", "share": 0.0574}, {"bin": "0–100", "brier_elo": 0.24652, "brier_ens": 0.24359, "fav_win_rate": 0.5589, "gain_brier": 0.002927, "hi": 100.0, "label": "ATP 250/500 (A)", "level": "A", "lo": 0.0, "mean_gap": 47.3, "mean_p_fav": 0.5698, "n": 3369, "period": "test 2022-2026", "share": 0.2985}, {"bin": "100–200", "brier_elo": 0.21324, "brier_ens": 0.21254, "fav_win_rate": 0.6859, "gain_brier": 0.000701, "hi": 200.0, "label": "ATP 250/500 (A)", "level": "A", "lo": 100.0, "mean_gap": 142.9, "mean_p_fav": 0.6748, "n": 1627, "period": "test 2022-2026", "share": 0.1441}, {"bin": "200+", "brier_elo": 0.15245, "brier_ens": 0.15245, "fav_win_rate": 0.8097, "gain_brier": -3e-06, "hi": null, "label": "ATP 250/500 (A)", "level": "A", "lo": 200.0, "mean_gap": 277.5, "mean_p_fav": 0.7906, "n": 846, "period": "test 2022-2026", "share": 0.075}, {"bin": "0–100", "brier_elo": 0.24237, "brier_ens": 0.23915, "fav_win_rate": 0.5851, "gain_brier": 0.003217, "hi": 100.0, "label": "Otros (D/F/O)", "level": "X", "lo": 0.0, "mean_gap": 44.2, "mean_p_fav": 0.5715, "n": 282, "period": "test 2022-2026", "share": 0.025}, {"bin": "100–200", "brier_elo": 0.23647, "brier_ens": 0.23132, "fav_win_rate": 0.6286, "gain_brier": 0.005155, "hi": 200.0, "label": "Otros (D/F/O)", "level": "X", "lo": 100.0, "mean_gap": 140.0, "mean_p_fav": 0.6808, "n": 140, "period": "test 2022-2026", "share": 0.0124}, {"bin": "200+", "brier_elo": 0.10374, "brier_ens": 0.10564, "fav_win_rate": 0.8854, "gain_brier": -0.001892, "hi": null, "label": "Otros (D/F/O)", "level": "X", "lo": 200.0, "mean_gap": 285.7, "mean_p_fav": 0.7996, "n": 96, "period": "test 2022-2026", "share": 0.0085}];
function analyzeEnsembleLevelGap(index=2){
  if(!Number.isInteger(index)||index<0||index>=ELG_ROWS.length)
    throw new Error("celda fuera de la tabla");
  return {index,row:ELG_ROWS[index],rows:ELG_ROWS};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeEnsembleLevelGap,ELG_ROWS};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  const signed=(x,d=6)=>(x>0?"+":"")+fmt(x,d);
  function render(){
    const idx=Number($("elg-cell").value);
    const a=analyzeEnsembleLevelGap(idx),r=a.row;
    $("val-elg-cell").textContent=r.label+", brecha "+r.bin
      +" puntos Elo (n="+r.n.toLocaleString("es-MX")+", "
      +fmt(r.share*100,1)+" % del test, brecha media "
      +fmt(r.mean_gap,1)+")";
    $("out-elg-main").textContent="favorito gana "
      +fmt(r.fav_win_rate*100,1)+" %; ensamble predice "
      +fmt(r.mean_p_fav*100,1)+" %";
    $("out-elg-brier").textContent="Brier ensamble "
      +fmt(r.brier_ens,5)+" contra Elo "+fmt(r.brier_elo,5)
      +": ganancia "+signed(r.gain_brier);
    const g=ELG_ROWS[2],mm=ELG_ROWS[5];
    $("out-elg-contrast").textContent="en brecha 200+ el signo "
      +"depende del nivel: Grand Slam "+signed(g.gain_brier)
      +" (n="+g.n.toLocaleString("es-MX")+"), Masters "
      +signed(mm.gain_brier)+" (n="
      +mm.n.toLocaleString("es-MX")
      +"); en validacion, -0,001617 contra +0,002387";
    $("out-elg-ladder").textContent=ELG_ROWS.map((x)=>
      x.level+" "+x.bin+": "+signed(x.gain_brier)).join(" \u00b7 ");
  }
  $("elg-cell").addEventListener("input",render);
  render();
}
