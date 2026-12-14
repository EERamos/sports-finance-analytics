"use strict";
/* Error del ensamble por cuadro x entrada del rival
   (ola 74). DATOS REALES: muestra comun ATP n=19.732,
   pesos congelados, cuadro real agrupado grande/
   mediano/chico/resto, entrada del rival (no favorito)
   real. Resto rival Q/WC/LL vacias en ambos periodos,
   declarado; celda no vacia mas chica mediano rival LL
   test n=49. Identico a
   crossover/ensemble_draw_opponent_entry.py. */
const EDOE_SIGNED=[{"label": "grande (96+128) rival directo", "draw_bin": "grande (96+128)", "entry": "directo", "period": "validación 2018-2021", "n": 1818, "brier": 0.194177, "fav_win_rate": 0.6964, "mean_p_fav": 0.6633, "gap": 0.0331}, {"label": "grande (96+128) rival Q", "draw_bin": "grande (96+128)", "entry": "Q", "period": "validación 2018-2021", "n": 274, "brier": 0.204123, "fav_win_rate": 0.6898, "mean_p_fav": 0.6763, "gap": 0.0135}, {"label": "grande (96+128) rival WC", "draw_bin": "grande (96+128)", "entry": "WC", "period": "validación 2018-2021", "n": 74, "brier": 0.202773, "fav_win_rate": 0.6622, "mean_p_fav": 0.683, "gap": -0.0208}, {"label": "grande (96+128) rival LL", "draw_bin": "grande (96+128)", "entry": "LL", "period": "validación 2018-2021", "n": 54, "brier": 0.175638, "fav_win_rate": 0.7963, "mean_p_fav": 0.6715, "gap": 0.1248}, {"label": "mediano (48-64) rival directo", "draw_bin": "mediano (48-64)", "entry": "directo", "period": "validación 2018-2021", "n": 1273, "brier": 0.214705, "fav_win_rate": 0.6528, "mean_p_fav": 0.6365, "gap": 0.0163}, {"label": "mediano (48-64) rival Q", "draw_bin": "mediano (48-64)", "entry": "Q", "period": "validación 2018-2021", "n": 266, "brier": 0.209055, "fav_win_rate": 0.6579, "mean_p_fav": 0.6707, "gap": -0.0128}, {"label": "mediano (48-64) rival WC", "draw_bin": "mediano (48-64)", "entry": "WC", "period": "validación 2018-2021", "n": 118, "brier": 0.195778, "fav_win_rate": 0.678, "mean_p_fav": 0.6663, "gap": 0.0117}, {"label": "mediano (48-64) rival LL", "draw_bin": "mediano (48-64)", "entry": "LL", "period": "validación 2018-2021", "n": 69, "brier": 0.238585, "fav_win_rate": 0.6377, "mean_p_fav": 0.6796, "gap": -0.0419}, {"label": "chico (28+32) rival directo", "draw_bin": "chico (28+32)", "entry": "directo", "period": "validación 2018-2021", "n": 2763, "brier": 0.227815, "fav_win_rate": 0.6211, "mean_p_fav": 0.6111, "gap": 0.01}, {"label": "chico (28+32) rival Q", "draw_bin": "chico (28+32)", "entry": "Q", "period": "validación 2018-2021", "n": 634, "brier": 0.226238, "fav_win_rate": 0.6088, "mean_p_fav": 0.6434, "gap": -0.0346}, {"label": "chico (28+32) rival WC", "draw_bin": "chico (28+32)", "entry": "WC", "period": "validación 2018-2021", "n": 305, "brier": 0.220404, "fav_win_rate": 0.6525, "mean_p_fav": 0.6471, "gap": 0.0054}, {"label": "chico (28+32) rival LL", "draw_bin": "chico (28+32)", "entry": "LL", "period": "validación 2018-2021", "n": 150, "brier": 0.201662, "fav_win_rate": 0.7067, "mean_p_fav": 0.6463, "gap": 0.0604}, {"label": "resto (24 o menos) rival directo", "draw_bin": "resto (24 o menos)", "entry": "directo", "period": "validación 2018-2021", "n": 472, "brier": 0.203618, "fav_win_rate": 0.6864, "mean_p_fav": 0.6494, "gap": 0.037}, {"label": "grande (96+128) rival directo", "draw_bin": "grande (96+128)", "entry": "directo", "period": "test 2022-2026", "n": 3164, "brier": 0.197079, "fav_win_rate": 0.6937, "mean_p_fav": 0.6561, "gap": 0.0376}, {"label": "grande (96+128) rival Q", "draw_bin": "grande (96+128)", "entry": "Q", "period": "test 2022-2026", "n": 523, "brier": 0.221549, "fav_win_rate": 0.6099, "mean_p_fav": 0.6823, "gap": -0.0724}, {"label": "grande (96+128) rival WC", "draw_bin": "grande (96+128)", "entry": "WC", "period": "test 2022-2026", "n": 184, "brier": 0.21502, "fav_win_rate": 0.6793, "mean_p_fav": 0.6661, "gap": 0.0132}, {"label": "grande (96+128) rival LL", "draw_bin": "grande (96+128)", "entry": "LL", "period": "test 2022-2026", "n": 117, "brier": 0.227548, "fav_win_rate": 0.6581, "mean_p_fav": 0.6794, "gap": -0.0213}, {"label": "mediano (48-64) rival directo", "draw_bin": "mediano (48-64)", "entry": "directo", "period": "test 2022-2026", "n": 1032, "brier": 0.217345, "fav_win_rate": 0.6386, "mean_p_fav": 0.6326, "gap": 0.006}, {"label": "mediano (48-64) rival Q", "draw_bin": "mediano (48-64)", "entry": "Q", "period": "test 2022-2026", "n": 194, "brier": 0.204971, "fav_win_rate": 0.6907, "mean_p_fav": 0.676, "gap": 0.0147}, {"label": "mediano (48-64) rival WC", "draw_bin": "mediano (48-64)", "entry": "WC", "period": "test 2022-2026", "n": 99, "brier": 0.220081, "fav_win_rate": 0.596, "mean_p_fav": 0.6435, "gap": -0.0475}, {"label": "mediano (48-64) rival LL", "draw_bin": "mediano (48-64)", "entry": "LL", "period": "test 2022-2026", "n": 49, "brier": 0.206055, "fav_win_rate": 0.7347, "mean_p_fav": 0.6422, "gap": 0.0925}, {"label": "chico (28+32) rival directo", "draw_bin": "chico (28+32)", "entry": "directo", "period": "test 2022-2026", "n": 3568, "brier": 0.224431, "fav_win_rate": 0.6239, "mean_p_fav": 0.6223, "gap": 0.0016}, {"label": "chico (28+32) rival Q", "draw_bin": "chico (28+32)", "entry": "Q", "period": "test 2022-2026", "n": 812, "brier": 0.222642, "fav_win_rate": 0.6392, "mean_p_fav": 0.6527, "gap": -0.0135}, {"label": "chico (28+32) rival WC", "draw_bin": "chico (28+32)", "entry": "WC", "period": "test 2022-2026", "n": 448, "brier": 0.209461, "fav_win_rate": 0.6674, "mean_p_fav": 0.6469, "gap": 0.0205}, {"label": "chico (28+32) rival LL", "draw_bin": "chico (28+32)", "entry": "LL", "period": "test 2022-2026", "n": 227, "brier": 0.212553, "fav_win_rate": 0.6564, "mean_p_fav": 0.6573, "gap": -0.0009}, {"label": "resto (24 o menos) rival directo", "draw_bin": "resto (24 o menos)", "entry": "directo", "period": "test 2022-2026", "n": 665, "brier": 0.216764, "fav_win_rate": 0.6406, "mean_p_fav": 0.6453, "gap": -0.0047}];
const EDOE_BINS=[{"label": "grande (96+128) rival Q", "draw_bin": "grande (96+128)", "entry": "Q", "period": "validación 2018-2021", "n": 274, "brier": 0.204123, "fav_win_rate": 0.6898, "mean_p_fav": 0.6763, "gap": 0.0135}, {"label": "mediano (48-64) rival Q", "draw_bin": "mediano (48-64)", "entry": "Q", "period": "validación 2018-2021", "n": 266, "brier": 0.209055, "fav_win_rate": 0.6579, "mean_p_fav": 0.6707, "gap": -0.0128}, {"label": "chico (28+32) rival Q", "draw_bin": "chico (28+32)", "entry": "Q", "period": "validación 2018-2021", "n": 634, "brier": 0.226238, "fav_win_rate": 0.6088, "mean_p_fav": 0.6434, "gap": -0.0346}, {"label": "grande (96+128) rival Q", "draw_bin": "grande (96+128)", "entry": "Q", "period": "test 2022-2026", "n": 523, "brier": 0.221549, "fav_win_rate": 0.6099, "mean_p_fav": 0.6823, "gap": -0.0724}, {"label": "mediano (48-64) rival Q", "draw_bin": "mediano (48-64)", "entry": "Q", "period": "test 2022-2026", "n": 194, "brier": 0.204971, "fav_win_rate": 0.6907, "mean_p_fav": 0.676, "gap": 0.0147}, {"label": "chico (28+32) rival Q", "draw_bin": "chico (28+32)", "entry": "Q", "period": "test 2022-2026", "n": 812, "brier": 0.222642, "fav_win_rate": 0.6392, "mean_p_fav": 0.6527, "gap": -0.0135}];
const EDOE_HEADLINE=[{"label": "grande (96+128) rival directo", "draw_bin": "grande (96+128)", "entry": "directo", "period": "test 2022-2026", "n": 3164, "brier": 0.197079, "fav_win_rate": 0.6937, "mean_p_fav": 0.6561, "gap": 0.0376}, {"label": "grande (96+128) rival Q", "draw_bin": "grande (96+128)", "entry": "Q", "period": "test 2022-2026", "n": 523, "brier": 0.221549, "fav_win_rate": 0.6099, "mean_p_fav": 0.6823, "gap": -0.0724}, {"label": "grande (96+128) rival WC", "draw_bin": "grande (96+128)", "entry": "WC", "period": "test 2022-2026", "n": 184, "brier": 0.21502, "fav_win_rate": 0.6793, "mean_p_fav": 0.6661, "gap": 0.0132}, {"label": "grande (96+128) rival LL", "draw_bin": "grande (96+128)", "entry": "LL", "period": "test 2022-2026", "n": 117, "brier": 0.227548, "fav_win_rate": 0.6581, "mean_p_fav": 0.6794, "gap": -0.0213}, {"label": "mediano (48-64) rival directo", "draw_bin": "mediano (48-64)", "entry": "directo", "period": "test 2022-2026", "n": 1032, "brier": 0.217345, "fav_win_rate": 0.6386, "mean_p_fav": 0.6326, "gap": 0.006}, {"label": "mediano (48-64) rival Q", "draw_bin": "mediano (48-64)", "entry": "Q", "period": "test 2022-2026", "n": 194, "brier": 0.204971, "fav_win_rate": 0.6907, "mean_p_fav": 0.676, "gap": 0.0147}, {"label": "mediano (48-64) rival WC", "draw_bin": "mediano (48-64)", "entry": "WC", "period": "test 2022-2026", "n": 99, "brier": 0.220081, "fav_win_rate": 0.596, "mean_p_fav": 0.6435, "gap": -0.0475}, {"label": "mediano (48-64) rival LL", "draw_bin": "mediano (48-64)", "entry": "LL", "period": "test 2022-2026", "n": 49, "brier": 0.206055, "fav_win_rate": 0.7347, "mean_p_fav": 0.6422, "gap": 0.0925}, {"label": "chico (28+32) rival directo", "draw_bin": "chico (28+32)", "entry": "directo", "period": "test 2022-2026", "n": 3568, "brier": 0.224431, "fav_win_rate": 0.6239, "mean_p_fav": 0.6223, "gap": 0.0016}, {"label": "chico (28+32) rival Q", "draw_bin": "chico (28+32)", "entry": "Q", "period": "test 2022-2026", "n": 812, "brier": 0.222642, "fav_win_rate": 0.6392, "mean_p_fav": 0.6527, "gap": -0.0135}, {"label": "chico (28+32) rival WC", "draw_bin": "chico (28+32)", "entry": "WC", "period": "test 2022-2026", "n": 448, "brier": 0.209461, "fav_win_rate": 0.6674, "mean_p_fav": 0.6469, "gap": 0.0205}, {"label": "chico (28+32) rival LL", "draw_bin": "chico (28+32)", "entry": "LL", "period": "test 2022-2026", "n": 227, "brier": 0.212553, "fav_win_rate": 0.6564, "mean_p_fav": 0.6573, "gap": -0.0009}, {"label": "resto (24 o menos) rival directo", "draw_bin": "resto (24 o menos)", "entry": "directo", "period": "test 2022-2026", "n": 665, "brier": 0.216764, "fav_win_rate": 0.6406, "mean_p_fav": 0.6453, "gap": -0.0047}];
const EDOE_LABELS=["grande (96+128) rival directo", "grande (96+128) rival Q", "grande (96+128) rival WC", "grande (96+128) rival LL", "mediano (48-64) rival directo", "mediano (48-64) rival Q", "mediano (48-64) rival WC", "mediano (48-64) rival LL", "chico (28+32) rival directo", "chico (28+32) rival Q", "chico (28+32) rival WC", "chico (28+32) rival LL", "resto (24 o menos) rival directo", "resto (24 o menos) rival Q", "resto (24 o menos) rival WC", "resto (24 o menos) rival LL"];
function analyzeEnsembleDrawOpponentEntry(index=1){
  if(!Number.isInteger(index)||index<0||index>=16)
    throw new Error("celda fuera de la tabla");
  const label=EDOE_LABELS[index];
  return {index,label,
    rows:EDOE_SIGNED.filter((r)=>r.label===label),
    headline:EDOE_HEADLINE,bins:EDOE_BINS,
    signed:EDOE_SIGNED};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeEnsembleDrawOpponentEntry,
    EDOE_SIGNED,EDOE_BINS,EDOE_HEADLINE,EDOE_LABELS};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,dec=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:dec,maximumFractionDigits:dec});
  const signed=(x)=>((x>=0?"+":"")+fmt(x*100)+" pp");
  let period="test", hover=-1, anim=1, raf=null;
  const reduced=window.matchMedia(
    "(prefers-reduced-motion: reduce)").matches;
  function chartRows(){
    return EDOE_LABELS.map((label)=>
      EDOE_SIGNED.find((r)=>r.label===label
        &&r.period.startsWith(period))||null);}
  function draw(){
    const cv=$("chart-edoe"); if(!cv) return;
    const ctx=cv.getContext("2d"), W=cv.width, H=cv.height;
    const dark=document.documentElement.dataset.theme==="dark";
    const ink=dark?"#f0e8d8":"#171510",
      muted=dark?"#b8ad94":"#6d6655",
      cobalt=dark?"#8fa8ff":"#1d3fae",
      red=dark?"#ff9a8a":"#a33327",
      paper=dark?"#1c1a16":"#fbf8ef";
    ctx.fillStyle=paper; ctx.fillRect(0,0,W,H);
    const rows=chartRows(), padL=54, padR=16, padT=34, padB=64;
    const maxAbs=0.14, zeroY=padT+(H-padT-padB)/2;
    const scale=(H-padT-padB)/2/maxAbs;
    ctx.strokeStyle=muted; ctx.lineWidth=1;
    [-0.10,-0.05,0,0.05,0.10].forEach((g)=>{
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
    ctx.fillText("brecha favorito por celda, "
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
      ctx.fillText(EDOE_LABELS[i]
        .replace("grande (96+128)","grande")
        .replace("mediano (48-64)","mediano")
        .replace("chico (28+32)","chico")
        .replace("resto (24 o menos)","resto")
        .replace(" rival "," · "),0,0); ctx.restore();
      if(!r){ ctx.fillStyle=muted; ctx.textAlign="center";
        ctx.font="11px 'IBM Plex Mono',monospace";
        ctx.fillText("vacía",x+w/2,zeroY-8); return; }
      const h=r.gap*scale*anim;
      ctx.fillStyle=r.gap>=0?cobalt:red;
      if(i===hover){ ctx.strokeStyle=ink; ctx.lineWidth=2; }
      ctx.fillRect(x,zeroY-Math.max(h,0),w,Math.abs(h));
      if(i===hover) ctx.strokeRect(x,zeroY-Math.max(h,0),
        w,Math.abs(h));});
    if(hover>=0&&rows[hover]){
      const r=rows[hover], x=padL+hover*bw+bw/2;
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
    const a=analyzeEnsembleDrawOpponentEntry(
      Number($("edoe-bin").value));
    const val=a.rows.find((r)=>r.period.startsWith("val"));
    const test=a.rows.find((r)=>r.period.startsWith("test"));
    $("val-edoe-bin").textContent=a.label;
    $("out-edoe-main").textContent=a.label+": brecha "
      +(val?"validación "+signed(val.gap)+" (n="
        +val.n.toLocaleString("es-MX")+")"
        :"validación sin partidos (n=0, celda vacía)")
      +(test?", test "+signed(test.gap)+" (n="
        +test.n.toLocaleString("es-MX")+", Brier "
        +fmt(test.brier,6)+")"
        :", test sin partidos (n=0, celda vacía)");
    $("out-edoe-headline").textContent="rival Q en test "
      +"negativo en cuadro grande y chico, voltea en "
      +"grande: "+EDOE_BINS
      .filter((r)=>r.period.startsWith("test"))
      .map((r)=>r.label+" "+signed(r.gap)
        +" (n="+r.n+")").join(" \u00b7 ")
      +"; resto rival Q vacía en ambos periodos";
    $("out-edoe-bins").textContent="rival directo "
      +"en cuadro grande replica positivo: "+EDOE_SIGNED
      .filter((r)=>r.label==="grande (96+128) rival directo")
      .map((r)=>r.period.split(" ")[0]+" "+signed(r.gap)
        +" (n="+r.n+")").join(" \u00b7 ");
    $("out-edoe-ladder").textContent=EDOE_SIGNED.map((r)=>
      r.period.split(" ")[0]+" "+r.label+": "
      +signed(r.gap)).join(" \u00b7 ");
    draw();
  }
  $("edoe-bin").addEventListener("input",render);
  document.querySelectorAll("[data-edoe-period]")
    .forEach((b)=>b.addEventListener("click",()=>{
      period=b.dataset.edoePeriod;
      document.querySelectorAll("[data-edoe-period]")
        .forEach((x)=>x.setAttribute("aria-pressed",
          String(x===b)));
      animate();}));
  const cv=$("chart-edoe"), tip=$("tip-edoe");
  if(cv){
    const pick=(ev)=>{
      const rect=cv.getBoundingClientRect();
      const x=(ev.clientX-rect.left)*cv.width/rect.width;
      const padL=54,padR=16;
      const i=Math.floor((x-padL)
        /((cv.width-padL-padR)/16));
      hover=(i>=0&&i<16)?i:-1; draw();
      if(tip){
        const r=hover>=0?chartRows()[hover]:null;
        tip.textContent=r?r.label+" · "+r.period
          +": brecha "+signed(r.gap)+", n="
          +r.n.toLocaleString("es-MX")+", Brier "
          +fmt(r.brier,6)
          :(hover>=0?EDOE_LABELS[hover]
            +": celda vacía en este periodo, declarado"
            :"Pasa el cursor o toca una barra.");
      }};
    cv.addEventListener("pointermove",pick);
    cv.addEventListener("pointerleave",()=>{
      hover=-1; draw();});
    cv.addEventListener("click",(ev)=>{ pick(ev);
      if(hover>=0){ $("edoe-bin").value=hover; render(); }});
  }
  const dl=(name,href)=>{ const a=document.createElement("a");
    a.href=href; a.download=name; a.click(); };
  const csvBtn=$("edoe-csv"), pngBtn=$("edoe-png");
  if(csvBtn) csvBtn.addEventListener("click",()=>{
    const head="label,draw_bin,entry,period,n,brier,"
      +"fav_win_rate,mean_p_fav,gap\n";
    const body=EDOE_SIGNED.map((r)=>[r.label,r.draw_bin,
      r.entry,r.period,r.n,r.brier,r.fav_win_rate,
      r.mean_p_fav,r.gap].join(",")).join("\n");
    dl("ensemble_draw_opponent_entry.csv",
      URL.createObjectURL(new Blob([head+body],
        {type:"text/csv"})));});
  if(pngBtn) pngBtn.addEventListener("click",()=>{
    draw(); dl("ensemble_draw_opponent_entry.png",
      cv.toDataURL("image/png"));});
  document.addEventListener("hub:theme",draw);
  render(); animate();
}
