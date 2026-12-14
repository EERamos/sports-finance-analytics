"use strict";
/* Recalibración del gran ensamble (ola 26). DATOS REALES:
   a=1,15 elegido SOLO en validación por log-loss (rejilla
   0,80-1,60), congelado y confirmado en test. Idéntico a
   crossover/ensemble_recalibration.py. */
const ER_PERIODS=["test 2022-2026","validación 2018-2021"];
const ER_CHOSEN_A=1.15;
const ER_DATA={"test 2022-2026": {"n": 11287, "before": {"brier": 0.21385, "log_loss": 0.61532, "accuracy": 0.6522, "ece_bins": 0.01535}, "after": {"brier": 0.21366, "log_loss": 0.61467, "accuracy": 0.6522, "ece_bins": 0.01182}, "bins_before": [{"period": "test 2022-2026", "bin": "50–55 %", "lo": 0.5, "hi": 0.55, "n": 2419, "share": 0.2143, "mean_p_fav": 0.525, "fav_win_rate": 0.5097, "gap": -0.0153, "brier": 0.24996, "error_share": 0.2505}, {"period": "test 2022-2026", "bin": "55–60 %", "lo": 0.55, "hi": 0.6, "n": 2182, "share": 0.1933, "mean_p_fav": 0.5749, "fav_win_rate": 0.5807, "gap": 0.0057, "brier": 0.24293, "error_share": 0.2196}, {"period": "test 2022-2026", "bin": "60–70 %", "lo": 0.6, "hi": 0.7, "n": 3572, "share": 0.3165, "mean_p_fav": 0.6473, "fav_win_rate": 0.6604, "gap": 0.0131, "brier": 0.22377, "error_share": 0.3312}, {"period": "test 2022-2026", "bin": "70–80 %", "lo": 0.7, "hi": 0.8, "n": 2132, "share": 0.1889, "mean_p_fav": 0.7441, "fav_win_rate": 0.7603, "gap": 0.0162, "brier": 0.18156, "error_share": 0.1604}, {"period": "test 2022-2026", "bin": "80–90 %", "lo": 0.8, "hi": 0.9, "n": 830, "share": 0.0735, "mean_p_fav": 0.8409, "fav_win_rate": 0.8892, "gap": 0.0482, "brier": 0.10138, "error_share": 0.0349}, {"period": "test 2022-2026", "bin": "90+ %", "lo": 0.9, "hi": 1.0, "n": 152, "share": 0.0135, "mean_p_fav": 0.9246, "fav_win_rate": 0.9408, "gap": 0.0162, "brier": 0.05554, "error_share": 0.0035}], "bins_after": [{"period": "test 2022-2026", "bin": "50–55 %", "lo": 0.5, "hi": 0.55, "n": 2117, "share": 0.1876, "mean_p_fav": 0.5252, "fav_win_rate": 0.5064, "gap": -0.0188, "brier": 0.25021, "error_share": 0.2196}, {"period": "test 2022-2026", "bin": "55–60 %", "lo": 0.55, "hi": 0.6, "n": 1927, "share": 0.1707, "mean_p_fav": 0.5747, "fav_win_rate": 0.5636, "gap": -0.0111, "brier": 0.24566, "error_share": 0.1963}, {"period": "test 2022-2026", "bin": "60–70 %", "lo": 0.6, "hi": 0.7, "n": 3388, "share": 0.3002, "mean_p_fav": 0.6478, "fav_win_rate": 0.6491, "gap": 0.0013, "brier": 0.2267, "error_share": 0.3185}, {"period": "test 2022-2026", "bin": "70–80 %", "lo": 0.7, "hi": 0.8, "n": 2386, "share": 0.2114, "mean_p_fav": 0.7458, "fav_win_rate": 0.7251, "gap": -0.0208, "brier": 0.1985, "error_share": 0.1964}, {"period": "test 2022-2026", "bin": "80–90 %", "lo": 0.8, "hi": 0.9, "n": 1171, "share": 0.1037, "mean_p_fav": 0.8427, "fav_win_rate": 0.8548, "gap": 0.0121, "brier": 0.12308, "error_share": 0.0598}, {"period": "test 2022-2026", "bin": "90+ %", "lo": 0.9, "hi": 1.0, "n": 298, "share": 0.0264, "mean_p_fav": 0.9295, "fav_win_rate": 0.9161, "gap": -0.0134, "brier": 0.07624, "error_share": 0.0094}]}, "validación 2018-2021": {"n": 8445, "before": {"brier": 0.21402, "log_loss": 0.61513, "accuracy": 0.6533, "ece_bins": 0.01495}, "after": {"brier": 0.21375, "log_loss": 0.6141, "accuracy": 0.6533, "ece_bins": 0.00803}, "bins_before": [{"period": "validación 2018-2021", "bin": "50–55 %", "lo": 0.5, "hi": 0.55, "n": 1918, "share": 0.2271, "mean_p_fav": 0.525, "fav_win_rate": 0.5224, "gap": -0.0026, "brier": 0.24928, "error_share": 0.2645}, {"period": "validación 2018-2021", "bin": "55–60 %", "lo": 0.55, "hi": 0.6, "n": 1715, "share": 0.2031, "mean_p_fav": 0.5748, "fav_win_rate": 0.5866, "gap": 0.0118, "brier": 0.24254, "error_share": 0.2301}, {"period": "validación 2018-2021", "bin": "60–70 %", "lo": 0.6, "hi": 0.7, "n": 2577, "share": 0.3052, "mean_p_fav": 0.6457, "fav_win_rate": 0.6616, "gap": 0.0159, "brier": 0.22374, "error_share": 0.319}, {"period": "validación 2018-2021", "bin": "70–80 %", "lo": 0.7, "hi": 0.8, "n": 1501, "share": 0.1777, "mean_p_fav": 0.744, "fav_win_rate": 0.7588, "gap": 0.0148, "brier": 0.18224, "error_share": 0.1513}, {"period": "validación 2018-2021", "bin": "80–90 %", "lo": 0.8, "hi": 0.9, "n": 608, "share": 0.072, "mean_p_fav": 0.8407, "fav_win_rate": 0.8947, "gap": 0.0541, "brier": 0.09568, "error_share": 0.0322}, {"period": "validación 2018-2021", "bin": "90+ %", "lo": 0.9, "hi": 1.0, "n": 126, "share": 0.0149, "mean_p_fav": 0.9213, "fav_win_rate": 0.9603, "gap": 0.039, "brier": 0.0396, "error_share": 0.0028}], "bins_after": [{"period": "validación 2018-2021", "bin": "50–55 %", "lo": 0.5, "hi": 0.55, "n": 1677, "share": 0.1986, "mean_p_fav": 0.5251, "fav_win_rate": 0.5206, "gap": -0.0046, "brier": 0.24933, "error_share": 0.2316}, {"period": "validación 2018-2021", "bin": "55–60 %", "lo": 0.55, "hi": 0.6, "n": 1542, "share": 0.1826, "mean_p_fav": 0.5751, "fav_win_rate": 0.5824, "gap": 0.0073, "brier": 0.2425, "error_share": 0.2072}, {"period": "validación 2018-2021", "bin": "60–70 %", "lo": 0.6, "hi": 0.7, "n": 2507, "share": 0.2969, "mean_p_fav": 0.6469, "fav_win_rate": 0.643, "gap": -0.0039, "brier": 0.22833, "error_share": 0.3171}, {"period": "validación 2018-2021", "bin": "70–80 %", "lo": 0.7, "hi": 0.8, "n": 1640, "share": 0.1942, "mean_p_fav": 0.7466, "fav_win_rate": 0.7287, "gap": -0.018, "brier": 0.19662, "error_share": 0.1786}, {"period": "validación 2018-2021", "bin": "80–90 %", "lo": 0.8, "hi": 0.9, "n": 850, "share": 0.1007, "mean_p_fav": 0.8429, "fav_win_rate": 0.8447, "gap": 0.0018, "brier": 0.1295, "error_share": 0.061}, {"period": "validación 2018-2021", "bin": "90+ %", "lo": 0.9, "hi": 1.0, "n": 229, "share": 0.0271, "mean_p_fav": 0.9299, "fav_win_rate": 0.9651, "gap": 0.0351, "brier": 0.03544, "error_share": 0.0045}]}};
const ER_LADDER=[{"a": 0.95, "val_log_loss": 0.61598, "val_brier": 0.21429, "test_log_loss": 0.61606, "test_brier": 0.21411}, {"a": 1.0, "val_log_loss": 0.61513, "val_brier": 0.21402, "test_log_loss": 0.61532, "test_brier": 0.21385}, {"a": 1.05, "val_log_loss": 0.61454, "val_brier": 0.21384, "test_log_loss": 0.61485, "test_brier": 0.21369}, {"a": 1.1, "val_log_loss": 0.6142, "val_brier": 0.21375, "test_log_loss": 0.61464, "test_brier": 0.21363}, {"a": 1.15, "val_log_loss": 0.6141, "val_brier": 0.21375, "test_log_loss": 0.61467, "test_brier": 0.21366}, {"a": 1.2, "val_log_loss": 0.61423, "val_brier": 0.21383, "test_log_loss": 0.61494, "test_brier": 0.21377}];
const ER_MAPPING=[{"p": 0.525, "p_recalibrated": 0.5287}, {"p": 0.65, "p_recalibrated": 0.6708}, {"p": 0.8409, "p_recalibrated": 0.8715}, {"p": 0.9246, "p_recalibrated": 0.947}];
function erRecalibrate(p,a){
  if(!(p>0&&p<1)||a<=0)throw new Error("p en (0,1) y a positivo");
  return 1/(1+Math.exp(-a*Math.log(p/(1-p))));}
