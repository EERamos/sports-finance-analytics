"use strict";
/* Ensamble Bo3 por superficie (ola 35). DATOS REALES: test
   2022-2026, pesos congelados, temperatura por superficie
   elegida solo en validacion. Identico a
   crossover/ensemble_bo3_surface.py. */
const EBS_ROWS=[{"chosen_a": 1.05, "label": "Dura", "period": "test 2022-2026", "raw": {"brier": 0.218473, "fav_win_rate": 0.643, "log_loss": 0.625985, "mean_p_fav": 0.6432, "n": 5602}, "single": {"brier": 0.21847, "fav_win_rate": 0.643, "log_loss": 0.625973, "mean_p_fav": 0.6468, "n": 5602}, "single_a": 1.03, "surface": "Hard", "surface_m": {"brier": 0.218487, "fav_win_rate": 0.643, "log_loss": 0.626018, "mean_p_fav": 0.6492, "n": 5602}}, {"chosen_a": 0.95, "label": "Arcilla", "period": "test 2022-2026", "raw": {"brier": 0.223489, "fav_win_rate": 0.6244, "log_loss": 0.636487, "mean_p_fav": 0.632, "n": 2974}, "single": {"brier": 0.223517, "fav_win_rate": 0.6244, "log_loss": 0.636508, "mean_p_fav": 0.6354, "n": 2974}, "single_a": 1.03, "surface": "Clay", "surface_m": {"brier": 0.223514, "fav_win_rate": 0.6244, "log_loss": 0.636639, "mean_p_fav": 0.6263, "n": 2974}}, {"chosen_a": 1.17, "label": "Hierba", "period": "test 2022-2026", "raw": {"brier": 0.222955, "fav_win_rate": 0.6398, "log_loss": 0.636264, "mean_p_fav": 0.6223, "n": 669}, "single": {"brier": 0.222848, "fav_win_rate": 0.6398, "log_loss": 0.636003, "mean_p_fav": 0.6255, "n": 669}, "single_a": 1.03, "surface": "Grass", "surface_m": {"brier": 0.222712, "fav_win_rate": 0.6398, "log_loss": 0.63572, "mean_p_fav": 0.6401, "n": 669}}];
const EBS_SUMMARIES=[{"chosen_a": {"Clay": 0.95, "Grass": 1.17, "Hard": 1.05}, "period": "test 2022-2026", "raw": {"brier": 0.220411, "fav_win_rate": 0.6368, "log_loss": 0.630107, "mean_p_fav": 0.6381, "n": 9245}, "single": {"brier": 0.22041, "fav_win_rate": 0.6368, "log_loss": 0.630088, "mean_p_fav": 0.6416, "n": 9245}, "single_a": 1.03, "surface_m": {"brier": 0.22041, "fav_win_rate": 0.6368, "log_loss": 0.630136, "mean_p_fav": 0.6412, "n": 9245}}, {"chosen_a": {"Clay": 0.95, "Grass": 1.17, "Hard": 1.05}, "period": "validación 2018-2021", "raw": {"brier": 0.221807, "fav_win_rate": 0.6345, "log_loss": 0.632972, "mean_p_fav": 0.6318, "n": 6711}, "single": {"brier": 0.221795, "fav_win_rate": 0.6345, "log_loss": 0.632918, "mean_p_fav": 0.6351, "n": 6711}, "single_a": 1.03, "surface_m": {"brier": 0.221705, "fav_win_rate": 0.6345, "log_loss": 0.632769, "mean_p_fav": 0.6351, "n": 6711}}];
function analyzeEnsembleBo3Surface(index=2){
  if(!Number.isInteger(index)||index<0||index>=EBS_ROWS.length)
    throw new Error("celda fuera de la tabla");
  return {index,row:EBS_ROWS[index],rows:EBS_ROWS,
    summaries:EBS_SUMMARIES};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeEnsembleBo3Surface,EBS_ROWS,
    EBS_SUMMARIES};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  function render(){
    const idx=Number($("ebs-cell").value);
    const a=analyzeEnsembleBo3Surface(idx),r=a.row;
    const test=EBS_SUMMARIES[0];
    $("val-ebs-cell").textContent="Bo3, "+r.label.toLowerCase()
      +" (n="+r.raw.n.toLocaleString("es-MX")
      +", a de validacion "+fmt(r.chosen_a)+")";
    $("out-ebs-main").textContent="favorito gana "
      +fmt(r.raw.fav_win_rate*100,1)+" %; predicho crudo "
      +fmt(r.raw.mean_p_fav*100,1)+" %, por superficie "
      +fmt(r.surface_m.mean_p_fav*100,1)+" %, a unica "
      +fmt(r.single.mean_p_fav*100,1)+" %";
    $("out-ebs-brier").textContent="Brier celda: crudo "
      +fmt(r.raw.brier,6)+", por superficie "
      +fmt(r.surface_m.brier,6)+", a unica 1,03 "
      +fmt(r.single.brier,6);
    $("out-ebs-contrast").textContent="Bo3 agrupado test "
      +"(n="+test.raw.n.toLocaleString("es-MX")+"): crudo "
      +fmt(test.raw.brier,6)+", por superficie "
      +fmt(test.surface_m.brier,6)+", a unica "
      +fmt(test.single.brier,6)
      +": partir por superficie no gana";
    $("out-ebs-ladder").textContent=EBS_ROWS.map((x)=>
      x.label+" a="+fmt(x.chosen_a)+": Brier superficie "
      +fmt(x.surface_m.brier,6)+" contra unica "
      +fmt(x.single.brier,6)).join(" · ");
  }
  $("ebs-cell").addEventListener("input",render);
  render();
}
