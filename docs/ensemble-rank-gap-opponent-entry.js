"use strict";
/* Error del ensamble por brecha de ranking x entrada
   del rival (ola 80). DATOS REALES: muestra comun ATP
   n=19.732, pesos congelados, brecha de ranking
   firmada del favorito y entrada del rival (no
   favorito) reales, sin proxy. Ninguna celda vacia;
   celda mas chica favorito peor ranking rival WC
   validacion n=19. Identico a
   crossover/ensemble_rank_gap_opponent_entry.py. */
const ERGEO_SIGNED=[{"label": "favorito ranking 4x+ mejor rival directo", "rank_cat": "grande4", "entry": "directo", "period": "validación 2018-2021", "n": 1630, "brier": 0.160607, "fav_win_rate": 0.7834, "mean_p_fav": 0.7424, "gap": 0.041}, {"label": "favorito ranking 4x+ mejor rival Q", "rank_cat": "grande4", "entry": "Q", "period": "validación 2018-2021", "n": 446, "brier": 0.186054, "fav_win_rate": 0.7309, "mean_p_fav": 0.7332, "gap": -0.0023}, {"label": "favorito ranking 4x+ mejor rival WC", "rank_cat": "grande4", "entry": "WC", "period": "validación 2018-2021", "n": 227, "brier": 0.175137, "fav_win_rate": 0.7621, "mean_p_fav": 0.7197, "gap": 0.0424}, {"label": "favorito ranking 4x+ mejor rival LL", "rank_cat": "grande4", "entry": "LL", "period": "validación 2018-2021", "n": 76, "brier": 0.145456, "fav_win_rate": 0.8289, "mean_p_fav": 0.7615, "gap": 0.0674}, {"label": "brecha de ranking menor de 4x rival directo", "rank_cat": "media", "entry": "directo", "period": "validación 2018-2021", "n": 3229, "brier": 0.227466, "fav_win_rate": 0.6268, "mean_p_fav": 0.613, "gap": 0.0138}, {"label": "brecha de ranking menor de 4x rival Q", "rank_cat": "media", "entry": "Q", "period": "validación 2018-2021", "n": 670, "brier": 0.23607, "fav_win_rate": 0.5836, "mean_p_fav": 0.6146, "gap": -0.031}, {"label": "brecha de ranking menor de 4x rival WC", "rank_cat": "media", "entry": "WC", "period": "validación 2018-2021", "n": 251, "brier": 0.245705, "fav_win_rate": 0.5697, "mean_p_fav": 0.6053, "gap": -0.0356}, {"label": "brecha de ranking menor de 4x rival LL", "rank_cat": "media", "entry": "LL", "period": "validación 2018-2021", "n": 174, "brier": 0.230348, "fav_win_rate": 0.6609, "mean_p_fav": 0.6238, "gap": 0.0371}, {"label": "favorito peor ranking rival directo", "rank_cat": "peor", "entry": "directo", "period": "validación 2018-2021", "n": 1467, "brier": 0.242412, "fav_win_rate": 0.5699, "mean_p_fav": 0.5601, "gap": 0.0098}, {"label": "favorito peor ranking rival Q", "rank_cat": "peor", "entry": "Q", "period": "validación 2018-2021", "n": 58, "brier": 0.238392, "fav_win_rate": 0.569, "mean_p_fav": 0.5657, "gap": 0.0033}, {"label": "favorito peor ranking rival WC", "rank_cat": "peor", "entry": "WC", "period": "validación 2018-2021", "n": 19, "brier": 0.205378, "fav_win_rate": 0.6316, "mean_p_fav": 0.5903, "gap": 0.0413}, {"label": "favorito peor ranking rival LL", "rank_cat": "peor", "entry": "LL", "period": "validación 2018-2021", "n": 23, "brier": 0.220043, "fav_win_rate": 0.6522, "mean_p_fav": 0.5947, "gap": 0.0575}, {"label": "favorito ranking 4x+ mejor rival directo", "rank_cat": "grande4", "entry": "directo", "period": "test 2022-2026", "n": 2266, "brier": 0.159917, "fav_win_rate": 0.7926, "mean_p_fav": 0.741, "gap": 0.0516}, {"label": "favorito ranking 4x+ mejor rival Q", "rank_cat": "grande4", "entry": "Q", "period": "test 2022-2026", "n": 653, "brier": 0.188263, "fav_win_rate": 0.7366, "mean_p_fav": 0.7374, "gap": -0.0008}, {"label": "favorito ranking 4x+ mejor rival WC", "rank_cat": "grande4", "entry": "WC", "period": "test 2022-2026", "n": 336, "brier": 0.186549, "fav_win_rate": 0.7381, "mean_p_fav": 0.7114, "gap": 0.0267}, {"label": "favorito ranking 4x+ mejor rival LL", "rank_cat": "grande4", "entry": "LL", "period": "test 2022-2026", "n": 129, "brier": 0.163756, "fav_win_rate": 0.7984, "mean_p_fav": 0.7616, "gap": 0.0368}, {"label": "brecha de ranking menor de 4x rival directo", "rank_cat": "media", "entry": "directo", "period": "test 2022-2026", "n": 4204, "brier": 0.226272, "fav_win_rate": 0.6258, "mean_p_fav": 0.6162, "gap": 0.0096}, {"label": "brecha de ranking menor de 4x rival Q", "rank_cat": "media", "entry": "Q", "period": "test 2022-2026", "n": 778, "brier": 0.242954, "fav_win_rate": 0.5733, "mean_p_fav": 0.6155, "gap": -0.0422}, {"label": "brecha de ranking menor de 4x rival WC", "rank_cat": "media", "entry": "WC", "period": "test 2022-2026", "n": 357, "brier": 0.232797, "fav_win_rate": 0.6022, "mean_p_fav": 0.603, "gap": -0.0008}, {"label": "brecha de ranking menor de 4x rival LL", "rank_cat": "media", "entry": "LL", "period": "test 2022-2026", "n": 209, "brier": 0.239728, "fav_win_rate": 0.622, "mean_p_fav": 0.6223, "gap": -0.0003}, {"label": "favorito peor ranking rival directo", "rank_cat": "peor", "entry": "directo", "period": "test 2022-2026", "n": 1959, "brier": 0.244592, "fav_win_rate": 0.5508, "mean_p_fav": 0.5659, "gap": -0.0151}, {"label": "favorito peor ranking rival Q", "rank_cat": "peor", "entry": "Q", "period": "test 2022-2026", "n": 98, "brier": 0.249645, "fav_win_rate": 0.4592, "mean_p_fav": 0.5873, "gap": -0.1281}, {"label": "favorito peor ranking rival WC", "rank_cat": "peor", "entry": "WC", "period": "test 2022-2026", "n": 38, "brier": 0.247401, "fav_win_rate": 0.5263, "mean_p_fav": 0.5736, "gap": -0.0473}, {"label": "favorito peor ranking rival LL", "rank_cat": "peor", "entry": "LL", "period": "test 2022-2026", "n": 55, "brier": 0.249846, "fav_win_rate": 0.5273, "mean_p_fav": 0.5793, "gap": -0.052}];
const ERGEO_BINS=[{"label": "favorito ranking 4x+ mejor rival directo", "rank_cat": "grande4", "entry": "directo", "period": "validación 2018-2021", "n": 1630, "brier": 0.160607, "fav_win_rate": 0.7834, "mean_p_fav": 0.7424, "gap": 0.041}, {"label": "favorito ranking 4x+ mejor rival Q", "rank_cat": "grande4", "entry": "Q", "period": "validación 2018-2021", "n": 446, "brier": 0.186054, "fav_win_rate": 0.7309, "mean_p_fav": 0.7332, "gap": -0.0023}, {"label": "favorito ranking 4x+ mejor rival WC", "rank_cat": "grande4", "entry": "WC", "period": "validación 2018-2021", "n": 227, "brier": 0.175137, "fav_win_rate": 0.7621, "mean_p_fav": 0.7197, "gap": 0.0424}, {"label": "favorito ranking 4x+ mejor rival LL", "rank_cat": "grande4", "entry": "LL", "period": "validación 2018-2021", "n": 76, "brier": 0.145456, "fav_win_rate": 0.8289, "mean_p_fav": 0.7615, "gap": 0.0674}, {"label": "favorito ranking 4x+ mejor rival directo", "rank_cat": "grande4", "entry": "directo", "period": "test 2022-2026", "n": 2266, "brier": 0.159917, "fav_win_rate": 0.7926, "mean_p_fav": 0.741, "gap": 0.0516}, {"label": "favorito ranking 4x+ mejor rival Q", "rank_cat": "grande4", "entry": "Q", "period": "test 2022-2026", "n": 653, "brier": 0.188263, "fav_win_rate": 0.7366, "mean_p_fav": 0.7374, "gap": -0.0008}, {"label": "favorito ranking 4x+ mejor rival WC", "rank_cat": "grande4", "entry": "WC", "period": "test 2022-2026", "n": 336, "brier": 0.186549, "fav_win_rate": 0.7381, "mean_p_fav": 0.7114, "gap": 0.0267}, {"label": "favorito ranking 4x+ mejor rival LL", "rank_cat": "grande4", "entry": "LL", "period": "test 2022-2026", "n": 129, "brier": 0.163756, "fav_win_rate": 0.7984, "mean_p_fav": 0.7616, "gap": 0.0368}];
const ERGEO_HEADLINE=[{"label": "favorito ranking 4x+ mejor rival directo", "rank_cat": "grande4", "entry": "directo", "period": "test 2022-2026", "n": 2266, "brier": 0.159917, "fav_win_rate": 0.7926, "mean_p_fav": 0.741, "gap": 0.0516}, {"label": "favorito ranking 4x+ mejor rival Q", "rank_cat": "grande4", "entry": "Q", "period": "test 2022-2026", "n": 653, "brier": 0.188263, "fav_win_rate": 0.7366, "mean_p_fav": 0.7374, "gap": -0.0008}, {"label": "favorito ranking 4x+ mejor rival WC", "rank_cat": "grande4", "entry": "WC", "period": "test 2022-2026", "n": 336, "brier": 0.186549, "fav_win_rate": 0.7381, "mean_p_fav": 0.7114, "gap": 0.0267}, {"label": "favorito ranking 4x+ mejor rival LL", "rank_cat": "grande4", "entry": "LL", "period": "test 2022-2026", "n": 129, "brier": 0.163756, "fav_win_rate": 0.7984, "mean_p_fav": 0.7616, "gap": 0.0368}, {"label": "brecha de ranking menor de 4x rival directo", "rank_cat": "media", "entry": "directo", "period": "test 2022-2026", "n": 4204, "brier": 0.226272, "fav_win_rate": 0.6258, "mean_p_fav": 0.6162, "gap": 0.0096}, {"label": "brecha de ranking menor de 4x rival Q", "rank_cat": "media", "entry": "Q", "period": "test 2022-2026", "n": 778, "brier": 0.242954, "fav_win_rate": 0.5733, "mean_p_fav": 0.6155, "gap": -0.0422}, {"label": "brecha de ranking menor de 4x rival WC", "rank_cat": "media", "entry": "WC", "period": "test 2022-2026", "n": 357, "brier": 0.232797, "fav_win_rate": 0.6022, "mean_p_fav": 0.603, "gap": -0.0008}, {"label": "brecha de ranking menor de 4x rival LL", "rank_cat": "media", "entry": "LL", "period": "test 2022-2026", "n": 209, "brier": 0.239728, "fav_win_rate": 0.622, "mean_p_fav": 0.6223, "gap": -0.0003}, {"label": "favorito peor ranking rival directo", "rank_cat": "peor", "entry": "directo", "period": "test 2022-2026", "n": 1959, "brier": 0.244592, "fav_win_rate": 0.5508, "mean_p_fav": 0.5659, "gap": -0.0151}, {"label": "favorito peor ranking rival Q", "rank_cat": "peor", "entry": "Q", "period": "test 2022-2026", "n": 98, "brier": 0.249645, "fav_win_rate": 0.4592, "mean_p_fav": 0.5873, "gap": -0.1281}, {"label": "favorito peor ranking rival WC", "rank_cat": "peor", "entry": "WC", "period": "test 2022-2026", "n": 38, "brier": 0.247401, "fav_win_rate": 0.5263, "mean_p_fav": 0.5736, "gap": -0.0473}, {"label": "favorito peor ranking rival LL", "rank_cat": "peor", "entry": "LL", "period": "test 2022-2026", "n": 55, "brier": 0.249846, "fav_win_rate": 0.5273, "mean_p_fav": 0.5793, "gap": -0.052}];
const ERGEO_LABELS=["favorito ranking 4x+ mejor rival directo", "favorito ranking 4x+ mejor rival Q", "favorito ranking 4x+ mejor rival WC", "favorito ranking 4x+ mejor rival LL", "brecha de ranking menor de 4x rival directo", "brecha de ranking menor de 4x rival Q", "brecha de ranking menor de 4x rival WC", "brecha de ranking menor de 4x rival LL", "favorito peor ranking rival directo", "favorito peor ranking rival Q", "favorito peor ranking rival WC", "favorito peor ranking rival LL"];
function analyzeEnsembleRankGapOpponentEntry(index=0){
  if(!Number.isInteger(index)||index<0||index>=12)
    throw new Error("celda fuera de la tabla");
  const label=ERGEO_LABELS[index];
  return {index,label,
    rows:ERGEO_SIGNED.filter((r)=>r.label===label),
    headline:ERGEO_HEADLINE,bins:ERGEO_BINS,
    signed:ERGEO_SIGNED};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeEnsembleRankGapOpponentEntry,
    ERGEO_SIGNED,ERGEO_BINS,ERGEO_HEADLINE,ERGEO_LABELS};}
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
      ERGEO_SIGNED.find((r)=>r.rank_cat==="grande4"
        &&r.entry===en
        &&r.period.startsWith(period))||null);}
  function draw(){
    const cv=$("chart-ergeo"); if(!cv) return;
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
    [-0.09,-0.06,-0.03,0,0.03,0.06].forEach((g)=>{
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
    ctx.fillText("brecha favorito ranking 4x+ mejor por entrada del rival, "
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
      ctx.fillText("4x+ rival "+ENTRIES[i],0,0);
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
    const a=analyzeEnsembleRankGapOpponentEntry(
      Number($("ergeo-bin").value));
    const val=a.rows.find((r)=>r.period.startsWith("val"));
    const test=a.rows.find((r)=>r.period.startsWith("test"));
    $("val-ergeo-bin").textContent=a.label;
    $("out-ergeo-main").textContent=a.label+": brecha "
      +(val?"validación "+signed(val.gap)+" (n="
        +val.n.toLocaleString("es-MX")+")"
        :"validación sin partidos (n=0, celda vacía)")
      +(test?", test "+signed(test.gap)+" (n="
        +test.n.toLocaleString("es-MX")+", Brier "
        +fmt(test.brier,6)+")"
        :", test sin partidos (n=0, celda vacía)");
    $("out-ergeo-headline").textContent="favorito ranking 4x+ mejor "
      +"en test positivo contra directo/WC/LL y en cero contra Q: "+ERGEO_HEADLINE
      .filter((r)=>r.rank_cat==="grande4")
      .map((r)=>r.label+" "+signed(r.gap)
        +" (n="+r.n+")").join(" \u00b7 ")
      +"; contra rival Q queda en cero en ambos periodos";
    $("out-ergeo-bins").textContent="4x+ rival directo replica positivo; brecha menor rival Q replica negativo: "
      +ERGEO_SIGNED
      .filter((r)=>(r.rank_cat==="grande4"
        &&r.entry==="directo")
        ||(r.rank_cat==="media"&&r.entry==="Q"))
      .map((r)=>r.period.split(" ")[0]+" "+r.label
        +" "+signed(r.gap)+" (n="+r.n+")").join(" \u00b7 ");
    $("out-ergeo-ladder").textContent=ERGEO_SIGNED.map((r)=>
      r.period.split(" ")[0]+" "+r.label+": "
      +signed(r.gap)).join(" \u00b7 ");
    draw();
  }
  $("ergeo-bin").addEventListener("input",render);
  document.querySelectorAll("[data-ergeo-period]")
    .forEach((b)=>b.addEventListener("click",()=>{
      period=b.dataset.ergeoPeriod;
      document.querySelectorAll("[data-ergeo-period]")
        .forEach((x)=>x.setAttribute("aria-pressed",
          String(x===b)));
      animate();}));
  const cv=$("chart-ergeo"), tip=$("tip-ergeo");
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
          :(hover>=0?ERGEO_LABELS[hover]
            +": celda vacía en este periodo, declarado"
            :"Pasa el cursor o toca una barra.");
      }};
    cv.addEventListener("pointermove",pick);
    cv.addEventListener("pointerleave",()=>{
      hover=-1; draw();});
    cv.addEventListener("click",(ev)=>{ pick(ev);
      if(hover>=0){ $("ergeo-bin").value=hover; render(); }});
  }
  const dl=(name,href)=>{ const a=document.createElement("a");
    a.href=href; a.download=name; a.click(); };
  const csvBtn=$("ergeo-csv"), pngBtn=$("ergeo-png");
  if(csvBtn) csvBtn.addEventListener("click",()=>{
    const head="label,rank_cat,entry,period,n,brier,"
      +"fav_win_rate,mean_p_fav,gap\n";
    const body=ERGEO_SIGNED.map((r)=>[r.label,r.rank_cat,
      r.entry,r.period,r.n,r.brier,r.fav_win_rate,
      r.mean_p_fav,r.gap].join(",")).join("\n");
    dl("ensemble_rank_gap_opponent_entry.csv",
      URL.createObjectURL(new Blob([head+body],
        {type:"text/csv"})));});
  if(pngBtn) pngBtn.addEventListener("click",()=>{
    draw(); dl("ensemble_rank_gap_opponent_entry.png",
      cv.toDataURL("image/png"));});
  document.addEventListener("hub:theme",draw);
  render(); animate();
}
