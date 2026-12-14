"use strict";
/* Hub visual (ola 86, pulido ronda 83): tema claro/oscuro,
   contadores con count-up, ticker de titulares reales con
   pausa, hero animado con la tabla real manos x cuadro,
   atajos de teclado y revelado escalonado. Todo progresivo:
   sin JS el contenido se ve completo; con
   prefers-reduced-motion no hay animacion. */
if (typeof document !== "undefined") {
  const reduced = window.matchMedia(
    "(prefers-reduced-motion: reduce)").matches;
  const root = document.documentElement;

  /* Tema: respeta la preferencia guardada; si no hay,
     la del sistema. El boton anuncia el estado. */
  const themeBtn = document.getElementById("theme-toggle");
  function applyTheme(theme) {
    root.dataset.theme = theme;
    if (themeBtn) {
      themeBtn.setAttribute("aria-pressed",
        String(theme === "dark"));
      themeBtn.textContent = theme === "dark"
        ? "Tema claro" : "Tema oscuro";
    }
    document.dispatchEvent(new CustomEvent("hub:theme",
      { detail: { theme } }));
  }
  let savedTheme = null;
  try { savedTheme = localStorage.getItem("hub-theme"); }
  catch (e) { /* almacenamiento no disponible */ }
  applyTheme(savedTheme
    || (window.matchMedia("(prefers-color-scheme: dark)").matches
      ? "dark" : "light"));
  if (themeBtn) themeBtn.addEventListener("click", () => {
    const next = root.dataset.theme === "dark"
      ? "light" : "dark";
    try { localStorage.setItem("hub-theme", next); }
    catch (e) { /* almacenamiento no disponible */ }
    applyTheme(next);
  });

  /* Contadores: count-up al entrar en pantalla, con el
     valor final ya en el HTML para lectores sin JS. */
  const counters = document.querySelectorAll("[data-count]");
  const fmtInt = (x) => Math.round(x)
    .toLocaleString("es-MX");
  function runCounter(el) {
    const target = Number(el.dataset.count);
    if (reduced || !Number.isFinite(target)) {
      el.textContent = fmtInt(target); return;
    }
    const t0 = performance.now(), dur = 1100;
    const step = (t) => {
      const k = Math.min(1, (t - t0) / dur);
      el.textContent = fmtInt(target
        * (1 - Math.pow(1 - k, 3)));
      if (k < 1) requestAnimationFrame(step);
    };
    requestAnimationFrame(step);
  }
  if ("IntersectionObserver" in window) {
    const io = new IntersectionObserver((entries) => {
      entries.forEach((e) => {
        if (e.isIntersecting) {
          runCounter(e.target); io.unobserve(e.target);
        }
      });
    }, { threshold: 0.4 });
    counters.forEach((el) => io.observe(el));
  } else {
    counters.forEach(runCounter);
  }

  /* Ticker de titulares reales: pista duplicada para el
     bucle, pausa con boton y al pasar el cursor o enfocar. */
  const ticker = document.getElementById("ticker-track");
  const tickerBtn = document.getElementById("ticker-toggle");
  if (ticker) {
    ticker.innerHTML += ticker.innerHTML;
    ticker.setAttribute("aria-hidden", "false");
    let paused = reduced;
    const applyTicker = () => {
      ticker.classList.toggle("ticker-paused", paused);
      if (tickerBtn) {
        tickerBtn.setAttribute("aria-pressed", String(paused));
        tickerBtn.textContent = paused
          ? "Reanudar titulares" : "Pausar titulares";
      }
    };
    applyTicker();
    if (tickerBtn) tickerBtn.addEventListener("click", () => {
      paused = !paused; applyTicker();
    });
  }

  /* Hero animado: barras reales de la brecha del
     favorito R contra rival R por tamano del cuadro
     (test), sin proxy, dibujadas con draw-in y
     play/pausa, con el valor en cada barra. Datos:
     EHDR_SIGNED de ensemble-handedness-draw.js. */
  const hero = document.getElementById("hero-chart");
  const heroBtn = document.getElementById("hero-toggle");
  if (hero && typeof EHDR_SIGNED !== "undefined") {
    const DRAWS = ["grande (96+128)", "mediano (48-64)",
      "chico (28+32)", "resto (24 o menos)"];
    const DRAW_NAMES = { "grande (96+128)": "grande",
      "mediano (48-64)": "mediano", "chico (28+32)": "chico",
      "resto (24 o menos)": "resto" };
    const rows = DRAWS.map((lv) =>
      EHDR_SIGNED.find((r) => r.fav_hand === "R"
        && r.rival_hand === "R"
        && r.draw_bin === lv
        && r.period.startsWith("test")) || null);
    let progress = reduced ? 1 : 0, playing = !reduced, raf = null;
    function drawHero() {
      const ctx = hero.getContext("2d");
      const W = hero.width, H = hero.height;
      const dark = root.dataset.theme === "dark";
      const ink = dark ? "#f0e8d8" : "#171510";
      const muted = dark ? "#b8ad94" : "#6d6655";
      const cobalt = dark ? "#8fa8ff" : "#1d3fae";
      const red = dark ? "#ff9a8a" : "#a33327";
      ctx.clearRect(0, 0, W, H);
      const padL = 46, padR = 12, padT = 30, padB = 46;
      const zeroY = padT + (H - padT - padB) / 2;
      const scale = (H - padT - padB) / 2 / 0.10;
      ctx.strokeStyle = muted; ctx.lineWidth = 1;
      ctx.beginPath(); ctx.moveTo(padL, zeroY);
      ctx.lineTo(W - padR, zeroY); ctx.stroke();
      ctx.fillStyle = ink; ctx.textAlign = "left";
      ctx.font = "bold 14px 'IBM Plex Mono',monospace";
      ctx.fillText("brecha favorito R rival R por tamano "
        + "del cuadro (test, pp), datos reales ATP", padL, 18);
      const bw = (W - padL - padR) / rows.length;
      rows.forEach((r, i) => {
        const x = padL + i * bw + bw * 0.18, w = bw * 0.64;
        if (r) {
          const h = r.gap * scale * progress;
          ctx.fillStyle = r.gap >= 0 ? cobalt : red;
          ctx.fillRect(x, zeroY - Math.max(h, 0), w,
            Math.abs(h));
          if (progress > 0.95) {
            ctx.font = "bold 11px 'IBM Plex Mono',monospace";
            ctx.textAlign = "center";
            ctx.fillText((r.gap >= 0 ? "+" : "")
              + (r.gap * 100).toFixed(2).replace(".", ","),
              x + w / 2, r.gap >= 0 ? zeroY - h - 5
                : zeroY - h + 15);
          }
        } else {
          ctx.fillStyle = muted; ctx.textAlign = "center";
          ctx.font = "10px 'IBM Plex Mono',monospace";
          ctx.fillText("vacía", x + w / 2, zeroY - 6);
        }
        ctx.save(); ctx.translate(x + w / 2, H - 6);
        ctx.rotate(-Math.PI / 4); ctx.textAlign = "right";
        ctx.fillStyle = muted;
        ctx.font = "10px 'IBM Plex Mono',monospace";
        ctx.fillText("fav R rival R " + DRAW_NAMES[DRAWS[i]], 0, 0);
        ctx.restore();
      });
    }
    function tick(t0) {
      const step = (t) => {
        progress = Math.min(1, (t - t0) / 1200);
        progress = 1 - Math.pow(1 - progress, 3);
        drawHero();
        if (progress < 1 && playing) {
          raf = requestAnimationFrame(step);
        } else { playing = false; syncBtn(); }
      };
      raf = requestAnimationFrame(step);
    }
    function syncBtn() {
      if (!heroBtn) return;
      heroBtn.setAttribute("aria-pressed", String(playing));
      heroBtn.textContent = playing
        ? "Pausar animación" : "Reproducir animación";
    }
    drawHero(); syncBtn();
    if (playing && "IntersectionObserver" in window) {
      const io = new IntersectionObserver((entries) => {
        entries.forEach((e) => {
          if (e.isIntersecting) {
            tick(performance.now()); io.disconnect();
          }
        });
      }, { threshold: 0.3 });
      io.observe(hero);
    } else if (playing) {
      tick(performance.now());
    }
    if (heroBtn) heroBtn.addEventListener("click", () => {
      if (playing) {
        playing = false;
        if (raf) cancelAnimationFrame(raf);
      } else {
        playing = true; progress = 0;
        tick(performance.now());
      }
      syncBtn();
    });
    document.addEventListener("hub:theme", drawHero);
  }

  /* Revelado escalonado de tarjetas de ruta y catalogo. */
  if (!reduced && "IntersectionObserver" in window) {
    const io = new IntersectionObserver((entries) => {
      entries.forEach((e, i) => {
        if (e.isIntersecting) {
          e.target.style.transitionDelay = (i % 6) * 60 + "ms";
          e.target.classList.add("in");
          io.unobserve(e.target);
        }
      });
    }, { rootMargin: "0px 0px -6% 0px" });
    document.querySelectorAll(
      ".tour-route li, .hub-stat, .sister").forEach((el) => {
      el.classList.add("reveal"); io.observe(el);
    });
  }

  /* Atajos: "/" busca en el indice, "t" alterna el tema.
     Nunca dentro de un campo de texto. */
  document.addEventListener("keydown", (ev) => {
    const tag = (ev.target && ev.target.tagName) || "";
    if (/INPUT|TEXTAREA|SELECT/.test(tag)
        || ev.metaKey || ev.ctrlKey || ev.altKey) return;
    if (ev.key === "/") {
      const q = document.getElementById("cat-q");
      if (q) {
        ev.preventDefault();
        q.scrollIntoView({ behavior: reduced
          ? "auto" : "smooth", block: "center" });
        q.focus({ preventScroll: true });
      }
    } else if (ev.key === "t" && themeBtn) {
      themeBtn.click();
    }
  });

  /* Imagenes perezosas si alguna aparece en el futuro. */
  document.querySelectorAll("img:not([loading])")
    .forEach((img) => { img.loading = "lazy"; });
}
