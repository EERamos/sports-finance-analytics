"use strict";
/* Desglose del gran ensamble (ola 24). DATOS REALES: misma
   muestra común de la ola 22 por superficie y nivel, pesos
   congelados; tabla medida, sin interpolar. Idéntico a
   crossover/ensemble_breakdown.py. */
const EB_ROWS=[
 {"period": "test 2022-2026", "cut": "superficie", "group": "Hard", "label": "Dura", "n": 6644, "share": 0.5886, "brier_grand": 0.21282, "brier_elo": 0.21478, "gain_vs_elo": 0.00196, "brier_sr": 0.21286, "gain_vs_sr": 4.2e-05, "contribution_vs_elo": 0.001154, "accuracy": 0.6556},
 {"period": "test 2022-2026", "cut": "superficie", "group": "Clay", "label": "Arcilla", "n": 3530, "share": 0.3127, "brier_grand": 0.21737, "brier_elo": 0.21902, "gain_vs_elo": 0.001649, "brier_sr": 0.2176, "gain_vs_sr": 0.000224, "contribution_vs_elo": 0.000516, "accuracy": 0.6385},
 {"period": "test 2022-2026", "cut": "superficie", "group": "Grass", "label": "Hierba", "n": 1113, "share": 0.0986, "brier_grand": 0.20883, "brier_elo": 0.20918, "gain_vs_elo": 0.000348, "brier_sr": 0.20867, "gain_vs_sr": -0.000165, "contribution_vs_elo": 3.4e-05, "accuracy": 0.6748},
 {"period": "test 2022-2026", "cut": "nivel", "group": "A", "label": "ATP 250/500 (A)", "n": 5842, "share": 0.5176, "brier_grand": 0.22174, "brier_elo": 0.22363, "gain_vs_elo": 0.001883, "brier_sr": 0.22186, "gain_vs_sr": 0.000114, "contribution_vs_elo": 0.000974, "accuracy": 0.6306},
 {"period": "test 2022-2026", "cut": "nivel", "group": "M", "label": "Masters 1000 (M)", "n": 2925, "share": 0.2591, "brier_grand": 0.21911, "brier_elo": 0.22118, "gain_vs_elo": 0.002067, "brier_sr": 0.21924, "gain_vs_sr": 0.000126, "contribution_vs_elo": 0.000536, "accuracy": 0.6468},
 {"period": "test 2022-2026", "cut": "nivel", "group": "G", "label": "Grand Slam (G)", "n": 2002, "share": 0.1774, "brier_grand": 0.18352, "brier_elo": 0.18388, "gain_vs_elo": 0.000369, "brier_sr": 0.18337, "gain_vs_sr": -0.000148, "contribution_vs_elo": 6.5e-05, "accuracy": 0.7228},
 {"period": "test 2022-2026", "cut": "nivel", "group": "D", "label": "Davis Cup (D)", "n": 380, "share": 0.0337, "brier_grand": 0.21998, "brier_elo": 0.22326, "gain_vs_elo": 0.00328, "brier_sr": 0.22032, "gain_vs_sr": 0.000348, "contribution_vs_elo": 0.00011, "accuracy": 0.6368},
 {"period": "test 2022-2026", "cut": "nivel", "group": "F", "label": "Finales (F)", "n": 79, "share": 0.007, "brier_grand": 0.20739, "brier_elo": 0.21088, "gain_vs_elo": 0.003492, "brier_sr": 0.20756, "gain_vs_sr": 0.000169, "contribution_vs_elo": 2.4e-05, "accuracy": 0.6835},
 {"period": "test 2022-2026", "cut": "nivel", "group": "O", "label": "Nivel O (código de la fuente)", "n": 59, "share": 0.0052, "brier_grand": 0.16936, "brier_elo": 0.16809, "gain_vs_elo": -0.001272, "brier_sr": 0.16943, "gain_vs_sr": 7e-05, "contribution_vs_elo": -7e-06, "accuracy": 0.7119},
 {"period": "validación 2018-2021", "cut": "superficie", "group": "Hard", "label": "Dura", "n": 5152, "share": 0.6101, "brier_grand": 0.21239, "brier_elo": 0.21426, "gain_vs_elo": 0.001873, "brier_sr": 0.21239, "gain_vs_sr": 0.0, "contribution_vs_elo": 0.001142, "accuracy": 0.6574},
 {"period": "validación 2018-2021", "cut": "superficie", "group": "Clay", "label": "Arcilla", "n": 2437, "share": 0.2886, "brier_grand": 0.21823, "brier_elo": 0.22045, "gain_vs_elo": 0.002226, "brier_sr": 0.21825, "gain_vs_sr": 2e-05, "contribution_vs_elo": 0.000642, "accuracy": 0.6405},
 {"period": "validación 2018-2021", "cut": "superficie", "group": "Grass", "label": "Hierba", "n": 856, "share": 0.1014, "brier_grand": 0.2118, "brier_elo": 0.21379, "gain_vs_elo": 0.001992, "brier_sr": 0.21178, "gain_vs_sr": -1.9e-05, "contribution_vs_elo": 0.000202, "accuracy": 0.6647},
 {"period": "validación 2018-2021", "cut": "nivel", "group": "A", "label": "ATP 250/500 (A)", "n": 4682, "share": 0.5544, "brier_grand": 0.22425, "brier_elo": 0.22705, "gain_vs_elo": 0.002796, "brier_sr": 0.22426, "gain_vs_sr": 1e-05, "contribution_vs_elo": 0.00155, "accuracy": 0.6288},
 {"period": "validación 2018-2021", "cut": "nivel", "group": "M", "label": "Masters 1000 (M)", "n": 1725, "share": 0.2043, "brier_grand": 0.21729, "brier_elo": 0.21843, "gain_vs_elo": 0.001142, "brier_sr": 0.21737, "gain_vs_sr": 8e-05, "contribution_vs_elo": 0.000233, "accuracy": 0.6429},
 {"period": "validación 2018-2021", "cut": "nivel", "group": "G", "label": "Grand Slam (G)", "n": 1697, "share": 0.2009, "brier_grand": 0.1838, "brier_elo": 0.18493, "gain_vs_elo": 0.001128, "brier_sr": 0.18361, "gain_vs_sr": -0.000191, "contribution_vs_elo": 0.000227, "accuracy": 0.7266},
 {"period": "validación 2018-2021", "cut": "nivel", "group": "D", "label": "Davis Cup (D)", "n": 253, "share": 0.03, "brier_grand": 0.20237, "brier_elo": 0.20092, "gain_vs_elo": -0.001447, "brier_sr": 0.20288, "gain_vs_sr": 0.000504, "contribution_vs_elo": -4.3e-05, "accuracy": 0.6838},
 {"period": "validación 2018-2021", "cut": "nivel", "group": "F", "label": "Finales (F)", "n": 88, "share": 0.0104, "brier_grand": 0.22128, "brier_elo": 0.22319, "gain_vs_elo": 0.001906, "brier_sr": 0.22177, "gain_vs_sr": 0.000489, "contribution_vs_elo": 2e-05, "accuracy": 0.6591}];
