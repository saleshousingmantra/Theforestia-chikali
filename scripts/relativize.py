#!/usr/bin/env python3
"""Rewrites root-absolute links ("/css/..", "/about/") in every built page to relative paths
(../ per folder level), so the site works at a domain root AND under a sub-path such as
https://<org>.github.io/<repo>/. build_all.sh runs it after build_site.py.
404.html keeps root-absolute links because servers show it at any depth.
Canonical, hreflang, og: and JSON-LD URLs stay absolute on the real domain."""
import re, os, glob

R = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
n = 0
for f in glob.glob(R + "/**/*.html", recursive=True):
    rel = os.path.relpath(f, R)
    if rel.startswith("scripts") or rel == "404.html":
        continue  # the 404 page is served at any URL depth, so it keeps root-absolute links
    pre = "../" * rel.count("/")
    h = open(f, encoding="utf8").read()

    def attr(m):
        u = m.group(3)
        if u.startswith("//"):
            return m.group(0)
        p = u[1:]
        return f'{m.group(1)}={m.group(2)}{pre + p if p else (pre or "./")}{m.group(2)}'

    def srcset(m):
        out = []
        for part in m.group(1).split(","):
            part = part.strip()
            if part.startswith("/") and not part.startswith("//"):
                part = pre + part[1:]
            out.append(part)
        return 'srcset="' + ", ".join(out) + '"'

    h2 = re.sub(r'\b(href|src|data-src|data-zoom|poster)=(["\'])(/[^"\']*)\2', attr, h)
    h2 = re.sub(r'\bsrcset="([^"]*)"', srcset, h2)
    if h2 != h:
        open(f, "w", encoding="utf8").write(h2)
        n += 1
print("relativized", n, "pages")