function analyzeEnsembleRecalibration(index=0){
  if(!Number.isInteger(index)||index<0||index>=ER_PERIODS.length)
    throw new Error("periodo fuera de la tabla");
  const period=ER_PERIODS[index];
  const block=ER_DATA[period];
  return {index,period,chosenA:ER_CHOSEN_A,n:block.n,
    before:block.before,after:block.after,
    binsBefore:block.bins_before,binsAfter:block.bins_after,
    strongBefore:block.bins_before.find((r)=>r.bin==="80–90 %"),
    strongAfter:block.bins_after.find((r)=>r.bin==="80–90 %"),
    ladder:ER_LADDER,mapping:ER_MAPPING};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeEnsembleRecalibration,erRecalibrate,
    ER_PERIODS,ER_CHOSEN_A,ER_DATA,ER_LADDER,ER_MAPPING};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=1)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  const labels=["test 2022–2026","validación 2018–2021"];
  function render(){
    const idx=Number($("er-period").value);
    const a=analyzeEnsembleRecalibration(idx);
    $("val-er-period").textContent=labels[idx];
    $("out-er-main").textContent="a=1,15 (validación): Brier "
      +fmt(a.before.brier,5)+" → "+fmt(a.after.brier,5)
      +"; log-loss "+fmt(a.before.log_loss,5)+" → "
      +fmt(a.after.log_loss,5)+" (n="
      +a.n.toLocaleString("es-MX")+")";
    $("out-er-ece").textContent="ECE por tramos "
      +fmt(100*a.before.ece_bins,2)+" → "
      +fmt(100*a.after.ece_bins,2)+" pp; exactitud "
      +fmt(100*a.after.accuracy)+" % sin cambio (monótona)";
    const sb=a.strongBefore,sa=a.strongAfter;
    $("out-er-strong").textContent="favorito 80–90 %: brecha +"
      +fmt(100*sb.gap)+" pp (n="+sb.n.toLocaleString("es-MX")
      +") → +"+fmt(100*sa.gap)+" pp (n="
      +sa.n.toLocaleString("es-MX")+", otros partidos)";
    $("out-er-ladder").textContent="mapa p → p': "
      +a.mapping.map((m)=>fmt(100*m.p)+" % → "
        +fmt(100*m.p_recalibrated)+" %").join(" · ")
      +" · escalera a: "+a.ladder.map((r)=>
        fmt(r.a,2)+" log-loss test "+fmt(r.test_log_loss,5))
        .join(" · ");
  }
  $("er-period").addEventListener("input",render);
  render();
}
