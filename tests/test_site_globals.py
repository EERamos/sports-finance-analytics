"""Los scripts de docs/index.html comparten el ámbito global del navegador.

Si dos scripts declaran el mismo const/let/class de nivel superior, el
navegador rechaza el segundo completo (SyntaxError) y su simulador no
corre. Si dos declaran la misma función, la última pisa a la primera y
rompe sus controles. Esta prueba exige nombres únicos entre scripts.
"""
import os
import re
import unittest

DOCS = os.path.join(os.path.dirname(__file__), "..", "docs")


def _statement_end(txt, i):
    depth, quote, n = 0, None, len(txt)
    while i < n:
        c = txt[i]
        if quote:
            if c == "\\":
                i += 2
                continue
            if c == quote:
                quote = None
        elif c in "\"'`":
            quote = c
        elif txt.startswith("//", i):
            j = txt.find("\n", i)
            i = n if j < 0 else j
            continue
        elif txt.startswith("/*", i):
            i = txt.find("*/", i) + 2
            continue
        elif c in "([{":
            depth += 1
        elif c in ")]}":
            depth -= 1
        elif c == ";" and depth == 0:
            return i
        i += 1
    return n


def _split_top(s):
    parts, depth, quote, cur = [], 0, None, ""
    for c in s:
        if quote:
            if c == quote:
                quote = None
        elif c in "\"'`":
            quote = c
        elif c in "([{":
            depth += 1
        elif c in ")]}":
            depth -= 1
        elif c == "," and depth == 0:
            parts.append(cur)
            cur = ""
            continue
        cur += c
    parts.append(cur)
    return parts


def top_level_names(txt):
    """Nombres declarados en la columna 0 (nivel superior del script)."""
    names = []
    for m in re.finditer(r"^(?:const|let|var)\s+", txt, re.M):
        end = _statement_end(txt, m.end())
        for part in _split_top(txt[m.end():end]):
            ident = re.match(r"\s*([A-Za-z_$][\w$]*)", part)
            if ident:
                names.append(ident.group(1))
    names += re.findall(r"^(?:async\s+)?(?:function\*?|class)\s+([A-Za-z_$][\w$]*)",
                        txt, re.M)
    return names


class TestSiteGlobals(unittest.TestCase):
    def test_no_duplicate_top_level_names_across_scripts(self):
        with open(os.path.join(DOCS, "index.html"), encoding="utf-8") as f:
            scripts = re.findall(r'<script[^>]*\ssrc="([^"]+\.js)"', f.read())
        self.assertGreater(len(scripts), 300)
        owner, dupes = {}, []
        for src in scripts:
            with open(os.path.join(DOCS, src), encoding="utf-8") as f:
                for name in set(top_level_names(f.read())):
                    if name in owner:
                        dupes.append(f"{name}: {owner[name]} y {src}")
                    else:
                        owner[name] = src
        self.assertEqual(dupes, [], "nombres globales repetidos entre scripts")


if __name__ == "__main__":
    unittest.main()
