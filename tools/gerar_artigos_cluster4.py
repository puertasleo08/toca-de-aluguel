#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Gerador dos 5 artigos do Cluster 4 do Blog da Toca de Aluguel:
Compra de Imóveis, Financiamento e Documentação
1. documentos-para-comprar-apartamento-financiado.html
2. quanto-custa-itbi-escritura-e-registro-de-imovel.html
3. comprar-apartamento-na-planta-ou-pronto-para-morar.html
4. como-usar-fgts-para-comprar-imovel-regras.html
5. o-que-avaliar-antes-de-comprar-apartamento-usado.html
"""

import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[1]
BLOG_DIR = BASE_DIR / "blog"
BLOG_DIR.mkdir(parents=True, exist_ok=True)

HEADER_HTML = """    <header
      class="fixed inset-x-0 top-0 z-50 border-b border-white/40 bg-white/70 backdrop-blur-md supports-[backdrop-filter]:bg-white/60"
    >
      <nav
        class="mx-auto flex h-24 max-w-6xl items-center justify-between gap-3 px-3 py-1 sm:h-28 sm:gap-4 sm:px-6 lg:px-8"
        aria-label="Navegação principal"
      >
        <a
          href="/"
          class="group flex shrink-0 items-center rounded-lg focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-brand-orange focus-visible:ring-offset-2"
          aria-label="Toca de Aluguel — página inicial"
        >
          <img
            src="../assets/logo.png"
            alt="Toca de Aluguel — aluguel e compra de imóveis"
            width="280"
            height="112"
            class="h-20 w-auto scale-110 object-contain sm:h-24"
            decoding="async"
          />
        </a>

        <!-- Busca Desktop -->
        <div class="relative hidden min-w-0 max-w-md flex-1 lg:block" data-search>
          <form
            role="search"
            action="/"
            class="flex items-center gap-2 rounded-full border border-slate-200/80 bg-white/85 p-1.5 pl-4 shadow-[0_10px_30px_-18px_rgba(11,31,58,0.45)] transition-all focus-within:border-brand-orange/60 focus-within:ring-4 focus-within:ring-brand-orange/15"
          >
            <svg xmlns="http://www.w3.org/2000/svg" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="shrink-0 text-slate-400" aria-hidden="true"><circle cx="11" cy="11" r="8" /><path d="m21 21-4.3-4.3" /></svg>
            <label for="busca-desktop" class="sr-only">Buscar guias, cidades ou imóveis</label>
            <input
              id="busca-desktop"
              type="search"
              name="q"
              autocomplete="off"
              placeholder="Busque por guias, contratos ou cidades..."
              role="combobox"
              aria-autocomplete="list"
              aria-expanded="false"
              aria-controls="busca-desktop-lista"
              class="min-w-0 flex-1 bg-transparent py-1.5 text-sm text-blue-950 placeholder:text-slate-400 focus:outline-none [&::-webkit-search-cancel-button]:hidden"
              data-search-input
            />
            <button
              type="submit"
              class="shrink-0 rounded-full bg-brand-orange px-5 py-2 text-sm font-semibold text-white shadow-[0_8px_20px_-10px_rgba(249,115,22,0.8)] transition-all duration-200 hover:bg-orange-600 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-brand-orange focus-visible:ring-offset-2 active:scale-95"
            >
              Buscar
            </button>
          </form>
          <ul
            id="busca-desktop-lista"
            role="listbox"
            aria-label="Páginas encontradas"
            class="absolute inset-x-0 top-full z-50 mt-2 max-h-80 space-y-1 overflow-auto rounded-2xl border border-white/60 bg-white/75 p-2 shadow-[0_24px_48px_-20px_rgba(11,31,58,0.45)] backdrop-blur-xl"
            hidden
            data-search-list
          ></ul>
        </div>

        <!-- Links Desktop -->
        <ul class="hidden shrink-0 items-center gap-6 lg:flex" role="list">
          <li class="group relative" data-menu>
            <button
              type="button"
              class="inline-flex items-center gap-1.5 rounded-lg py-2 text-sm font-semibold tracking-tight text-blue-950 transition-colors hover:text-brand-orange focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-brand-orange focus-visible:ring-offset-2"
              aria-expanded="false"
              aria-controls="menu-alugar"
              data-menu-button
            >
              Imóveis
              <svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="transition-transform duration-200 group-hover:rotate-180 group-data-[open]:rotate-180" aria-hidden="true"><path d="m6 9 6 6 6-6" /></svg>
            </button>
            <div
              id="menu-alugar"
              class="invisible absolute left-1/2 top-full z-50 w-[29rem] -translate-x-1/2 translate-y-1 pt-3 opacity-0 transition-all duration-200 group-hover:visible group-hover:translate-y-0 group-hover:opacity-100 group-data-[open]:visible group-data-[open]:translate-y-0 group-data-[open]:opacity-100"
            >
              <div class="grid grid-cols-12 gap-5 rounded-2xl border border-white/60 bg-white/95 p-4 shadow-lg backdrop-blur-xl">
                <div class="col-span-7 space-y-3">
                  <div>
                    <p class="px-2 text-[11px] font-bold uppercase tracking-[0.14em] text-slate-400">Locação Mensal (Sul)</p>
                    <ul class="mt-1 space-y-0.5" role="list">
                      <li><a href="/apartamentos-porto-alegre" class="block rounded-lg px-2 py-1.5 text-sm text-slate-700 transition-colors hover:bg-brand-sand hover:text-brand-orange">Porto Alegre (RS)</a></li>
                      <li><a href="/apartamentos-curitiba" class="block rounded-lg px-2 py-1.5 text-sm text-slate-700 transition-colors hover:bg-brand-sand hover:text-brand-orange">Curitiba (PR)</a></li>
                    </ul>
                  </div>
                  <div class="border-t border-slate-100 pt-2.5">
                    <p class="px-2 text-[11px] font-bold uppercase tracking-[0.14em] text-slate-400">Temporada (Litoral SP)</p>
                    <ul class="mt-1 space-y-0.5" role="list">
                      <li><a href="/casas-ubatuba" class="block rounded-lg px-2 py-1.5 text-sm text-slate-700 transition-colors hover:bg-brand-sand hover:text-brand-orange">Ubatuba (SP)</a></li>
                    </ul>
                  </div>
                  <div class="border-t border-slate-100 pt-2.5">
                    <p class="px-2 text-[11px] font-bold uppercase tracking-[0.14em] text-slate-400">Compra e Alto Padrão</p>
                    <ul class="mt-1 space-y-0.5" role="list">
                      <li><a href="/apartamento-santo-amaro" class="block rounded-lg px-2 py-1.5 text-sm text-slate-700 transition-colors hover:bg-brand-sand hover:text-brand-orange">Santo Amaro (São Paulo, SP)</a></li>
                      <li><a href="/coberturas-rio-de-janeiro" class="block rounded-lg px-2 py-1.5 text-sm text-slate-700 transition-colors hover:bg-brand-sand hover:text-brand-orange">Rio de Janeiro (Coberturas)</a></li>
                      <li><a href="/casas-alphaville-fortaleza" class="block rounded-lg px-2 py-1.5 text-sm text-slate-700 transition-colors hover:bg-brand-sand hover:text-brand-orange">Fortaleza (Alphaville)</a></li>
                    </ul>
                  </div>
                </div>
                <div class="col-span-5 border-l border-slate-100 pl-4">
                  <p class="px-2 text-[11px] font-bold uppercase tracking-[0.14em] text-slate-400">Portal</p>
                  <ul class="mt-1.5 space-y-0.5" role="list">
                    <li><a href="/#apartamentos" class="block rounded-lg px-2 py-1.5 text-sm text-slate-700 transition-colors hover:bg-brand-sand hover:text-brand-orange">Apartamentos</a></li>
                    <li><a href="/#casas-para-alugar" class="block rounded-lg px-2 py-1.5 text-sm text-slate-700 transition-colors hover:bg-brand-sand hover:text-brand-orange">Casas</a></li>
                  </ul>
                </div>
              </div>
            </div>
          </li>
          <li><a href="/blog" class="text-sm font-semibold tracking-tight text-brand-orange transition-colors">Blog</a></li>
          <li><a href="/anunciar" class="text-sm font-semibold tracking-tight text-blue-950 transition-colors hover:text-brand-orange">Anunciar</a></li>
        </ul>

        <!-- Botão Mobile -->
        <div class="flex shrink-0 items-center gap-2">
          <button
            type="button"
            class="inline-flex h-11 w-11 items-center justify-center rounded-xl border border-slate-200/80 bg-white/80 text-blue-950 transition-all hover:border-brand-orange/50 hover:text-brand-orange active:scale-95 lg:hidden focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-brand-orange focus-visible:ring-offset-2"
            aria-label="Abrir menu"
            aria-expanded="false"
            aria-controls="menu-mobile"
            data-mobile-toggle
          >
            <svg xmlns="http://www.w3.org/2000/svg" width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><line x1="4" x2="20" y1="12" y2="12" /><line x1="4" x2="20" y1="6" y2="6" /><line x1="4" x2="20" y1="18" y2="18" /></svg>
          </button>
        </div>
      </nav>

      <!-- Menu Mobile -->
      <div
        id="menu-mobile"
        class="border-b border-slate-200/80 bg-white px-4 py-6 shadow-xl lg:hidden"
        hidden
        data-mobile-menu
      >
        <div class="space-y-4">
          <div class="space-y-2">
            <p class="text-xs font-bold uppercase tracking-wider text-slate-400">Guias de Compra &amp; Alto Padrão</p>
            <a href="/apartamento-santo-amaro" class="block rounded-lg py-1.5 text-sm font-semibold text-slate-700 hover:text-brand-orange">Santo Amaro (São Paulo, SP)</a>
            <a href="/coberturas-rio-de-janeiro" class="block rounded-lg py-1.5 text-sm font-semibold text-slate-700 hover:text-brand-orange">Coberturas no Rio de Janeiro</a>
            <a href="/casas-alphaville-fortaleza" class="block rounded-lg py-1.5 text-sm font-semibold text-slate-700 hover:text-brand-orange">Casas em Alphaville Fortaleza</a>
            <a href="/apartamentos-porto-alegre" class="block rounded-lg py-1.5 text-sm font-semibold text-slate-700 hover:text-brand-orange">Apartamentos em Porto Alegre</a>
            <a href="/apartamentos-curitiba" class="block rounded-lg py-1.5 text-sm font-semibold text-slate-700 hover:text-brand-orange">Apartamentos em Curitiba</a>
            <a href="/casas-ubatuba" class="block rounded-lg py-1.5 text-sm font-semibold text-slate-700 hover:text-brand-orange">Casas em Ubatuba</a>
            <a href="/blog" class="block rounded-lg py-1.5 text-sm font-semibold text-brand-orange">Blog e Guias Práticos</a>
            <a href="/anunciar" class="block rounded-lg py-1.5 text-sm font-semibold text-slate-700 hover:text-brand-orange">Anunciar Imóvel</a>
          </div>
        </div>
      </div>
    </header>"""

FOOTER_HTML = """    <footer class="bg-blue-950 text-slate-300" role="contentinfo">
      <div class="mx-auto grid max-w-6xl gap-10 px-4 py-14 sm:px-6 md:grid-cols-12 lg:px-8">
        <div class="md:col-span-4">
          <a
            href="/"
            class="inline-flex items-center justify-center rounded-2xl bg-white p-3 shadow-sm transition-transform hover:-translate-y-1 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-brand-orange"
          >
            <img
              src="../assets/logo-fundo-branco.jpg"
              alt="Toca de Aluguel — aluguel e compra de imóveis"
              width="180"
              height="64"
              class="h-12 w-auto object-contain sm:h-14"
              loading="lazy"
              decoding="async"
            />
          </a>
          <p class="mt-4 text-xs leading-relaxed text-slate-400">
            A Toca de Aluguel conecta compradores e locatários a corretores credenciados (CRECI), unindo inteligência de preços por bairro com rigor jurídico e documental.
          </p>
        </div>

        <div class="md:col-span-3">
          <p class="text-xs font-bold uppercase tracking-wider text-orange-400">Compra &amp; Locação</p>
          <ul class="mt-3 space-y-2 text-xs">
            <li><a href="/apartamento-santo-amaro" class="hover:text-white transition-colors">Apartamentos em Santo Amaro (SP)</a></li>
            <li><a href="/coberturas-rio-de-janeiro" class="hover:text-white transition-colors">Coberturas no Rio de Janeiro (RJ)</a></li>
            <li><a href="/casas-alphaville-fortaleza" class="hover:text-white transition-colors">Casas em Alphaville Fortaleza (CE)</a></li>
            <li><a href="/apartamentos-porto-alegre" class="hover:text-white transition-colors">Apartamentos em Porto Alegre (RS)</a></li>
            <li><a href="/apartamentos-curitiba" class="hover:text-white transition-colors">Apartamentos em Curitiba (PR)</a></li>
            <li><a href="/casas-ubatuba" class="hover:text-white transition-colors">Casas em Ubatuba (SP)</a></li>
          </ul>
        </div>

        <div class="md:col-span-2">
          <p class="text-xs font-bold uppercase tracking-wider text-orange-400">Guias de Compra</p>
          <ul class="mt-3 space-y-2 text-xs">
            <li><a href="/blog" class="hover:text-white transition-colors">Todos os Artigos</a></li>
            <li><a href="/blog/documentos-para-comprar-apartamento-financiado" class="hover:text-white transition-colors">Checklist de Documentos</a></li>
            <li><a href="/blog/quanto-custa-itbi-escritura-e-registro-de-imovel" class="hover:text-white transition-colors">ITBI, Escritura e Registro</a></li>
            <li><a href="/blog/comprar-apartamento-na-planta-ou-pronto-para-morar" class="hover:text-white transition-colors">Planta vs. Imóvel Pronto</a></li>
            <li><a href="/blog/como-usar-fgts-para-comprar-imovel-regras" class="hover:text-white transition-colors">Regras do FGTS</a></li>
            <li><a href="/blog/o-que-avaliar-antes-de-comprar-apartamento-usado" class="hover:text-white transition-colors">Avaliar Imóvel Usado</a></li>
          </ul>
        </div>

        <div class="md:col-span-3">
          <p class="text-xs font-bold uppercase tracking-wider text-orange-400">Contato &amp; Institucional</p>
          <ul class="mt-3 space-y-2 text-xs">
            <li><a href="/sobre-o-autor" class="hover:text-white transition-colors">Sobre o Autor</a></li>
            <li><a href="/sobre-nos" class="hover:text-white transition-colors">Sobre a Toca de Aluguel</a></li>
            <li><a href="/contato" class="hover:text-white transition-colors">Fale Conosco</a></li>
            <li><a href="/termos-de-uso" class="hover:text-white transition-colors">Termos de Uso</a></li>
            <li><a href="/politicas-de-privacidade" class="hover:text-white transition-colors">Políticas de Privacidade</a></li>
            <li>
              <a
                href="https://wa.me/5589959014753"
                target="_blank"
                rel="noopener noreferrer"
                class="inline-flex items-center gap-1.5 font-bold text-emerald-400 hover:text-emerald-300 transition-colors"
              >
                <span>WhatsApp: (89) 95901-4753</span>
              </a>
            </li>
          </ul>
        </div>
      </div>

      <div class="border-t border-slate-800 py-6 text-center text-xs text-slate-500">
        <p>&copy; 2026 Toca de Aluguel — Todos os direitos reservados.</p>
      </div>
    </footer>"""

AUTHOR_BOX_HTML = """        <!-- Author Box -->
        <div class="mt-12 rounded-3xl border border-slate-200 bg-white p-6 shadow-sm sm:p-8">
          <div class="flex flex-col gap-6 sm:flex-row sm:items-center">
            <img
              src="../assets/autor-leonardo-puertas.webp"
              alt="Leonardo Puertas, especialista em mercado imobiliário da Toca de Aluguel"
              width="120"
              height="160"
              class="h-28 w-20 shrink-0 rounded-2xl object-cover object-top ring-2 ring-brand-orange/30 sm:h-32 sm:w-24"
              loading="lazy"
            />
            <div class="space-y-2">
              <p class="text-xs font-bold uppercase tracking-wider text-brand-orange-hot">Sobre o Autor</p>
              <p class="text-lg font-bold text-blue-950">
                <a href="/sobre-o-autor" class="hover:text-brand-orange transition-colors">Leonardo Puertas</a>
              </p>
              <p class="text-sm leading-relaxed text-slate-600">
                Fundador da Toca de Aluguel, pesquisador de preços medianos e estrutura jurídica imobiliária para compra, venda e locação. Conecte-se no <a href="https://www.linkedin.com/in/leonardo-puertas-033545444/" target="_blank" rel="noopener noreferrer" class="font-semibold text-brand-orange underline">LinkedIn</a> ou conheça nossa metodologia em <a href="/sobre-o-autor" class="font-semibold text-brand-orange underline">sobre o autor</a>.
              </p>
            </div>
          </div>
        </div>"""

def build_article_page(cfg):
    slug = cfg["slug"]
    url = f"https://www.tocadealuguel.com.br/blog/{slug}"
    faq_entities = [
        {
            "@type": "Question",
            "name": q,
            "acceptedAnswer": {"@type": "Answer", "text": a}
        }
        for q, a in cfg["faqs"]
    ]
    json_ld = {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "RealEstateAgent",
                "@id": "https://www.tocadealuguel.com.br/#organization",
                "name": "Toca de Aluguel",
                "url": "https://www.tocadealuguel.com.br/",
                "logo": "https://www.tocadealuguel.com.br/assets/logo.png",
                "telephone": "+55-89-95901-4753",
                "sameAs": [
                    "https://www.linkedin.com/in/leonardo-puertas-033545444/"
                ]
            },
            {
                "@type": "WebSite",
                "@id": "https://www.tocadealuguel.com.br/#website",
                "url": "https://www.tocadealuguel.com.br/",
                "name": "Toca de Aluguel"
            },
            {
                "@type": "Person",
                "@id": "https://www.tocadealuguel.com.br/#author-leonardo-puertas",
                "name": "Leonardo Puertas",
                "url": "https://www.tocadealuguel.com.br/sobre-o-autor",
                "sameAs": [
                    "https://www.linkedin.com/in/leonardo-puertas-033545444/"
                ]
            },
            {
                "@type": "BreadcrumbList",
                "@id": f"{url}#breadcrumb",
                "itemListElement": [
                    {"@type": "ListItem", "position": 1, "name": "Início", "item": "https://www.tocadealuguel.com.br/"},
                    {"@type": "ListItem", "position": 2, "name": "Blog", "item": "https://www.tocadealuguel.com.br/blog"},
                    {"@type": "ListItem", "position": 3, "name": cfg["breadcrumb"], "item": url}
                ]
            },
            {
                "@type": "Article",
                "@id": f"{url}#article",
                "headline": cfg["h1"],
                "description": cfg["description"],
                "datePublished": "2026-11-24T10:00:00-03:00",
                "dateModified": "2026-11-24T10:00:00-03:00",
                "author": {"@id": "https://www.tocadealuguel.com.br/#author-leonardo-puertas"},
                "publisher": {"@id": "https://www.tocadealuguel.com.br/#organization"},
                "mainEntityOfPage": url,
                "image": "https://www.tocadealuguel.com.br/assets/autor-leonardo-puertas.webp",
                "citation": cfg["citations"]
            },
            {
                "@type": "FAQPage",
                "@id": f"{url}#faq",
                "mainEntity": faq_entities
            }
        ]
    }
    json_ld_str = json.dumps(json_ld, ensure_ascii=False, indent=8)

    jump_links_html = "\n".join(
        f'            <li><a href="#{jid}" class="text-blue-900 font-semibold hover:text-brand-orange transition-colors">{label}</a></li>'
        for jid, label in cfg["jump_links"]
    )

    faq_html = "\n".join(
        f"""          <details class="group rounded-2xl border border-slate-200 bg-white p-5 transition-colors open:border-orange-500/40">
            <summary class="flex cursor-pointer items-center justify-between font-bold text-blue-950">
              <span>{q}</span>
              <svg xmlns="http://www.w3.org/2000/svg" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="shrink-0 transition-transform group-open:rotate-180 text-slate-400"><path d="m6 9 6 6 6-6" /></svg>
            </summary>
            <p class="mt-3 text-sm leading-relaxed text-slate-600">{a}</p>
          </details>"""
        for q, a in cfg["faqs"]
    )

    wa_msg = cfg["wa_text"].replace(" ", "%20")
    wa_href = f"https://wa.me/5589959014753?text={wa_msg}"

    sidebar_html = f"""        <aside class="mt-10 lg:col-span-4 lg:mt-0" aria-label="Consultoria imobiliária para compra">
          <div class="lg:sticky lg:top-32 space-y-6">
            <div class="rounded-3xl border border-slate-200/90 bg-white p-6 shadow-[0_20px_50px_-24px_rgba(11,31,58,0.18)]">
              <span class="inline-flex items-center gap-1.5 rounded-full bg-orange-100 px-3 py-1 text-[11px] font-bold uppercase tracking-wider text-brand-orange-hot">
                Assessoria CRECI
              </span>
              <p class="mt-3 text-lg font-extrabold tracking-tight text-blue-950">
                {cfg["sidebar_title"]}
              </p>
              <p class="mt-2 text-sm leading-relaxed text-slate-600">
                {cfg["sidebar_desc"]}
              </p>
              <ul class="mt-4 space-y-2 text-xs text-slate-600">
                <li class="flex items-start gap-2">
                  <span class="font-bold text-emerald-600">&#10003;</span>
                  <span>Análise de matrícula e certidões sem custo preliminar</span>
                </li>
                <li class="flex items-start gap-2">
                  <span class="font-bold text-emerald-600">&#10003;</span>
                  <span>Simulação de ITBI, escritura e uso do FGTS</span>
                </li>
                <li class="flex items-start gap-2">
                  <span class="font-bold text-emerald-600">&#10003;</span>
                  <span>Atendimento direto com corretor credenciado (CRECI)</span>
                </li>
              </ul>
              <a
                href="{wa_href}"
                target="_blank"
                rel="noopener noreferrer"
                class="mt-5 flex w-full items-center justify-center gap-2 rounded-xl bg-emerald-600 px-4 py-3 text-sm font-bold text-white shadow-md transition-all hover:bg-emerald-500 active:scale-[0.98] focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-emerald-600 focus-visible:ring-offset-2"
              >
                <svg xmlns="http://www.w3.org/2000/svg" width="18" height="18" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M.057 24l1.687-6.163c-1.041-1.804-1.588-3.849-1.587-5.946.003-6.556 5.338-11.891 11.893-11.891 3.181.001 6.167 1.24 8.413 3.488 2.245 2.248 3.481 5.236 3.48 8.414-.003 6.557-5.338 11.892-11.893 11.892-1.99-.001-3.951-.5-5.688-1.448l-6.305 1.654zm6.597-3.807c1.676.995 3.276 1.591 5.392 1.592 5.448 0 9.886-4.434 9.889-9.885.002-5.462-4.415-9.89-9.881-9.892-5.452 0-9.887 4.434-9.889 9.884-.001 2.225.651 3.891 1.746 5.634l-.999 3.648 3.742-.981z"/></svg>
                {cfg["sidebar_cta"]}
              </a>
            </div>

            <div class="rounded-3xl border border-slate-200/80 bg-white/80 p-5">
              <p class="text-xs font-bold uppercase tracking-wider text-slate-400">Guias de Compra do Portal</p>
              <ul class="mt-3 space-y-2 text-xs font-semibold text-blue-950">
                <li><a href="/apartamento-santo-amaro" class="hover:text-brand-orange transition-colors">&rarr; Apartamentos em Santo Amaro (SP)</a></li>
                <li><a href="/coberturas-rio-de-janeiro" class="hover:text-brand-orange transition-colors">&rarr; Coberturas no Rio de Janeiro (RJ)</a></li>
                <li><a href="/casas-alphaville-fortaleza" class="hover:text-brand-orange transition-colors">&rarr; Casas em Alphaville Fortaleza (CE)</a></li>
              </ul>
            </div>
          </div>
        </aside>"""

    full_html = f"""<!DOCTYPE html>
