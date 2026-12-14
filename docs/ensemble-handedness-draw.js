"use strict";
/* Error del ensamble por cruce de manos x ronda del
   torneo (ola 85). DATOS REALES: muestra comun ATP
   n=19.732, pesos congelados, mano de favorito y
   rival y ronda reales, sin proxy; revisado, manos x
   ronda no existia, sin pivotar; 16 celdas con
   partidos, L-L chicas (minimo n=7), ruido declarado.
   Identico a crossover/ensemble_handedness_draw.py. */
const EHDR_SIGNED=[{"label": "favorito R, rival R grande (96+128)", "fav_hand": "R", "rival_hand": "R", "draw_bin": "grande (96+128)", "period": "validación 2018-2021", "n": 1651, "brier": 0.197481, "fav_win_rate": 0.6959, "mean_p_fav": 0.6658, "gap": 0.0301}, {"label": "favorito R, rival R mediano (48-64)", "fav_hand": "R", "rival_hand": "R", "draw_bin": "mediano (48-64)", "period": "validación 2018-2021", "n": 1322, "brier": 0.21568, "fav_win_rate": 0.6505, "mean_p_fav": 0.6418, "gap": 0.0087}, {"label": "favorito R, rival R chico (28+32)", "fav_hand": "R", "rival_hand": "R", "draw_bin": "chico (28+32)", "period": "validación 2018-2021", "n": 2915, "brier": 0.224546, "fav_win_rate": 0.6309, "mean_p_fav": 0.6249, "gap": 0.006}, {"label": "favorito R, rival R resto (24 o menos)", "fav_hand": "R", "rival_hand": "R", "draw_bin": "resto (24 o menos)", "period": "validación 2018-2021", "n": 370, "brier": 0.201592, "fav_win_rate": 0.6919, "mean_p_fav": 0.647, "gap": 0.0449}, {"label": "favorito R, rival L grande (96+128)", "fav_hand": "R", "rival_hand": "L", "draw_bin": "grande (96+128)", "period": "validación 2018-2021", "n": 308, "brier": 0.192005, "fav_win_rate": 0.7175, "mean_p_fav": 0.6653, "gap": 0.0522}, {"label": "favorito R, rival L mediano (48-64)", "fav_hand": "R", "rival_hand": "L", "draw_bin": "mediano (48-64)", "period": "validación 2018-2021", "n": 228, "brier": 0.218529, "fav_win_rate": 0.6404, "mean_p_fav": 0.6456, "gap": -0.0052}, {"label": "favorito R, rival L chico (28+32)", "fav_hand": "R", "rival_hand": "L", "draw_bin": "chico (28+32)", "period": "validación 2018-2021", "n": 523, "brier": 0.22429, "fav_win_rate": 0.6367, "mean_p_fav": 0.6247, "gap": 0.012}, {"label": "favorito R, rival L resto (24 o menos)", "fav_hand": "R", "rival_hand": "L", "draw_bin": "resto (24 o menos)", "period": "validación 2018-2021", "n": 52, "brier": 0.203846, "fav_win_rate": 0.6731, "mean_p_fav": 0.6482, "gap": 0.0249}, {"label": "favorito L, rival R grande (96+128)", "fav_hand": "L", "rival_hand": "R", "draw_bin": "grande (96+128)", "period": "validación 2018-2021", "n": 236, "brier": 0.181574, "fav_win_rate": 0.678, "mean_p_fav": 0.6639, "gap": 0.0141}, {"label": "favorito L, rival R mediano (48-64)", "fav_hand": "L", "rival_hand": "R", "draw_bin": "mediano (48-64)", "period": "validación 2018-2021", "n": 174, "brier": 0.202445, "fav_win_rate": 0.6839, "mean_p_fav": 0.6672, "gap": 0.0167}, {"label": "favorito L, rival R chico (28+32)", "fav_hand": "L", "rival_hand": "R", "draw_bin": "chico (28+32)", "period": "validación 2018-2021", "n": 449, "brier": 0.230823, "fav_win_rate": 0.5902, "mean_p_fav": 0.5975, "gap": -0.0073}, {"label": "favorito L, rival R resto (24 o menos)", "fav_hand": "L", "rival_hand": "R", "draw_bin": "resto (24 o menos)", "period": "validación 2018-2021", "n": 43, "brier": 0.212782, "fav_win_rate": 0.7209, "mean_p_fav": 0.6707, "gap": 0.0502}, {"label": "favorito L, rival L grande (96+128)", "fav_hand": "L", "rival_hand": "L", "draw_bin": "grande (96+128)", "period": "validación 2018-2021", "n": 32, "brier": 0.209443, "fav_win_rate": 0.6562, "mean_p_fav": 0.6828, "gap": -0.0266}, {"label": "favorito L, rival L mediano (48-64)", "fav_hand": "L", "rival_hand": "L", "draw_bin": "mediano (48-64)", "period": "validación 2018-2021", "n": 29, "brier": 0.155763, "fav_win_rate": 0.7241, "mean_p_fav": 0.6857, "gap": 0.0384}, {"label": "favorito L, rival L chico (28+32)", "fav_hand": "L", "rival_hand": "L", "draw_bin": "chico (28+32)", "period": "validación 2018-2021", "n": 106, "brier": 0.24838, "fav_win_rate": 0.5566, "mean_p_fav": 0.5944, "gap": -0.0378}, {"label": "favorito L, rival L resto (24 o menos)", "fav_hand": "L", "rival_hand": "L", "draw_bin": "resto (24 o menos)", "period": "validación 2018-2021", "n": 7, "brier": 0.252716, "fav_win_rate": 0.2857, "mean_p_fav": 0.6586, "gap": -0.3729}, {"label": "favorito R, rival R grande (96+128)", "fav_hand": "R", "rival_hand": "R", "draw_bin": "grande (96+128)", "period": "test 2022-2026", "n": 3056, "brier": 0.19992, "fav_win_rate": 0.6878, "mean_p_fav": 0.6635, "gap": 0.0243}, {"label": "favorito R, rival R mediano (48-64)", "fav_hand": "R", "rival_hand": "R", "draw_bin": "mediano (48-64)", "period": "test 2022-2026", "n": 1099, "brier": 0.214022, "fav_win_rate": 0.6442, "mean_p_fav": 0.6422, "gap": 0.002}, {"label": "favorito R, rival R chico (28+32)", "fav_hand": "R", "rival_hand": "R", "draw_bin": "chico (28+32)", "period": "test 2022-2026", "n": 3849, "brier": 0.220905, "fav_win_rate": 0.6347, "mean_p_fav": 0.6333, "gap": 0.0014}, {"label": "favorito R, rival R resto (24 o menos)", "fav_hand": "R", "rival_hand": "R", "draw_bin": "resto (24 o menos)", "period": "test 2022-2026", "n": 505, "brier": 0.211402, "fav_win_rate": 0.6495, "mean_p_fav": 0.6477, "gap": 0.0018}, {"label": "favorito R, rival L grande (96+128)", "fav_hand": "R", "rival_hand": "L", "draw_bin": "grande (96+128)", "period": "test 2022-2026", "n": 494, "brier": 0.202161, "fav_win_rate": 0.6842, "mean_p_fav": 0.6636, "gap": 0.0206}, {"label": "favorito R, rival L mediano (48-64)", "fav_hand": "R", "rival_hand": "L", "draw_bin": "mediano (48-64)", "period": "test 2022-2026", "n": 163, "brier": 0.218883, "fav_win_rate": 0.681, "mean_p_fav": 0.6491, "gap": 0.0319}, {"label": "favorito R, rival L chico (28+32)", "fav_hand": "R", "rival_hand": "L", "draw_bin": "chico (28+32)", "period": "test 2022-2026", "n": 651, "brier": 0.225876, "fav_win_rate": 0.6298, "mean_p_fav": 0.6323, "gap": -0.0025}, {"label": "favorito R, rival L resto (24 o menos)", "fav_hand": "R", "rival_hand": "L", "draw_bin": "resto (24 o menos)", "period": "test 2022-2026", "n": 71, "brier": 0.216222, "fav_win_rate": 0.662, "mean_p_fav": 0.6572, "gap": 0.0048}, {"label": "favorito L, rival R grande (96+128)", "fav_hand": "L", "rival_hand": "R", "draw_bin": "grande (96+128)", "period": "test 2022-2026", "n": 399, "brier": 0.217932, "fav_win_rate": 0.6416, "mean_p_fav": 0.635, "gap": 0.0066}, {"label": "favorito L, rival R mediano (48-64)", "fav_hand": "L", "rival_hand": "R", "draw_bin": "mediano (48-64)", "period": "test 2022-2026", "n": 143, "brier": 0.222708, "fav_win_rate": 0.6364, "mean_p_fav": 0.6115, "gap": 0.0249}, {"label": "favorito L, rival R chico (28+32)", "fav_hand": "L", "rival_hand": "R", "draw_bin": "chico (28+32)", "period": "test 2022-2026", "n": 577, "brier": 0.226148, "fav_win_rate": 0.6239, "mean_p_fav": 0.6145, "gap": 0.0094}, {"label": "favorito L, rival R resto (24 o menos)", "fav_hand": "L", "rival_hand": "R", "draw_bin": "resto (24 o menos)", "period": "test 2022-2026", "n": 77, "brier": 0.251494, "fav_win_rate": 0.5455, "mean_p_fav": 0.6267, "gap": -0.0812}, {"label": "favorito L, rival L grande (96+128)", "fav_hand": "L", "rival_hand": "L", "draw_bin": "grande (96+128)", "period": "test 2022-2026", "n": 59, "brier": 0.221179, "fav_win_rate": 0.5763, "mean_p_fav": 0.6308, "gap": -0.0545}, {"label": "favorito L, rival L mediano (48-64)", "fav_hand": "L", "rival_hand": "L", "draw_bin": "mediano (48-64)", "period": "test 2022-2026", "n": 12, "brier": 0.291844, "fav_win_rate": 0.5, "mean_p_fav": 0.6613, "gap": -0.1613}, {"label": "favorito L, rival L chico (28+32)", "fav_hand": "L", "rival_hand": "L", "draw_bin": "chico (28+32)", "period": "test 2022-2026", "n": 91, "brier": 0.216602, "fav_win_rate": 0.6044, "mean_p_fav": 0.6239, "gap": -0.0195}, {"label": "favorito L, rival L resto (24 o menos)", "fav_hand": "L", "rival_hand": "L", "draw_bin": "resto (24 o menos)", "period": "test 2022-2026", "n": 9, "brier": 0.228641, "fav_win_rate": 0.6667, "mean_p_fav": 0.6092, "gap": 0.0575}];
const EHDR_BINS=[{"label": "favorito L, rival L grande (96+128)", "fav_hand": "L", "rival_hand": "L", "draw_bin": "grande (96+128)", "period": "validación 2018-2021", "n": 32, "brier": 0.209443, "fav_win_rate": 0.6562, "mean_p_fav": 0.6828, "gap": -0.0266}, {"label": "favorito L, rival L mediano (48-64)", "fav_hand": "L", "rival_hand": "L", "draw_bin": "mediano (48-64)", "period": "validación 2018-2021", "n": 29, "brier": 0.155763, "fav_win_rate": 0.7241, "mean_p_fav": 0.6857, "gap": 0.0384}, {"label": "favorito L, rival L chico (28+32)", "fav_hand": "L", "rival_hand": "L", "draw_bin": "chico (28+32)", "period": "validación 2018-2021", "n": 106, "brier": 0.24838, "fav_win_rate": 0.5566, "mean_p_fav": 0.5944, "gap": -0.0378}, {"label": "favorito L, rival L resto (24 o menos)", "fav_hand": "L", "rival_hand": "L", "draw_bin": "resto (24 o menos)", "period": "validación 2018-2021", "n": 7, "brier": 0.252716, "fav_win_rate": 0.2857, "mean_p_fav": 0.6586, "gap": -0.3729}, {"label": "favorito L, rival L grande (96+128)", "fav_hand": "L", "rival_hand": "L", "draw_bin": "grande (96+128)", "period": "test 2022-2026", "n": 59, "brier": 0.221179, "fav_win_rate": 0.5763, "mean_p_fav": 0.6308, "gap": -0.0545}, {"label": "favorito L, rival L mediano (48-64)", "fav_hand": "L", "rival_hand": "L", "draw_bin": "mediano (48-64)", "period": "test 2022-2026", "n": 12, "brier": 0.291844, "fav_win_rate": 0.5, "mean_p_fav": 0.6613, "gap": -0.1613}, {"label": "favorito L, rival L chico (28+32)", "fav_hand": "L", "rival_hand": "L", "draw_bin": "chico (28+32)", "period": "test 2022-2026", "n": 91, "brier": 0.216602, "fav_win_rate": 0.6044, "mean_p_fav": 0.6239, "gap": -0.0195}, {"label": "favorito L, rival L resto (24 o menos)", "fav_hand": "L", "rival_hand": "L", "draw_bin": "resto (24 o menos)", "period": "test 2022-2026", "n": 9, "brier": 0.228641, "fav_win_rate": 0.6667, "mean_p_fav": 0.6092, "gap": 0.0575}];
const EHDR_HEADLINE=[{"label": "favorito R, rival R grande (96+128)", "fav_hand": "R", "rival_hand": "R", "draw_bin": "grande (96+128)", "period": "test 2022-2026", "n": 3056, "brier": 0.19992, "fav_win_rate": 0.6878, "mean_p_fav": 0.6635, "gap": 0.0243}, {"label": "favorito R, rival R mediano (48-64)", "fav_hand": "R", "rival_hand": "R", "draw_bin": "mediano (48-64)", "period": "test 2022-2026", "n": 1099, "brier": 0.214022, "fav_win_rate": 0.6442, "mean_p_fav": 0.6422, "gap": 0.002}, {"label": "favorito R, rival R chico (28+32)", "fav_hand": "R", "rival_hand": "R", "draw_bin": "chico (28+32)", "period": "test 2022-2026", "n": 3849, "brier": 0.220905, "fav_win_rate": 0.6347, "mean_p_fav": 0.6333, "gap": 0.0014}, {"label": "favorito R, rival R resto (24 o menos)", "fav_hand": "R", "rival_hand": "R", "draw_bin": "resto (24 o menos)", "period": "test 2022-2026", "n": 505, "brier": 0.211402, "fav_win_rate": 0.6495, "mean_p_fav": 0.6477, "gap": 0.0018}, {"label": "favorito R, rival L grande (96+128)", "fav_hand": "R", "rival_hand": "L", "draw_bin": "grande (96+128)", "period": "test 2022-2026", "n": 494, "brier": 0.202161, "fav_win_rate": 0.6842, "mean_p_fav": 0.6636, "gap": 0.0206}, {"label": "favorito R, rival L mediano (48-64)", "fav_hand": "R", "rival_hand": "L", "draw_bin": "mediano (48-64)", "period": "test 2022-2026", "n": 163, "brier": 0.218883, "fav_win_rate": 0.681, "mean_p_fav": 0.6491, "gap": 0.0319}, {"label": "favorito R, rival L chico (28+32)", "fav_hand": "R", "rival_hand": "L", "draw_bin": "chico (28+32)", "period": "test 2022-2026", "n": 651, "brier": 0.225876, "fav_win_rate": 0.6298, "mean_p_fav": 0.6323, "gap": -0.0025}, {"label": "favorito R, rival L resto (24 o menos)", "fav_hand": "R", "rival_hand": "L", "draw_bin": "resto (24 o menos)", "period": "test 2022-2026", "n": 71, "brier": 0.216222, "fav_win_rate": 0.662, "mean_p_fav": 0.6572, "gap": 0.0048}, {"label": "favorito L, rival R grande (96+128)", "fav_hand": "L", "rival_hand": "R", "draw_bin": "grande (96+128)", "period": "test 2022-2026", "n": 399, "brier": 0.217932, "fav_win_rate": 0.6416, "mean_p_fav": 0.635, "gap": 0.0066}, {"label": "favorito L, rival R mediano (48-64)", "fav_hand": "L", "rival_hand": "R", "draw_bin": "mediano (48-64)", "period": "test 2022-2026", "n": 143, "brier": 0.222708, "fav_win_rate": 0.6364, "mean_p_fav": 0.6115, "gap": 0.0249}, {"label": "favorito L, rival R chico (28+32)", "fav_hand": "L", "rival_hand": "R", "draw_bin": "chico (28+32)", "period": "test 2022-2026", "n": 577, "brier": 0.226148, "fav_win_rate": 0.6239, "mean_p_fav": 0.6145, "gap": 0.0094}, {"label": "favorito L, rival R resto (24 o menos)", "fav_hand": "L", "rival_hand": "R", "draw_bin": "resto (24 o menos)", "period": "test 2022-2026", "n": 77, "brier": 0.251494, "fav_win_rate": 0.5455, "mean_p_fav": 0.6267, "gap": -0.0812}, {"label": "favorito L, rival L grande (96+128)", "fav_hand": "L", "rival_hand": "L", "draw_bin": "grande (96+128)", "period": "test 2022-2026", "n": 59, "brier": 0.221179, "fav_win_rate": 0.5763, "mean_p_fav": 0.6308, "gap": -0.0545}, {"label": "favorito L, rival L mediano (48-64)", "fav_hand": "L", "rival_hand": "L", "draw_bin": "mediano (48-64)", "period": "test 2022-2026", "n": 12, "brier": 0.291844, "fav_win_rate": 0.5, "mean_p_fav": 0.6613, "gap": -0.1613}, {"label": "favorito L, rival L chico (28+32)", "fav_hand": "L", "rival_hand": "L", "draw_bin": "chico (28+32)", "period": "test 2022-2026", "n": 91, "brier": 0.216602, "fav_win_rate": 0.6044, "mean_p_fav": 0.6239, "gap": -0.0195}, {"label": "favorito L, rival L resto (24 o menos)", "fav_hand": "L", "rival_hand": "L", "draw_bin": "resto (24 o menos)", "period": "test 2022-2026", "n": 9, "brier": 0.228641, "fav_win_rate": 0.6667, "mean_p_fav": 0.6092, "gap": 0.0575}];
const EHDR_LABELS=["favorito R, rival R grande (96+128)", "favorito R, rival R mediano (48-64)", "favorito R, rival R chico (28+32)", "favorito R, rival R resto (24 o menos)", "favorito R, rival L grande (96+128)", "favorito R, rival L mediano (48-64)", "favorito R, rival L chico (28+32)", "favorito R, rival L resto (24 o menos)", "favorito L, rival R grande (96+128)", "favorito L, rival R mediano (48-64)", "favorito L, rival R chico (28+32)", "favorito L, rival R resto (24 o menos)", "favorito L, rival L grande (96+128)", "favorito L, rival L mediano (48-64)", "favorito L, rival L chico (28+32)", "favorito L, rival L resto (24 o menos)"];
function analyzeEnsembleHandednessDraw(index=0){
  if(!Number.isInteger(index)||index<0||index>=16)
    throw new Error("celda fuera de la tabla");
  const label=EHDR_LABELS[index];
  return {index,label,
    rows:EHDR_SIGNED.filter((r)=>r.label===label),
    headline:EHDR_HEADLINE,bins:EHDR_BINS,
    signed:EHDR_SIGNED};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeEnsembleHandednessDraw,
    EHDR_SIGNED,EHDR_BINS,EHDR_HEADLINE,EHDR_LABELS};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,dec=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:dec,maximumFractionDigits:dec});
  const signed=(x)=>((x>=0?"+":"")+fmt(x*100)+" pp");
  let period="test", hover=-1, anim=1, raf=null;
  const reduced=window.matchMedia(
    "(prefers-reduced-motion: reduce)").matches;
  const DRAWS=["grande (96+128)","mediano (48-64)",
    "chico (28+32)","resto (24 o menos)"];
  const DRAW_NAMES={"grande (96+128)":"grande",
    "mediano (48-64)":"mediano","chico (28+32)":"chico",
    "resto (24 o menos)":"resto"};
  function chartRows(){
    return DRAWS.map((lv)=>
      EHDR_SIGNED.find((r)=>r.fav_hand==="R"&&r.rival_hand==="R"
        &&r.draw_bin===lv
        &&r.period.startsWith(period))||null);}
  function draw(){
    const cv=$("chart-ehdr"); if(!cv) return;
    const ctx=cv.getContext("2d"), W=cv.width, H=cv.height;
    const dark=document.documentElement.dataset.theme==="dark";
    const ink=dark?"#f0e8d8":"#171510",
      muted=dark?"#b8ad94":"#6d6655",
      cobalt=dark?"#8fa8ff":"#1d3fae",
      red=dark?"#ff9a8a":"#a33327",
      paper=dark?"#1c1a16":"#fbf8ef";
    ctx.fillStyle=paper; ctx.fillRect(0,0,W,H);
    const rows=chartRows(), padL=54, padR=16, padT=34, padB=64;
    const maxAbs=0.10, zeroY=padT+(H-padT-padB)/2;
    const scale=(H-padT-padB)/2/maxAbs;
    ctx.strokeStyle=muted; ctx.lineWidth=1;
    [-0.09,-0.06,-0.03,0,0.03,0.06,0.09].forEach((g)=>{
      const y=zeroY-g*scale;
      ctx.globalAlpha=g===0?0.9:0.35;
      ctx.beginPath(); ctx.moveTo(padL,y);
      ctx.lineTo(W-padR,y); ctx.stroke();
      ctx.globalAlpha=1; ctx.fillStyle=muted;
      ctx.font="12px 'IBM Plex Mono',monospace";
      ctx.textAlign="right";
      ctx.fillText((g>0?"+":"")+fmt(g*100,0),padL-6,y+4);});
    ctx.fillStyle=ink; ctx.textAlign="left";
    ctx.font="bold 15px 'IBM Plex Mono',monospace";
    ctx.fillText("brecha favorito R rival R por tamano del cuadro, "
      +(period==="test"?"test 2022-2026":"validación 2018-2021")
      +" (pp)",padL,20);
    const bw=(W-padL-padR)/rows.length;
    rows.forEach((r,i)=>{
      const x=padL+i*bw+bw*0.18, w=bw*0.64;
      ctx.save(); ctx.translate(x+w/2,H-8);
      ctx.rotate(-Math.PI/4); ctx.textAlign="right";
      ctx.fillStyle=i===hover?ink:muted;
      ctx.font=(i===hover?"bold ":"")
        +"11px 'IBM Plex Mono',monospace";
      ctx.fillText("fav R rival R "+DRAW_NAMES[DRAWS[i]],0,0);
      ctx.restore();
      if(!r){ ctx.fillStyle=muted; ctx.textAlign="center";
        ctx.font="11px 'IBM Plex Mono',monospace";
        ctx.fillText("vacía",x+w/2,zeroY-8); return; }
      const h=r.gap*scale*anim;
      ctx.fillStyle=r.gap>=0?cobalt:red;
      if(i===hover){ ctx.strokeStyle=ink; ctx.lineWidth=2; }
      ctx.fillRect(x,zeroY-Math.max(h,0),w,Math.abs(h));
      if(i===hover) ctx.strokeRect(x,zeroY-Math.max(h,0),
        w,Math.abs(h));
      if(anim>0.95){
        ctx.fillStyle=ink; ctx.textAlign="center";
        ctx.font="bold 12px 'IBM Plex Mono',monospace";
        ctx.fillText(signed(r.gap),x+w/2,
          r.gap>=0?zeroY-h-6:zeroY-h+16);}});
    if(hover>=0&&rows[hover]){
      const x=padL+hover*bw+bw/2;
      ctx.strokeStyle=ink; ctx.setLineDash([4,4]);
      ctx.beginPath(); ctx.moveTo(x,padT);
      ctx.lineTo(x,H-padB); ctx.stroke(); ctx.setLineDash([]);}
  }
  function animate(){
    if(reduced){ anim=1; draw(); return; }
    const t0=performance.now(); anim=0;
    const step=(t)=>{ anim=Math.min(1,(t-t0)/650);
      anim=1-Math.pow(1-anim,3); draw();
      if(anim<1) raf=requestAnimationFrame(step); };
    if(raf) cancelAnimationFrame(raf);
    raf=requestAnimationFrame(step);}
  function render(){
    const a=analyzeEnsembleHandednessDraw(
      Number($("ehdr-bin").value));
    const val=a.rows.find((r)=>r.period.startsWith("val"));
    const test=a.rows.find((r)=>r.period.startsWith("test"));
    $("val-ehdr-bin").textContent=a.label;
    $("out-ehdr-main").textContent=a.label+": brecha "
      +(val?"validación "+signed(val.gap)+" (n="
        +val.n.toLocaleString("es-MX")+")"
        :"validación sin partidos (n=0, celda vacía)")
      +(test?", test "+signed(test.gap)+" (n="
        +test.n.toLocaleString("es-MX")+", Brier "
        +fmt(test.brier,6)+")"
        :", test sin partidos (n=0, celda vacía)");
    $("out-ehdr-headline").textContent="en cuadro grande R-R replica positivo y L-L replica negativo: "+EHDR_SIGNED
      .filter((r)=>r.draw_bin.startsWith("grande")
        &&((r.fav_hand==="R"&&r.rival_hand==="R")
        ||(r.fav_hand==="L"&&r.rival_hand==="L")))
      .map((r)=>r.period.split(" ")[0]+" "+r.label+" "
        +signed(r.gap)+" (n="+r.n+")").join(" \u00b7 ");
    $("out-ehdr-bins").textContent="favorito L rival L en cuadro chico replica negativo y mediano voltea chico; L-R resto voltea: "
      +EHDR_SIGNED
      .filter((r)=>(r.fav_hand==="L"&&r.rival_hand==="L"
        &&(r.draw_bin.startsWith("chico")
        ||r.draw_bin.startsWith("mediano")))
        ||(r.fav_hand==="L"&&r.rival_hand==="R"
        &&r.draw_bin.startsWith("resto")))
      .map((r)=>r.period.split(" ")[0]+" "+r.label
        +" "+signed(r.gap)+" (n="+r.n+")").join(" \u00b7 ");
    $("out-ehdr-ladder").textContent=EHDR_SIGNED.map((r)=>
      r.period.split(" ")[0]+" "+r.label+": "
      +signed(r.gap)).join(" \u00b7 ");
    draw();
  }
  $("ehdr-bin").addEventListener("input",render);
  document.querySelectorAll("[data-ehdr-period]")
    .forEach((b)=>b.addEventListener("click",()=>{
      period=b.dataset.ehdrPeriod;
      document.querySelectorAll("[data-ehdr-period]")
        .forEach((x)=>x.setAttribute("aria-pressed",
          String(x===b)));
      animate();}));
  const cv=$("chart-ehdr"), tip=$("tip-ehdr");
  if(cv){
    const pick=(ev)=>{
      const rect=cv.getBoundingClientRect();
      const x=(ev.clientX-rect.left)*cv.width/rect.width;
      const padL=54,padR=16;
      const i=Math.floor((x-padL)
        /((cv.width-padL-padR)/4));
      hover=(i>=0&&i<4)?i:-1; draw();
      if(tip){
        const r=hover>=0?chartRows()[hover]:null;
        tip.textContent=r?r.label+" · "+r.period
          +": brecha "+signed(r.gap)+", n="
          +r.n.toLocaleString("es-MX")+", Brier "
          +fmt(r.brier,6)
          :(hover>=0?EHDR_LABELS[hover]
            +": celda vacía en este periodo, declarado"
            :"Pasa el cursor o toca una barra.");
      }};
    cv.addEventListener("pointermove",pick);
    cv.addEventListener("pointerleave",()=>{
      hover=-1; draw();});
    cv.addEventListener("click",(ev)=>{ pick(ev);
      if(hover>=0){ $( "ehdr-bin").value=hover; render(); }});
  }
  const dl=(name,href)=>{ const a=document.createElement("a");
    a.href=href; a.download=name; a.click(); };
  const csvBtn=$("ehdr-csv"), pngBtn=$("ehdr-png");
  if(csvBtn) csvBtn.addEventListener("click",()=>{
    const head="label,fav_hand,rival_hand,draw_bin,period,n,brier,"
      +"fav_win_rate,mean_p_fav,gap\n";
    const body=EHDR_SIGNED.map((r)=>[r.label,r.fav_hand,r.rival_hand,
      r.draw_bin,r.period,r.n,r.brier,r.fav_win_rate,
      r.mean_p_fav,r.gap].join(",")).join("\n");
    dl("ensemble_handedness_draw.csv",
      URL.createObjectURL(new Blob([head+body],
        {type:"text/csv"})));});
  if(pngBtn) pngBtn.addEventListener("click",()=>{
    draw(); dl("ensemble_handedness_draw.png",
      cv.toDataURL("image/png"));});
  document.addEventListener("hub:theme",draw);
  render(); animate();
}
