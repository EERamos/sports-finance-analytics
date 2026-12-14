"use strict";
/* Pulido ola 4: barra de progreso de lectura, aparición suave de secciones
   y enlace activo en el índice fijo. Todo progresivo: sin JS (o con
   prefers-reduced-motion) el contenido se ve completo y sin animación. */
if (typeof document !== "undefined") {
  const reduced = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  const bar = document.createElement("div");
  bar.className = "read-progress";
  bar.setAttribute("aria-hidden", "true");
  document.body.appendChild(bar);
  const onScroll = () => {
    const max = document.documentElement.scrollHeight - window.innerHeight;
    bar.style.transform = "scaleX(" + (max > 0 ? window.scrollY / max : 0) + ")";
  };
  window.addEventListener("scroll", onScroll, { passive: true });
  onScroll();

  if (!reduced && "IntersectionObserver" in window) {
    const io = new IntersectionObserver((entries) => {
      entries.forEach((e) => {
        if (e.isIntersecting) { e.target.classList.add("in"); io.unobserve(e.target); }
      });
    }, { rootMargin: "0px 0px -8% 0px" });
    document.querySelectorAll("main > section").forEach((s) => {
      s.classList.add("reveal"); io.observe(s);
    });
  }

  const links = document.querySelectorAll(".toc a[href^='#']");
  if (links.length && "IntersectionObserver" in window) {
    const byId = {};
    links.forEach((a) => { byId[a.getAttribute("href").slice(1)] = a; });
    const spy = new IntersectionObserver((entries) => {
      entries.forEach((e) => {
        if (e.isIntersecting && byId[e.target.id]) {
          links.forEach((a) => a.classList.remove("active"));
          byId[e.target.id].classList.add("active");
        }
      });
    }, { rootMargin: "-30% 0px -60% 0px" });
    document.querySelectorAll("main > section[id]").forEach((s) => spy.observe(s));
  }
}