const EB_VIEWS=[["test 2022-2026","superficie"],
 ["test 2022-2026","nivel"],
 ["validación 2018-2021","superficie"],
 ["validación 2018-2021","nivel"]];
function analyzeEnsembleBreakdown(index=0){
  if(!Number.isInteger(index)||index<0||index>=EB_VIEWS.length)
    throw new Error("vista fuera de la tabla");
  const [period,cut]=EB_VIEWS[index];
  const rows=EB_ROWS.filter((r)=>r.period===period&&r.cut===cut);
  const best=(key)=>rows.reduce((a,r)=>r[key]>a[key]?r:a,rows[0]);
  const worst=(key)=>rows.reduce((a,r)=>r[key]<a[key]?r:a,rows[0]);
  return {index,period,cut,rows,allRows:EB_ROWS,
    bestGainVsElo:best("gain_vs_elo"),
    bestContribution:best("contribution_vs_elo"),
    worstGainVsSr:worst("gain_vs_sr")};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeEnsembleBreakdown,EB_ROWS,EB_VIEWS};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=6)=>(x<0?"−":"")+Math.abs(x).toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  const signed=(x,d=6)=>(x>=0?"+":"−")+fmt(Math.abs(x),d);
  const labels=["test por superficie","test por nivel",
    "validación por superficie","validación por nivel"];
  function render(){
    const idx=Number($("eb-view").value);
    const a=analyzeEnsembleBreakdown(idx);
    $("val-eb-view").textContent=labels[idx];
    const b=a.bestContribution,w=a.worstGainVsSr;
    $("out-eb-best").textContent=b.label+": contribución "
      +signed(b.contribution_vs_elo)+" de la ganancia total "
      +"(ganancia/partido "+signed(b.gain_vs_elo)+", n="
      +b.n.toLocaleString("es-MX")+")";
    $("out-eb-worst").textContent=w.label+": ganancia vs "
      +"Elo+saque/resto "+signed(w.gain_vs_sr)
      +" (n="+w.n.toLocaleString("es-MX")+")";
    $("out-eb-total").textContent="contribuciones suman "
      +signed(a.rows.reduce((s,r)=>s+r.contribution_vs_elo,0))
      +" contra Elo solo";
    $("out-eb-ladder").textContent=a.rows.map((r)=>
      r.label+" n="+r.n.toLocaleString("es-MX")
      +": vs Elo "+signed(r.gain_vs_elo)
      +", vs Elo+S/R "+signed(r.gain_vs_sr)).join(" · ");
  }
  $("eb-view").addEventListener("input",render);
  render();
}
