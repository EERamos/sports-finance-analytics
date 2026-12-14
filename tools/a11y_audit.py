"""Auditoría de accesibilidad estática (ola 6, pulido ronda 3).

Sin dependencias ni navegador: parsea docs/*.html y docs/style.css y
verifica lo verificable sin renderizar, lang, title, viewport, skip-link,
ids únicos, etiquetas de controles, alt de imágenes, aria-label de canvas,
texto de enlaces, orden de encabezados, anclas internas existentes,
scripts con defer, foco visible en CSS, prefers-reduced-motion y contraste
WCAG de la paleta declarada. Lo que NO puede verificar (orden de tabulación
real, lector de pantalla, zoom) se declara en AUDIT.md.

Uso: python3 tools/a11y_audit.py [docs]   -> código 1 si hay fallos.
"""
import os
import re
import sys
from html.parser import HTMLParser

VOID = {"meta", "link", "input", "br", "hr", "img", "source"}


class Page(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.ids, self.labels, self.controls = [], set(), []
        self.headings, self.links, self.scripts = [], [], []
        self.imgs_no_alt, self.canvas_no_label = [], []
        self.lang = self.title = self.viewport = None
        self._in_title = self._link = False
        self._link_text, self._link_href = "", None

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "html":
            self.lang = a.get("lang")
        if tag == "title":
            self._in_title = True
        if tag == "meta" and a.get("name") == "viewport":
            self.viewport = a.get("content")
        if "id" in a:
            self.ids.append(a["id"])
        if tag == "label" and a.get("for"):
            self.labels.add(a["for"])
        if tag in ("input", "select", "textarea") and a.get("type") != "hidden":
            self.controls.append((tag, a.get("id"), a.get("aria-label")))
        if tag == "img" and not a.get("alt"):
            self.imgs_no_alt.append(a.get("src", "?"))
        if tag == "canvas" and not (a.get("aria-label") or a.get("role")):
            self.canvas_no_label.append(a.get("id", "?"))
        if re.fullmatch(r"h[1-6]", tag):
            self.headings.append(int(tag[1]))
        if tag == "script" and a.get("src"):
            self.scripts.append((a["src"], "defer" in a or "async" in a))
        if tag == "a":
            self._link, self._link_text, self._link_href = True, "", a.get("href", "")

    def handle_endtag(self, tag):
        if tag == "title":
            self._in_title = False
        if tag == "a" and self._link:
            self.links.append((self._link_href, self._link_text.strip()))
            self._link = False

    def handle_data(self, data):
        if self._in_title:
            self.title = (self.title or "") + data
        if self._link:
            self._link_text += data


def contrast(fg, bg):
    def lum(hexcolor):
        rgb = [int(hexcolor[i:i + 2], 16) / 255 for i in (1, 3, 5)]
        rgb = [c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4
               for c in rgb]
        return 0.2126 * rgb[0] + 0.7152 * rgb[1] + 0.0722 * rgb[2]
    l1, l2 = sorted((lum(fg), lum(bg)), reverse=True)
    return (l1 + 0.05) / (l2 + 0.05)


# Paleta del sitio (docs/style.css): pares texto/fondo que deben pasar AA.
PALETTE_PAIRS = [("#171510", "#f6f1e5", "ink/paper"),
                 ("#454034", "#f6f1e5", "ink-soft/paper"),
                 ("#6d6655", "#f6f1e5", "muted/paper"),
                 ("#1d3fae", "#f6f1e5", "cobalt/paper"),
                 ("#a33327", "#f6f1e5", "red/paper"),
                 ("#f6f1e5", "#1d3fae", "paper/cobalt (tag-live)"),
                 ("#a33327", "#f9ece7", "red/banner"),
                 ("#f0e8d8", "#171510", "dark ink/paper"),
                 ("#b8ad94", "#171510", "dark muted/paper"),
                 ("#8fa8ff", "#171510", "dark cobalt/paper"),
                 ("#ff9a8a", "#171510", "dark red/paper"),
                 ("#171510", "#8fa8ff", "dark paper/cobalt")]


def audit(docs):
    failures, warnings = [], []
    pages = {}
    for name in sorted(os.listdir(docs)):
        if not name.endswith(".html"):
            continue
        page = Page()
        with open(os.path.join(docs, name), encoding="utf-8") as f:
            page.feed(f.read())
        pages[name] = page
        if page.lang != "es":
            failures.append(f"{name}: lang={page.lang!r}, esperado 'es'")
        if not (page.title or "").strip():
            failures.append(f"{name}: sin <title>")
        if not page.viewport:
            failures.append(f"{name}: sin meta viewport")
        dupes = {i for i in page.ids if page.ids.count(i) > 1}
        if dupes:
            failures.append(f"{name}: ids duplicados {sorted(dupes)}")
        for tag, cid, aria in page.controls:
            if cid not in page.labels and not aria:
                failures.append(f"{name}: <{tag} id={cid}> sin label ni aria-label")
        for src in page.imgs_no_alt:
            failures.append(f"{name}: img sin alt: {src}")
        for cid in page.canvas_no_label:
            failures.append(f"{name}: canvas sin aria-label/role: {cid}")
        if page.headings.count(1) != 1:
            failures.append(f"{name}: {page.headings.count(1)} h1 (esperado 1)")
        for prev, cur in zip(page.headings, page.headings[1:]):
            if cur > prev + 1:
                failures.append(f"{name}: salto de encabezado h{prev}->h{cur}")
                break
        for href, text in page.links:
            if not text:
                failures.append(f"{name}: enlace sin texto -> {href}")
            if href.startswith("#") and href[1:] not in page.ids:
                failures.append(f"{name}: ancla interna inexistente {href}")
        for src, deferred in page.scripts:
            if not deferred:
                failures.append(f"{name}: script sin defer: {src}")
            if not os.path.exists(os.path.join(docs, src)):
                failures.append(f"{name}: script no encontrado: {src}")
        if not any("skip" in (t or "").lower() or href.startswith("#")
                   for href, t in page.links[:3]):
            warnings.append(f"{name}: sin skip-link al inicio")
    css_path = os.path.join(docs, "style.css")
    css = open(css_path, encoding="utf-8").read() if os.path.exists(css_path) else ""
    for needle, label in ((":focus-visible", "foco visible"),
                          ("prefers-reduced-motion", "reduced-motion"),
                          ("@media print", "estilos de impresión"),
                          ("forced-colors", "forced-colors (ola 7)"),
                          ("prefers-contrast", "prefers-contrast (ola 7)"),
                          ("section:target", "sección destino marcada (ola 8)"),
                          (".sim:focus-within", "simulador activo (ola 8)"),
                          ("tabular-nums", "dígitos tabulares (ola 9)"),
                          ("scrollbar-gutter", "scrollbar estable (ola 10)"),
                          ("hyphens: auto", "guionado es (ola 10)"),
                          ('input[type="range"]', "sliders táctiles (ola 11)"),
                          ("accent-color", "accent-color slider (ola 11)"),
                          ("a:focus-visible", "foco en enlaces (ola 12)"),
                          (".preset-clear", "botón táctil índice (ola 12)"),
                          (".sim-banner a", "enlaces en banners (ola 13)"),
                          ("text-wrap: pretty", "párrafos pretty (ola 14)"),
                          ("touch-action: pan-y", "scroll sobre sliders (ola 15)"),
                          ("content-visibility: auto", "índice diferido (ola 16)"),
                          ("overflow-wrap: anywhere", "salidas largas (ola 17)"),
                          ("tabular-nums", "dígitos tabulares (ola 18)"),
                          ("scroll-padding-top", "anclas con respiro (ola 19)"),
                          ("outline-offset", "foco ruta guiada (ola 20)"),
                          (".section-head .section-sub { text-wrap: balance",
                           "subtítulos sin viuda (ola 21)"),
                          (".tour-route li a { text-underline-offset",
                           "enlaces ruta subrayado (ola 22)"),
                          (".controls output { font-variant-numeric",
                           "valores slider tabulares (ola 23)"),
                          (".catalog-count { font-variant-numeric",
                           "conteos tabulares (ola 24)"),
                          (".catalog-empty { text-wrap: balance",
                           "vacío índice sin viuda (ola 25)"),
                          (".sim-banner a { text-underline-offset",
                           "banners subrayado (ola 26)"),
                          (".big-numbers dd { font-variant-numeric",
                           "intervalos tabulares (ola 27)"),
                          (".small-numbers dd { font-variant-numeric",
                           "escaleras tabulares (ola 28)"),
                          (".big-numbers dd { overflow-wrap",
                           "ganancias con signo (ola 29)"),
                          (".controls output { font-variant-numeric",
                           "tramos tabulares (ola 30)"),
                          (".small-numbers dd { letter-spacing",
                           "celdas nivel-brecha (ola 31)"),
                          (".controls label { text-wrap",
                           "etiquetas sin viuda (ola 32)"),
                          (".big-numbers dd { text-wrap",
                           "salidas sin viuda (ola 33)"),
                          (".small-numbers dd { text-wrap",
                           "escaleras sin viuda (ola 34)"),
                          (".big-numbers dd { font-variant-numeric",
                           "salidas Bo3/ruina tabulares (ola 35)"),
                          (".small-numbers dd { text-wrap",
                           "escaleras estacionamiento/academia (ola 36)"),
                          (".ensemble-drift-surface-year .small-numbers dd { letter-spacing",
                           "escaleras deriva/hospitality (ola 37)"),
                          (".ensemble-age-gap .small-numbers dd { letter-spacing",
                           "escaleras edad/suite (ola 38)"),
                          (".ensemble-height-gap .small-numbers dd { letter-spacing",
                           "escaleras altura/club (ola 39)"),
                          (".ensemble-rank-gap .small-numbers dd { letter-spacing",
                           "escaleras ranking/naming (ola 40)"),
                          (".ensemble-seed-gap .small-numbers dd { letter-spacing",
                           "escaleras siembra/camiseta (ola 41)"),
                          (".ensemble-entry-type .small-numbers dd { letter-spacing",
                           "escaleras entrada/entrenamiento (ola 42)"),
                          (".ensemble-handedness .small-numbers dd { letter-spacing",
                           "escaleras manos/manga (ola 43)"),
                          (".ensemble-tournament-round .small-numbers dd { letter-spacing",
                           "escaleras ronda/shorts (ola 44)"),
                          (".ensemble-draw-size .small-numbers dd { letter-spacing",
                           "escaleras cuadro/calcetines (ola 45)"),
                          (".ensemble-indoor-proxy .small-numbers dd { letter-spacing",
                           "escaleras indoor/calentamiento (ola 46)"),
                          (".ensemble-month-season .small-numbers dd { letter-spacing",
                           "escaleras mes/balon (ola 47)"),
                          (".ensemble-surface-transition .small-numbers dd { letter-spacing",
                           "escaleras transicion/guante (ola 48)"),
                          (".ensemble-bestof-surface .small-numbers dd { letter-spacing",
                           "escaleras formato/botas (ola 49)"),
                          (".ensemble-bestof-round .small-numbers dd { letter-spacing",
                           "escaleras formato-ronda/espinilleras (ola 50)"),
                          (".ensemble-bestof-entry .small-numbers dd { letter-spacing",
                           "escaleras formato-entrada/brazalete (ola 51)"),
                          (".ensemble-bestof-handedness .small-numbers dd { letter-spacing",
                           "escaleras formato-manos/kit arbitral (ola 52)"),
                          (".ensemble-bestof-age-gap .small-numbers dd { letter-spacing",
                           "escaleras formato-edad/mascota (ola 53)"),
                          (".ensemble-bestof-height-gap .small-numbers dd { letter-spacing",
                           "escaleras formato-altura/baile (ola 54)"),
                          (".ensemble-bestof-rank-gap .small-numbers dd { letter-spacing",
                           "escaleras formato-ranking/tunel (ola 55)"),
                          (".ensemble-bestof-seed-gap .small-numbers dd { letter-spacing",
                           "escaleras formato-siembra/banquillo (ola 56)"),
                          (".ensemble-bestof-indoor-proxy .small-numbers dd { letter-spacing",
                           "escaleras formato-indoor/peto (ola 57)"),
                          (".ensemble-bestof-month-season .small-numbers dd { letter-spacing",
                           "escaleras formato-temporada/fondo-medios (ola 58)"),
                          (".ensemble-bestof-surface-transition .small-numbers dd { letter-spacing",
                           "escaleras formato-transicion/zona-mixta (ola 59)"),
                          (".ensemble-surface-entry .small-numbers dd { letter-spacing",
                           "escaleras superficie-entrada/tour-estadio (ola 60)"),
                          (".ensemble-surface-handedness .small-numbers dd { letter-spacing",
                           "escaleras superficie-manos/academia (ola 61)"),
                          (".ensemble-surface-age-gap .small-numbers dd { letter-spacing",
                           "escaleras superficie-edad/fundacion (ola 62)"),
                          (".ensemble-surface-height-gap .small-numbers dd { letter-spacing",
                           "escaleras superficie-altura/partido-benefico (ola 63)"),
                          (".ensemble-surface-rank-gap .small-numbers dd { letter-spacing",
                           "escaleras superficie-ranking/partido-homenaje (ola 64)"),
                          (".ensemble-surface-seed-gap .small-numbers dd { letter-spacing",
                           "escaleras superficie-siembra/partido-leyendas (ola 65)"),
                          (".ensemble-surface-draw-size .small-numbers dd { letter-spacing",
                           "escaleras superficie-cuadro/partido-reencuentro (ola 66)"),
                          (".ensemble-surface-indoor-proxy .small-numbers dd { letter-spacing",
                           "escaleras superficie-indoor/partido-despedida (ola 67)"),
                          (".ensemble-surface-month .small-numbers dd { letter-spacing",
                           "escaleras superficie-mes/partido-aniversario (ola 68)"),
                          (".ensemble-surface-x-transition .small-numbers dd { letter-spacing",
                           "escaleras superficie-transicion/partido-centenario (ola 69)"),
                          (".ensemble-surface-opponent-entry .small-numbers dd { letter-spacing",
                           "escaleras superficie-rival/partido-exalumnos (ola 70)"),
                          (".ensemble-transition-opponent-entry .small-numbers dd { letter-spacing",
                           "escaleras transicion-rival/partido-veteranos (ola 71)"),
                          (".ensemble-level-opponent-entry .small-numbers dd { letter-spacing",
                           "escaleras nivel-rival/partido-memorial (ola 72)")):
        if needle not in css:
            failures.append(f"style.css: falta {label} ({needle})")
    for fg, bg, label in PALETTE_PAIRS:
        ratio = contrast(fg, bg)
        status = "OK " if ratio >= 4.5 else "FALLO"
        print(f"  contraste {label}: {ratio:.2f}:1 [{status} AA]")
        if ratio < 4.5:
            failures.append(f"contraste {label} {ratio:.2f}:1 < 4.5:1")
    return pages, failures, warnings


def main():
    docs = sys.argv[1] if len(sys.argv) > 1 else os.path.join(
        os.path.dirname(__file__), "..", "docs")
    pages, failures, warnings = audit(docs)
    for name, p in pages.items():
        print(f"{name}: {len(p.ids)} ids, {len(p.controls)} controles, "
              f"{len(p.links)} enlaces, {len(p.scripts)} scripts")
    for w in warnings:
        print("AVISO:", w)
    for f in failures:
        print("FALLO:", f)
    print(f"{'OK' if not failures else 'CON FALLOS'}: "
          f"{len(failures)} fallos, {len(warnings)} avisos")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
