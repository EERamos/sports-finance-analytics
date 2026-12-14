"use strict";
/* Error del ensamble por cruce de manos x nivel de
   torneo (ola 84). DATOS REALES: muestra comun ATP
   n=19.732, pesos congelados, mano de favorito y
   rival y nivel reales, sin proxy; 16 celdas con
   partidos, L-L chicas fuera de ATP 250/500 (minimo
   n=5), ruido declarado. Identico a
   crossover/ensemble_handedness_level.py. */
const EHLV_SIGNED=[{"label": "favorito R, rival R Grand Slam (G)", "fav_hand": "R", "rival_hand": "R", "level": "G", "period": "validación 2018-2021", "n": 1261, "brier": 0.186192, "fav_win_rate": 0.7216, "mean_p_fav": 0.6674, "gap": 0.0542}, {"label": "favorito R, rival R Masters 1000 (M)", "fav_hand": "R", "rival_hand": "R", "level": "M", "period": "validación 2018-2021", "n": 1295, "brier": 0.219424, "fav_win_rate": 0.6471, "mean_p_fav": 0.6524, "gap": -0.0053}, {"label": "favorito R, rival R ATP 250/500 (A)", "fav_hand": "R", "rival_hand": "R", "level": "A", "period": "validación 2018-2021", "n": 3432, "brier": 0.223412, "fav_win_rate": 0.6326, "mean_p_fav": 0.6262, "gap": 0.0064}, {"label": "favorito R, rival R Otros (D/F/O)", "fav_hand": "R", "rival_hand": "R", "level": "X", "period": "validación 2018-2021", "n": 270, "brier": 0.202295, "fav_win_rate": 0.6852, "mean_p_fav": 0.6416, "gap": 0.0436}, {"label": "favorito R, rival L Grand Slam (G)", "fav_hand": "R", "rival_hand": "L", "level": "G", "period": "validación 2018-2021", "n": 224, "brier": 0.18116, "fav_win_rate": 0.7634, "mean_p_fav": 0.6735, "gap": 0.0899}, {"label": "favorito R, rival L Masters 1000 (M)", "fav_hand": "R", "rival_hand": "L", "level": "M", "period": "validación 2018-2021", "n": 239, "brier": 0.217991, "fav_win_rate": 0.6109, "mean_p_fav": 0.6502, "gap": -0.0393}, {"label": "favorito R, rival L ATP 250/500 (A)", "fav_hand": "R", "rival_hand": "L", "level": "A", "period": "validación 2018-2021", "n": 612, "brier": 0.221857, "fav_win_rate": 0.6471, "mean_p_fav": 0.6271, "gap": 0.02}, {"label": "favorito R, rival L Otros (D/F/O)", "fav_hand": "R", "rival_hand": "L", "level": "X", "period": "validación 2018-2021", "n": 36, "brier": 0.233598, "fav_win_rate": 0.6111, "mean_p_fav": 0.6257, "gap": -0.0146}, {"label": "favorito L, rival R Grand Slam (G)", "fav_hand": "L", "rival_hand": "R", "level": "G", "period": "validación 2018-2021", "n": 187, "brier": 0.168646, "fav_win_rate": 0.7219, "mean_p_fav": 0.6737, "gap": 0.0482}, {"label": "favorito L, rival R Masters 1000 (M)", "fav_hand": "L", "rival_hand": "R", "level": "M", "period": "validación 2018-2021", "n": 166, "brier": 0.208493, "fav_win_rate": 0.6386, "mean_p_fav": 0.6609, "gap": -0.0223}, {"label": "favorito L, rival R ATP 250/500 (A)", "fav_hand": "L", "rival_hand": "R", "level": "A", "period": "validación 2018-2021", "n": 519, "brier": 0.228235, "fav_win_rate": 0.5992, "mean_p_fav": 0.6059, "gap": -0.0067}, {"label": "favorito L, rival R Otros (D/F/O)", "fav_hand": "L", "rival_hand": "R", "level": "X", "period": "validación 2018-2021", "n": 30, "brier": 0.20885, "fav_win_rate": 0.7667, "mean_p_fav": 0.6584, "gap": 0.1083}, {"label": "favorito L, rival L Grand Slam (G)", "fav_hand": "L", "rival_hand": "L", "level": "G", "period": "validación 2018-2021", "n": 25, "brier": 0.200041, "fav_win_rate": 0.68, "mean_p_fav": 0.7045, "gap": -0.0245}, {"label": "favorito L, rival L Masters 1000 (M)", "fav_hand": "L", "rival_hand": "L", "level": "M", "period": "validación 2018-2021", "n": 25, "brier": 0.158309, "fav_win_rate": 0.76, "mean_p_fav": 0.6904, "gap": 0.0696}, {"label": "favorito L, rival L ATP 250/500 (A)", "fav_hand": "L", "rival_hand": "L", "level": "A", "period": "validación 2018-2021", "n": 119, "brier": 0.243527, "fav_win_rate": 0.5546, "mean_p_fav": 0.5998, "gap": -0.0452}, {"label": "favorito L, rival L Otros (D/F/O)", "fav_hand": "L", "rival_hand": "L", "level": "X", "period": "validación 2018-2021", "n": 5, "brier": 0.275629, "fav_win_rate": 0.2, "mean_p_fav": 0.6226, "gap": -0.4226}, {"label": "favorito R, rival R Grand Slam (G)", "fav_hand": "R", "rival_hand": "R", "level": "G", "period": "test 2022-2026", "n": 1506, "brier": 0.181047, "fav_win_rate": 0.7304, "mean_p_fav": 0.6718, "gap": 0.0586}, {"label": "favorito R, rival R Masters 1000 (M)", "fav_hand": "R", "rival_hand": "R", "level": "M", "period": "test 2022-2026", "n": 2267, "brier": 0.217263, "fav_win_rate": 0.6484, "mean_p_fav": 0.6541, "gap": -0.0057}, {"label": "favorito R, rival R ATP 250/500 (A)", "fav_hand": "R", "rival_hand": "R", "level": "A", "period": "test 2022-2026", "n": 4347, "brier": 0.220294, "fav_win_rate": 0.6342, "mean_p_fav": 0.6332, "gap": 0.001}, {"label": "favorito R, rival R Otros (D/F/O)", "fav_hand": "R", "rival_hand": "R", "level": "X", "period": "test 2022-2026", "n": 389, "brier": 0.206638, "fav_win_rate": 0.653, "mean_p_fav": 0.6455, "gap": 0.0075}, {"label": "favorito R, rival L Grand Slam (G)", "fav_hand": "R", "rival_hand": "L", "level": "G", "period": "test 2022-2026", "n": 259, "brier": 0.189356, "fav_win_rate": 0.7104, "mean_p_fav": 0.6698, "gap": 0.0406}, {"label": "favorito R, rival L Masters 1000 (M)", "fav_hand": "R", "rival_hand": "L", "level": "M", "period": "test 2022-2026", "n": 325, "brier": 0.211878, "fav_win_rate": 0.6831, "mean_p_fav": 0.6564, "gap": 0.0267}, {"label": "favorito R, rival L ATP 250/500 (A)", "fav_hand": "R", "rival_hand": "L", "level": "A", "period": "test 2022-2026", "n": 739, "brier": 0.227034, "fav_win_rate": 0.6265, "mean_p_fav": 0.6339, "gap": -0.0074}, {"label": "favorito R, rival L Otros (D/F/O)", "fav_hand": "R", "rival_hand": "L", "level": "X", "period": "test 2022-2026", "n": 56, "brier": 0.218946, "fav_win_rate": 0.6607, "mean_p_fav": 0.6543, "gap": 0.0064}, {"label": "favorito L, rival R Grand Slam (G)", "fav_hand": "L", "rival_hand": "R", "level": "G", "period": "test 2022-2026", "n": 201, "brier": 0.197405, "fav_win_rate": 0.6816, "mean_p_fav": 0.6389, "gap": 0.0427}, {"label": "favorito L, rival R Masters 1000 (M)", "fav_hand": "L", "rival_hand": "R", "level": "M", "period": "test 2022-2026", "n": 286, "brier": 0.236246, "fav_win_rate": 0.6119, "mean_p_fav": 0.6245, "gap": -0.0126}, {"label": "favorito L, rival R ATP 250/500 (A)", "fav_hand": "L", "rival_hand": "R", "level": "A", "period": "test 2022-2026", "n": 645, "brier": 0.226116, "fav_win_rate": 0.6171, "mean_p_fav": 0.6142, "gap": 0.0029}, {"label": "favorito L, rival R Otros (D/F/O)", "fav_hand": "L", "rival_hand": "R", "level": "X", "period": "test 2022-2026", "n": 64, "brier": 0.2432, "fav_win_rate": 0.6094, "mean_p_fav": 0.6318, "gap": -0.0224}, {"label": "favorito L, rival L Grand Slam (G)", "fav_hand": "L", "rival_hand": "L", "level": "G", "period": "test 2022-2026", "n": 31, "brier": 0.181022, "fav_win_rate": 0.6774, "mean_p_fav": 0.6432, "gap": 0.0342}, {"label": "favorito L, rival L Masters 1000 (M)", "fav_hand": "L", "rival_hand": "L", "level": "M", "period": "test 2022-2026", "n": 34, "brier": 0.279125, "fav_win_rate": 0.4706, "mean_p_fav": 0.6353, "gap": -0.1647}, {"label": "favorito L, rival L ATP 250/500 (A)", "fav_hand": "L", "rival_hand": "L", "level": "A", "period": "test 2022-2026", "n": 100, "brier": 0.220751, "fav_win_rate": 0.59, "mean_p_fav": 0.6245, "gap": -0.0345}, {"label": "favorito L, rival L Otros (D/F/O)", "fav_hand": "L", "rival_hand": "L", "level": "X", "period": "test 2022-2026", "n": 6, "brier": 0.19054, "fav_win_rate": 0.8333, "mean_p_fav": 0.5706, "gap": 0.2627}];
const EHLV_BINS=[{"label": "favorito L, rival L Grand Slam (G)", "fav_hand": "L", "rival_hand": "L", "level": "G", "period": "validación 2018-2021", "n": 25, "brier": 0.200041, "fav_win_rate": 0.68, "mean_p_fav": 0.7045, "gap": -0.0245}, {"label": "favorito L, rival L Masters 1000 (M)", "fav_hand": "L", "rival_hand": "L", "level": "M", "period": "validación 2018-2021", "n": 25, "brier": 0.158309, "fav_win_rate": 0.76, "mean_p_fav": 0.6904, "gap": 0.0696}, {"label": "favorito L, rival L ATP 250/500 (A)", "fav_hand": "L", "rival_hand": "L", "level": "A", "period": "validación 2018-2021", "n": 119, "brier": 0.243527, "fav_win_rate": 0.5546, "mean_p_fav": 0.5998, "gap": -0.0452}, {"label": "favorito L, rival L Otros (D/F/O)", "fav_hand": "L", "rival_hand": "L", "level": "X", "period": "validación 2018-2021", "n": 5, "brier": 0.275629, "fav_win_rate": 0.2, "mean_p_fav": 0.6226, "gap": -0.4226}, {"label": "favorito L, rival L Grand Slam (G)", "fav_hand": "L", "rival_hand": "L", "level": "G", "period": "test 2022-2026", "n": 31, "brier": 0.181022, "fav_win_rate": 0.6774, "mean_p_fav": 0.6432, "gap": 0.0342}, {"label": "favorito L, rival L Masters 1000 (M)", "fav_hand": "L", "rival_hand": "L", "level": "M", "period": "test 2022-2026", "n": 34, "brier": 0.279125, "fav_win_rate": 0.4706, "mean_p_fav": 0.6353, "gap": -0.1647}, {"label": "favorito L, rival L ATP 250/500 (A)", "fav_hand": "L", "rival_hand": "L", "level": "A", "period": "test 2022-2026", "n": 100, "brier": 0.220751, "fav_win_rate": 0.59, "mean_p_fav": 0.6245, "gap": -0.0345}, {"label": "favorito L, rival L Otros (D/F/O)", "fav_hand": "L", "rival_hand": "L", "level": "X", "period": "test 2022-2026", "n": 6, "brier": 0.19054, "fav_win_rate": 0.8333, "mean_p_fav": 0.5706, "gap": 0.2627}];
const EHLV_HEADLINE=[{"label": "favorito R, rival R Grand Slam (G)", "fav_hand": "R", "rival_hand": "R", "level": "G", "period": "test 2022-2026", "n": 1506, "brier": 0.181047, "fav_win_rate": 0.7304, "mean_p_fav": 0.6718, "gap": 0.0586}, {"label": "favorito R, rival R Masters 1000 (M)", "fav_hand": "R", "rival_hand": "R", "level": "M", "period": "test 2022-2026", "n": 2267, "brier": 0.217263, "fav_win_rate": 0.6484, "mean_p_fav": 0.6541, "gap": -0.0057}, {"label": "favorito R, rival R ATP 250/500 (A)", "fav_hand": "R", "rival_hand": "R", "level": "A", "period": "test 2022-2026", "n": 4347, "brier": 0.220294, "fav_win_rate": 0.6342, "mean_p_fav": 0.6332, "gap": 0.001}, {"label": "favorito R, rival R Otros (D/F/O)", "fav_hand": "R", "rival_hand": "R", "level": "X", "period": "test 2022-2026", "n": 389, "brier": 0.206638, "fav_win_rate": 0.653, "mean_p_fav": 0.6455, "gap": 0.0075}, {"label": "favorito R, rival L Grand Slam (G)", "fav_hand": "R", "rival_hand": "L", "level": "G", "period": "test 2022-2026", "n": 259, "brier": 0.189356, "fav_win_rate": 0.7104, "mean_p_fav": 0.6698, "gap": 0.0406}, {"label": "favorito R, rival L Masters 1000 (M)", "fav_hand": "R", "rival_hand": "L", "level": "M", "period": "test 2022-2026", "n": 325, "brier": 0.211878, "fav_win_rate": 0.6831, "mean_p_fav": 0.6564, "gap": 0.0267}, {"label": "favorito R, rival L ATP 250/500 (A)", "fav_hand": "R", "rival_hand": "L", "level": "A", "period": "test 2022-2026", "n": 739, "brier": 0.227034, "fav_win_rate": 0.6265, "mean_p_fav": 0.6339, "gap": -0.0074}, {"label": "favorito R, rival L Otros (D/F/O)", "fav_hand": "R", "rival_hand": "L", "level": "X", "period": "test 2022-2026", "n": 56, "brier": 0.218946, "fav_win_rate": 0.6607, "mean_p_fav": 0.6543, "gap": 0.0064}, {"label": "favorito L, rival R Grand Slam (G)", "fav_hand": "L", "rival_hand": "R", "level": "G", "period": "test 2022-2026", "n": 201, "brier": 0.197405, "fav_win_rate": 0.6816, "mean_p_fav": 0.6389, "gap": 0.0427}, {"label": "favorito L, rival R Masters 1000 (M)", "fav_hand": "L", "rival_hand": "R", "level": "M", "period": "test 2022-2026", "n": 286, "brier": 0.236246, "fav_win_rate": 0.6119, "mean_p_fav": 0.6245, "gap": -0.0126}, {"label": "favorito L, rival R ATP 250/500 (A)", "fav_hand": "L", "rival_hand": "R", "level": "A", "period": "test 2022-2026", "n": 645, "brier": 0.226116, "fav_win_rate": 0.6171, "mean_p_fav": 0.6142, "gap": 0.0029}, {"label": "favorito L, rival R Otros (D/F/O)", "fav_hand": "L", "rival_hand": "R", "level": "X", "period": "test 2022-2026", "n": 64, "brier": 0.2432, "fav_win_rate": 0.6094, "mean_p_fav": 0.6318, "gap": -0.0224}, {"label": "favorito L, rival L Grand Slam (G)", "fav_hand": "L", "rival_hand": "L", "level": "G", "period": "test 2022-2026", "n": 31, "brier": 0.181022, "fav_win_rate": 0.6774, "mean_p_fav": 0.6432, "gap": 0.0342}, {"label": "favorito L, rival L Masters 1000 (M)", "fav_hand": "L", "rival_hand": "L", "level": "M", "period": "test 2022-2026", "n": 34, "brier": 0.279125, "fav_win_rate": 0.4706, "mean_p_fav": 0.6353, "gap": -0.1647}, {"label": "favorito L, rival L ATP 250/500 (A)", "fav_hand": "L", "rival_hand": "L", "level": "A", "period": "test 2022-2026", "n": 100, "brier": 0.220751, "fav_win_rate": 0.59, "mean_p_fav": 0.6245, "gap": -0.0345}, {"label": "favorito L, rival L Otros (D/F/O)", "fav_hand": "L", "rival_hand": "L", "level": "X", "period": "test 2022-2026", "n": 6, "brier": 0.19054, "fav_win_rate": 0.8333, "mean_p_fav": 0.5706, "gap": 0.2627}];
const EHLV_LABELS=["favorito R, rival R Grand Slam (G)", "favorito R, rival R Masters 1000 (M)", "favorito R, rival R ATP 250/500 (A)", "favorito R, rival R Otros (D/F/O)", "favorito R, rival L Grand Slam (G)", "favorito R, rival L Masters 1000 (M)", "favorito R, rival L ATP 250/500 (A)", "favorito R, rival L Otros (D/F/O)", "favorito L, rival R Grand Slam (G)", "favorito L, rival R Masters 1000 (M)", "favorito L, rival R ATP 250/500 (A)", "favorito L, rival R Otros (D/F/O)", "favorito L, rival L Grand Slam (G)", "favorito L, rival L Masters 1000 (M)", "favorito L, rival L ATP 250/500 (A)", "favorito L, rival L Otros (D/F/O)"];
function analyzeEnsembleHandednessLevel(index=0){
  if(!Number.isInteger(index)||index<0||index>=16)
    throw new Error("celda fuera de la tabla");
  const label=EHLV_LABELS[index];
  return {index,label,
    rows:EHLV_SIGNED.filter((r)=>r.label===label),
    headline:EHLV_HEADLINE,bins:EHLV_BINS,
    signed:EHLV_SIGNED};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeEnsembleHandednessLevel,
    EHLV_SIGNED,EHLV_BINS,EHLV_HEADLINE,EHLV_LABELS};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,dec=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:dec,maximumFractionDigits:dec});
  const signed=(x)=>((x>=0?"+":"")+fmt(x*100)+" pp");
  let period="test", hover=-1, anim=1, raf=null;
  const reduced=window.matchMedia(
    "(prefers-reduced-motion: reduce)").matches;
  const LEVELS=["G","M","A","X"];
  const LEVEL_NAMES={"G":"Grand Slam","M":"Masters 1000","A":"ATP 250/500","X":"Otros"};
  function chartRows(){
    return LEVELS.map((lv)=>
      EHLV_SIGNED.find((r)=>r.fav_hand==="R"&&r.rival_hand==="R"
        &&r.level===lv
        &&r.period.startsWith(period))||null);}
  function draw(){
    const cv=$("chart-ehlv"); if(!cv) return;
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
    ctx.fillText("brecha favorito R rival R por nivel de torneo, "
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
      ctx.fillText("fav R rival R "+LEVEL_NAMES[LEVELS[i]],0,0);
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
    const a=analyzeEnsembleHandednessLevel(
      Number($("ehlv-bin").value));
    const val=a.rows.find((r)=>r.period.startsWith("val"));
    const test=a.rows.find((r)=>r.period.startsWith("test"));
    $("val-ehlv-bin").textContent=a.label;
    $("out-ehlv-main").textContent=a.label+": brecha "
      +(val?"validación "+signed(val.gap)+" (n="
        +val.n.toLocaleString("es-MX")+")"
        :"validación sin partidos (n=0, celda vacía)")
      +(test?", test "+signed(test.gap)+" (n="
        +test.n.toLocaleString("es-MX")+", Brier "
        +fmt(test.brier,6)+")"
        :", test sin partidos (n=0, celda vacía)");
    $("out-ehlv-headline").textContent="en Grand Slam test las cuatro manos quedan positivas (timidez Bo5): "+EHLV_HEADLINE
      .filter((r)=>r.level==="G")
      .map((r)=>r.label+" "+signed(r.gap)
        +" (n="+r.n+")").join(" \u00b7 ")
      +"; el hueco L-L vive en ATP 250/500";
    $("out-ehlv-bins").textContent="favorito L rival L en ATP 250/500 replica negativo; favorito R rival R en Grand Slam replica positivo: "
      +EHLV_SIGNED
      .filter((r)=>(r.fav_hand==="L"&&r.rival_hand==="L"
        &&r.level==="A")
        ||(r.fav_hand==="R"&&r.rival_hand==="R"&&r.level==="G"))
      .map((r)=>r.period.split(" ")[0]+" "+r.label
        +" "+signed(r.gap)+" (n="+r.n+")").join(" \u00b7 ");
    $("out-ehlv-ladder").textContent=EHLV_SIGNED.map((r)=>
      r.period.split(" ")[0]+" "+r.label+": "
      +signed(r.gap)).join(" \u00b7 ");
    draw();
  }
  $("ehlv-bin").addEventListener("input",render);
  document.querySelectorAll("[data-ehlv-period]")
    .forEach((b)=>b.addEventListener("click",()=>{
      period=b.dataset.ehlvPeriod;
      document.querySelectorAll("[data-ehlv-period]")
        .forEach((x)=>x.setAttribute("aria-pressed",
          String(x===b)));
      animate();}));
  const cv=$("chart-ehlv"), tip=$("tip-ehlv");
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
          :(hover>=0?EHLV_LABELS[hover]
            +": celda vacía en este periodo, declarado"
            :"Pasa el cursor o toca una barra.");
      }};
    cv.addEventListener("pointermove",pick);
    cv.addEventListener("pointerleave",()=>{
      hover=-1; draw();});
    cv.addEventListener("click",(ev)=>{ pick(ev);
      if(hover>=0){ $( "ehlv-bin").value=hover; render(); }});
  }
  const dl=(name,href)=>{ const a=document.createElement("a");
    a.href=href; a.download=name; a.click(); };
  const csvBtn=$("ehlv-csv"), pngBtn=$("ehlv-png");
  if(csvBtn) csvBtn.addEventListener("click",()=>{
    const head="label,fav_hand,rival_hand,level,period,n,brier,"
      +"fav_win_rate,mean_p_fav,gap\n";
    const body=EHLV_SIGNED.map((r)=>[r.label,r.fav_hand,r.rival_hand,
      r.level,r.period,r.n,r.brier,r.fav_win_rate,
      r.mean_p_fav,r.gap].join(",")).join("\n");
    dl("ensemble_handedness_level.csv",
      URL.createObjectURL(new Blob([head+body],
        {type:"text/csv"})));});
  if(pngBtn) pngBtn.addEventListener("click",()=>{
    draw(); dl("ensemble_handedness_level.png",
      cv.toDataURL("image/png"));});
  document.addEventListener("hub:theme",draw);
  render(); animate();
}
