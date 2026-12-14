"use strict";
/* Error del ensamble por indoor/outdoor proxy (ola 46).
   DATOS REALES: muestra comun ATP, pesos congelados,
   proxy por tourney_name declarado (la cache no trae
   campo indoor; resto = proxy outdoor/no clasificado).
   Identico a crossover/ensemble_indoor_proxy.py. */
const EIP_SIGNED=[{"label": "Paris Masters", "period": "validación 2018-2021", "n": 195, "brier": 0.206505, "fav_win_rate": 0.6923, "mean_p_fav": 0.6595, "gap": 0.0328}, {"label": "finales indoor proxy", "period": "validación 2018-2021", "n": 98, "brier": 0.214229, "fav_win_rate": 0.6837, "mean_p_fav": 0.6424, "gap": 0.0413}, {"label": "otros indoor proxy", "period": "validación 2018-2021", "n": 1207, "brier": 0.216073, "fav_win_rate": 0.6545, "mean_p_fav": 0.6303, "gap": 0.0242}, {"label": "resto (proxy outdoor/no clasificado)", "period": "validación 2018-2021", "n": 6945, "brier": 0.213866, "fav_win_rate": 0.6515, "mean_p_fav": 0.6405, "gap": 0.011}, {"label": "Paris Masters", "period": "test 2022-2026", "n": 216, "brier": 0.207031, "fav_win_rate": 0.6852, "mean_p_fav": 0.6606, "gap": 0.0246}, {"label": "finales indoor proxy", "period": "test 2022-2026", "n": 104, "brier": 0.207133, "fav_win_rate": 0.6635, "mean_p_fav": 0.6511, "gap": 0.0124}, {"label": "otros indoor proxy", "period": "test 2022-2026", "n": 1211, "brier": 0.214502, "fav_win_rate": 0.6573, "mean_p_fav": 0.6415, "gap": 0.0158}, {"label": "resto (proxy outdoor/no clasificado)", "period": "test 2022-2026", "n": 9756, "brier": 0.21399, "fav_win_rate": 0.6507, "mean_p_fav": 0.6431, "gap": 0.0076}];
const EIP_BINS=[{"label": "indoor proxy (nombre)", "period": "validación 2018-2021", "n": 1500, "brier": 0.214709, "fav_win_rate": 0.6613, "mean_p_fav": 0.6349, "gap": 0.0264}, {"label": "resto (proxy outdoor/no clasificado)", "period": "validación 2018-2021", "n": 6945, "brier": 0.213866, "fav_win_rate": 0.6515, "mean_p_fav": 0.6405, "gap": 0.011}, {"label": "indoor proxy (nombre)", "period": "test 2022-2026", "n": 1531, "brier": 0.212948, "fav_win_rate": 0.6617, "mean_p_fav": 0.6449, "gap": 0.0168}, {"label": "resto (proxy outdoor/no clasificado)", "period": "test 2022-2026", "n": 9756, "brier": 0.21399, "fav_win_rate": 0.6507, "mean_p_fav": 0.6431, "gap": 0.0076}];
const EIP_HEADLINE=[{"label": "indoor proxy (nombre)", "period": "validación 2018-2021", "n": 1500, "brier": 0.214709, "fav_win_rate": 0.6613, "mean_p_fav": 0.6349, "gap": 0.0264}, {"label": "resto (proxy outdoor/no clasificado)", "period": "validación 2018-2021", "n": 6945, "brier": 0.213866, "fav_win_rate": 0.6515, "mean_p_fav": 0.6405, "gap": 0.011}, {"label": "indoor proxy (nombre)", "period": "test 2022-2026", "n": 1531, "brier": 0.212948, "fav_win_rate": 0.6617, "mean_p_fav": 0.6449, "gap": 0.0168}, {"label": "resto (proxy outdoor/no clasificado)", "period": "test 2022-2026", "n": 9756, "brier": 0.21399, "fav_win_rate": 0.6507, "mean_p_fav": 0.6431, "gap": 0.0076}];
const EIP_LABELS=["Paris Masters","finales indoor proxy",
  "otros indoor proxy",
  "resto (proxy outdoor/no clasificado)"];
function analyzeEnsembleIndoorProxy(index=0){
  if(!Number.isInteger(index)||index<0||index>=4)
    throw new Error("categoria fuera de la tabla");
  const label=EIP_LABELS[index];
  return {index,label,
    rows:EIP_SIGNED.filter((r)=>r.label===label),
    headline:EIP_HEADLINE,bins:EIP_BINS};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeEnsembleIndoorProxy,
    EIP_SIGNED,EIP_BINS,EIP_HEADLINE};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  const signed=(x)=>((x>=0?"+":"")+fmt(x*100)+" pp");
  function render(){
    const a=analyzeEnsembleIndoorProxy(
      Number($("eip-bin").value));
    const val=a.rows.find((r)=>r.period.startsWith("val"));
    const test=a.rows.find((r)=>r.period.startsWith("test"));
    const indoor=EIP_HEADLINE[2],resto=EIP_HEADLINE[3];
    $("val-eip-bin").textContent=a.label;
    $("out-eip-main").textContent=a.label+": brecha "
      +"validacion "+signed(val.gap)+" (n="
      +val.n.toLocaleString("es-MX")+"), test "
      +signed(test.gap)+" (n="
      +test.n.toLocaleString("es-MX")+", Brier "
      +fmt(test.brier,6)+")";
    $("out-eip-headline").textContent="test: indoor "
      +"proxy (nombre) "+signed(indoor.gap)+" (n="
      +indoor.n.toLocaleString("es-MX")+", Brier "
      +fmt(indoor.brier,6)+"); resto proxy "
      +signed(resto.gap)+" (n="
      +resto.n.toLocaleString("es-MX")+")";
    $("out-eip-bins").textContent="por tramo, "
      +"validacion: "+EIP_BINS.filter(
      (r)=>r.period.startsWith("val")).map((r)=>r.label
      +" "+signed(r.gap)).join(" \u00b7 ");
    $("out-eip-ladder").textContent=EIP_SIGNED.filter(
      (r)=>r.period.startsWith("test")).map((r)=>
      r.label+": "+signed(r.gap)).join(" \u00b7 ");
  }
  $("eip-bin").addEventListener("input",render);
  render();
}