<html lang="pt-BR">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <title>{cfg["title"]}</title>
    <meta name="description" content="{cfg["description"]}" />
    <meta name="robots" content="index, follow, max-image-preview:large" />
    <meta name="theme-color" content="#0B1F3A" />
    <meta property="og:type" content="article" />
    <meta property="og:locale" content="pt_BR" />
    <meta property="og:site_name" content="Toca de Aluguel" />
    <meta property="og:title" content="{cfg["h1"]}" />
    <meta property="og:description" content="{cfg["description"]}" />
    <meta property="og:image" content="https://www.tocadealuguel.com.br/assets/autor-leonardo-puertas.webp" />
    <meta property="og:url" content="{url}" />
    <meta name="twitter:card" content="summary_large_image" />
    <link rel="canonical" href="{url}" />
    <link rel="icon" href="../assets/logo.png" type="image/png" />
    <link rel="apple-touch-icon" href="../assets/logo.png" />
    <link rel="preconnect" href="https://fonts.googleapis.com" />
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
    <link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap" rel="stylesheet" />
    <link rel="stylesheet" href="../assets/styles.css" />
    <script type="application/ld+json">
{json_ld_str}
    </script>
  </head>
  <body class="min-h-screen bg-slate-50 pb-24 font-sans text-slate-800 antialiased selection:bg-brand-orange selection:text-white lg:pb-0">
{HEADER_HTML}

    <main id="conteudo" class="pt-32 pb-20 sm:pt-36 lg:pt-40">
      <div class="mx-auto max-w-6xl px-4 sm:px-6 lg:grid lg:grid-cols-12 lg:gap-10 lg:px-8">
        <article class="min-w-0 lg:col-span-8">
          <header class="space-y-4">
            <nav aria-label="Breadcrumb" class="text-xs font-semibold text-slate-500">
              <ol class="flex flex-wrap items-center gap-2">
                <li><a href="/" class="hover:text-brand-orange transition-colors">Início</a></li>
                <li aria-hidden="true">/</li>
                <li><a href="/blog" class="hover:text-brand-orange transition-colors">Blog</a></li>
                <li aria-hidden="true">/</li>
                <li class="text-brand-orange font-bold">{cfg["breadcrumb"]}</li>
              </ol>
            </nav>

            <h1 class="text-3xl font-extrabold tracking-[-0.03em] text-blue-950 sm:text-4xl lg:text-[2.6rem] lg:leading-[1.15]">
              {cfg["h1"]}
            </h1>

            <div class="flex flex-wrap items-center gap-4 text-xs sm:text-sm text-slate-500 pb-4 border-b border-slate-200">
              <span class="font-bold text-slate-700">Por Leonardo Puertas</span>
              <span aria-hidden="true">&middot;</span>
              <span>Atualizado em <time datetime="2026-11-24">24 de novembro de 2026</time></span>
              <span aria-hidden="true">&middot;</span>
              <span>Tempo de leitura: {cfg["read_time"]}</span>
            </div>
          </header>

          <!-- Resumo Executivo -->
          <section aria-labelledby="resumo-heading" class="mt-8 rounded-3xl border border-orange-500/20 bg-orange-50/70 p-6 sm:p-8">
            <h2 id="resumo-heading" class="text-xs font-bold uppercase tracking-wider text-brand-orange-hot">
              Resumo Executivo
            </h2>
            <p class="mt-2 text-sm leading-relaxed text-slate-700 sm:text-base">
              {cfg["resumo"]}
            </p>
          </section>

          <!-- Jump Links -->
          <nav aria-label="Índice do artigo" class="mt-8 rounded-2xl border border-slate-200 bg-white p-5 shadow-sm">
            <p class="text-xs font-bold uppercase tracking-wider text-slate-400">Neste Guia Prático</p>
            <ul class="mt-3 grid gap-2 text-sm sm:grid-cols-2">
{jump_links_html}
            </ul>
          </nav>

{cfg["body_sections"]}

          <!-- Perguntas Frequentes -->
          <section id="perguntas-frequentes" class="mt-12 space-y-4">
            <h2 class="text-2xl font-bold tracking-tight text-blue-950 sm:text-3xl">
              {cfg["faq_heading"]}
            </h2>
            <div class="space-y-4 pt-2">
{faq_html}
            </div>
          </section>

{AUTHOR_BOX_HTML}
        </article>

{sidebar_html}
      </div>
    </main>

{FOOTER_HTML}

    <!-- Barra Fixa Mobile com CTA para WhatsApp -->
    <div
      class="fixed inset-x-0 bottom-0 z-40 flex items-center justify-between border-t border-slate-200 bg-white/95 px-4 py-3 shadow-lg backdrop-blur-md md:hidden"
    >
      <a
        href="{wa_href}"
        target="_blank"
        rel="noopener noreferrer"
        class="flex w-full items-center justify-center gap-2 rounded-xl bg-emerald-600 py-3 text-sm font-bold text-white shadow-md active:scale-[0.98]"
      >
        <svg xmlns="http://www.w3.org/2000/svg" width="18" height="18" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M.057 24l1.687-6.163c-1.041-1.804-1.588-3.849-1.587-5.946.003-6.556 5.338-11.891 11.893-11.891 3.181.001 6.167 1.24 8.413 3.488 2.245 2.248 3.481 5.236 3.48 8.414-.003 6.557-5.338 11.892-11.893 11.892-1.99-.001-3.951-.5-5.688-1.448l-6.305 1.654zm6.597-3.807c1.676.995 3.276 1.591 5.392 1.592 5.448 0 9.886-4.434 9.889-9.885.002-5.462-4.415-9.89-9.881-9.892-5.452 0-9.887 4.434-9.889 9.884-.001 2.225.651 3.891 1.746 5.634l-.999 3.648 3.742-.981z"/></svg>
        {cfg["mobile_cta"]}
      </a>
    </div>

    <script src="../assets/menu.js" defer></script>
    <script src="../assets/search.js" defer></script>
  </body>
