#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import glob
import json
import re
from collections import Counter

def main():
    print("=== 1. AUDITORIA DE ASSETS, CANÔNICAS, SCHEMA E LINKS INTERNOS ===")
    erros = []

    # 1a. Artigos do blog/*.html
    artigos = sorted(glob.glob("blog/*.html"))
    print(f"Total de artigos em blog/*.html: {len(artigos)}")
    for f in artigos:
        c = open(f, "r", encoding="utf-8").read()
        # Check ./assets/ (proibido dentro de blog/)
        if "./assets/" in c and "../assets/" not in c.replace("./assets/", ""):
            pass
        bad_assets = re.findall(r'(?:src|href)="\./assets/[^"]+"', c)
        if bad_assets:
            erros.append(f"{f}: caminho relativo inválido ./assets/: {bad_assets}")

        # Check referenced local assets exist on disk
        for r in re.findall(r'(?:src|href)="((?:\.\./|/)assets/[^"]+)"', c):
            disk_p = r.lstrip("/").replace("../", "")
            import os
            if not os.path.exists(disk_p):
                erros.append(f"{f}: asset inexistente no disco: {r} ({disk_p})")

        # Check canonical & og:url sem .html
        can = re.findall(r'<link[^>]*rel="canonical"[^>]*href="([^"]+)"', c)
        og = re.findall(r'<meta[^>]*property="og:url"[^>]*content="([^"]+)"', c)
        for u in can + og:
            if ".html" in u:
                erros.append(f"{f}: URL com .html em meta/canonical: {u}")

        # Check JSON-LD @id, url, mainEntityOfPage
        m_ld = re.search(r'<script type="application/ld\+json">(.*?)</script>', c, re.S)
        if m_ld:
            ld_txt = m_ld.group(1)
            for m in re.findall(r'"(?:@id|url|mainEntityOfPage)"\s*:\s*"([^"]+)"', ld_txt):
                if ".html" in m:
                    erros.append(f"{f}: URL com .html no JSON-LD: {m}")

        # Check internal links <a href="...">
        for href in re.findall(r'<a[^>]*href="([^"]+)"', c):
            if href.startswith("http"):
                if "tocadealuguel.com.br" in href and ".html" in href:
                    erros.append(f"{f}: link interno absoluto com .html: {href}")
            elif not href.startswith("#") and not href.startswith("mailto:") and not href.startswith("tel:"):
                if ".html" in href:
                    erros.append(f"{f}: link interno com .html: {href}")

    # 1b. Raiz (*.html)
    raiz = [f for f in sorted(glob.glob("*.html")) if f != "_nw_payload.html"]
    print(f"Total de páginas raiz (*.html): {len(raiz)}")
    for f in raiz:
        c = open(f, "r", encoding="utf-8").read()
        for href in re.findall(r'<a[^>]*href="([^"]+)"', c):
            if href.startswith("http"):
                if "tocadealuguel.com.br" in href and ".html" in href:
                    erros.append(f"{f}: link interno absoluto com .html: {href}")
            elif not href.startswith("#") and not href.startswith("mailto:") and not href.startswith("tel:"):
                if ".html" in href:
                    erros.append(f"{f}: link interno com .html: {href}")

        can = re.findall(r'<link[^>]*rel="canonical"[^>]*href="([^"]+)"', c)
        og = re.findall(r'<meta[^>]*property="og:url"[^>]*content="([^"]+)"', c)
        for u in can + og:
            if ".html" in u:
                erros.append(f"{f}: URL com .html em meta/canonical: {u}")

    # 1c. assets/search.js
    sjs = open("assets/search.js", "r", encoding="utf-8").read()
    rotas_urls = re.findall(r'url:\s*"([^"]+)"', sjs)
    print(f"Total de rotas em assets/search.js: {len(rotas_urls)}")
    for u in rotas_urls:
        if ".html" in u:
            erros.append(f"assets/search.js: rota com .html: {u}")

    # 1d. sitemap.xml
    sm = open("sitemap.xml", "r", encoding="utf-8").read()
    locs = re.findall(r'<loc>(.*?)</loc>', sm)
    print(f"Total de URLs no sitemap.xml: {len(locs)}")
    dups = [k for k, v in Counter(locs).items() if v > 1]
    if dups:
        erros.append(f"sitemap.xml: URLs duplicadas: {dups}")
    for u in locs:
        if ".html" in u:
            erros.append(f"sitemap.xml: URL com .html: {u}")

    # Confirm all 25 articles + /blog are in sitemap
    expected = {"https://www.tocadealuguel.com.br/blog"}
    for f in artigos:
        slug = f.replace("\\", "/").replace("blog/", "").replace(".html", "")
        expected.add(f"https://www.tocadealuguel.com.br/blog/{slug}")
    missing = sorted(expected - set(locs))
    if missing:
        erros.append(f"sitemap.xml: URLs do blog ausentes: {missing}")

    if erros:
        print("\nERROS ENCONTRADOS:")
        for e in erros:
            print(" -", e)
        raise SystemExit(1)
    else:
        print("\n✅ ZERO ERROS! Todos os caminhos de assets, canônicas, schema, links internos, search.js e sitemap.xml estão 100% limpos e validados!")

if __name__ == "__main__":
    main()
