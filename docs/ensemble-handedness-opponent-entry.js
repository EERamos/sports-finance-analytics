"use strict";
/* Error del ensamble por cruce de manos x entrada
   del rival (ola 83). DATOS REALES: muestra comun ATP
   n=19.732, pesos congelados, mano de favorito y
   rival y entrada del rival reales, sin proxy; 16
   celdas con partidos, L-L contra WC/LL chicas
   (minimo n=2), ruido declarado. Identico a
   crossover/ensemble_handedness_opponent_entry.py. */
const EHOE_SIGNED=[{"label": "favorito R, rival R rival directo", "fav_hand": "R", "rival_hand": "R", "entry": "directo", "period": "validación 2018-2021", "n": 4695, "brier": 0.214035, "fav_win_rate": 0.6569, "mean_p_fav": 0.6345, "gap": 0.0224}, {"label": "favorito R, rival R rival Q", "fav_hand": "R", "rival_hand": "R", "entry": "Q", "period": "validación 2018-2021", "n": 855, "brier": 0.218479, "fav_win_rate": 0.6363, "mean_p_fav": 0.6604, "gap": -0.0241}, {"label": "favorito R, rival R rival WC", "fav_hand": "R", "rival_hand": "R", "entry": "WC", "period": "validación 2018-2021", "n": 376, "brier": 0.208122, "fav_win_rate": 0.6702, "mean_p_fav": 0.6602, "gap": 0.01}, {"label": "favorito R, rival R rival LL", "fav_hand": "R", "rival_hand": "R", "entry": "LL", "period": "validación 2018-2021", "n": 201, "brier": 0.203636, "fav_win_rate": 0.7114, "mean_p_fav": 0.6632, "gap": 0.0482}, {"label": "favorito R, rival L rival directo", "fav_hand": "R", "rival_hand": "L", "entry": "directo", "period": "validación 2018-2021", "n": 849, "brier": 0.2108, "fav_win_rate": 0.6608, "mean_p_fav": 0.6368, "gap": 0.024}, {"label": "favorito R, rival L rival Q", "fav_hand": "R", "rival_hand": "L", "entry": "Q", "period": "validación 2018-2021", "n": 154, "brier": 0.215597, "fav_win_rate": 0.6753, "mean_p_fav": 0.6583, "gap": 0.017}, {"label": "favorito R, rival L rival WC", "fav_hand": "R", "rival_hand": "L", "entry": "WC", "period": "validación 2018-2021", "n": 59, "brier": 0.2489, "fav_win_rate": 0.6102, "mean_p_fav": 0.652, "gap": -0.0418}, {"label": "favorito R, rival L rival LL", "fav_hand": "R", "rival_hand": "L", "entry": "LL", "period": "validación 2018-2021", "n": 29, "brier": 0.194733, "fav_win_rate": 0.7241, "mean_p_fav": 0.6658, "gap": 0.0583}, {"label": "favorito L, rival R rival directo", "fav_hand": "L", "rival_hand": "R", "entry": "directo", "period": "validación 2018-2021", "n": 658, "brier": 0.213194, "fav_win_rate": 0.6353, "mean_p_fav": 0.6302, "gap": 0.0051}, {"label": "favorito L, rival R rival Q", "fav_hand": "L", "rival_hand": "R", "entry": "Q", "period": "validación 2018-2021", "n": 132, "brier": 0.208042, "fav_win_rate": 0.6288, "mean_p_fav": 0.6407, "gap": -0.0119}, {"label": "favorito L, rival R rival WC", "fav_hand": "L", "rival_hand": "R", "entry": "WC", "period": "validación 2018-2021", "n": 52, "brier": 0.188933, "fav_win_rate": 0.6538, "mean_p_fav": 0.6352, "gap": 0.0186}, {"label": "favorito L, rival R rival LL", "fav_hand": "L", "rival_hand": "R", "entry": "LL", "period": "validación 2018-2021", "n": 41, "brier": 0.221884, "fav_win_rate": 0.6829, "mean_p_fav": 0.636, "gap": 0.0469}, {"label": "favorito L, rival L rival directo", "fav_hand": "L", "rival_hand": "L", "entry": "directo", "period": "validación 2018-2021", "n": 124, "brier": 0.223806, "fav_win_rate": 0.5968, "mean_p_fav": 0.6198, "gap": -0.023}, {"label": "favorito L, rival L rival Q", "fav_hand": "L", "rival_hand": "L", "entry": "Q", "period": "validación 2018-2021", "n": 33, "brier": 0.227591, "fav_win_rate": 0.5758, "mean_p_fav": 0.638, "gap": -0.0622}, {"label": "favorito L, rival L rival WC", "fav_hand": "L", "rival_hand": "L", "entry": "WC", "period": "validación 2018-2021", "n": 10, "brier": 0.256659, "fav_win_rate": 0.6, "mean_p_fav": 0.6807, "gap": -0.0807}, {"label": "favorito L, rival L rival LL", "fav_hand": "L", "rival_hand": "L", "entry": "LL", "period": "validación 2018-2021", "n": 2, "brier": 0.260374, "fav_win_rate": 0.5, "mean_p_fav": 0.7034, "gap": -0.2034}, {"label": "favorito R, rival R rival directo", "fav_hand": "R", "rival_hand": "R", "entry": "directo", "period": "test 2022-2026", "n": 6441, "brier": 0.210658, "fav_win_rate": 0.6566, "mean_p_fav": 0.641, "gap": 0.0156}, {"label": "favorito R, rival R rival Q", "fav_hand": "R", "rival_hand": "R", "entry": "Q", "period": "test 2022-2026", "n": 1092, "brier": 0.216975, "fav_win_rate": 0.6474, "mean_p_fav": 0.6685, "gap": -0.0211}, {"label": "favorito R, rival R rival WC", "fav_hand": "R", "rival_hand": "R", "entry": "WC", "period": "test 2022-2026", "n": 519, "brier": 0.213425, "fav_win_rate": 0.6513, "mean_p_fav": 0.6564, "gap": -0.0051}, {"label": "favorito R, rival R rival LL", "fav_hand": "R", "rival_hand": "R", "entry": "LL", "period": "test 2022-2026", "n": 313, "brier": 0.216251, "fav_win_rate": 0.6709, "mean_p_fav": 0.6655, "gap": 0.0054}, {"label": "favorito R, rival L rival directo", "fav_hand": "R", "rival_hand": "L", "entry": "directo", "period": "test 2022-2026", "n": 974, "brier": 0.210304, "fav_win_rate": 0.6653, "mean_p_fav": 0.6409, "gap": 0.0244}, {"label": "favorito R, rival L rival Q", "fav_hand": "R", "rival_hand": "L", "entry": "Q", "period": "test 2022-2026", "n": 228, "brier": 0.24275, "fav_win_rate": 0.5965, "mean_p_fav": 0.6709, "gap": -0.0744}, {"label": "favorito R, rival L rival WC", "fav_hand": "R", "rival_hand": "L", "entry": "WC", "period": "test 2022-2026", "n": 112, "brier": 0.218346, "fav_win_rate": 0.6607, "mean_p_fav": 0.6467, "gap": 0.014}, {"label": "favorito R, rival L rival LL", "fav_hand": "R", "rival_hand": "L", "entry": "LL", "period": "test 2022-2026", "n": 32, "brier": 0.198788, "fav_win_rate": 0.75, "mean_p_fav": 0.6616, "gap": 0.0884}, {"label": "favorito L, rival R rival directo", "fav_hand": "L", "rival_hand": "R", "entry": "directo", "period": "test 2022-2026", "n": 895, "brier": 0.228852, "fav_win_rate": 0.6212, "mean_p_fav": 0.6148, "gap": 0.0064}, {"label": "favorito L, rival R rival Q", "fav_hand": "L", "rival_hand": "R", "entry": "Q", "period": "test 2022-2026", "n": 163, "brier": 0.20827, "fav_win_rate": 0.6258, "mean_p_fav": 0.6517, "gap": -0.0259}, {"label": "favorito L, rival R rival WC", "fav_hand": "L", "rival_hand": "R", "entry": "WC", "period": "test 2022-2026", "n": 75, "brier": 0.20463, "fav_win_rate": 0.72, "mean_p_fav": 0.6327, "gap": 0.0873}, {"label": "favorito L, rival R rival LL", "fav_hand": "L", "rival_hand": "R", "entry": "LL", "period": "test 2022-2026", "n": 40, "brier": 0.230742, "fav_win_rate": 0.55, "mean_p_fav": 0.636, "gap": -0.086}, {"label": "favorito L, rival L rival directo", "fav_hand": "L", "rival_hand": "L", "entry": "directo", "period": "test 2022-2026", "n": 102, "brier": 0.231344, "fav_win_rate": 0.5784, "mean_p_fav": 0.6299, "gap": -0.0515}, {"label": "favorito L, rival L rival Q", "fav_hand": "L", "rival_hand": "L", "entry": "Q", "period": "test 2022-2026", "n": 42, "brier": 0.22035, "fav_win_rate": 0.5714, "mean_p_fav": 0.6255, "gap": -0.0541}, {"label": "favorito L, rival L rival WC", "fav_hand": "L", "rival_hand": "L", "entry": "WC", "period": "test 2022-2026", "n": 15, "brier": 0.186521, "fav_win_rate": 0.7333, "mean_p_fav": 0.6151, "gap": 0.1182}, {"label": "favorito L, rival L rival LL", "fav_hand": "L", "rival_hand": "L", "entry": "LL", "period": "test 2022-2026", "n": 7, "brier": 0.216579, "fav_win_rate": 0.7143, "mean_p_fav": 0.6678, "gap": 0.0465}];
const EHOE_BINS=[{"label": "favorito L, rival L rival directo", "fav_hand": "L", "rival_hand": "L", "entry": "directo", "period": "validación 2018-2021", "n": 124, "brier": 0.223806, "fav_win_rate": 0.5968, "mean_p_fav": 0.6198, "gap": -0.023}, {"label": "favorito L, rival L rival Q", "fav_hand": "L", "rival_hand": "L", "entry": "Q", "period": "validación 2018-2021", "n": 33, "brier": 0.227591, "fav_win_rate": 0.5758, "mean_p_fav": 0.638, "gap": -0.0622}, {"label": "favorito L, rival L rival WC", "fav_hand": "L", "rival_hand": "L", "entry": "WC", "period": "validación 2018-2021", "n": 10, "brier": 0.256659, "fav_win_rate": 0.6, "mean_p_fav": 0.6807, "gap": -0.0807}, {"label": "favorito L, rival L rival LL", "fav_hand": "L", "rival_hand": "L", "entry": "LL", "period": "validación 2018-2021", "n": 2, "brier": 0.260374, "fav_win_rate": 0.5, "mean_p_fav": 0.7034, "gap": -0.2034}, {"label": "favorito L, rival L rival directo", "fav_hand": "L", "rival_hand": "L", "entry": "directo", "period": "test 2022-2026", "n": 102, "brier": 0.231344, "fav_win_rate": 0.5784, "mean_p_fav": 0.6299, "gap": -0.0515}, {"label": "favorito L, rival L rival Q", "fav_hand": "L", "rival_hand": "L", "entry": "Q", "period": "test 2022-2026", "n": 42, "brier": 0.22035, "fav_win_rate": 0.5714, "mean_p_fav": 0.6255, "gap": -0.0541}, {"label": "favorito L, rival L rival WC", "fav_hand": "L", "rival_hand": "L", "entry": "WC", "period": "test 2022-2026", "n": 15, "brier": 0.186521, "fav_win_rate": 0.7333, "mean_p_fav": 0.6151, "gap": 0.1182}, {"label": "favorito L, rival L rival LL", "fav_hand": "L", "rival_hand": "L", "entry": "LL", "period": "test 2022-2026", "n": 7, "brier": 0.216579, "fav_win_rate": 0.7143, "mean_p_fav": 0.6678, "gap": 0.0465}];
const EHOE_HEADLINE=[{"label": "favorito R, rival R rival directo", "fav_hand": "R", "rival_hand": "R", "entry": "directo", "period": "test 2022-2026", "n": 6441, "brier": 0.210658, "fav_win_rate": 0.6566, "mean_p_fav": 0.641, "gap": 0.0156}, {"label": "favorito R, rival R rival Q", "fav_hand": "R", "rival_hand": "R", "entry": "Q", "period": "test 2022-2026", "n": 1092, "brier": 0.216975, "fav_win_rate": 0.6474, "mean_p_fav": 0.6685, "gap": -0.0211}, {"label": "favorito R, rival R rival WC", "fav_hand": "R", "rival_hand": "R", "entry": "WC", "period": "test 2022-2026", "n": 519, "brier": 0.213425, "fav_win_rate": 0.6513, "mean_p_fav": 0.6564, "gap": -0.0051}, {"label": "favorito R, rival R rival LL", "fav_hand": "R", "rival_hand": "R", "entry": "LL", "period": "test 2022-2026", "n": 313, "brier": 0.216251, "fav_win_rate": 0.6709, "mean_p_fav": 0.6655, "gap": 0.0054}, {"label": "favorito R, rival L rival directo", "fav_hand": "R", "rival_hand": "L", "entry": "directo", "period": "test 2022-2026", "n": 974, "brier": 0.210304, "fav_win_rate": 0.6653, "mean_p_fav": 0.6409, "gap": 0.0244}, {"label": "favorito R, rival L rival Q", "fav_hand": "R", "rival_hand": "L", "entry": "Q", "period": "test 2022-2026", "n": 228, "brier": 0.24275, "fav_win_rate": 0.5965, "mean_p_fav": 0.6709, "gap": -0.0744}, {"label": "favorito R, rival L rival WC", "fav_hand": "R", "rival_hand": "L", "entry": "WC", "period": "test 2022-2026", "n": 112, "brier": 0.218346, "fav_win_rate": 0.6607, "mean_p_fav": 0.6467, "gap": 0.014}, {"label": "favorito R, rival L rival LL", "fav_hand": "R", "rival_hand": "L", "entry": "LL", "period": "test 2022-2026", "n": 32, "brier": 0.198788, "fav_win_rate": 0.75, "mean_p_fav": 0.6616, "gap": 0.0884}, {"label": "favorito L, rival R rival directo", "fav_hand": "L", "rival_hand": "R", "entry": "directo", "period": "test 2022-2026", "n": 895, "brier": 0.228852, "fav_win_rate": 0.6212, "mean_p_fav": 0.6148, "gap": 0.0064}, {"label": "favorito L, rival R rival Q", "fav_hand": "L", "rival_hand": "R", "entry": "Q", "period": "test 2022-2026", "n": 163, "brier": 0.20827, "fav_win_rate": 0.6258, "mean_p_fav": 0.6517, "gap": -0.0259}, {"label": "favorito L, rival R rival WC", "fav_hand": "L", "rival_hand": "R", "entry": "WC", "period": "test 2022-2026", "n": 75, "brier": 0.20463, "fav_win_rate": 0.72, "mean_p_fav": 0.6327, "gap": 0.0873}, {"label": "favorito L, rival R rival LL", "fav_hand": "L", "rival_hand": "R", "entry": "LL", "period": "test 2022-2026", "n": 40, "brier": 0.230742, "fav_win_rate": 0.55, "mean_p_fav": 0.636, "gap": -0.086}, {"label": "favorito L, rival L rival directo", "fav_hand": "L", "rival_hand": "L", "entry": "directo", "period": "test 2022-2026", "n": 102, "brier": 0.231344, "fav_win_rate": 0.5784, "mean_p_fav": 0.6299, "gap": -0.0515}, {"label": "favorito L, rival L rival Q", "fav_hand": "L", "rival_hand": "L", "entry": "Q", "period": "test 2022-2026", "n": 42, "brier": 0.22035, "fav_win_rate": 0.5714, "mean_p_fav": 0.6255, "gap": -0.0541}, {"label": "favorito L, rival L rival WC", "fav_hand": "L", "rival_hand": "L", "entry": "WC", "period": "test 2022-2026", "n": 15, "brier": 0.186521, "fav_win_rate": 0.7333, "mean_p_fav": 0.6151, "gap": 0.1182}, {"label": "favorito L, rival L rival LL", "fav_hand": "L", "rival_hand": "L", "entry": "LL", "period": "test 2022-2026", "n": 7, "brier": 0.216579, "fav_win_rate": 0.7143, "mean_p_fav": 0.6678, "gap": 0.0465}];
const EHOE_LABELS=["favorito R, rival R rival directo", "favorito R, rival R rival Q", "favorito R, rival R rival WC", "favorito R, rival R rival LL", "favorito R, rival L rival directo", "favorito R, rival L rival Q", "favorito R, rival L rival WC", "favorito R, rival L rival LL", "favorito L, rival R rival directo", "favorito L, rival R rival Q", "favorito L, rival R rival WC", "favorito L, rival R rival LL", "favorito L, rival L rival directo", "favorito L, rival L rival Q", "favorito L, rival L rival WC", "favorito L, rival L rival LL"];
function analyzeEnsembleHandednessOpponentEntry(index=12){
  if(!Number.isInteger(index)||index<0||index>=16)
    throw new Error("celda fuera de la tabla");
  const label=EHOE_LABELS[index];
  return {index,label,
    rows:EHOE_SIGNED.filter((r)=>r.label===label),
    headline:EHOE_HEADLINE,bins:EHOE_BINS,
    signed:EHOE_SIGNED};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeEnsembleHandednessOpponentEntry,
    EHOE_SIGNED,EHOE_BINS,EHOE_HEADLINE,EHOE_LABELS};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,dec=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:dec,maximumFractionDigits:dec});
  const signed=(x)=>((x>=0?"+":"")+fmt(x*100)+" pp");
  let period="test", hover=-1, anim=1, raf=null;
  const reduced=window.matchMedia(
    "(prefers-reduced-motion: reduce)").matches;
  const ENTRIES=["directo","Q","WC","LL"];
  function chartRows(){
    return ENTRIES.map((en)=>
      EHOE_SIGNED.find((r)=>r.fav_hand==="L"&&r.rival_hand==="L"
        &&r.entry===en
        &&r.period.startsWith(period))||null);}
  function draw(){
    const cv=$("chart-ehoe"); if(!cv) return;
    const ctx=cv.getContext("2d"), W=cv.width, H=cv.height;
    const dark=document.documentElement.dataset.theme==="dark";
    const ink=dark?"#f0e8d8":"#171510",
      muted=dark?"#b8ad94":"#6d6655",
      cobalt=dark?"#8fa8ff":"#1d3fae",
      red=dark?"#ff9a8a":"#a33327",
      paper=dark?"#1c1a16":"#fbf8ef";
    ctx.fillStyle=paper; ctx.fillRect(0,0,W,H);
    const rows=chartRows(), padL=54, padR=16, padT=34, padB=64;
    const maxAbs=0.20, zeroY=padT+(H-padT-padB)/2;
    const scale=(H-padT-padB)/2/maxAbs;
    ctx.strokeStyle=muted; ctx.lineWidth=1;
    [-0.18,-0.12,-0.06,0,0.06,0.12].forEach((g)=>{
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
    ctx.fillText("brecha favorito L rival L por entrada del rival, "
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
      ctx.fillText("fav L rival L "+ENTRIES[i],0,0);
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
    const a=analyzeEnsembleHandednessOpponentEntry(
      Number($("ehoe-bin").value));
    const val=a.rows.find((r)=>r.period.startsWith("val"));
    const test=a.rows.find((r)=>r.period.startsWith("test"));
    $("val-ehoe-bin").textContent=a.label;
    $("out-ehoe-main").textContent=a.label+": brecha "
      +(val?"validación "+signed(val.gap)+" (n="
        +val.n.toLocaleString("es-MX")+")"
        :"validación sin partidos (n=0, celda vacía)")
      +(test?", test "+signed(test.gap)+" (n="
        +test.n.toLocaleString("es-MX")+", Brier "
        +fmt(test.brier,6)+")"
        :", test sin partidos (n=0, celda vacía)");
    $("out-ehoe-headline").textContent="favorito L rival L en test negativo contra directo/Q y positivo chico contra WC/LL: "+EHOE_HEADLINE
      .filter((r)=>r.fav_hand==="L"&&r.rival_hand==="L")
      .map((r)=>r.label+" "+signed(r.gap)
        +" (n="+r.n+")").join(" \u00b7 ")
      +"; favorito L rival L directo y Q replican negativo en ambos periodos";
    $("out-ehoe-bins").textContent="favorito L rival L directo replica negativo; favorito R rival R rival Q replica negativo: "
      +EHOE_SIGNED
      .filter((r)=>(r.fav_hand==="L"&&r.rival_hand==="L"
        &&r.entry==="directo")
        ||(r.fav_hand==="R"&&r.rival_hand==="R"&&r.entry==="Q"))
      .map((r)=>r.period.split(" ")[0]+" "+r.label
        +" "+signed(r.gap)+" (n="+r.n+")").join(" \u00b7 ");
    $("out-ehoe-ladder").textContent=EHOE_SIGNED.map((r)=>
      r.period.split(" ")[0]+" "+r.label+": "
      +signed(r.gap)).join(" \u00b7 ");
    draw();
  }
  $("ehoe-bin").addEventListener("input",render);
  document.querySelectorAll("[data-ehoe-period]")
    .forEach((b)=>b.addEventListener("click",()=>{
      period=b.dataset.ehoePeriod;
      document.querySelectorAll("[data-ehoe-period]")
        .forEach((x)=>x.setAttribute("aria-pressed",
          String(x===b)));
      animate();}));
  const cv=$("chart-ehoe"), tip=$("tip-ehoe");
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
          :(hover>=0?EHOE_LABELS[hover]
            +": celda vacía en este periodo, declarado"
            :"Pasa el cursor o toca una barra.");
      }};
    cv.addEventListener("pointermove",pick);
    cv.addEventListener("pointerleave",()=>{
      hover=-1; draw();});
    cv.addEventListener("click",(ev)=>{ pick(ev);
      if(hover>=0){ $( "ehoe-bin").value=hover+12; render(); }});
  }
  const dl=(name,href)=>{ const a=document.createElement("a");
    a.href=href; a.download=name; a.click(); };
  const csvBtn=$("ehoe-csv"), pngBtn=$("ehoe-png");
  if(csvBtn) csvBtn.addEventListener("click",()=>{
    const head="label,fav_hand,rival_hand,entry,period,n,brier,"
      +"fav_win_rate,mean_p_fav,gap\n";
    const body=EHOE_SIGNED.map((r)=>[r.label,r.fav_hand,r.rival_hand,
      r.entry,r.period,r.n,r.brier,r.fav_win_rate,
      r.mean_p_fav,r.gap].join(",")).join("\n");
    dl("ensemble_handedness_opponent_entry.csv",
      URL.createObjectURL(new Blob([head+body],
        {type:"text/csv"})));});
  if(pngBtn) pngBtn.addEventListener("click",()=>{
    draw(); dl("ensemble_handedness_opponent_entry.png",
      cv.toDataURL("image/png"));});
  document.addEventListener("hub:theme",draw);
  render(); animate();
}
