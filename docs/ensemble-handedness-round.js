"use strict";
/* Error del ensamble por cruce de manos x ronda del
   torneo (ola 85). DATOS REALES: muestra comun ATP
   n=19.732, pesos congelados, mano de favorito y
   rival y ronda reales, sin proxy; revisado, manos x
   ronda no existia, sin pivotar; 16 celdas con
   partidos, L-L chicas (minimo n=7), ruido declarado.
   Identico a crossover/ensemble_handedness_round.py. */
const EHRD_SIGNED=[{"label": "favorito R, rival R temprana (R128+R64)", "fav_hand": "R", "rival_hand": "R", "round_bin": "temprana (R128+R64)", "period": "validación 2018-2021", "n": 1671, "brier": 0.205355, "fav_win_rate": 0.6721, "mean_p_fav": 0.6462, "gap": 0.0259}, {"label": "favorito R, rival R media (R32+R16)", "fav_hand": "R", "rival_hand": "R", "round_bin": "media (R32+R16)", "period": "validación 2018-2021", "n": 3102, "brier": 0.218701, "fav_win_rate": 0.6451, "mean_p_fav": 0.6388, "gap": 0.0063}, {"label": "favorito R, rival R tardía (QF+SF+F)", "fav_hand": "R", "rival_hand": "R", "round_bin": "tardía (QF+SF+F)", "period": "validación 2018-2021", "n": 1147, "brier": 0.219375, "fav_win_rate": 0.6486, "mean_p_fav": 0.6359, "gap": 0.0127}, {"label": "favorito R, rival R resto (RR o BR)", "fav_hand": "R", "rival_hand": "R", "round_bin": "resto (RR o BR)", "period": "validación 2018-2021", "n": 338, "brier": 0.198613, "fav_win_rate": 0.6982, "mean_p_fav": 0.6456, "gap": 0.0526}, {"label": "favorito R, rival L temprana (R128+R64)", "fav_hand": "R", "rival_hand": "L", "round_bin": "temprana (R128+R64)", "period": "validación 2018-2021", "n": 350, "brier": 0.207954, "fav_win_rate": 0.68, "mean_p_fav": 0.6469, "gap": 0.0331}, {"label": "favorito R, rival L media (R32+R16)", "fav_hand": "R", "rival_hand": "L", "round_bin": "media (R32+R16)", "period": "validación 2018-2021", "n": 545, "brier": 0.21629, "fav_win_rate": 0.6532, "mean_p_fav": 0.6418, "gap": 0.0114}, {"label": "favorito R, rival L tardía (QF+SF+F)", "fav_hand": "R", "rival_hand": "L", "round_bin": "tardía (QF+SF+F)", "period": "validación 2018-2021", "n": 167, "brier": 0.214843, "fav_win_rate": 0.6527, "mean_p_fav": 0.6274, "gap": 0.0253}, {"label": "favorito R, rival L resto (RR o BR)", "fav_hand": "R", "rival_hand": "L", "round_bin": "resto (RR o BR)", "period": "validación 2018-2021", "n": 49, "brier": 0.21071, "fav_win_rate": 0.6531, "mean_p_fav": 0.645, "gap": 0.0081}, {"label": "favorito L, rival R temprana (R128+R64)", "fav_hand": "L", "rival_hand": "R", "round_bin": "temprana (R128+R64)", "period": "validación 2018-2021", "n": 226, "brier": 0.204612, "fav_win_rate": 0.6504, "mean_p_fav": 0.6277, "gap": 0.0227}, {"label": "favorito L, rival R media (R32+R16)", "fav_hand": "L", "rival_hand": "R", "round_bin": "media (R32+R16)", "period": "validación 2018-2021", "n": 468, "brier": 0.213716, "fav_win_rate": 0.6261, "mean_p_fav": 0.6268, "gap": -0.0007}, {"label": "favorito L, rival R tardía (QF+SF+F)", "fav_hand": "L", "rival_hand": "R", "round_bin": "tardía (QF+SF+F)", "period": "validación 2018-2021", "n": 169, "brier": 0.217498, "fav_win_rate": 0.6213, "mean_p_fav": 0.642, "gap": -0.0207}, {"label": "favorito L, rival R resto (RR o BR)", "fav_hand": "L", "rival_hand": "R", "round_bin": "resto (RR o BR)", "period": "validación 2018-2021", "n": 39, "brier": 0.20122, "fav_win_rate": 0.7692, "mean_p_fav": 0.6716, "gap": 0.0976}, {"label": "favorito L, rival L temprana (R128+R64)", "fav_hand": "L", "rival_hand": "L", "round_bin": "temprana (R128+R64)", "period": "validación 2018-2021", "n": 41, "brier": 0.230282, "fav_win_rate": 0.5854, "mean_p_fav": 0.6351, "gap": -0.0497}, {"label": "favorito L, rival L media (R32+R16)", "fav_hand": "L", "rival_hand": "L", "round_bin": "media (R32+R16)", "period": "validación 2018-2021", "n": 98, "brier": 0.22359, "fav_win_rate": 0.602, "mean_p_fav": 0.6224, "gap": -0.0204}, {"label": "favorito L, rival L tardía (QF+SF+F)", "fav_hand": "L", "rival_hand": "L", "round_bin": "tardía (QF+SF+F)", "period": "validación 2018-2021", "n": 28, "brier": 0.221221, "fav_win_rate": 0.6429, "mean_p_fav": 0.6327, "gap": 0.0102}, {"label": "favorito L, rival L resto (RR o BR)", "fav_hand": "L", "rival_hand": "L", "round_bin": "resto (RR o BR)", "period": "validación 2018-2021", "n": 7, "brier": 0.252716, "fav_win_rate": 0.2857, "mean_p_fav": 0.6586, "gap": -0.3729}, {"label": "favorito R, rival R temprana (R128+R64)", "fav_hand": "R", "rival_hand": "R", "round_bin": "temprana (R128+R64)", "period": "test 2022-2026", "n": 2508, "brier": 0.209373, "fav_win_rate": 0.6639, "mean_p_fav": 0.6494, "gap": 0.0145}, {"label": "favorito R, rival R media (R32+R16)", "fav_hand": "R", "rival_hand": "R", "round_bin": "media (R32+R16)", "period": "test 2022-2026", "n": 4063, "brier": 0.212598, "fav_win_rate": 0.6542, "mean_p_fav": 0.6449, "gap": 0.0093}, {"label": "favorito R, rival R tardía (QF+SF+F)", "fav_hand": "R", "rival_hand": "R", "round_bin": "tardía (QF+SF+F)", "period": "test 2022-2026", "n": 1474, "brier": 0.213726, "fav_win_rate": 0.6513, "mean_p_fav": 0.6438, "gap": 0.0075}, {"label": "favorito R, rival R resto (RR o BR)", "fav_hand": "R", "rival_hand": "R", "round_bin": "resto (RR o BR)", "period": "test 2022-2026", "n": 464, "brier": 0.213928, "fav_win_rate": 0.6422, "mean_p_fav": 0.647, "gap": -0.0048}, {"label": "favorito R, rival L temprana (R128+R64)", "fav_hand": "R", "rival_hand": "L", "round_bin": "temprana (R128+R64)", "period": "test 2022-2026", "n": 408, "brier": 0.215804, "fav_win_rate": 0.6569, "mean_p_fav": 0.6461, "gap": 0.0108}, {"label": "favorito R, rival L media (R32+R16)", "fav_hand": "R", "rival_hand": "L", "round_bin": "media (R32+R16)", "period": "test 2022-2026", "n": 697, "brier": 0.216207, "fav_win_rate": 0.67, "mean_p_fav": 0.6448, "gap": 0.0252}, {"label": "favorito R, rival L tardía (QF+SF+F)", "fav_hand": "R", "rival_hand": "L", "round_bin": "tardía (QF+SF+F)", "period": "test 2022-2026", "n": 207, "brier": 0.21727, "fav_win_rate": 0.6087, "mean_p_fav": 0.6507, "gap": -0.042}, {"label": "favorito R, rival L resto (RR o BR)", "fav_hand": "R", "rival_hand": "L", "round_bin": "resto (RR o BR)", "period": "test 2022-2026", "n": 67, "brier": 0.212292, "fav_win_rate": 0.6716, "mean_p_fav": 0.6593, "gap": 0.0123}, {"label": "favorito L, rival R temprana (R128+R64)", "fav_hand": "L", "rival_hand": "R", "round_bin": "temprana (R128+R64)", "period": "test 2022-2026", "n": 374, "brier": 0.220421, "fav_win_rate": 0.6364, "mean_p_fav": 0.629, "gap": 0.0074}, {"label": "favorito L, rival R media (R32+R16)", "fav_hand": "L", "rival_hand": "R", "round_bin": "media (R32+R16)", "period": "test 2022-2026", "n": 552, "brier": 0.22615, "fav_win_rate": 0.6178, "mean_p_fav": 0.6179, "gap": -0.0001}, {"label": "favorito L, rival R tardía (QF+SF+F)", "fav_hand": "L", "rival_hand": "R", "round_bin": "tardía (QF+SF+F)", "period": "test 2022-2026", "n": 200, "brier": 0.217971, "fav_win_rate": 0.655, "mean_p_fav": 0.6172, "gap": 0.0378}, {"label": "favorito L, rival R resto (RR o BR)", "fav_hand": "L", "rival_hand": "R", "round_bin": "resto (RR o BR)", "period": "test 2022-2026", "n": 70, "brier": 0.254116, "fav_win_rate": 0.5571, "mean_p_fav": 0.6267, "gap": -0.0696}, {"label": "favorito L, rival L temprana (R128+R64)", "fav_hand": "L", "rival_hand": "L", "round_bin": "temprana (R128+R64)", "period": "test 2022-2026", "n": 49, "brier": 0.216754, "fav_win_rate": 0.5714, "mean_p_fav": 0.6242, "gap": -0.0528}, {"label": "favorito L, rival L media (R32+R16)", "fav_hand": "L", "rival_hand": "L", "round_bin": "media (R32+R16)", "period": "test 2022-2026", "n": 86, "brier": 0.236166, "fav_win_rate": 0.5349, "mean_p_fav": 0.6363, "gap": -0.1014}, {"label": "favorito L, rival L tardía (QF+SF+F)", "fav_hand": "L", "rival_hand": "L", "round_bin": "tardía (QF+SF+F)", "period": "test 2022-2026", "n": 27, "brier": 0.197452, "fav_win_rate": 0.7778, "mean_p_fav": 0.6159, "gap": 0.1619}, {"label": "favorito L, rival L resto (RR o BR)", "fav_hand": "L", "rival_hand": "L", "round_bin": "resto (RR o BR)", "period": "test 2022-2026", "n": 9, "brier": 0.228641, "fav_win_rate": 0.6667, "mean_p_fav": 0.6092, "gap": 0.0575}];
const EHRD_BINS=[{"label": "favorito L, rival L temprana (R128+R64)", "fav_hand": "L", "rival_hand": "L", "round_bin": "temprana (R128+R64)", "period": "validación 2018-2021", "n": 41, "brier": 0.230282, "fav_win_rate": 0.5854, "mean_p_fav": 0.6351, "gap": -0.0497}, {"label": "favorito L, rival L media (R32+R16)", "fav_hand": "L", "rival_hand": "L", "round_bin": "media (R32+R16)", "period": "validación 2018-2021", "n": 98, "brier": 0.22359, "fav_win_rate": 0.602, "mean_p_fav": 0.6224, "gap": -0.0204}, {"label": "favorito L, rival L tardía (QF+SF+F)", "fav_hand": "L", "rival_hand": "L", "round_bin": "tardía (QF+SF+F)", "period": "validación 2018-2021", "n": 28, "brier": 0.221221, "fav_win_rate": 0.6429, "mean_p_fav": 0.6327, "gap": 0.0102}, {"label": "favorito L, rival L resto (RR o BR)", "fav_hand": "L", "rival_hand": "L", "round_bin": "resto (RR o BR)", "period": "validación 2018-2021", "n": 7, "brier": 0.252716, "fav_win_rate": 0.2857, "mean_p_fav": 0.6586, "gap": -0.3729}, {"label": "favorito L, rival L temprana (R128+R64)", "fav_hand": "L", "rival_hand": "L", "round_bin": "temprana (R128+R64)", "period": "test 2022-2026", "n": 49, "brier": 0.216754, "fav_win_rate": 0.5714, "mean_p_fav": 0.6242, "gap": -0.0528}, {"label": "favorito L, rival L media (R32+R16)", "fav_hand": "L", "rival_hand": "L", "round_bin": "media (R32+R16)", "period": "test 2022-2026", "n": 86, "brier": 0.236166, "fav_win_rate": 0.5349, "mean_p_fav": 0.6363, "gap": -0.1014}, {"label": "favorito L, rival L tardía (QF+SF+F)", "fav_hand": "L", "rival_hand": "L", "round_bin": "tardía (QF+SF+F)", "period": "test 2022-2026", "n": 27, "brier": 0.197452, "fav_win_rate": 0.7778, "mean_p_fav": 0.6159, "gap": 0.1619}, {"label": "favorito L, rival L resto (RR o BR)", "fav_hand": "L", "rival_hand": "L", "round_bin": "resto (RR o BR)", "period": "test 2022-2026", "n": 9, "brier": 0.228641, "fav_win_rate": 0.6667, "mean_p_fav": 0.6092, "gap": 0.0575}];
const EHRD_HEADLINE=[{"label": "favorito R, rival R temprana (R128+R64)", "fav_hand": "R", "rival_hand": "R", "round_bin": "temprana (R128+R64)", "period": "test 2022-2026", "n": 2508, "brier": 0.209373, "fav_win_rate": 0.6639, "mean_p_fav": 0.6494, "gap": 0.0145}, {"label": "favorito R, rival R media (R32+R16)", "fav_hand": "R", "rival_hand": "R", "round_bin": "media (R32+R16)", "period": "test 2022-2026", "n": 4063, "brier": 0.212598, "fav_win_rate": 0.6542, "mean_p_fav": 0.6449, "gap": 0.0093}, {"label": "favorito R, rival R tardía (QF+SF+F)", "fav_hand": "R", "rival_hand": "R", "round_bin": "tardía (QF+SF+F)", "period": "test 2022-2026", "n": 1474, "brier": 0.213726, "fav_win_rate": 0.6513, "mean_p_fav": 0.6438, "gap": 0.0075}, {"label": "favorito R, rival R resto (RR o BR)", "fav_hand": "R", "rival_hand": "R", "round_bin": "resto (RR o BR)", "period": "test 2022-2026", "n": 464, "brier": 0.213928, "fav_win_rate": 0.6422, "mean_p_fav": 0.647, "gap": -0.0048}, {"label": "favorito R, rival L temprana (R128+R64)", "fav_hand": "R", "rival_hand": "L", "round_bin": "temprana (R128+R64)", "period": "test 2022-2026", "n": 408, "brier": 0.215804, "fav_win_rate": 0.6569, "mean_p_fav": 0.6461, "gap": 0.0108}, {"label": "favorito R, rival L media (R32+R16)", "fav_hand": "R", "rival_hand": "L", "round_bin": "media (R32+R16)", "period": "test 2022-2026", "n": 697, "brier": 0.216207, "fav_win_rate": 0.67, "mean_p_fav": 0.6448, "gap": 0.0252}, {"label": "favorito R, rival L tardía (QF+SF+F)", "fav_hand": "R", "rival_hand": "L", "round_bin": "tardía (QF+SF+F)", "period": "test 2022-2026", "n": 207, "brier": 0.21727, "fav_win_rate": 0.6087, "mean_p_fav": 0.6507, "gap": -0.042}, {"label": "favorito R, rival L resto (RR o BR)", "fav_hand": "R", "rival_hand": "L", "round_bin": "resto (RR o BR)", "period": "test 2022-2026", "n": 67, "brier": 0.212292, "fav_win_rate": 0.6716, "mean_p_fav": 0.6593, "gap": 0.0123}, {"label": "favorito L, rival R temprana (R128+R64)", "fav_hand": "L", "rival_hand": "R", "round_bin": "temprana (R128+R64)", "period": "test 2022-2026", "n": 374, "brier": 0.220421, "fav_win_rate": 0.6364, "mean_p_fav": 0.629, "gap": 0.0074}, {"label": "favorito L, rival R media (R32+R16)", "fav_hand": "L", "rival_hand": "R", "round_bin": "media (R32+R16)", "period": "test 2022-2026", "n": 552, "brier": 0.22615, "fav_win_rate": 0.6178, "mean_p_fav": 0.6179, "gap": -0.0001}, {"label": "favorito L, rival R tardía (QF+SF+F)", "fav_hand": "L", "rival_hand": "R", "round_bin": "tardía (QF+SF+F)", "period": "test 2022-2026", "n": 200, "brier": 0.217971, "fav_win_rate": 0.655, "mean_p_fav": 0.6172, "gap": 0.0378}, {"label": "favorito L, rival R resto (RR o BR)", "fav_hand": "L", "rival_hand": "R", "round_bin": "resto (RR o BR)", "period": "test 2022-2026", "n": 70, "brier": 0.254116, "fav_win_rate": 0.5571, "mean_p_fav": 0.6267, "gap": -0.0696}, {"label": "favorito L, rival L temprana (R128+R64)", "fav_hand": "L", "rival_hand": "L", "round_bin": "temprana (R128+R64)", "period": "test 2022-2026", "n": 49, "brier": 0.216754, "fav_win_rate": 0.5714, "mean_p_fav": 0.6242, "gap": -0.0528}, {"label": "favorito L, rival L media (R32+R16)", "fav_hand": "L", "rival_hand": "L", "round_bin": "media (R32+R16)", "period": "test 2022-2026", "n": 86, "brier": 0.236166, "fav_win_rate": 0.5349, "mean_p_fav": 0.6363, "gap": -0.1014}, {"label": "favorito L, rival L tardía (QF+SF+F)", "fav_hand": "L", "rival_hand": "L", "round_bin": "tardía (QF+SF+F)", "period": "test 2022-2026", "n": 27, "brier": 0.197452, "fav_win_rate": 0.7778, "mean_p_fav": 0.6159, "gap": 0.1619}, {"label": "favorito L, rival L resto (RR o BR)", "fav_hand": "L", "rival_hand": "L", "round_bin": "resto (RR o BR)", "period": "test 2022-2026", "n": 9, "brier": 0.228641, "fav_win_rate": 0.6667, "mean_p_fav": 0.6092, "gap": 0.0575}];
const EHRD_LABELS=["favorito R, rival R temprana (R128+R64)", "favorito R, rival R media (R32+R16)", "favorito R, rival R tardía (QF+SF+F)", "favorito R, rival R resto (RR o BR)", "favorito R, rival L temprana (R128+R64)", "favorito R, rival L media (R32+R16)", "favorito R, rival L tardía (QF+SF+F)", "favorito R, rival L resto (RR o BR)", "favorito L, rival R temprana (R128+R64)", "favorito L, rival R media (R32+R16)", "favorito L, rival R tardía (QF+SF+F)", "favorito L, rival R resto (RR o BR)", "favorito L, rival L temprana (R128+R64)", "favorito L, rival L media (R32+R16)", "favorito L, rival L tardía (QF+SF+F)", "favorito L, rival L resto (RR o BR)"];
function analyzeEnsembleHandednessRound(index=0){
  if(!Number.isInteger(index)||index<0||index>=16)
    throw new Error("celda fuera de la tabla");
  const label=EHRD_LABELS[index];
  return {index,label,
    rows:EHRD_SIGNED.filter((r)=>r.label===label),
    headline:EHRD_HEADLINE,bins:EHRD_BINS,
    signed:EHRD_SIGNED};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeEnsembleHandednessRound,
    EHRD_SIGNED,EHRD_BINS,EHRD_HEADLINE,EHRD_LABELS};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,dec=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:dec,maximumFractionDigits:dec});
  const signed=(x)=>((x>=0?"+":"")+fmt(x*100)+" pp");
  let period="test", hover=-1, anim=1, raf=null;
  const reduced=window.matchMedia(
    "(prefers-reduced-motion: reduce)").matches;
  const ROUNDS=["temprana (R128+R64)","media (R32+R16)",
    "tardía (QF+SF+F)","resto (RR o BR)"];
  const ROUND_NAMES={"temprana (R128+R64)":"temprana",
    "media (R32+R16)":"media","tardía (QF+SF+F)":"tardía",
    "resto (RR o BR)":"resto RR/BR"};
  function chartRows(){
    return ROUNDS.map((lv)=>
      EHRD_SIGNED.find((r)=>r.fav_hand==="R"&&r.rival_hand==="R"
        &&r.round_bin===lv
        &&r.period.startsWith(period))||null);}
  function draw(){
    const cv=$("chart-ehrd"); if(!cv) return;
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
    ctx.fillText("brecha favorito R rival R por ronda del torneo, "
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
      ctx.fillText("fav R rival R "+ROUND_NAMES[ROUNDS[i]],0,0);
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
    const a=analyzeEnsembleHandednessRound(
      Number($("ehrd-bin").value));
    const val=a.rows.find((r)=>r.period.startsWith("val"));
    const test=a.rows.find((r)=>r.period.startsWith("test"));
    $("val-ehrd-bin").textContent=a.label;
    $("out-ehrd-main").textContent=a.label+": brecha "
      +(val?"validación "+signed(val.gap)+" (n="
        +val.n.toLocaleString("es-MX")+")"
        :"validación sin partidos (n=0, celda vacía)")
      +(test?", test "+signed(test.gap)+" (n="
        +test.n.toLocaleString("es-MX")+", Brier "
        +fmt(test.brier,6)+")"
        :", test sin partidos (n=0, celda vacía)");
    $("out-ehrd-headline").textContent="temprano R-R replica positivo y L-L replica negativo: "+EHRD_SIGNED
      .filter((r)=>r.round_bin.startsWith("temprana")
        &&((r.fav_hand==="R"&&r.rival_hand==="R")
        ||(r.fav_hand==="L"&&r.rival_hand==="L")))
      .map((r)=>r.period.split(" ")[0]+" "+r.label+" "
        +signed(r.gap)+" (n="+r.n+")").join(" \u00b7 ");
    $("out-ehrd-bins").textContent="favorito L rival L en ronda media replica negativo y tarde se dispara chico; R-L tardia voltea: "
      +EHRD_SIGNED
      .filter((r)=>(r.fav_hand==="L"&&r.rival_hand==="L"
        &&(r.round_bin.startsWith("media")
        ||r.round_bin.startsWith("tard")))
        ||(r.fav_hand==="R"&&r.rival_hand==="L"
        &&r.round_bin.startsWith("tard")))
      .map((r)=>r.period.split(" ")[0]+" "+r.label
        +" "+signed(r.gap)+" (n="+r.n+")").join(" \u00b7 ");
    $("out-ehrd-ladder").textContent=EHRD_SIGNED.map((r)=>
      r.period.split(" ")[0]+" "+r.label+": "
      +signed(r.gap)).join(" \u00b7 ");
    draw();
  }
  $("ehrd-bin").addEventListener("input",render);
  document.querySelectorAll("[data-ehrd-period]")
    .forEach((b)=>b.addEventListener("click",()=>{
      period=b.dataset.ehrdPeriod;
      document.querySelectorAll("[data-ehrd-period]")
        .forEach((x)=>x.setAttribute("aria-pressed",
          String(x===b)));
      animate();}));
  const cv=$("chart-ehrd"), tip=$("tip-ehrd");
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
          :(hover>=0?EHRD_LABELS[hover]
            +": celda vacía en este periodo, declarado"
            :"Pasa el cursor o toca una barra.");
      }};
    cv.addEventListener("pointermove",pick);
    cv.addEventListener("pointerleave",()=>{
      hover=-1; draw();});
    cv.addEventListener("click",(ev)=>{ pick(ev);
      if(hover>=0){ $( "ehrd-bin").value=hover; render(); }});
  }
  const dl=(name,href)=>{ const a=document.createElement("a");
    a.href=href; a.download=name; a.click(); };
  const csvBtn=$("ehrd-csv"), pngBtn=$("ehrd-png");
  if(csvBtn) csvBtn.addEventListener("click",()=>{
    const head="label,fav_hand,rival_hand,round_bin,period,n,brier,"
      +"fav_win_rate,mean_p_fav,gap\n";
    const body=EHRD_SIGNED.map((r)=>[r.label,r.fav_hand,r.rival_hand,
      r.round_bin,r.period,r.n,r.brier,r.fav_win_rate,
      r.mean_p_fav,r.gap].join(",")).join("\n");
    dl("ensemble_handedness_round.csv",
      URL.createObjectURL(new Blob([head+body],
        {type:"text/csv"})));});
  if(pngBtn) pngBtn.addEventListener("click",()=>{
    draw(); dl("ensemble_handedness_round.png",
      cv.toDataURL("image/png"));});
  document.addEventListener("hub:theme",draw);
  render(); animate();
}