</html>
"""
    out_file = BLOG_DIR / f"{slug}.html"
    out_file.write_text(full_html, encoding="utf-8")
    print(f"Gerado: {out_file.relative_to(BASE_DIR)}")


ARTIGOS = [
    # =========================================================================
    # ARTIGO 1: documentos-para-comprar-apartamento-financiado.html
    # =========================================================================
    {
        "slug": "documentos-para-comprar-apartamento-financiado",
        "title": "Documentos para Comprar Apartamento Financiado ou à Vista [Checklist]",
        "description": "Checklist completo de documentos para comprar apartamento financiado: dossiê do comprador, certidões negativas do vendedor, matrícula atualizada e análise jurídica.",
        "breadcrumb": "Documentos para Comprar Apartamento",
        "h1": "Documentos para Comprar Apartamento: Checklist Completo do Comprador, Vendedor e Imóvel",
        "read_time": "9 min",
        "wa_text": "Olá, gostaria de auxílio de um corretor CRECI para validar a documentação de um apartamento que pretendo comprar.",
        "sidebar_title": "Quer checar a matrícula antes de dar sinal?",
        "sidebar_desc": "Corretores parceiros credenciados no CRECI ajudam a conferir certidões, ônus reais e viabilidade de financiamento antes da assinatura do contrato.",
        "sidebar_cta": "Validar compra no WhatsApp",
        "mobile_cta": "Validar documentos da compra",
        "citations": [
            "https://www.planalto.gov.br/ccivil_03/leis/l6015compilada.htm",
            "https://www.caixa.gov.br/voce/habitacao/Paginas/default.aspx",
            "https://www.crecisp.gov.br/"
        ],
        "resumo": (
            "Reunir os documentos para comprar apartamento financiado ou à vista divide-se em três frentes obrigatórias: "
            "(1) dossiê pessoal e comprovante de renda do comprador; (2) certidões negativas de débitos e ações judiciais do vendedor; e "
            "(3) certidão de matrícula atualizada do imóvel emitida nos últimos 30 dias pelo Cartório de Registro de Imóveis. "
            "Na prática de mercado — como na compra de apartamentos em Santo Amaro com mediana de R$ 640 mil ou de casas no eixo Fortaleza–Eusébio — "
            "conferir a regularidade registral e o Habite-se antes de assinar o compromisso de compra e venda evita a perda do sinal e bloqueios bancários."
        ),
        "jump_links": [
            ("eixo-comprador", "1. Documentos Pessoais e de Renda do Comprador"),
            ("tabela-comprovacao", "2. Tabela: CLT vs. Autônomo vs. Vendedor PJ"),
            ("eixo-vendedor", "3. Certidões Negativas do Vendedor (Due Diligence)"),
            ("eixo-imovel", "4. Documentos do Imóvel e Matrícula Atualizada"),
            ("financiamento-etapas", "5. Fluxo no Financiamento Imobiliário e FGTS"),
            ("exemplos-regionais", "6. Cuidados em São Paulo, Rio e Fortaleza"),
            ("perguntas-frequentes", "7. Perguntas Frequentes"),
        ],
        "body_sections": """
          <section id="eixo-comprador" class="mt-12 space-y-4">
            <h2 class="text-2xl font-bold tracking-tight text-blue-950 sm:text-3xl">
              1. Documentos Pessoais e Comprovação de Renda do Comprador
            </h2>
            <p class="leading-relaxed text-slate-600">
              Antes de escolher a unidade ou negociar a proposta, o comprador deve estruturar sua pasta de documentos pessoais e financeiros. Em operações de <strong>financiamento imobiliário</strong>, o banco avalia primeiro a capacidade de pagamento e a ausência de restrições cadastrais para emitir a carta de crédito aprovada.
            </p>
            <p class="leading-relaxed text-slate-600">
              Os documentos indispensáveis do comprador (e de eventual cônjuge ou segundo proponente na composição de renda) são:
            </p>
            <ul class="list-disc space-y-2 pl-6 text-slate-600">
              <li><strong>Identificação oficial:</strong> RG e CPF ou CNH válida dentro do prazo de validade (em caso de estrangeiro residente, RNE/RNM e CPF regularizado na Receita Federal).</li>
              <li><strong>Comprovante de estado civil atualizado:</strong> certidão de nascimento para solteiros; certidão de casamento atualizada para casados, acompanhada do pacto antenupcial registrado caso o regime seja separação convencional de bens ou comunhão universal pós-1977; escritura pública de união estável; ou certidão de casamento com averbação de divórcio.</li>
              <li><strong>Comprovante de residência atual:</strong> fatura recente (últimos 60 dias) de água, energia elétrica, gás encanado ou internet fixa no nome do comprador ou dos pais.</li>
              <li><strong>Comprovantes de renda:</strong> últimos três holerites para trabalhadores sob regime CLT, ou extrato bancário dos últimos 3 a 6 meses e declaração do Imposto de Renda Pessoa Física (IRPF) completa com recibo de entrega à Receita Federal para empresários, sócios e autônomos.</li>
              <li><strong>Documentação para uso do FGTS:</strong> carteira de trabalho digital ou física, extrato do FGTS atualizado com histórico de depósitos e última declaração do IRPF comprovando ausência de imóvel impeditivo. Confira detalhadamente todas as <a href="/blog/como-usar-fgts-para-comprar-imovel-regras" class="font-semibold text-brand-orange underline">regras para usar o FGTS na compra de imóvel</a>.</li>
            </ul>
            <p class="leading-relaxed text-slate-600">
              Se você estiver pesquisando unidades com tíquete mediano de <strong>R$ 640 mil</strong> ou compactos de entrada por <strong>R$ 390 mil</strong> conforme o levantamento de <a href="/apartamento-santo-amaro" class="font-semibold text-brand-orange underline">apartamentos à venda em Santo Amaro</a>, ter o IRPF e os extratos já organizados antecipa a aprovação do crédito em até 10 dias úteis.
            </p>
          </section>

          <section id="tabela-comprovacao" class="mt-12 space-y-4">
            <h2 class="text-2xl font-bold tracking-tight text-blue-950 sm:text-3xl">
              2. Tabela Comparativa: Documentação por Perfil Profissional e Jurídico
            </h2>
            <p class="leading-relaxed text-slate-600">
              A lista de documentos exigida pelos bancos e pelos cartórios varia conforme o vínculo de trabalho do comprador e a natureza jurídica de quem vende o imóvel (pessoa física ou construtora/empresa).
            </p>
            <div class="mt-4 overflow-x-auto rounded-2xl border border-slate-200 bg-white p-4 shadow-sm">
              <table class="w-full min-w-[600px] text-left text-xs sm:text-sm">
                <caption class="mb-3 text-left text-sm font-bold text-blue-950">
                  Comparativo de Documentos Exigidos na Análise Bancária e Cartorária
                </caption>
                <thead>
                  <tr class="border-b border-slate-200 bg-slate-100/70 text-blue-950">
                    <th class="p-3 font-semibold">Parte Envolvida</th>
                    <th class="p-3 font-semibold">Comprovação de Renda / Capacidade</th>
                    <th class="p-3 font-semibold">Certidões e Registros Críticos</th>
                  </tr>
                </thead>
                <tbody class="divide-y divide-slate-100 text-slate-700">
                  <tr>
                    <td class="p-3 font-semibold text-blue-950">Comprador CLT / Servidor</td>
                    <td class="p-3">3 últimos holerites, Carteira de Trabalho e último IRPF com recibo de entrega.</td>
                    <td class="p-3">RG/CPF, estado civil, comprovante de endereço e extrato do FGTS.</td>
                  </tr>
                  <tr>
                    <td class="p-3 font-semibold text-blue-950">Comprador Autônomo / MEI / Sócio</td>
                    <td class="p-3">Último IRPF completo, pró-labore, contrato social da empresa e extratos bancários dos últimos 6 meses.</td>
                    <td class="p-3">Certidão negativa de débitos pessoais e regularidade do CPF na Receita Federal.</td>
                  </tr>
                  <tr>
                    <td class="p-3 font-semibold text-blue-950">Vendedor Pessoa Física</td>
                    <td class="p-3">Não comprova renda, mas comprova ausência de insolvência ou fraudes contra credores.</td>
                    <td class="p-3">Certidões cíveis, trabalhistas (TRT), Justiça Federal, Fazenda Estadual/Municipal e Cartórios de Protesto.</td>
                  </tr>
                  <tr>
                    <td class="p-3 font-semibold text-blue-950">Vendedor Pessoa Jurídica (PJ)</td>
                    <td class="p-3">Contrato social consolidado, certidão simplificada da Junta Comercial e RG/CPF dos sócios administradores.</td>
                    <td class="p-3">CND Conjunta da Receita Federal/PGFN (INSS), FGTS (CRF), CND trabalhista e ações federais/estaduais.</td>
                  </tr>
                </tbody>
              </table>
            </div>
          </section>

          <section id="eixo-vendedor" class="mt-12 space-y-4">
            <h2 class="text-2xl font-bold tracking-tight text-blue-950 sm:text-3xl">
              3. Certidões Negativas do Vendedor: Blindagem Contra Fraude à Execução
            </h2>
            <p class="leading-relaxed text-slate-600">
              Um erro frequente na compra de imóvel é checar apenas se o nome do vendedor está limpo em birôs comerciais. No direito brasileiro, se o proprietário possuir dívidas judiciais prévias capazes de levá-lo à insolvência, a venda pode ser anulada posteriormente por <em>fraude contra credores</em> ou <em>fraude à execução</em>.
            </p>
            <p class="leading-relaxed text-slate-600">
              Por isso, a etapa de due diligence exige solicitar todas as certidões negativas do vendedor (e de seu cônjuge, se casado) emitidas em seu domicílio e no município onde o imóvel está situado:
            </p>
            <ul class="list-disc space-y-2 pl-6 text-slate-600">
              <li><strong>Justiça do Trabalho (CNDT e ações nos TRTs):</strong> comprova inexistência de execuções trabalhistas pendentes em todo o território nacional.</li>
              <li><strong>Justiça Federal (TRF da respectiva região):</strong> aponta processos movidos pela União, INSS, Receita Federal ou bancos públicos.</li>
              <li><strong>Justiça Estadual (Distribuidor Cível, Família e Executivos Fiscais):</strong> verifica ações de cobrança, execuções de títulos, interdições, tutelas, curatelas e inventários abertos.</li>
              <li><strong>Cartórios de Protesto de Títulos:</strong> abrangendo os últimos 5 a 10 anos na comarca do imóvel e na residência do vendedor.</li>
              <li><strong>Receita Federal e Procuradoria-Geral da Fazenda Nacional (PGFN):</strong> certidão conjunta negativa de débitos relativos a tributos federais e à dívida ativa da União.</li>
            </ul>
            <p class="leading-relaxed text-slate-600">
              A intermediação conduzida por corretor credenciado no sistema <a href="https://www.crecisp.gov.br/" target="_blank" rel="noopener noreferrer" class="font-semibold text-brand-orange underline">CRECI-SP</a> ou no conselho regional correspondente ajuda a coordenar a emissão dessas certidões antes da assinatura definitiva do contrato. Caso alguma certidão aponte apontamento positivo (processo ativo), recomenda-se obter a certidão de objeto e pé e consultar um advogado imobiliário antes do pagamento.
            </p>
          </section>

          <section id="eixo-imovel" class="mt-12 space-y-4">
            <h2 class="text-2xl font-bold tracking-tight text-blue-950 sm:text-3xl">
              4. Documentos do Imóvel: Matrícula Atualizada, Ônus Reais e Habite-se
            </h2>
            <p class="leading-relaxed text-slate-600">
              O histórico jurídico do apartamento está concentrado no Cartório de Registro de Imóveis da respectiva circunscrição, conforme disciplina a <a href="https://www.planalto.gov.br/ccivil_03/leis/l6015compilada.htm" target="_blank" rel="noopener noreferrer" class="font-semibold text-brand-orange underline">Lei dos Registros Públicos (Lei nº 6.015/1973)</a>. Nenhum contrato particular ou escritura antiga substitui a conferência da matrícula atualizada.
            </p>
            <ul class="list-disc space-y-2 pl-6 text-slate-600">
              <li><strong>Certidão de Inteiro Teor da Matrícula com Negativa de Ônus Reais e Ações Pessoais Reipersecutórias:</strong> emitida há no máximo 30 dias pelo Registro de Imóveis. Ela confirma quem é o proprietário legal, a metragem privativa, as vagas de garagem vinculadas e se existe hipoteca, alienação fiduciária anterior, penhora, usufruto ou bloqueio judicial.</li>
              <li><strong>Certidão Negativa de Débitos de IPTU e Dados Cadastrais:</strong> emitida pela Prefeitura municipal para comprovar que não há dívida ativa de IPTU. Dívidas fiscais acompanham o imóvel (obrigação <em>propter rem</em>).</li>
              <li><strong>Declaração de Quitação Condominial (Assinada pelo Síndico e Administradora):</strong> obrigatória com firma reconhecida ou validação digital junto à ata de eleição do síndico. Como as cotas condominiais também acompanham o bem, o novo dono responde por eventuais atrasos não quitados na escritura.</li>
              <li><strong>Certidão de Habite-se e Averbação da Construção:</strong> comprova que a edificação foi aprovada pela Prefeitura e averbada na matrícula. Sem essa regularização, nenhum banco libera financiamento habitacional.</li>
            </ul>
            <p class="leading-relaxed text-slate-600">
              Além da papelada registral, avalie sempre a conservação física do apartamento antes da compra seguindo nosso <a href="/blog/o-que-avaliar-antes-de-comprar-apartamento-usado" class="font-semibold text-brand-orange underline">guia do que avaliar antes de comprar apartamento usado</a> e nosso <a href="/blog/vistoria-de-imovel-alugado-checklist-completo" class="font-semibold text-brand-orange underline">checklist técnico de vistoria por cômodo</a>.
            </p>
          </section>

          <section id="financiamento-etapas" class="mt-12 space-y-4">
            <h2 class="text-2xl font-bold tracking-tight text-blue-950 sm:text-3xl">
              5. Fluxo no Financiamento Imobiliário: Da Aprovação ao Registro
            </h2>
            <p class="leading-relaxed text-slate-600">
              Nas operações financiadas por instituições como a <a href="https://www.caixa.gov.br/voce/habitacao/Paginas/default.aspx" target="_blank" rel="noopener noreferrer" class="font-semibold text-brand-orange underline">Caixa Econômica Federal</a> ou bancos privados, o banco conduz uma dupla checagem jurídica e de engenharia antes da assinatura do contrato:
            </p>
            <ol class="list-decimal space-y-2 pl-6 text-slate-600">
              <li><strong>Análise de Crédito e Renda:</strong> entrega dos documentos pessoais e comprovantes de renda para definir o teto liberado e o sistema de amortização (SAC ou Price).</li>
              <li><strong>Vistoria de Engenharia do Banco:</strong> um engenheiro credenciado visita o imóvel para emitir o laudo de avaliação, comparando o valor de mercado com o preço negociado.</li>
              <li><strong>Conformidade Jurídica e Emissão do Contrato:</strong> o setor jurídico do banco valida a matrícula atualizada, as certidões do vendedor e a autorização do FGTS, emitindo o contrato com força de escritura pública.</li>
              <li><strong>Recolhimento do ITBI e Registro em Cartório:</strong> após assinar com o gerente, o comprador quita a guia do imposto municipal e leva o contrato ao Cartório de Registro de Imóveis. Para calcular essas despesas com precisão, consulte nosso artigo sobre <a href="/blog/quanto-custa-itbi-escritura-e-registro-de-imovel" class="font-semibold text-brand-orange underline">quanto custa escritura, ITBI e registro de imóvel</a>.</li>
            </ol>
          </section>

          <section id="exemplos-regionais" class="mt-12 space-y-4">
            <h2 class="text-2xl font-bold tracking-tight text-blue-950 sm:text-3xl">
              6. Particularidades Documentais em Grandes Mercados do Brasil
            </h2>
            <p class="leading-relaxed text-slate-600">
              Cada praça imobiliária apresenta nuances cartorárias e tributárias que devem ser observadas antes da assinatura do contrato de compra e venda:
            </p>
            <ul class="list-disc space-y-2 pl-6 text-slate-600">
              <li><strong>São Paulo (Santo Amaro e Zona Sul):</strong> com mediana de <strong>R$ 640 mil</strong> e R$ 11,2 mil/m², muitos prédios da região possuem mais de uma vaga de garagem em matrículas autônomas separadas da unidade principal. Confira sempre se a vaga tem matrícula própria ou está vinculada à fração ideal. Veja mais dados em <a href="/apartamento-santo-amaro" class="font-semibold text-brand-orange underline">apartamentos em Santo Amaro</a>.</li>
              <li><strong>Rio de Janeiro (Coberturas na Zona Sul e Barra):</strong> em negociações de alto valor — onde a mediana chega a <strong>R$ 2 milhões</strong> e R$ 4,5 milhões no Leblon — é vital conferir a averbação de eventuais acréscimos de área no terraço ou piscina junto à Prefeitura e na matrícula. Sem essa averbação, o financiamento bancário trava. Consulte os números no guia de <a href="/coberturas-rio-de-janeiro" class="font-semibold text-brand-orange underline">coberturas à venda no Rio de Janeiro</a>.</li>
              <li><strong>Região Metropolitana de Fortaleza (Alphaville):</strong> em aquisições de alto padrão com mediana de <strong>R$ 3,95 milhões</strong> (ou lotes entre R$ 1,45 mi e R$ 3,55 mi), a atenção documental recai sobre a circunscrição territorial no eixo Fortaleza–Eusébio. Confirme na matrícula em qual município o imóvel está inscrito para emitir o IPTU, o ITBI e as certidões no cartório correto. Saiba mais em <a href="/casas-alphaville-fortaleza" class="font-semibold text-brand-orange underline">casas em Alphaville Fortaleza</a>.</li>
            </ul>
          </section>
        """,
        "faq_heading": "7. Perguntas Frequentes sobre Documentos para Comprar Apartamento",
        "faqs": [
            (
                "Qual é a validade da certidão de matrícula atualizada para compra de imóvel?",
                "Cartórios e bancos exigem que a certidão de matrícula com negativa de ônus reais tenha sido emitida há no máximo 30 dias antes da lavratura da escritura ou da assinatura do contrato de financiamento."
            ),
            (
                "Quais documentos o vendedor precisa entregar para aprovar financiamento?",
                "O vendedor pessoa física deve apresentar RG, CPF, comprovante de estado civil e certidões negativas de ações cíveis, Justiça Federal, Justiça do Trabalho (CNDT), protestos e tributos federais, além das certidões negativas de IPTU e quitação condominial do imóvel."
            ),
            (
                "Quem é autônomo ou MEI consegue comprovar renda para financiar apartamento?",
                "Sim. Trabalhadores autônomos, profissionais liberais e sócios de empresas comprovam renda por meio da declaração completa do Imposto de Renda Pessoa Física (IRPF) com recibo de entrega, pró-labore, extratos bancários dos últimos 3 a 6 meses e contratos de prestação de serviços."
            ),
            (
                "Preciso reconhecer firma no contrato de compra e venda antes do banco?",
                "Na compra à vista, recomenda-se o reconhecimento de firma no compromisso particular ou a lavratura direta da escritura pública em Tabelionato de Notas. Já no financiamento habitacional, o contrato bancário possui força de escritura pública e dispensa o tabelionato."
            ),
            (
                "O que acontece se o apartamento tiver dívida de condomínio ou IPTU?",
                "Tanto o condomínio quanto o IPTU são obrigações ligadas ao próprio imóvel. Se o comprador não exigir as certidões negativas de quitação antes da transferência, o novo proprietário herdará a responsabilidade pelo pagamento dos débitos atrasados."
            )
        ]
    },

    # =========================================================================
    # ARTIGO 2: quanto-custa-itbi-escritura-e-registro-de-imovel.html
    # =========================================================================
    {
        "slug": "quanto-custa-itbi-escritura-e-registro-de-imovel",
        "title": "Quanto Custa ITBI, Escritura e Registro de Imóvel? [Simulação Real]",
        "description": "Calcule quanto custa escritura, ITBI e registro de imóvel na compra à vista ou financiada. Veja alíquotas, desconto de 50% no 1º imóvel e simulação para R$ 640 mil.",
        "breadcrumb": "Quanto Custa Escritura e Registro",
        "h1": "Quanto Custa ITBI, Escritura e Registro de Imóvel: Guia de Cálculo, Descontos e Simulação Real",
        "read_time": "9 min",
        "wa_text": "Olá, quero simular os custos de ITBI, escritura e registro para a compra do meu imóvel com um especialista.",
        "sidebar_title": "Quer saber o custo exato de cartório?",
        "sidebar_desc": "Planeje sua reserva financeira além da entrada. Corretores parceiros ajudam a estimar ITBI, emolumentos e enquadramento no desconto de 50% do 1º imóvel.",
        "sidebar_cta": "Simular despesas no WhatsApp",
        "mobile_cta": "Simular ITBI e cartório",
        "citations": [
            "https://www.prefeitura.sp.gov.br/cidade/secretarias/fazenda/servicos/itbi/",
            "https://www.planalto.gov.br/ccivil_03/leis/l6015compilada.htm",
            "https://www.caixa.gov.br/voce/habitacao/Paginas/default.aspx"
        ],
        "resumo": (
            "Ao planejar a compra de um imóvel, reserve entre 4% e 5% do valor da propriedade para cobrir três despesas obrigatórias de transferência: "
            "ITBI (imposto municipal que varia de 2% a 3% nas grandes capitais), Escritura Pública em Tabelionato de Notas (para compras à vista) e "
            "Registro da matrícula no Cartório de Registro de Imóveis. Em um apartamento mediano de R$ 640 mil em Santo Amaro (SP), com ITBI de 3% (R$ 19.200), "
            "a conta total de transferência gira em torno de R$ 24 mil a R$ 28 mil — podendo cair pela metade nos emolumentos de registro para quem compra o primeiro imóvel financiado pelo SFH."
        ),
        "jump_links": [
            ("diferenca-tres-custos", "1. ITBI, Escritura e Registro: O que Cada Um Faz"),
            ("simulacao-640-mil", "2. Simulação Real: Imóvel de R$ 390 mil, R$ 640 mil e R$ 2 mi"),
            ("financiado-vs-vista", "3. Economia no Financiado (Contrato com Força de Escritura)"),
            ("desconto-primeiro-imovel", "4. Desconto de 50% no Cartório (Art. 290 da Lei 6.015/73)"),
            ("como-calcular-itbi", "5. Base de Cálculo do ITBI e Valor Venal de Referência"),
            ("planejamento-financeiro", "6. Dicas para Organizar a Reserva de Documentação"),
            ("perguntas-frequentes", "7. Perguntas Frequentes"),
        ],
        "body_sections": """
          <section id="diferenca-tres-custos" class="mt-12 space-y-4">
            <h2 class="text-2xl font-bold tracking-tight text-blue-950 sm:text-3xl">
              1. ITBI, Escritura Pública e Registro: Entenda Cada Cobrança
            </h2>
            <p class="leading-relaxed text-slate-600">
              Quem pesquisa <strong>quanto custa escritura e registro de imóvel</strong> frequentemente confunde os três pagamentos exigidos para transferir oficialmente um apartamento ou casa em qualquer <strong>negócio</strong> imobiliário. Na prática, nenhum deles substitui o outro, os serviços cartorários variam por <strong>estado</strong>, e a ordem de pagamento segue um fluxo rígido:
            </p>
            <ul class="list-disc space-y-2 pl-6 text-slate-600">
              <li><strong>1º — ITBI (Imposto sobre Transmissão de Bens Imóveis):</strong> tributo municipal cobrado pela Prefeitura onde o imóvel está localizado. Em São Paulo, a alíquota padrão é de <strong>3%</strong> sobre o valor da transação ou valor venal de referência, conforme regras da <a href="https://www.prefeitura.sp.gov.br/cidade/secretarias/fazenda/servicos/itbi/" target="_blank" rel="noopener noreferrer" class="font-semibold text-brand-orange underline">Secretaria Municipal da Fazenda de São Paulo</a>. Sem a quitação do ITBI, o cartório fica impedido por lei de lavrar a escritura ou registrar o contrato.</li>
              <li><strong>2º — Escritura Pública de Compra e Venda:</strong> ato formal lavrado pelo Tabelião em um <strong>Tabelionato de Notas</strong> que declara a vontade das partes e as condições de preço nas compras realizadas à vista (sem financiamento bancário). Os <strong>emolumentos</strong> são tabelados por lei estadual conforme faixas progressivas de valor.</li>
              <li><strong>3º — Registro do Imóvel na Matrícula:</strong> ato praticado exclusivamente pelo Oficial do <strong>Cartório de Registro de Imóveis</strong> competente pela região do bem, conforme a <a href="https://www.planalto.gov.br/ccivil_03/leis/l6015compilada.htm" target="_blank" rel="noopener noreferrer" class="font-semibold text-brand-orange underline">Lei dos Registros Públicos (Lei nº 6.015/1973)</a>. É apenas o registro na matrícula — e não a escritura isolada — que transfere efetivamente a propriedade no Brasil ("quem não registra não é dono").</li>
            </ul>
            <p class="leading-relaxed text-slate-600">
              Antes de recolher qualquer guia ou pagar custas cartorárias, lembre-se de conferir toda a pasta de <a href="/blog/documentos-para-comprar-apartamento-financiado" class="font-semibold text-brand-orange underline">documentos para comprar apartamento</a> e certidões negativas do vendedor.
            </p>
          </section>

          <section id="simulacao-640-mil" class="mt-12 space-y-4">
            <h2 class="text-2xl font-bold tracking-tight text-blue-950 sm:text-3xl">
              2. Tabela de Simulação Real: R$ 390 mil, R$ 640 mil e R$ 2 Milhões
            </h2>
            <p class="leading-relaxed text-slate-600">
              Para dar visibilidade concreta ao impacto no orçamento, simulamos os custos aproximados de documentação tomando por base três perfis reais das páginas pilares do portal: um compacto de entrada em Santo Amaro (<strong>R$ 390 mil</strong>), o apartamento mediano de Santo Amaro (<strong>R$ 640 mil</strong>) e uma cobertura mediana no Rio de Janeiro (<strong>R$ 2 milhões</strong>).
            </p>
            <div class="mt-4 overflow-x-auto rounded-2xl border border-slate-200 bg-white p-4 shadow-sm">
              <table class="w-full min-w-[640px] text-left text-xs sm:text-sm">
                <caption class="mb-3 text-left text-sm font-bold text-blue-950">
                  Estimativa Prática de Custos Cartorários e ITBI (Valores de Referência)
                </caption>
                <thead>
                  <tr class="border-b border-slate-200 bg-slate-100/70 text-blue-950">
                    <th class="p-3 font-semibold">Cenário de Imóvel (Base Pilar)</th>
                    <th class="p-3 font-semibold">ITBI Municipal Estimado</th>
                    <th class="p-3 font-semibold">Escritura (Só à Vista)*</th>
                    <th class="p-3 font-semibold">Registro + Taxas RGI**</th>
                    <th class="p-3 font-semibold text-brand-orange-hot">Total Aproximado</th>
                  </tr>
                </thead>
                <tbody class="divide-y divide-slate-100 text-slate-700">
                  <tr>
                    <td class="p-3 font-semibold text-blue-950">Compacto Santo Amaro (R$ 390 mil) — Financiado SFH (1º Imóvel)</td>
                    <td class="p-3">R$ 11.700 (3% SP — pode ter redução na faixa financiada)</td>
                    <td class="p-3 text-emerald-700 font-semibold">Isento (Contrato bancário)</td>
                    <td class="p-3">~R$ 2.100 (c/ 50% desc. SFH)</td>
                    <td class="p-3 font-bold text-blue-950">R$ 13.800 (aprox. 3,5%)</td>
                  </tr>
                  <tr>
                    <td class="p-3 font-semibold text-blue-950">Apartamento Mediano Santo Amaro (R$ 640 mil) — Compra à Vista</td>
                    <td class="p-3">R$ 19.200 (alíquota 3% SP)</td>
                    <td class="p-3">~R$ 5.400 (faixa estadual SP)</td>
                    <td class="p-3">~R$ 4.300 + certidões</td>
                    <td class="p-3 font-bold text-blue-950">R$ 28.900 (aprox. 4,5%)</td>
                  </tr>
                  <tr>
                    <td class="p-3 font-semibold text-blue-950">Apartamento Mediano Santo Amaro (R$ 640 mil) — Financiado</td>
                    <td class="p-3">R$ 19.200 (alíquota 3% SP)</td>
                    <td class="p-3 text-emerald-700 font-semibold">Isento (Força de escritura)</td>
                    <td class="p-3">~R$ 4.800 (compra + alienação)</td>
                    <td class="p-3 font-bold text-blue-950">R$ 24.000 (aprox. 3,75%)</td>
                  </tr>
                  <tr>
                    <td class="p-3 font-semibold text-blue-950">Cobertura Mediana Rio de Janeiro (R$ 2 milhões) — Compra à Vista</td>
                    <td class="p-3">R$ 60.000 (alíquota 3% RJ)</td>
                    <td class="p-3">~R$ 8.500 (tabela RJ)</td>
                    <td class="p-3">~R$ 7.800 (tabela RGI RJ)</td>
                    <td class="p-3 font-bold text-blue-950">R$ 76.300 (aprox. 3,8%)</td>
                  </tr>
                </tbody>
              </table>
            </div>
            <p class="text-xs text-slate-500 italic">
              *Nota metodológica: As tabelas de emolumentos de Tabelionato de Notas e Registro de Imóveis sofrem correção anual por cada Tribunal de Justiça estadual (TJSP, TJRJ, TJCE) com acréscimos de fundos estaduais e ISS municipal. Os valores de escritura e registro acima são estimativas orientativas baseadas nas faixas vigentes para visualização de orçamento. Consulte os preços medianos dos imóveis nos guias de <a href="/apartamento-santo-amaro" class="font-semibold text-brand-orange underline">Santo Amaro</a> e <a href="/coberturas-rio-de-janeiro" class="font-semibold text-brand-orange underline">Coberturas no Rio de Janeiro</a>.
            </p>
          </section>

          <section id="financiado-vs-vista" class="mt-12 space-y-4">
            <h2 class="text-2xl font-bold tracking-tight text-blue-950 sm:text-3xl">
              3. Por que o Imóvel Financiado Dispensa Escritura Pública no Tabelionato?
            </h2>
            <p class="leading-relaxed text-slate-600">
              Muita gente pergunta se precisa pagar escritura pública ao financiar pela <a href="https://www.caixa.gov.br/voce/habitacao/Paginas/default.aspx" target="_blank" rel="noopener noreferrer" class="font-semibold text-brand-orange underline">Caixa Econômica Federal</a> ou banco privado. A resposta é <strong>não</strong>.
            </p>
            <p class="leading-relaxed text-slate-600">
              Por força de lei federal (Sistema Financeiro da Habitação e Sistema de Financiamento Imobiliário), o contrato emitido pelo banco tem <strong>força de escritura pública</strong>. Esse detalhe gera uma economia direta imediata de R$ 4 mil a R$ 8 mil, dependendo do preço do imóvel, pois elimina a etapa do Tabelionato de Notas.
            </p>
            <p class="leading-relaxed text-slate-600">
              Por outro lado, no contrato financiado existem dois atos no Cartório de Registro de Imóveis: o registro da transmissão da compra e venda e o registro da <strong>constituição de alienação fiduciária</strong> (garantia em favor do banco), além da taxa de avaliação de engenharia e análise jurídica cobrada pela instituição financeira.
            </p>
          </section>

          <section id="desconto-primeiro-imovel" class="mt-12 space-y-4">
            <h2 class="text-2xl font-bold tracking-tight text-blue-950 sm:text-3xl">
              4. Como Funciona o Desconto de 50% no Registro do Primeiro Imóvel
            </h2>
            <p class="leading-relaxed text-slate-600">
              Um direito pouco divulgado e garantido pelo <strong>Art. 290 da Lei dos Registros Públicos (Lei nº 6.015/1973)</strong> assegura redução de <strong>50% nos emolumentos de registro</strong> na primeira aquisição imobiliária para fins residenciais financiada pelo Sistema Financeiro da Habitação (SFH).
            </p>
            <p class="leading-relaxed text-slate-600">
              Para ter acesso ao desconto no cartório de registro, você precisa cumprir quatro condições simultâneas:
            </p>
            <ul class="list-disc space-y-2 pl-6 text-slate-600">
              <li>Ser a primeira aquisição imobiliária residencial do comprador (inclusive sem usufruto ou fração anterior registrada em seu CPF).</li>
              <li>A compra precisa ser financiada dentro das regras do SFH (não se aplica a compras 100% à vista em dinheiro sem contrato SFH, salvo legislações municipais específicas para ITBI).</li>
              <li>O imóvel deve ter destinação residencial e respeitar o teto vigente do SFH. Um compacto de R$ 390 mil ou um apartamento de R$ 640 mil em Santo Amaro enquadram-se perfeitamente nesse benefício.</li>
              <li>O comprador deve assinar no próprio cartório ou no contrato bancário uma declaração formal de primeiro imóvel sob as penas da lei.</li>
            </ul>
            <p class="leading-relaxed text-slate-600">
              Além disso, quem se enquadra no primeiro imóvel costuma combinar essa redução com o saldo da conta vinculada. Veja todas as condições no nosso artigo sobre <a href="/blog/como-usar-fgts-para-comprar-imovel-regras" class="font-semibold text-brand-orange underline">regras para usar o FGTS na compra de imóvel</a>.
            </p>
          </section>

          <section id="como-calcular-itbi" class="mt-12 space-y-4">
            <h2 class="text-2xl font-bold tracking-tight text-blue-950 sm:text-3xl">
              5. Base de Cálculo do ITBI: Valor Declarado vs. Valor Venal
            </h2>
            <p class="leading-relaxed text-slate-600">
              A base de cálculo do ITBI varia de acordo com a legislação de cada município e o entendimento jurisprudencial vigente. Em regra, as prefeituras aplicam a alíquota municipal (geralmente entre 2% e 3%) sobre o valor efetivo da transação declarado pelas partes, podendo haver apuração caso o valor declarado esteja muito abaixo da realidade de mercado.
            </p>
            <p class="leading-relaxed text-slate-600">
              Nos contratos financiados pelo SFH, diversas cidades — incluindo São Paulo — oferecem alíquotas reduzidas (como 0,5% na parcela financiada até determinado limite legal, aplicando 3% apenas sobre o restante pago com recursos próprios ou FGTS). Verifique sempre no portal tributário do seu município antes de gerar a guia.
            </p>
            <p class="leading-relaxed text-slate-600">
              Se você estiver negociando uma residência em condomínio fechado no eixo Fortaleza–Eusébio — como as propriedades analisadas no guia de <a href="/casas-alphaville-fortaleza" class="font-semibold text-brand-orange underline">casas em Alphaville Fortaleza</a>, onde a mediana chega a <strong>R$ 3,95 milhões</strong> — confira atentamente a localização cadastral do lote ou casa: imóveis registrados em Fortaleza e imóveis registrados no município do Eusébio possuem guias de ITBI, alíquotas e Tabelionatos/RGI distintos.
            </p>
          </section>

          <section id="planejamento-financeiro" class="mt-12 space-y-4">
            <h2 class="text-2xl font-bold tracking-tight text-blue-950 sm:text-3xl">
              6. Dicas Práticas para Planejar a Reserva de Documentação
            </h2>
            <p class="leading-relaxed text-slate-600">
              Muitos compradores comprometem 100% de suas economias na entrada do apartamento e são surpreendidos no momento da assinatura pelo boleto à vista do ITBI e das custas do Registro de Imóveis. Para não travar a entrega das chaves:
            </p>
            <ol class="list-decimal space-y-2 pl-6 text-slate-600">
              <li><strong>Separe 4% a 5% fora da entrada:</strong> considere esse percentual intocável para impostos, cartório, certidões atualizadas e taxa de vistoria de engenharia.</li>
              <li><strong>Verifique se o banco aceita financiar as despesas:</strong> alguns bancos permitem incluir até 4% a 5% do valor do imóvel no financiamento para cobrir ITBI e registro, desde que respeite a cota máxima de financiamento (geralmente 80% do valor avaliado).</li>
              <li><strong>Compare o custo total entre imóveis novos e na planta:</strong> ao comprar <a href="/blog/comprar-apartamento-na-planta-ou-pronto-para-morar" class="font-semibold text-brand-orange underline">apartamento na planta ou pronto para morar</a>, lembre-se de que na planta o ITBI e o registro serão pagos apenas na entrega das chaves, mas corrigidos pelo valor final do contrato atualizado pelo INCC.</li>
            </ol>
          </section>
        """,
        "faq_heading": "7. Perguntas Frequentes sobre ITBI, Escritura e Registro",
        "faqs": [
            (
                "Qual a diferença entre escritura pública e registro de imóvel?",
                "A escritura pública é o contrato oficial lavrado no Tabelionato de Notas formalizando a compra à vista. O registro é o ato feito no Cartório de Registro de Imóveis que insere o nome do comprador na matrícula do imóvel, transferindo efetivamente a propriedade."
            ),
            (
                "Quem compra imóvel financiado precisa pagar escritura pública?",
                "Não. Nos financiamentos habitacionais por bancos, o próprio contrato bancário emitido pela instituição financeira possui força de escritura pública perante a lei, dispensando o pagamento da escritura no Tabelionato de Notas."
            ),
            (
                "Quanto custa o ITBI e o cartório para um apartamento de R$ 640 mil em São Paulo?",
                "Considerando a alíquota padrão de 3% de ITBI em São Paulo (R$ 19.200) somada aos emolumentos de escritura (se for à vista) e de registro de imóveis, a despesa total varia entre R$ 24 mil na compra financiada e cerca de R$ 28,9 mil na compra à vista."
            ),
            (
                "É possível parcelar o ITBI ou usar o FGTS para pagar o imposto?",
                "O FGTS não pode ser utilizado para pagar ITBI nem despesas de cartório diretamente. Já o parcelamento do ITBI varia por município: algumas prefeituras exigem pagamento à vista antes do registro, enquanto outras permitem parcelar, liberando a transferência após quitação ou entrada conforme regra local."
            ),
            (
                "Como conseguir o desconto de 50% no registro do primeiro imóvel?",
                "O desconto de 50% previsto no Art. 290 da Lei 6.015/1973 aplica-se exclusivamente à primeira aquisição residencial financiada pelo Sistema Financeiro da Habitação (SFH). Basta apresentar declaração formal de que nunca teve outro imóvel residencial registrado em seu nome."
            )
        ]
    },

    # =========================================================================
    # ARTIGO 3: comprar-apartamento-na-planta-ou-pronto-para-morar.html
    # =========================================================================
    {
        "slug": "comprar-apartamento-na-planta-ou-pronto-para-morar",
        "title": "Comprar Apartamento na Planta ou Pronto para Morar: Qual Vale Mais a Pena?",
        "description": "Comparativo completo: comprar apartamento na planta ou pronto para morar. Veja impacto do INCC no saldo devedor, entrada facilitada, riscos de obra e rentabilidade.",
        "breadcrumb": "Apartamento na Planta ou Pronto",
        "h1": "Apartamento na Planta ou Pronto para Morar: Comparativo Financeiro, INCC e Riscos Reais",
        "read_time": "9 min",
        "wa_text": "Olá, estou em dúvida entre comprar um apartamento na planta ou pronto e gostaria de comparar opções reais com um corretor.",
        "sidebar_title": "Em dúvida entre planta e pronto?",
        "sidebar_desc": "Compare preços medianos por m² e descubra imóveis prontos que já permitem mudança imediata e negociação direta sem incidência de INCC.",
        "sidebar_cta": "Comparar opções no WhatsApp",
        "mobile_cta": "Comparar planta vs. pronto",
        "citations": [
            "https://www.planalto.gov.br/ccivil_03/leis/l6015compilada.htm",
            "https://www.caixa.gov.br/voce/habitacao/Paginas/default.aspx",
            "https://www.crecisp.gov.br/"
        ],
        "resumo": (
            "A escolha entre comprar apartamento na planta ou pronto para morar depende diretamente do seu fôlego de entrada, urgência de mudança e tolerância à correção monetária do INCC. "
            "Na planta, a entrada costuma ser parcelada durante a obra (24 a 36 meses), mas o saldo devedor sofre correção mensal pelo INCC até a entrega das chaves. "
            "Já no imóvel pronto — como apartamentos medianos de R$ 640 mil em Santo Amaro (R$ 11,2 mil/m²) ou casas prontas em Alphaville Fortaleza (R$ 3,95 milhões) — "
            "você trava o preço fechado na compra, faz a vistoria física antes de pagar e já sabe exatamente o valor do condomínio e do IPTU."
        ),
        "jump_links": [
            ("diferencas-estruturais", "1. O que Muda na Prática: Planta vs. Pronto"),
            ("tabela-comparativa", "2. Tabela: Comparativo Financeiro e de Riscos"),
            ("efeito-incc-obra", "3. O Impacto Silencioso do INCC no Saldo Devedor"),
            ("quando-escolher-planta", "4. Quando Comprar na Planta Realmente Vale a Pena"),
            ("quando-escolher-pronto", "5. Quando o Imóvel Pronto é Mais Vantajoso"),
            ("vistoria-entrega-chaves", "6. Segurança Jurídica, Atraso de Obra e Vistoria"),
            ("perguntas-frequentes", "7. Perguntas Frequentes"),
        ],
        "body_sections": """
          <section id="diferencas-estruturais" class="mt-12 space-y-4">
            <h2 class="text-2xl font-bold tracking-tight text-blue-950 sm:text-3xl">
              1. O que Realmente Muda Entre Comprar na Planta e Comprar Pronto
            </h2>
            <p class="leading-relaxed text-slate-600">
              Ao analisar se é melhor optar por um <strong>apartamento na planta ou pronto</strong>, o erro mais comum do comprador iniciante é comparar apenas o valor nominal estampado no estande de vendas com o preço pedido por um apartamento já habitado.
            </p>
            <p class="leading-relaxed text-slate-600">
              Um imóvel na planta é uma promessa futura de entrega em 24 a 42 meses. Durante o período de construção, não há financiamento bancário imediato para todo o valor (a menos que seja crédito associativo na planta), e o saldo a ser financiado no futuro sofre reajuste mensal pelo Índice Nacional de Custo da Construção (INCC). Já no imóvel pronto, você negocia sobre um bem existente, com matrícula individualizada, vista real, iluminação natural comprovada e condomínio implantado.
            </p>
          </section>

          <section id="tabela-comparativa" class="mt-12 space-y-4">
            <h2 class="text-2xl font-bold tracking-tight text-blue-950 sm:text-3xl">
              2. Tabela Comparativa: Planta vs. Pronto para Morar (Novo ou Usado)
            </h2>
            <p class="leading-relaxed text-slate-600">
              Avalie lado a lado os principais critérios financeiros, técnicos e jurídicos que determinam qual modalidade faz seu capital render mais:
            </p>
            <div class="mt-4 overflow-x-auto rounded-2xl border border-slate-200 bg-white p-4 shadow-sm">
              <table class="w-full min-w-[620px] text-left text-xs sm:text-sm">
                <caption class="mb-3 text-left text-sm font-bold text-blue-950">
                  Comparativo Completo: Apartamento na Planta vs. Imóvel Pronto
                </caption>
                <thead>
                  <tr class="border-b border-slate-200 bg-slate-100/70 text-blue-950">
                    <th class="p-3 font-semibold">Critério</th>
                    <th class="p-3 font-semibold text-blue-900">Apartamento na Planta</th>
                    <th class="p-3 font-semibold text-emerald-800">Imóvel Pronto (Novo ou Usado)</th>
                  </tr>
                </thead>
                <tbody class="divide-y divide-slate-100 text-slate-700">
                  <tr>
                    <td class="p-3 font-semibold text-blue-950">Fluxo de Entrada</td>
                    <td class="p-3">Parcelada direto com a construtora durante 24 a 36 meses (ideal se não tem 20% à vista).</td>
                    <td class="p-3">Exige entrada integral de 20% a 30% no ato (podendo usar o saldo do FGTS).</td>
                  </tr>
                  <tr>
                    <td class="p-3 font-semibold text-blue-950">Correção Monetária</td>
                    <td class="p-3 text-rose-700 font-semibold">Correção mensal pelo INCC sobre as parcelas e sobre todo o saldo devedor.</td>
                    <td class="p-3 text-emerald-700 font-semibold">Zero INCC: preço fechado e contratado na aprovação do financiamento.</td>
                  </tr>
                  <tr>
                    <td class="p-3 font-semibold text-blue-950">Prazo de Mudança</td>
                    <td class="p-3">Longo prazo (2 a 3,5 anos de espera + tempo de reforma e armários).</td>
                    <td class="p-3">Mudança imediata após o registro da escritura/contrato (30 a 45 dias).</td>
                  </tr>
                  <tr>
                    <td class="p-3 font-semibold text-blue-950">Uso do FGTS</td>
                    <td class="p-3">Na maioria dos casos, apenas na quitação/financiamento após o Habite-se.</td>
                    <td class="p-3">Liberação imediata como entrada ou amortização na assinatura do contrato.</td>
                  </tr>
                  <tr>
                    <td class="p-3 font-semibold text-blue-950">Custos de Acabamento</td>
                    <td class="p-3">Entregue geralmente no contrapiso nas áreas secas, sem luminárias, box ou armários.</td>
                    <td class="p-3">Apartamentos usados costumam incluir piso instalado, marcenaria planejada e luminárias.</td>
                  </tr>
                  <tr>
                    <td class="p-3 font-semibold text-blue-950">Previsibilidade de Custos</td>
                    <td class="p-3">Valor real do condomínio e do IPTU só são definidos após a entrega das chaves.</td>
                    <td class="p-3">Condomínio e IPTU reais já conhecidos (ex.: R$ 630/mês mediano em Santo Amaro).</td>
                  </tr>
                </tbody>
              </table>
            </div>
          </section>

          <section id="efeito-incc-obra" class="mt-12 space-y-4">
            <h2 class="text-2xl font-bold tracking-tight text-blue-950 sm:text-3xl">
              3. O Impacto do INCC no Saldo Devedor Durante a Construção
            </h2>
            <p class="leading-relaxed text-slate-600">
              O ponto mais negligenciado na compra de um empreendimento em construção é a incidência do <strong>INCC (Índice Nacional de Custo da Construção)</strong> sobre o saldo devedor que será financiado apenas na entrega das chaves.
            </p>
            <p class="leading-relaxed text-slate-600">
              Suponha que você compre um apartamento compacto de <strong>R$ 390 mil</strong> (patamar mediano de compactos de 36 m² em <a href="/apartamento-santo-amaro" class="font-semibold text-brand-orange underline">Santo Amaro São Paulo</a>), pagando R$ 90 mil parcelados durante 30 meses de obra e deixando R$ 300 mil para financiar na entrega. Se o INCC acumular 18% ao longo desses 30 meses, aqueles R$ 300 mil de saldo devedor subirão para <strong>R$ 354 mil</strong> antes mesmo de o banco começar a cobrar a primeira parcela do financiamento!
            </p>
            <p class="leading-relaxed text-slate-600">
              Além disso, se a sua renda familiar não acompanhar essa inflação do saldo, você pode ter que complementar a entrada em dinheiro vivo na entrega das chaves. Por isso, exija a simulação do fluxo de pagamento corrigido antes de assinar a proposta na construtora.
            </p>
          </section>

          <section id="quando-escolher-planta" class="mt-12 space-y-4">
            <h2 class="text-2xl font-bold tracking-tight text-blue-950 sm:text-3xl">
              4. Quando Comprar Apartamento na Planta Realmente Compensa?
            </h2>
            <p class="leading-relaxed text-slate-600">
              Apesar da correção do INCC e do prazo de espera, comprar na planta continua sendo uma excelente estratégia financeira em três cenários objetivos:
            </p>
            <ul class="list-disc space-y-2 pl-6 text-slate-600">
              <li><strong>Ausência de reserva imediata para 20% de entrada:</strong> se você tem alta capacidade de poupança mensal, mas ainda não acumulou os R$ 80 mil a R$ 130 mil necessários para entrar em um imóvel pronto de R$ 400 mil a R$ 640 mil, o parcelamento direto na obra viabiliza a aquisição.</li>
              <li><strong>Personalização de planta e infraestrutura moderna:</strong> empreendimentos recém-lançados oferecem preparação para ar-condicionado multi-split, tomada para carro elétrico, automação e áreas de lazer completas (coworking, academia, piscina).</li>
              <li><strong>Aquisição no lançamento com bom desconto de tabela:</strong> unidades adquiridas nas primeiras semanas de lançamento em regiões em franca expansão costumam capturar ganhos de valorização até a emissão do Habite-se, especialmente quando o comprador antecipa parcelas para reduzir a exposição ao INCC.</li>
            </ul>
          </section>

          <section id="quando-escolher-pronto" class="mt-12 space-y-4">
            <h2 class="text-2xl font-bold tracking-tight text-blue-950 sm:text-3xl">
              5. Quando o Imóvel Pronto (ou Usado) é a Melhor Escolha Financeira?
            </h2>
            <p class="leading-relaxed text-slate-600">
              Se você já possui o valor da entrada (ou saldo acumulado no <a href="/blog/como-usar-fgts-para-comprar-imovel-regras" class="font-semibold text-brand-orange underline">FGTS para compra de imóvel</a>), o imóvel pronto apresenta vantagens matemáticas muito fortes:
            </p>
            <ul class="list-disc space-y-2 pl-6 text-slate-600">
              <li><strong>Eliminação de aluguel em dobro:</strong> quem paga aluguel enquanto espera um apartamento na planta arca simultaneamente com o aluguel atual e as parcelas da obra com INCC. No imóvel pronto, você troca o aluguel pela parcela de amortização do seu patrimônio imediatamente.</li>
              <li><strong>Metragem maior pelo mesmo valor por m²:</strong> em mercados maduros, unidades prontas oferecem plantas mais espaçosas. Em <a href="/coberturas-rio-de-janeiro" class="font-semibold text-brand-orange underline">coberturas no Rio de Janeiro</a>, por exemplo, a mediana fica em R$ 2 milhões (cerca de R$ 9,2 mil/m²), permitindo negociar descontos diretos à vista ou com entrada robusta sem surpresas de construção.</li>
              <li><strong>Comparação direta em condomínios horizontais:</strong> no mercado de casas de alto padrão, como o levantamento de <a href="/casas-alphaville-fortaleza" class="font-semibold text-brand-orange underline">casas em Alphaville Fortaleza</a>, lotes de 525 m² a 1.050 m² custam entre R$ 1,45 milhão e R$ 3,55 milhões antes mesmo de contratar projeto e obra. Comparar esse investimento com casas prontas (mediana de R$ 3,95 milhões) muitas vezes revela que a casa pronta entrega mudança imediata com menor risco de estouro de orçamento.</li>
            </ul>
          </section>

          <section id="vistoria-entrega-chaves" class="mt-12 space-y-4">
            <h2 class="text-2xl font-bold tracking-tight text-blue-950 sm:text-3xl">
              6. Segurança Jurídica, Atraso de Obra e Vistoria de Entrega de Chaves
            </h2>
            <p class="leading-relaxed text-slate-600">
              Para quem opta por apartamento na planta, a segurança jurídica passa por checar o <strong>Registro de Incorporação (RI)</strong> averbado na matrícula do terreno no Cartório de Registro de Imóveis, conforme exige a <a href="https://www.planalto.gov.br/ccivil_03/leis/l6015compilada.htm" target="_blank" rel="noopener noreferrer" class="font-semibold text-brand-orange underline">Lei nº 6.015/1973</a>. Nunca assine contrato de unidade na planta sem verificar o RI e o regime de Patrimônio de Afetação, que protege a obra contra eventual falência da construtora.
            </p>
            <p class="leading-relaxed text-slate-600">
              Observe também a cláusula de tolerância de atraso (até 180 dias corridos previstos em contrato) e acompanhe a vistoria de recebimento de chaves comparando o <strong>memorial descritivo</strong> item a item. Seja na entrega de chaves de um imóvel novo ou na inspeção de um usado, utilize sempre uma base técnica rigorosa como o nosso <a href="/blog/o-que-avaliar-antes-de-comprar-apartamento-usado" class="font-semibold text-brand-orange underline">checklist para avaliar apartamento usado</a> e o nosso <a href="/blog/vistoria-de-imovel-alugado-checklist-completo" class="font-semibold text-brand-orange underline">roteiro de vistoria elétrica e hidráulica por cômodo</a>.
            </p>
            <p class="leading-relaxed text-slate-600">
              Por fim, lembre-se de provisionar o pagamento do imposto municipal e do registro assim que sair o Habite-se — veja como calcular esses valores em <a href="/blog/quanto-custa-itbi-escritura-e-registro-de-imovel" class="font-semibold text-brand-orange underline">quanto custa ITBI, escritura e registro de imóvel</a> e valide sua lista em <a href="/blog/documentos-para-comprar-apartamento-financiado" class="font-semibold text-brand-orange underline">documentos para comprar apartamento</a>.
            </p>
          </section>
        """,
        "faq_heading": "7. Perguntas Frequentes: Planta vs. Pronto para Morar",
        "faqs": [
            (
                "Qual opção sai mais barata no final: apartamento na planta ou pronto?",
                "Depende do comportamento do INCC e da sua reserva de entrada. Se você já possui os 20% de entrada e o FGTS disponível, o imóvel pronto frequentemente sai mais em conta por não sofrer correção do INCC sobre o saldo devedor nem gerar gastos com aluguel em dobro durante a obra."
            ),
            (
                "É possível usar o FGTS para comprar apartamento na planta?",
                "Na maioria das compras tradicionais direto com a construtora, o FGTS só pode ser usado na fase de financiamento bancário após a conclusão da obra e emissão do Habite-se. Apenas projetos enquadrados em crédito associativo na planta permitem o uso do FGTS desde a assinatura inicial."
            ),
            (
                "O que acontece se a construtora atrasar a entrega das chaves?",
                "A legislação brasileira permite um prazo de tolerância contratual de até 180 dias corridos além da data prevista. Ultrapassado esse prazo sem justificativa legal, o comprador pode exigir a rescisão do contrato com devolução integral e corrigida de tudo que pagou ou cobrar indenização mensal pelo atraso."
            ),
            (
                "Apartamento na planta valoriza mais do que pronto?",
                "A valorização maior costuma ocorrer entre a tabela de pré-lançamento e a conclusão da obra em bairros com escassez de terrenos. No entanto, é preciso descontar o INCC acumulado e os custos de acabamento (piso, armários, box) que um apartamento usado já possui."
            ),
            (
                "Quais custos extras surgem após a entrega de um imóvel na planta?",
                "Além da atualização do saldo financiado, o comprador precisará pagar ITBI e registro de cartório, taxa de ligação de concessionárias, contratação de seguro habitacional e o investimento em revestimentos, iluminação, box e marcenaria para deixar o imóvel habitável."
            )
        ]
    },

    # =========================================================================
    # ARTIGO 4: como-usar-fgts-para-comprar-imovel-regras.html
    # =========================================================================
    {
        "slug": "como-usar-fgts-para-comprar-imovel-regras",
        "title": "Regras para Usar FGTS na Compra de Imóvel: Quem Pode e Limites [Guia]",
        "description": "Conheça todas as regras oficiais para usar FGTS na compra de imóvel: 3 anos de trabalho, limites do SFH, segundo imóvel, documentos e passo a passo na Caixa.",
        "breadcrumb": "Regras para Usar FGTS no Imóvel",
        "h1": "Regras para Usar FGTS na Compra de Imóvel: Requisitos Oficiais, Limites do SFH e Passo a Passo",
        "read_time": "9 min",
        "wa_text": "Olá, quero saber se posso usar meu FGTS na compra de um apartamento e simular o financiamento com um corretor.",
        "sidebar_title": "Quer usar seu FGTS como entrada?",
        "sidebar_desc": "Verificamos seu enquadramento nas normas do SFH, checamos a matrícula do vendedor e aceleramos sua aprovação habitacional com segurança.",
        "sidebar_cta": "Simular compra com FGTS",
        "mobile_cta": "Simular compra com FGTS",
        "citations": [
            "https://www.caixa.gov.br/voce/habitacao/Paginas/default.aspx",
            "https://www.planalto.gov.br/ccivil_03/leis/l8036consol.htm",
            "https://www.planalto.gov.br/ccivil_03/leis/l6015compilada.htm"
        ],
        "resumo": (
            "As regras para usar o FGTS na compra de imóvel são definidas pela Lei nº 8.036/1990 e pelo Manual da Moradia da Caixa Econômica Federal. "
            "Para liberar o saldo como entrada, compra à vista ou amortização de saldo devedor, o trabalhador precisa somar no mínimo 3 anos (36 meses) sob o regime do FGTS, "
            "não possuir financiamento ativo no SFH em todo o país e não ser proprietário de outro imóvel residencial no município de trabalho ou residência. "
            "Além disso, a operação deve respeitar o teto vigente do Sistema Financeiro da Habitação (SFH)."
        ),
        "jump_links": [
            ("requisitos-trabalhador", "1. Os 4 Requisitos Obrigatórios do Comprador"),
            ("regras-do-imovel", "2. Exigências do Imóvel e Teto do SFH"),
            ("formas-de-uso", "3. Tabela: 4 Formas de Usar o FGTS na Habitação"),
            ("segundo-imovel-excecoes", "4. Posso Usar FGTS para Comprar Segundo Imóvel?"),
            ("impedimentos-comuns", "5. Situações que Bloqueiam a Liberação do Saldo"),
            ("passo-a-passo-caixa", "6. Passo a Passo Documental e Prazos na Caixa"),
            ("perguntas-frequentes", "7. Perguntas Frequentes"),
        ],
        "body_sections": """
          <section id="requisitos-trabalhador" class="mt-12 space-y-4">
            <h2 class="text-2xl font-bold tracking-tight text-blue-950 sm:text-3xl">
              1. Os 4 Requisitos Obrigatórios para o Trabalhador Usar o FGTS
            </h2>
            <p class="leading-relaxed text-slate-600">
              A utilização do Fundo de Garantia do Tempo de Serviço para aquisição da casa própria é disciplinada pela <a href="https://www.planalto.gov.br/ccivil_03/leis/l8036consol.htm" target="_blank" rel="noopener noreferrer" class="font-semibold text-brand-orange underline">Lei do FGTS (Lei 8.036, de 11 de maio de 1990)</a> e regulamentada pelas normas operacionais de habitação da <a href="https://www.caixa.gov.br/voce/habitacao/Paginas/default.aspx" target="_blank" rel="noopener noreferrer" class="font-semibold text-brand-orange underline">Caixa Econômica Federal</a> em todo o <strong>Brasil</strong>.
            </p>
            <p class="leading-relaxed text-slate-600">
              Para ter o saque autorizado no ato da compra — seja com financiamento bancário ou pagamento à vista — o comprador deve cumprir simultaneamente quatro critérios pessoais:
            </p>
            <ul class="list-disc space-y-2 pl-6 text-slate-600">
              <li><strong>Mínimo de três anos (36 meses) de trabalho com carteira assinada sob regime do FGTS:</strong> a exigência de três anos não precisa ser contínua nem no mesmo empregador. Contam períodos somados ao longo de toda a carreira profissional, inclusive de contas inativas que ainda possuam saldo ou já tenham sido sacadas anteriormente em rescisão.</li>
              <li><strong>Ausência de financiamento ativo no SFH:</strong> o comprador não pode ter nenhum contrato de financiamento imobiliário ativo enquadrado no Sistema Financeiro da Habitação em qualquer parte do território nacional.</li>
              <li><strong>Não ser proprietário de imóvel residencial impeditivo:</strong> não é permitido possuir (como dono, promitente comprador, usufrutuário ou cessionário) outro imóvel residencial urbano concluído ou em construção no município onde exerce a ocupação principal, no município onde reside atualmente ou nos municípios limítrofes da mesma região metropolitana.</li>
              <li><strong>Respeito ao interstício mínimo:</strong> caso você já tenha utilizado o FGTS anteriormente para comprar ou construir determinado imóvel, existe o prazo mínimo de 3 anos para usar o saldo novamente em outra aquisição ou sobre o mesmo bem (para fins de construção/compra; na amortização extraordinária, o intervalo mínimo entre usos no mesmo contrato é de 2 anos).</li>
            </ul>
          </section>

          <section id="regras-do-imovel" class="mt-12 space-y-4">
            <h2 class="text-2xl font-bold tracking-tight text-blue-950 sm:text-3xl">
              2. Regras Exigidas do Imóvel e Enquadramento no Teto do SFH
            </h2>
            <p class="leading-relaxed text-slate-600">
              Não basta que o trabalhador preencha os requisitos: o apartamento ou casa escolhido também precisa se enquadrar nas normas do <strong>Sistema Financeiro da Habitação (SFH)</strong> e estar com a documentação 100% regular no cartório:
            </p>
            <ul class="list-disc space-y-2 pl-6 text-slate-600">
              <li><strong>Destinação estritamente residencial em área urbana:</strong> o FGTS pode ser usado para moradia situada em área urbana regularizada, mas não pode ser sacado para comprar imóveis puramente comerciais, terrenos vazios sem construção vinculada, imóveis rurais ou imóveis de lazer/temporada onde o titular não residirá ou trabalhará.</li>
              <li><strong>Avaliação dentro do limite vigente do SFH:</strong> tanto o preço de compra e venda quanto o valor apurado pela vistoria de engenharia do banco devem respeitar o teto máximo fixado pelo Conselho Curador do FGTS e pelo Conselho Monetário Nacional. Imóveis como compactos de <strong>R$ 390 mil</strong> ou apartamentos medianos de <strong>R$ 640 mil</strong> na região de <a href="/apartamento-santo-amaro" class="font-semibold text-brand-orange underline">apartamentos em Santo Amaro</a> enquadram-se plenamente nas operações do SFH.</li>
              <li><strong>Imóveis de altíssimo padrão fora do teto:</strong> propriedades luxuosas com mediana de <strong>R$ 3,95 milhões</strong> (caso de <a href="/casas-alphaville-fortaleza" class="font-semibold text-brand-orange underline">casas em Alphaville Fortaleza</a>) ou unidades exclusivas de <strong>R$ 2 milhões a R$ 4,5 milhões</strong> (como <a href="/coberturas-rio-de-janeiro" class="font-semibold text-brand-orange underline">coberturas no Rio de Janeiro</a>) ficam submetidas aos limites e resoluções vigentes do Conselho Curador do FGTS para eventual uso no SFH; ultrapassando o teto estabelecido na data da contratação, o financiamento ocorre exclusivamente via SFI sem uso do fundo.</li>
              <li><strong>Ausência de uso anterior recente na mesma matrícula:</strong> o imóvel objeto da compra não pode ter sido adquirido pelo atual vendedor com recursos do FGTS há menos de 3 anos.</li>
              <li><strong>Matrícula sem ônus impeditivos e Habite-se averbado:</strong> como exige a <a href="https://www.planalto.gov.br/ccivil_03/leis/l6015compilada.htm" target="_blank" rel="noopener noreferrer" class="font-semibold text-brand-orange underline">Lei dos Registros Públicos (Lei nº 6.015/1973)</a>, a matrícula deve estar livre de penhoras, bloqueios judiciais e com a construção averbada.</li>
            </ul>
          </section>

          <section id="formas-de-uso" class="mt-12 space-y-4">
            <h2 class="text-2xl font-bold tracking-tight text-blue-950 sm:text-3xl">
              3. Tabela: As 4 Formas Legais de Utilizar o Saldo do FGTS
            </h2>
            <p class="leading-relaxed text-slate-600">
              O saldo do Fundo de Garantia pode ser empregado tanto antes quanto depois da assinatura do contrato habitacional:
            </p>
            <div class="mt-4 overflow-x-auto rounded-2xl border border-slate-200 bg-white p-4 shadow-sm">
              <table class="w-full min-w-[600px] text-left text-xs sm:text-sm">
                <caption class="mb-3 text-left text-sm font-bold text-blue-950">
                  Modalidades Permitidas de Utilização do FGTS na Habitação (Caixa Econômica)
                </caption>
                <thead>
                  <tr class="border-b border-slate-200 bg-slate-100/70 text-blue-950">
                    <th class="p-3 font-semibold">Modalidade de Uso</th>
                    <th class="p-3 font-semibold">Como Funciona na Prática</th>
                    <th class="p-3 font-semibold">Intervalo Mínimo / Regra</th>
                  </tr>
                </thead>
                <tbody class="divide-y divide-slate-100 text-slate-700">
                  <tr>
                    <td class="p-3 font-semibold text-blue-950">1. Composição da Entrada</td>
                    <td class="p-3">Abate diretamente o valor de entrada exigido no financiamento (reduz o valor financiado e os juros).</td>
                    <td class="p-3">Regra de 3 anos de FGTS e primeiro imóvel na cidade de residência/trabalho.</td>
                  </tr>
                  <tr>
                    <td class="p-3 font-semibold text-blue-950">2. Compra 100% à Vista</td>
                    <td class="p-3">O saldo do FGTS paga o imóvel integralmente ou soma-se aos recursos próprios sem precisar financiar saldo.</td>
                    <td class="p-3">Mesmo à vista, exige intermediação de um agente financeiro habilitado (como a Caixa) para vistoria e registro.</td>
                  </tr>
                  <tr>
                    <td class="p-3 font-semibold text-blue-950">3. Amortização do Saldo Devedor</td>
                    <td class="p-3">Reduz o saldo devedor total de um financiamento ativo no SFH (diminuindo o prazo final ou o valor das parcelas).</td>
                    <td class="p-3">Permitido a cada 2 anos (interstício de 24 meses entre utilizações no mesmo contrato).</td>
                  </tr>
                  <tr>
                    <td class="p-3 font-semibold text-blue-950">4. Abatimento de Até 80% das Prestações</td>
                    <td class="p-3">Paga até 80% do valor mensal de 12 prestações consecutivas do financiamento ativo (inclusive até 3 em atraso).</td>
                    <td class="p-3">Ideal para momentos de aperto no orçamento; pode ser renovado ao fim dos 12 meses.</td>
                  </tr>
                </tbody>
              </table>
            </div>
          </section>

          <section id="segundo-imovel-excecoes" class="mt-12 space-y-4">
            <h2 class="text-2xl font-bold tracking-tight text-blue-950 sm:text-3xl">
              4. Posso Usar o FGTS para Comprar um Segundo Imóvel?
            </h2>
            <p class="leading-relaxed text-slate-600">
              A regra geral proíbe usar o FGTS caso você já seja dono de outro imóvel residencial. Contudo, as normas da Caixa preveem <strong>exceções legais importantes</strong> em que o trabalhador com imóvel em seu CPF consegue liberar o fundo para uma nova aquisição:
            </p>
            <ul class="list-disc space-y-2 pl-6 text-slate-600">
              <li><strong>Imóvel em outro município fora da região metropolitana:</strong> se você tem um apartamento ou casa em uma cidade distinta onde não trabalha nem reside (e que não faça divisa nem integre a mesma região metropolitana ou área de atuação), é possível usar o FGTS para comprar sua moradia na cidade atual.</li>
              <li><strong>Fração ideal igual ou inferior a 40%:</strong> se você herdou ou possui parte de um imóvel residencial com fração ideal não superior a 40% e não reside nele.</li>
              <li><strong>Imóvel adquirido em divórcio sem posse exclusiva:</strong> quando na separação judicial o imóvel anterior ficou exclusivamente para o ex-cônjuge morar com os filhos, sem renda de aluguel.</li>
              <li><strong>Venda prévia do imóvel impeditivo:</strong> caso você venda seu imóvel atual e averbe o registro da venda na matrícula antes da contratação da nova compra.</li>
            </ul>
          </section>

          <section id="impedimentos-comuns" class="mt-12 space-y-4">
            <h2 class="text-2xl font-bold tracking-tight text-blue-950 sm:text-3xl">
              5. Situações Comuns que Bloqueiam o Saque do FGTS na Hora H
            </h2>
            <p class="leading-relaxed text-slate-600">
              Para não perder o prazo de assinatura ou comprometer o sinal dado ao vendedor, evite estas quatro armadilhas que bloqueiam o FGTS na análise bancária:
            </p>
            <ol class="list-decimal space-y-2 pl-6 text-slate-600">
              <li><strong>Esquecer de informar o município de trabalho no IRPF:</strong> se você mora em um município e trabalha em outro, precisa atender à regra de não possuir imóvel em nenhuma das duas cidades nem nas cidades limítrofes.</li>
              <li><strong>Tentar pagar ITBI e cartório com o FGTS:</strong> o fundo só pode ser transferido diretamente para a conta do vendedor na aquisição do imóvel, jamais para custear impostos ou taxas cartorárias. Planeje essa despesa à parte consultando nosso guia sobre <a href="/blog/quanto-custa-itbi-escritura-e-registro-de-imovel" class="font-semibold text-brand-orange underline">quanto custa escritura, ITBI e registro de imóvel</a>.</li>
              <li><strong>Ter aderido ao Saque-Aniversário com bloqueio parcial:</strong> quem optou pelo saque-aniversário e antecipou parcelas via empréstimo bancário fica com o saldo alienado como garantia até a quitação do empréstimo, não podendo sacar essa quantia bloqueada para o imóvel.</li>
              <li><strong>Falta de comprovação do vínculo de residência ou trabalho atual:</strong> certifique-se de que seu comprovante de endereço e seu extrato do FGTS estejam atualizados antes de protocolar os <a href="/blog/documentos-para-comprar-apartamento-financiado" class="font-semibold text-brand-orange underline">documentos para comprar apartamento</a>.</li>
            </ol>
          </section>

          <section id="passo-a-passo-caixa" class="mt-12 space-y-4">
            <h2 class="text-2xl font-bold tracking-tight text-blue-950 sm:text-3xl">
              6. Passo a Passo Documental para Liberar o FGTS na Compra
            </h2>
            <p class="leading-relaxed text-slate-600">
              O dinheiro do FGTS nunca cai na conta do comprador: ele é transferido diretamente pelo banco para a conta do vendedor após o registro do contrato no Cartório de Registro de Imóveis. O fluxo leva em média de 30 a 45 dias:
            </p>
            <ul class="list-disc space-y-2 pl-6 text-slate-600">
              <li><strong>Etapa 1 — Consulta de Saldo e Desbloqueio:</strong> baixe o aplicativo oficial do FGTS, consulte o extrato atualizado e confira se não há bloqueio de empréstimo por saque-aniversário.</li>
              <li><strong>Etapa 2 — Apresentação ao Agente Financeiro:</strong> entregue o extrato do FGTS, documento de identidade, comprovante de estado civil, comprovante de residência e última declaração do IRPF ao gerente do banco ou correspondente Caixa Aqui.</li>
              <li><strong>Etapa 3 — Vistoria de Engenharia e Aprovação Jurídica:</strong> o banco avalia o valor do imóvel e verifica na matrícula se não houve uso recente de FGTS nos últimos 3 anos.</li>
              <li><strong>Etapa 4 — Assinatura, Registro e Crédito ao Vendedor:</strong> após registrar o contrato no Cartório de Registro de Imóveis e entregar a matrícula averbada ao banco, a instituição libera o saldo do FGTS ao vendedor em até 5 dias úteis.</li>
            </ul>
            <p class="leading-relaxed text-slate-600">
              Se você estiver comparando imóveis novos em construção ou unidades já habitadas para aproveitar o fundo imediatamente, leia também nosso comparativo sobre <a href="/blog/comprar-apartamento-na-planta-ou-pronto-para-morar" class="font-semibold text-brand-orange underline">comprar apartamento na planta ou pronto para morar</a>.
            </p>
          </section>
        """,
        "faq_heading": "7. Perguntas Frequentes sobre Uso do FGTS na Compra de Imóvel",
        "faqs": [
            (
                "Qual é o tempo mínimo de trabalho para usar o FGTS na compra de imóvel?",
                "É obrigatório ter no mínimo 3 anos (36 meses) de trabalho sob o regime do FGTS, somando-se todos os períodos trabalhados em empresas diferentes, consecutivos ou não."
            ),
            (
                "Posso usar o FGTS para comprar um imóvel à vista sem financiar nada?",
                "Sim. Mesmo na compra à vista, você pode usar 100% do saldo disponível do FGTS para pagar parte ou todo o valor do imóvel. Porém, a operação deve ser intermediada por um banco habilitado (como a Caixa Econômica Federal) para vistoriar o imóvel e autorizar o saque."
            ),
            (
                "Posso juntar o meu FGTS com o do meu cônjuge ou namorado na compra?",
                "Sim. Até dois ou mais compradores que figurem como adquirentes na escritura ou contrato de financiamento podem somar seus respectivos saldos do FGTS, desde que cada um cumpra individualmente as regras de tempo mínimo e ausência de outro imóvel impeditivo."
            ),
            (
                "Quem optou pelo Saque-Aniversário perde o direito de usar o FGTS no imóvel?",
                "Não. A modalidade Saque-Aniversário não impede o uso do saldo restante do FGTS para moradia própria. Contudo, caso você tenha contratado antecipação de saque-aniversário em algum banco, a parcela do saldo dada em garantia permanecerá bloqueada até a quitação da operação."
            ),
            (
                "Quanto tempo demora para o vendedor receber o dinheiro do FGTS?",
                "Após a assinatura do contrato no banco, o pagamento do ITBI e a entrega do contrato devidamente registrado no Cartório de Registro de Imóveis de volta ao banco, a liberação do recurso na conta do vendedor ocorre em média entre 3 e 5 dias úteis."
            )
        ]
    },

    # =========================================================================
    # ARTIGO 5: o-que-avaliar-antes-de-comprar-apartamento-usado.html
    # =========================================================================
    {
        "slug": "o-que-avaliar-antes-de-comprar-apartamento-usado",
        "title": "O que Avaliar Antes de Comprar Apartamento Usado [Checklist Técnico]",
        "description": "Guia prático do que olhar antes de comprar apartamento usado: elétrica, hidráulica, infiltrações, sol, barulho, saúde financeira do condomínio e matrícula.",
        "breadcrumb": "Avaliar Apartamento Usado",
        "h1": "O que Olhar Antes de Comprar Apartamento Usado: Checklist Técnico, Condomínio e Documentação",
        "read_time": "9 min",
        "wa_text": "Olá, quero agendar visita acompanhada com corretor CRECI e conferir pontos técnicos de um apartamento usado que estou avaliando.",
        "sidebar_title": "Vai visitar um apartamento usado?",
        "sidebar_desc": "Conte com um corretor credenciado para avaliar o histórico do edifício, valor real por m² na região e levantar possíveis passivos ocultos de condomínio.",
        "sidebar_cta": "Agendar avaliação no WhatsApp",
        "mobile_cta": "Avaliar apartamento usado",
        "citations": [
            "https://www.planalto.gov.br/ccivil_03/leis/l6015compilada.htm",
            "https://www.crecisp.gov.br/",
            "https://www.prefeitura.sp.gov.br/cidade/secretarias/fazenda/servicos/itbi/"
        ],
        "resumo": (
            "Saber exatamente o que olhar antes de comprar apartamento usado evita reformas surpresas que podem consumir até 15% do valor do imóvel após a mudança. "
            "Sua inspeção presencial deve cobrir cinco pilares técnicos: (1) rede elétrica e quadro de disjuntores; (2) sistema hidráulico e sinais de infiltração; "
            "(3) orientação solar, ventilação e ruído acústico; (4) saúde financeira do condomínio (atas de assembleia, fundo de reserva e inadimplência); e "
            "(5) conferência jurídica da matrícula e do IPTU antes de assinar o compromisso."
        ),
        "jump_links": [
            ("vistoria-estrutura-infiltracao", "1. Estrutura, Alvenaria e Sinais de Infiltração"),
            ("rede-eletrica-hidraulica", "2. Rede Elétrica Antiga e Sistema Hidráulico"),
            ("sol-ventilacao-acustica", "3. Orientação Solar, Ventilação e Acústica"),
            ("tabela-checklist-tecnico", "4. Tabela Checklist: Inspeção Pronta em 10 Minutos"),
            ("saude-do-condominio", "5. Saúde Financeira do Condomínio e Taxas Extras"),
            ("documentacao-e-preco", "6. Matrícula, Preço por m² e Custo de Reforma"),
            ("perguntas-frequentes", "7. Perguntas Frequentes"),
        ],
        "body_sections": """
          <section id="vistoria-estrutura-infiltracao" class="mt-12 space-y-4">
            <h2 class="text-2xl font-bold tracking-tight text-blue-950 sm:text-3xl">
              1. Estrutura, Alvenaria e Sinais Disfarçados de Infiltração
            </h2>
            <p class="leading-relaxed text-slate-600">
              Apartamentos usados oferecem vantagens reais de metragem mais generosa e localização consolidada, sendo um <strong>investimento</strong> sólido quando bem avaliados. Além disso, avaliar o <strong>estado</strong> de conservação e a <strong>segurança</strong> das instalações é <strong>importante</strong> durante a visita, pois pinturas recém-feitas antes da venda podem esconder manchas de umidade e infiltrações crônicas vindas da fachada ou do apartamento vizinho superior.
            </p>
            <ul class="list-disc space-y-2 pl-6 text-slate-600">
              <li><strong>Olhe para o teto dos banheiros, área de serviço e perto das janelas:</strong> bolhas na tinta, descascamento de gesso, cheiro de mofo e rodapés estufados indicam infiltração ativa em prumadas ou esquadrias mal vedadas.</li>
              <li><strong>Diferencie fissuras de pintura de trincas estruturais:</strong> rachaduras superficiais finas no reboco são simples de corrigir, mas trincas diagonais a 45 graus perto de janelas e portas podem indicar recalque de estrutura ou necessidade de laudo de engenharia.</li>
              <li><strong>Verifique pisos de madeira, tacos e porcelanato:</strong> pise em diferentes pontos da sala e quartos para testar se há placas ocas soltas ou tábuas empenadas por umidade.</li>
            </ul>
          </section>

          <section id="rede-eletrica-hidraulica" class="mt-12 space-y-4">
            <h2 class="text-2xl font-bold tracking-tight text-blue-950 sm:text-3xl">
              2. Rede Elétrica Antiga e Sistema Hidráulico (Os Maiores Custos de Reforma)
            </h2>
            <p class="leading-relaxed text-slate-600">
              Em edifícios com mais de 20 anos, a modernização das instalações internas é o item que mais pesa no orçamento de reforma pós-compra. Antes de fechar proposta, avalie com atenção estes dois sistemas:
            </p>
            <ul class="list-disc space-y-2 pl-6 text-slate-600">
              <li><strong>Quadro de distribuição elétrica:</strong> abra a tampa do quadro de luz. Se houver disjuntores antigos pretos (padrão NEMA) ou fios finos sem aterramento, você precisará trocar toda a fiação e o quadro para padrão DIN com disjuntores DR antes de instalar forno elétrico, lava-louças ou ar-condicionado.</li>
              <li><strong>Voltagem e capacidade de carga do prédio:</strong> confirme se o edifício suporta instalação de ar-condicionado split nos quartos e se existem tomadas 220V dedicadas.</li>
              <li><strong>Teste hidráulico em tempo real:</strong> abra simultaneamente as torneiras da cozinha e do banheiro e acione a descarga para verificar a pressão da água e o escoamento nos ralos.</li>
              <li><strong>Tipo de tubulação do prédio:</strong> edifícios construídos até a década de 1980 frequentemente utilizavam canos de ferro galvanizado, que acumulam ferrugem e vazam com facilidade. Caso o prédio ainda não tenha trocado as colunas hidráulicas para cobre ou PEX, o custo da troca no apartamento e o risco de rateios futuros no condomínio são elevados.</li>
            </ul>
          </section>

          <section id="sol-ventilacao-acustica" class="mt-12 space-y-4">
            <h2 class="text-2xl font-bold tracking-tight text-blue-950 sm:text-3xl">
              3. Orientação Solar, Ventilação Cruzada e Isolamento Acústico
            </h2>
            <p class="leading-relaxed text-slate-600">
              Problemas elétricos e de pintura podem ser reformados, mas a posição do apartamento em relação ao sol e ao barulho da rua não mudam nunca. Por isso, observe o comportamento ambiental da unidade:
            </p>
            <ul class="list-disc space-y-2 pl-6 text-slate-600">
              <li><strong>Face solar dos dormitórios:</strong> apartamentos com face Norte ou Leste recebem o sol da manhã, garantindo ambientes secos, sem mofo e com temperatura amena à noite. Unidades voltadas exclusivamente para o Oeste sofrem com o calor intenso do sol da tarde, exigindo climatização frequente; já apartamentos face Sul sem insolação direta tendem a ser mais frios e úmidos no inverno.</li>
              <li><strong>Ventilação e distância para prédios vizinhos:</strong> abra todas as janelas para conferir se há circulação de ar e certifique-se de que não existe terreno vazio ou casa baixa exatamente na frente da sua janela com risco de futura construção de torre colada.</li>
              <li><strong>Acústica de rua e vizinhos:</strong> faça uma segunda visita em horários distintos — preferencialmente no fim da tarde ou à noite — com as janelas fechadas e depois abertas para medir o ruído real de avenidas, escolas, bares ou casas de máquinas de elevador.</li>
            </ul>
          </section>

          <section id="tabela-checklist-tecnico" class="mt-12 space-y-4">
            <h2 class="text-2xl font-bold tracking-tight text-blue-950 sm:text-3xl">
              4. Checklist Rápido de Visita: O que Testar Antes de Fazer Proposta
            </h2>
            <p class="leading-relaxed text-slate-600">
              Leve este resumo estruturado no celular ao visitar um apartamento usado para não esquecer nenhum detalhe técnico crucial:
            </p>
            <div class="mt-4 overflow-x-auto rounded-2xl border border-slate-200 bg-white p-4 shadow-sm">
              <table class="w-full min-w-[600px] text-left text-xs sm:text-sm">
                <caption class="mb-3 text-left text-sm font-bold text-blue-950">
                  Guia Técnico de Inspeção Presencial para Imóveis Usados
                </caption>
                <thead>
                  <tr class="border-b border-slate-200 bg-slate-100/70 text-blue-950">
                    <th class="p-3 font-semibold">Sistema / Área</th>
                    <th class="p-3 font-semibold">O que Testar na Visita</th>
                    <th class="p-3 font-semibold">Sinal de Alerta (Custo Alto)</th>
                  </tr>
                </thead>
                <tbody class="divide-y divide-slate-100 text-slate-700">
                  <tr>
                    <td class="p-3 font-semibold text-blue-950">Rede Elétrica</td>
                    <td class="p-3">Abrir quadro de disjuntores e testar tomadas com carregador.</td>
                    <td class="p-3">Disjuntores antigos pretos, fios rígidos antigos e ausência de fio terra.</td>
                  </tr>
                  <tr>
                    <td class="p-3 font-semibold text-blue-950">Hidráulica e Metais</td>
                    <td class="p-3">Abrir chuveiro, torneiras e olhar embaixo das pias dos banheiros.</td>
                    <td class="p-3">Água amarelada ao abrir, baixa pressão ou umidade nos sifões.</td>
                  </tr>
                  <tr>
                    <td class="p-3 font-semibold text-blue-950">Paredes e Teto</td>
                    <td class="p-3">Inspecionar cantos de janela, teto do banheiro e rodapés.</td>
                    <td class="p-3">Pintura nova apenas em um trecho isolado, cheiro forte de mofo ou estufamento.</td>
                  </tr>
                  <tr>
                    <td class="p-3 font-semibold text-blue-950">Esquadrias e Portas</td>
                    <td class="p-3">Abrir, fechar e travar todas as janelas e portas externas/internas.</td>
                    <td class="p-3">Batentes raspando no piso (desnível), vidro trincado ou trilhos oxidados.</td>
                  </tr>
                  <tr>
                    <td class="p-3 font-semibold text-blue-950">Vaga de Garagem</td>
                    <td class="p-3">Conferir localização exata, pilares ao redor e facilidade de manobra.</td>
                    <td class="p-3">Vaga presa/dupla com vizinho ou espaço estreito incompatível com seu carro.</td>
                  </tr>
                </tbody>
              </table>
            </div>
            <p class="leading-relaxed text-slate-600">
              Para aprofundar ainda mais a inspeção cômodo por cômodo na entrega das chaves ou na pré-compra, utilize também nosso <a href="/blog/vistoria-de-imovel-alugado-checklist-completo" class="font-semibold text-brand-orange underline">checklist completo de vistoria de imóvel</a>.
            </p>
          </section>

          <section id="saude-do-condominio" class="mt-12 space-y-4">
            <h2 class="text-2xl font-bold tracking-tight text-blue-950 sm:text-3xl">
              5. Saúde Financeira do Condomínio: Ata de Assembleia e Fundo de Reserva
            </h2>
            <p class="leading-relaxed text-slate-600">
              Na compra de apartamento usado, você não adquire apenas a área privativa, mas torna-se sócio das despesas e obras de todo o edifício. Antes de assinar qualquer compromisso, converse com o síndico ou peça à administradora os seguintes pontos:
            </p>
            <ul class="list-disc space-y-2 pl-6 text-slate-600">
              <li><strong>Últimas três atas de assembleia:</strong> descubra se há aprovação iminente de obras caras, como reforma da fachada, modernização de elevadores, troca de tubulação ou individualização de gás/água, que geram chamadas de capital extraordinárias.</li>
              <li><strong>Índice de inadimplência do condomínio e fundo de reserva:</strong> um prédio com caixa vazio e alta inadimplência obriga os moradores adimplentes a pagarem rateios extras mais pesados.</li>
              <li><strong>Comparação com o condomínio mediano da região:</strong> confira se a cota cobrada é compatível com o padrão oferecido. Na amostra de <a href="/apartamento-santo-amaro" class="font-semibold text-brand-orange underline">apartamentos em Santo Amaro</a>, o condomínio mediano é de <strong>R$ 630/mês</strong> (subindo para R$ 1,4 mil a R$ 2,1 mil em unidades de 125 a 189 m²). Já em propriedades amplas de luxo, como <a href="/coberturas-rio-de-janeiro" class="font-semibold text-brand-orange underline">coberturas no Rio de Janeiro</a>, a taxa condominial mediana gira em torno de <strong>R$ 2 mil/mês</strong> (alcançando R$ 2,8 mil no Leblon).</li>
            </ul>
          </section>

          <section id="documentacao-e-preco" class="mt-12 space-y-4">
            <h2 class="text-2xl font-bold tracking-tight text-blue-950 sm:text-3xl">
              6. Matrícula, Preço por m² e Intermediação Profissional
            </h2>
            <p class="leading-relaxed text-slate-600">
              Após validar a parte física e condominial, confirme se o preço pedido está alinhado à mediana do bairro por metro quadrado — por exemplo, <strong>R$ 11,2 mil/m²</strong> em Santo Amaro, <strong>R$ 9,2 mil/m²</strong> em coberturas no Rio, ou casas prontas em condomínio fechado como <a href="/casas-alphaville-fortaleza" class="font-semibold text-brand-orange underline">Alphaville Fortaleza</a> (mediana de R$ 3,95 milhões) — descontando o orçamento estimado de eventual reforma elétrica ou de marcenaria.
            </p>
            <p class="leading-relaxed text-slate-600">
              Por último, nunca pague sinal antes de conferir a matrícula atualizada segundo a <a href="https://www.planalto.gov.br/ccivil_03/leis/l6015compilada.htm" target="_blank" rel="noopener noreferrer" class="font-semibold text-brand-orange underline">Lei dos Registros Públicos (Lei nº 6.015/1973)</a>, com acompanhamento de corretor registrado no <a href="https://www.crecisp.gov.br/" target="_blank" rel="noopener noreferrer" class="font-semibold text-brand-orange underline">CRECI</a>. Confira a relação completa em <a href="/blog/documentos-para-comprar-apartamento-financiado" class="font-semibold text-brand-orange underline">documentos para comprar apartamento</a> e calcule os impostos municipais (como o <a href="https://www.prefeitura.sp.gov.br/cidade/secretarias/fazenda/servicos/itbi/" target="_blank" rel="noopener noreferrer" class="font-semibold text-brand-orange underline">ITBI de São Paulo</a>) em <a href="/blog/quanto-custa-itbi-escritura-e-registro-de-imovel" class="font-semibold text-brand-orange underline">quanto custa escritura, ITBI e registro de imóvel</a>.
            </p>
          </section>
        """,
        "faq_heading": "7. Perguntas Frequentes sobre Compra de Apartamento Usado",
        "faqs": [
            (
                "Qual é a idade ideal de um apartamento usado para evitar reformas caras?",
                "Apartamentos com até 10 a 15 anos costumam manter quadros elétricos no padrão moderno (DIN), tubulações em PEX ou cobre e infraestrutura pronta para ar-condicionado. Imóveis com mais de 25 a 30 anos geralmente exigem troca completa de fiação elétrica e atualização hidráulica."
            ),
            (
                "Como saber se o apartamento usado tem dívidas de condomínio ou IPTU antes de comprar?",
                "Exija do vendedor a Declaração de Quitação de Débitos Condominiais assinada pelo síndico ou administradora com firma reconhecida e a Certidão Negativa de Débitos de IPTU emitida no portal da Prefeitura. Ambos os débitos acompanham o imóvel caso não sejam quitados."
            ),
            (
                "Vale mais a pena comprar apartamento usado para reformar ou imóvel pronto reformado?",
                "Comprar um apartamento original para reformar costuma compensar quando o desconto no preço de aquisição supera em pelo menos 25% o custo estimado da obra, pois reformas enfrentam imprevistos hidráulicos, atrasos de mão de obra e restrições de horário no condomínio."
            ),
            (
                "Posso levar um engenheiro ou arquiteto na visita antes de fechar a compra?",
                "Sim, e essa prática é altamente recomendada em imóveis antigos ou de alto valor. Uma visita técnica de um engenheiro ou arquiteto antes da assinatura do contrato identifica vícios ocultos de infiltração, quadro elétrico subdimensionado e paredes estruturais que não podem ser demolidas."
            ),
            (
                "Qual orientação solar escolher ao comprar um apartamento usado?",
                "Em geral, as faces Norte e Leste oferecem excelente incidência de sol pela manhã, reduzindo umidade e mofo. A face Oeste recebe sol forte no período da tarde (esquentando bastante no verão), enquanto a face Sul recebe menos luz solar direta e tende a ser mais fria."
            )
        ]
    }
]


if __name__ == "__main__":
    for cfg in ARTIGOS:
        build_article_page(cfg)
    print("Todos os 5 artigos do Cluster 4 foram gerados com sucesso!")
