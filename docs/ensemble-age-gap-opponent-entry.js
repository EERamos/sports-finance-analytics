"use strict";
/* Error del ensamble por brecha de edad x entrada del
   rival (ola 78). DATOS REALES: muestra comun ATP
   n=19.732, pesos congelados, brecha de edad firmada
   del favorito y entrada del rival (no favorito) reales,
   sin proxy. Ninguna celda vacia; celda mas chica
   favorito 4+ mas viejo rival LL validacion n=66.
   Identico a
   crossover/ensemble_age_gap_opponent_entry.py. */
const EAGEO_SIGNED=[{"label": "favorito 4+ más joven rival directo", "age_cat": "joven4", "entry": "directo", "period": "validación 2018-2021", "n": 1747, "brier": 0.210539, "fav_win_rate": 0.6863, "mean_p_fav": 0.6294, "gap": 0.0569}, {"label": "favorito 4+ más joven rival Q", "age_cat": "joven4", "entry": "Q", "period": "validación 2018-2021", "n": 304, "brier": 0.219666, "fav_win_rate": 0.6546, "mean_p_fav": 0.6496, "gap": 0.005}, {"label": "favorito 4+ más joven rival WC", "age_cat": "joven4", "entry": "WC", "period": "validación 2018-2021", "n": 121, "brier": 0.230316, "fav_win_rate": 0.6116, "mean_p_fav": 0.6525, "gap": -0.0409}, {"label": "favorito 4+ más joven rival LL", "age_cat": "joven4", "entry": "LL", "period": "validación 2018-2021", "n": 76, "brier": 0.178626, "fav_win_rate": 0.7763, "mean_p_fav": 0.6838, "gap": 0.0925}, {"label": "brecha menor de 4 años rival directo", "age_cat": "media", "entry": "directo", "period": "validación 2018-2021", "n": 2815, "brier": 0.211873, "fav_win_rate": 0.6664, "mean_p_fav": 0.6302, "gap": 0.0362}, {"label": "brecha menor de 4 años rival Q", "age_cat": "media", "entry": "Q", "period": "validación 2018-2021", "n": 536, "brier": 0.216554, "fav_win_rate": 0.6343, "mean_p_fav": 0.6578, "gap": -0.0235}, {"label": "brecha menor de 4 años rival WC", "age_cat": "media", "entry": "WC", "period": "validación 2018-2021", "n": 210, "brier": 0.201592, "fav_win_rate": 0.6857, "mean_p_fav": 0.6609, "gap": 0.0248}, {"label": "brecha menor de 4 años rival LL", "age_cat": "media", "entry": "LL", "period": "validación 2018-2021", "n": 131, "brier": 0.212689, "fav_win_rate": 0.6947, "mean_p_fav": 0.653, "gap": 0.0417}, {"label": "favorito 4+ más viejo rival directo", "age_cat": "viejo4", "entry": "directo", "period": "validación 2018-2021", "n": 1764, "brier": 0.219763, "fav_win_rate": 0.602, "mean_p_fav": 0.6449, "gap": -0.0429}, {"label": "favorito 4+ más viejo rival Q", "age_cat": "viejo4", "entry": "Q", "period": "validación 2018-2021", "n": 334, "brier": 0.215934, "fav_win_rate": 0.6317, "mean_p_fav": 0.6633, "gap": -0.0316}, {"label": "favorito 4+ más viejo rival WC", "age_cat": "viejo4", "entry": "WC", "period": "validación 2018-2021", "n": 166, "brier": 0.211613, "fav_win_rate": 0.6627, "mean_p_fav": 0.6554, "gap": 0.0073}, {"label": "favorito 4+ más viejo rival LL", "age_cat": "viejo4", "entry": "LL", "period": "validación 2018-2021", "n": 66, "brier": 0.22361, "fav_win_rate": 0.6515, "mean_p_fav": 0.6452, "gap": 0.0063}, {"label": "favorito 4+ más joven rival directo", "age_cat": "joven4", "entry": "directo", "period": "test 2022-2026", "n": 2132, "brier": 0.196692, "fav_win_rate": 0.7012, "mean_p_fav": 0.6474, "gap": 0.0538}, {"label": "favorito 4+ más joven rival Q", "age_cat": "joven4", "entry": "Q", "period": "test 2022-2026", "n": 436, "brier": 0.203829, "fav_win_rate": 0.695, "mean_p_fav": 0.6745, "gap": 0.0205}, {"label": "favorito 4+ más joven rival WC", "age_cat": "joven4", "entry": "WC", "period": "test 2022-2026", "n": 282, "brier": 0.192508, "fav_win_rate": 0.7305, "mean_p_fav": 0.6584, "gap": 0.0721}, {"label": "favorito 4+ más joven rival LL", "age_cat": "joven4", "entry": "LL", "period": "test 2022-2026", "n": 108, "brier": 0.18998, "fav_win_rate": 0.7315, "mean_p_fav": 0.6712, "gap": 0.0603}, {"label": "brecha menor de 4 años rival directo", "age_cat": "media", "entry": "directo", "period": "test 2022-2026", "n": 4441, "brier": 0.214973, "fav_win_rate": 0.6546, "mean_p_fav": 0.6357, "gap": 0.0189}, {"label": "brecha menor de 4 años rival Q", "age_cat": "media", "entry": "Q", "period": "test 2022-2026", "n": 723, "brier": 0.223692, "fav_win_rate": 0.6169, "mean_p_fav": 0.6601, "gap": -0.0432}, {"label": "brecha menor de 4 años rival WC", "age_cat": "media", "entry": "WC", "period": "test 2022-2026", "n": 267, "brier": 0.220342, "fav_win_rate": 0.6479, "mean_p_fav": 0.6508, "gap": -0.0029}, {"label": "brecha menor de 4 años rival LL", "age_cat": "media", "entry": "LL", "period": "test 2022-2026", "n": 181, "brier": 0.207943, "fav_win_rate": 0.6685, "mean_p_fav": 0.6667, "gap": 0.0018}, {"label": "favorito 4+ más viejo rival directo", "age_cat": "viejo4", "entry": "directo", "period": "test 2022-2026", "n": 1856, "brier": 0.22561, "fav_win_rate": 0.5948, "mean_p_fav": 0.6329, "gap": -0.0381}, {"label": "favorito 4+ más viejo rival Q", "age_cat": "viejo4", "entry": "Q", "period": "test 2022-2026", "n": 370, "brier": 0.231948, "fav_win_rate": 0.6027, "mean_p_fav": 0.6667, "gap": -0.064}, {"label": "favorito 4+ más viejo rival WC", "age_cat": "viejo4", "entry": "WC", "period": "test 2022-2026", "n": 182, "brier": 0.231162, "fav_win_rate": 0.5714, "mean_p_fav": 0.6411, "gap": -0.0697}, {"label": "favorito 4+ más viejo rival LL", "age_cat": "viejo4", "entry": "LL", "period": "test 2022-2026", "n": 104, "brier": 0.257823, "fav_win_rate": 0.5962, "mean_p_fav": 0.6444, "gap": -0.0482}];
const EAGEO_BINS=[{"label": "favorito 4+ más joven rival Q", "age_cat": "joven4", "entry": "Q", "period": "validación 2018-2021", "n": 304, "brier": 0.219666, "fav_win_rate": 0.6546, "mean_p_fav": 0.6496, "gap": 0.005}, {"label": "brecha menor de 4 años rival Q", "age_cat": "media", "entry": "Q", "period": "validación 2018-2021", "n": 536, "brier": 0.216554, "fav_win_rate": 0.6343, "mean_p_fav": 0.6578, "gap": -0.0235}, {"label": "favorito 4+ más viejo rival Q", "age_cat": "viejo4", "entry": "Q", "period": "validación 2018-2021", "n": 334, "brier": 0.215934, "fav_win_rate": 0.6317, "mean_p_fav": 0.6633, "gap": -0.0316}, {"label": "favorito 4+ más joven rival Q", "age_cat": "joven4", "entry": "Q", "period": "test 2022-2026", "n": 436, "brier": 0.203829, "fav_win_rate": 0.695, "mean_p_fav": 0.6745, "gap": 0.0205}, {"label": "brecha menor de 4 años rival Q", "age_cat": "media", "entry": "Q", "period": "test 2022-2026", "n": 723, "brier": 0.223692, "fav_win_rate": 0.6169, "mean_p_fav": 0.6601, "gap": -0.0432}, {"label": "favorito 4+ más viejo rival Q", "age_cat": "viejo4", "entry": "Q", "period": "test 2022-2026", "n": 370, "brier": 0.231948, "fav_win_rate": 0.6027, "mean_p_fav": 0.6667, "gap": -0.064}];
const EAGEO_HEADLINE=[{"label": "favorito 4+ más joven rival directo", "age_cat": "joven4", "entry": "directo", "period": "test 2022-2026", "n": 2132, "brier": 0.196692, "fav_win_rate": 0.7012, "mean_p_fav": 0.6474, "gap": 0.0538}, {"label": "favorito 4+ más joven rival Q", "age_cat": "joven4", "entry": "Q", "period": "test 2022-2026", "n": 436, "brier": 0.203829, "fav_win_rate": 0.695, "mean_p_fav": 0.6745, "gap": 0.0205}, {"label": "favorito 4+ más joven rival WC", "age_cat": "joven4", "entry": "WC", "period": "test 2022-2026", "n": 282, "brier": 0.192508, "fav_win_rate": 0.7305, "mean_p_fav": 0.6584, "gap": 0.0721}, {"label": "favorito 4+ más joven rival LL", "age_cat": "joven4", "entry": "LL", "period": "test 2022-2026", "n": 108, "brier": 0.18998, "fav_win_rate": 0.7315, "mean_p_fav": 0.6712, "gap": 0.0603}, {"label": "brecha menor de 4 años rival directo", "age_cat": "media", "entry": "directo", "period": "test 2022-2026", "n": 4441, "brier": 0.214973, "fav_win_rate": 0.6546, "mean_p_fav": 0.6357, "gap": 0.0189}, {"label": "brecha menor de 4 años rival Q", "age_cat": "media", "entry": "Q", "period": "test 2022-2026", "n": 723, "brier": 0.223692, "fav_win_rate": 0.6169, "mean_p_fav": 0.6601, "gap": -0.0432}, {"label": "brecha menor de 4 años rival WC", "age_cat": "media", "entry": "WC", "period": "test 2022-2026", "n": 267, "brier": 0.220342, "fav_win_rate": 0.6479, "mean_p_fav": 0.6508, "gap": -0.0029}, {"label": "brecha menor de 4 años rival LL", "age_cat": "media", "entry": "LL", "period": "test 2022-2026", "n": 181, "brier": 0.207943, "fav_win_rate": 0.6685, "mean_p_fav": 0.6667, "gap": 0.0018}, {"label": "favorito 4+ más viejo rival directo", "age_cat": "viejo4", "entry": "directo", "period": "test 2022-2026", "n": 1856, "brier": 0.22561, "fav_win_rate": 0.5948, "mean_p_fav": 0.6329, "gap": -0.0381}, {"label": "favorito 4+ más viejo rival Q", "age_cat": "viejo4", "entry": "Q", "period": "test 2022-2026", "n": 370, "brier": 0.231948, "fav_win_rate": 0.6027, "mean_p_fav": 0.6667, "gap": -0.064}, {"label": "favorito 4+ más viejo rival WC", "age_cat": "viejo4", "entry": "WC", "period": "test 2022-2026", "n": 182, "brier": 0.231162, "fav_win_rate": 0.5714, "mean_p_fav": 0.6411, "gap": -0.0697}, {"label": "favorito 4+ más viejo rival LL", "age_cat": "viejo4", "entry": "LL", "period": "test 2022-2026", "n": 104, "brier": 0.257823, "fav_win_rate": 0.5962, "mean_p_fav": 0.6444, "gap": -0.0482}];
const EAGEO_LABELS=["favorito 4+ más joven rival directo", "favorito 4+ más joven rival Q", "favorito 4+ más joven rival WC", "favorito 4+ más joven rival LL", "brecha menor de 4 años rival directo", "brecha menor de 4 años rival Q", "brecha menor de 4 años rival WC", "brecha menor de 4 años rival LL", "favorito 4+ más viejo rival directo", "favorito 4+ más viejo rival Q", "favorito 4+ más viejo rival WC", "favorito 4+ más viejo rival LL"];
function analyzeEnsembleAgeGapOpponentEntry(index=9){
  if(!Number.isInteger(index)||index<0||index>=12)
    throw new Error("celda fuera de la tabla");
  const label=EAGEO_LABELS[index];
  return {index,label,
    rows:EAGEO_SIGNED.filter((r)=>r.label===label),
    headline:EAGEO_HEADLINE,bins:EAGEO_BINS,
    signed:EAGEO_SIGNED};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeEnsembleAgeGapOpponentEntry,
    EAGEO_SIGNED,EAGEO_BINS,EAGEO_HEADLINE,EAGEO_LABELS};}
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
      EAGEO_SIGNED.find((r)=>r.age_cat==="viejo4"
        &&r.entry===en
        &&r.period.startsWith(period))||null);}
  function draw(){
    const cv=$("chart-eageo"); if(!cv) return;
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
    ctx.fillText("brecha favorito 4+ más viejo por entrada del rival, "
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
      ctx.fillText("viejo rival "+ENTRIES[i],0,0);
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
    const a=analyzeEnsembleAgeGapOpponentEntry(
      Number($("eageo-bin").value));
    const val=a.rows.find((r)=>r.period.startsWith("val"));
    const test=a.rows.find((r)=>r.period.startsWith("test"));
    $("val-eageo-bin").textContent=a.label;
    $("out-eageo-main").textContent=a.label+": brecha "
      +(val?"validación "+signed(val.gap)+" (n="
        +val.n.toLocaleString("es-MX")+")"
        :"validación sin partidos (n=0, celda vacía)")
      +(test?", test "+signed(test.gap)+" (n="
        +test.n.toLocaleString("es-MX")+", Brier "
        +fmt(test.brier,6)+")"
        :", test sin partidos (n=0, celda vacía)");
    $("out-eageo-headline").textContent="favorito 4+ más viejo "
      +"en test negativo contra las 4 entradas: "+EAGEO_HEADLINE
      .filter((r)=>r.age_cat==="viejo4")
      .map((r)=>r.label+" "+signed(r.gap)
        +" (n="+r.n+")").join(" \u00b7 ")
      +"; el 4+ más joven, positivo contra las 4";
    $("out-eageo-bins").textContent="viejo rival Q y directo "
      +"replican negativos: "+EAGEO_SIGNED
      .filter((r)=>r.age_cat==="viejo4"
        &&(r.entry==="Q"||r.entry==="directo"))
      .map((r)=>r.period.split(" ")[0]+" "+r.label
        +" "+signed(r.gap)+" (n="+r.n+")").join(" \u00b7 ");
    $("out-eageo-ladder").textContent=EAGEO_SIGNED.map((r)=>
      r.period.split(" ")[0]+" "+r.label+": "
      +signed(r.gap)).join(" \u00b7 ");
    draw();
  }
  $("eageo-bin").addEventListener("input",render);
  document.querySelectorAll("[data-eageo-period]")
    .forEach((b)=>b.addEventListener("click",()=>{
      period=b.dataset.eageoPeriod;
      document.querySelectorAll("[data-eageo-period]")
        .forEach((x)=>x.setAttribute("aria-pressed",
          String(x===b)));
      animate();}));
  const cv=$("chart-eageo"), tip=$("tip-eageo");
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
          :(hover>=0?EAGEO_LABELS[hover+8]
            +": celda vacía en este periodo, declarado"
            :"Pasa el cursor o toca una barra.");
      }};
    cv.addEventListener("pointermove",pick);
    cv.addEventListener("pointerleave",()=>{
      hover=-1; draw();});
    cv.addEventListener("click",(ev)=>{ pick(ev);
      if(hover>=0){ $("eageo-bin").value=hover+8; render(); }});
  }
  const dl=(name,href)=>{ const a=document.createElement("a");
    a.href=href; a.download=name; a.click(); };
  const csvBtn=$("eageo-csv"), pngBtn=$("eageo-png");
  if(csvBtn) csvBtn.addEventListener("click",()=>{
    const head="label,age_cat,entry,period,n,brier,"
      +"fav_win_rate,mean_p_fav,gap\n";
    const body=EAGEO_SIGNED.map((r)=>[r.label,r.age_cat,
      r.entry,r.period,r.n,r.brier,r.fav_win_rate,
      r.mean_p_fav,r.gap].join(",")).join("\n");
    dl("ensemble_age_gap_opponent_entry.csv",
      URL.createObjectURL(new Blob([head+body],
        {type:"text/csv"})));});
  if(pngBtn) pngBtn.addEventListener("click",()=>{
    draw(); dl("ensemble_age_gap_opponent_entry.png",
      cv.toDataURL("image/png"));});
  document.addEventListener("hub:theme",draw);
  render(); animate();
}
