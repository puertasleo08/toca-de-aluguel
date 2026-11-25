#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Validador de integridade técnica e de SEO para os artigos e hubs do Blog da Toca de Aluguel.
Verifica:
- Tags HTML balanceadas
- Heading hierarchy (único H1, sem saltos)
- IDs duplicados e âncoras quebradas
- JSON-LD estruturado (@graph com Article, FAQPage, BreadcrumbList, Person)
- FAQ visível perfeitamente espelhado no schema JSON-LD
- E-E-A-T (autor Leonardo Puertas, Byline com data, Author Box com link para /sobre-o-autor e LinkedIn)
- Grounding legal (Planalto Lei 8.245) e ausência de concorrentes
- Imagens com alt, width e height
- Ausência de h2 no rodapé
"""

import sys
import re
import json
from collections import Counter
from pathlib import Path

def validar_arquivo(caminho: Path):
    s = caminho.read_text(encoding="utf-8")
    nome = caminho.name
    erros = []
    avisos = []
    
    # 1. Tags balanceadas (ignorando comentários)
    s_sem_comentarios = re.sub(r'<!--.*?-->', '', s, flags=re.S)
    tags_verificar = ("div", "section", "article", "ul", "ol", "li", "nav", "button", "a", "p", "h1", "h2", "h3", "table", "svg", "details", "summary", "script")
    tags_desbalanceadas = {}
    for t in tags_verificar:
        abertas = len(re.findall(rf"<{t}\b", s_sem_comentarios))
        fechadas = len(re.findall(rf"</{t}\s*>", s_sem_comentarios))
        if abertas != fechadas:
            tags_desbalanceadas[t] = (abertas, fechadas)
    if tags_desbalanceadas:
        erros.append(f"Tags desbalanceadas: {tags_desbalanceadas}")
        
    # 2. Heading tags
    levels = [int(l) for l in re.findall(r"<h([1-6])\b", s_sem_comentarios)]
    h1_count = levels.count(1)
    if h1_count != 1:
        erros.append(f"H1 incorreto: esperado 1, encontrado {h1_count}")
    saltos = [(a, b) for a, b in zip(levels, levels[1:]) if b > a + 1]
    if saltos:
        erros.append(f"Saltos ilegais de heading: {saltos}")
        
    # 3. IDs duplicados
    ids = re.findall(r'\sid="([^"]+)"', s_sem_comentarios)
    dups = [k for k, v in Counter(ids).items() if v > 1]
    if dups:
        erros.append(f"IDs duplicados: {dups}")
        
    # 4. Âncoras internas quebradas
    hrefs_internos = set(re.findall(r'href="#([^"]+)"', s_sem_comentarios))
    set_ids = set(ids)
    quebradas = sorted(hrefs_internos - set_ids)
    if quebradas:
        erros.append(f"Âncoras quebradas (href=#... sem id correspondente): {quebradas}")
        
    # 5. Imagens sem width/height/alt
    imgs = re.findall(r"<img\b[^>]*>", s_sem_comentarios, re.S)
    imgs_invalidas = [i for i in imgs if not all(attr in i for attr in ("width=", "height=", 'alt="'))]
    if imgs_invalidas:
        erros.append(f"{len(imgs_invalidas)} imagens sem width, height ou alt")
        
    # 6. Rodapé sem h2
    m_footer = re.search(r"<footer\b.*?</footer>", s_sem_comentarios, re.S)
    if m_footer and re.search(r"<h2\b", m_footer.group(0)):
        erros.append("Presença proibida de tag <h2> dentro do <footer>")
        
    # 7. CSS estático sem CDN
    if "tailwindcss/browser" in s:
        erros.append("Uso de tailwindcdn em runtime proibido")
        
    # 8. Ausência de links para concorrentes
    if re.search(r'href="https?://[^"]*(vivareal|quintoandar|zapimoveis|imovelweb|chavesnamao|loft\.com)', s, re.I):
        erros.append("Links proibidos para portais concorrentes detectados no HTML")
        
    # 9. JSON-LD
    m_ld = re.search(r'<script type="application/ld\+json">(.*?)</script>', s, re.S)
    if not m_ld:
        erros.append("Script JSON-LD ausente")
    else:
        try:
            ld = json.loads(m_ld.group(1))
            graph = ld.get("@graph", [])
            tipos = [g.get("@type") for g in graph]
            
            # Se for artigo de blog
            if "blog/" in str(caminho).replace("\\", "/"):
                if "Article" not in tipos:
                    erros.append("JSON-LD sem @type: Article")
                if "FAQPage" not in tipos:
                    erros.append("JSON-LD sem @type: FAQPage")
                else:
                    # Conferir espelhamento FAQ
                    faq_node = next(g for g in graph if g.get("@type") == "FAQPage")
                    faq_schema = faq_node.get("mainEntity", [])
                    vis_faqs = re.findall(r"<details[^>]*>.*?<summary[^>]*>\s*<span>(.*?)</span>.*?</summary>\s*<p[^>]*>\s*(.*?)\s*</p>.*?</details>", s_sem_comentarios, re.S)
                    
                    if len(vis_faqs) != len(faq_schema):
                        erros.append(f"FAQ visível ({len(vis_faqs)}) com contagem diferente do schema ({len(faq_schema)})")
                    else:
                        for idx, ((q_vis, a_vis), f_item) in enumerate(zip(vis_faqs, faq_schema)):
                            q_limpa = re.sub(r'\s+', ' ', q_vis).strip()
                            a_limpa = re.sub(r'\s+', ' ', a_vis).strip()
                            f_q = f_item.get("name", "").strip()
                            f_a = f_item.get("acceptedAnswer", {}).get("text", "").strip()
                            if q_limpa != f_q:
                                erros.append(f"FAQ [{idx+1}] Pergunta visível diferente do schema: '{q_limpa}' vs '{f_q}'")
                            if a_limpa != f_a:
                                erros.append(f"FAQ [{idx+1}] Resposta visível diferente do schema")
                                
                # E-E-A-T
                has_person = any(g.get("@type") == "Person" and g.get("@id") == "https://www.tocadealuguel.com.br/#author-leonardo-puertas" for g in graph)
                if not has_person:
                    erros.append("JSON-LD sem Person Leonardo Puertas")
                    
                if "/sobre-o-autor" not in s or "leonardo-puertas-033545444" not in s:
                    erros.append("Author Box com links de E-E-A-T incompletos")
                    
                if "<time datetime=" not in s:
                    erros.append("Byline sem tag <time datetime=...>")
                    
                fontes_oficiais_validas = (
                    "planalto.gov.br/ccivil_03/leis/l8245.htm",
                    "planalto.gov.br/ccivil_03/leis/l6015compilada.htm",
                    "planalto.gov.br/ccivil_03/leis/l8036consol.htm",
                    "planalto.gov.br/ccivil_03/leis/2002/l10406compilada.htm",
                    "caixa.gov.br",
                    "prefeitura.sp.gov.br",
                    "metro.sp.gov.br",
                    "cptm.sp.gov.br",
                    "cidades.ibge.gov.br",
                )
                if not any(f in s for f in fontes_oficiais_validas):
                    erros.append("Citação oficial governamental/Planalto não encontrada")
                    
        except Exception as e:
            erros.append(f"Erro ao parsear JSON-LD: {e}")
            
    return {
        "arquivo": nome,
        "status": "APROVADO" if not erros else "REPROVADO",
        "erros": erros,
        "avisos": avisos
    }

def main():
    base_dir = Path(__file__).resolve().parents[1]
    
    arquivos = [base_dir / "blog.html"] + list((base_dir / "blog").glob("*.html"))
    
    print("\n" + "=" * 70)
    print(" VALIDAÇÃO TÉCNICA E DE SEO DOS ARQUIVOS DO BLOG")
    print("=" * 70)
    
    todos_ok = True
    for arq in arquivos:
        res = validar_arquivo(arq)
        if res["status"] == "APROVADO":
            print(f"✅ {res['arquivo']}: APROVADO (zero erros técnicos)")
        else:
            print(f"❌ {res['arquivo']}: REPROVADO")
            for err in res["erros"]:
                print(f"   └─ ❌ {err}")
            todos_ok = False
            
    print("=" * 70)
    if todos_ok:
        print(" 🎉 TODOS OS ARQUIVOS PASSARAM NA VALIDAÇÃO TÉCNICA SEM NENHUM ERRO!")
    else:
        print(" ⚠️ HÁ ERROS TÉCNICOS A CORRIGIR.")
    print("=" * 70 + "\n")
    
    return 0 if todos_ok else 1

if __name__ == "__main__":
    sys.exit(main())
