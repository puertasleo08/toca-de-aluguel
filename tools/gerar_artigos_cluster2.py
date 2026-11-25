#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Gerador dos 5 artigos do Cluster 2 do Blog da Toca de Aluguel:
1. melhores-bairros-para-morar-em-porto-alegre.html
2. custo-de-vida-em-porto-alegre-aluguel-e-contas.html
3. melhores-bairros-para-morar-em-curitiba.html
4. morar-perto-da-ufrgs-ou-pucrs-bairros-estudantes.html
5. como-economizar-no-aluguel-e-condominio-apartamento.html
"""

from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[1]
BLOG_DIR = BASE_DIR / "blog"
BLOG_DIR.mkdir(parents=True, exist_ok=True)

# Layout de cabeçalho padrão comum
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
            alt="Toca de Aluguel — aluguel de imóveis e casas para alugar"
            width="280"
            height="112"
            class="h-20 w-auto scale-110 object-contain sm:h-24"
            decoding="async"
          />
        </a>

        <div class="relative hidden min-w-0 max-w-md flex-1 lg:block" data-search>
          <form
            role="search"
            action="/"
            class="flex items-center gap-2 rounded-full border border-slate-200/80 bg-white/85 p-1.5 pl-4 shadow-[0_10px_30px_-18px_rgba(11,31,58,0.45)] transition-all focus-within:border-brand-orange/60 focus-within:ring-4 focus-within:ring-brand-orange/15"
          >
            <svg xmlns="http://www.w3.org/2000/svg" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="shrink-0 text-slate-400" aria-hidden="true"><circle cx="11" cy="11" r="8" /><path d="m21 21-4.3-4.3" /></svg>
            <label for="busca-desktop" class="sr-only">Buscar no site</label>
            <input
              id="busca-desktop"
              type="search"
              name="q"
              autocomplete="off"
              placeholder="Buscar no site..."
              class="min-w-0 flex-1 bg-transparent py-1.5 text-sm text-blue-950 placeholder:text-slate-400 focus:outline-none"
              data-search-input
            />
            <button
              type="submit"
              class="shrink-0 rounded-full bg-brand-orange px-5 py-2 text-sm font-semibold text-white shadow-sm hover:bg-orange-600 transition-colors"
            >
              Buscar
            </button>
          </form>
          <ul
            id="busca-desktop-lista"
            role="listbox"
            class="absolute inset-x-0 top-full z-50 mt-2 max-h-80 space-y-1 overflow-auto rounded-2xl border border-white/60 bg-white/95 p-2 shadow-xl backdrop-blur-xl"
            hidden
            data-search-list
          ></ul>
        </div>

        <ul class="hidden shrink-0 items-center gap-6 lg:flex" role="list">
          <li>
            <a href="/apartamentos-porto-alegre" class="text-sm font-semibold text-blue-950 hover:text-brand-orange transition-colors">Porto Alegre</a>
          </li>
          <li>
            <a href="/apartamentos-curitiba" class="text-sm font-semibold text-blue-950 hover:text-brand-orange transition-colors">Curitiba</a>
          </li>
          <li>
            <a href="/blog" class="text-sm font-semibold text-brand-orange">Blog</a>
          </li>
          <li>
            <a href="/anunciar" class="text-sm font-semibold text-blue-950 hover:text-brand-orange transition-colors">Anunciar</a>
          </li>
        </ul>

        <div class="flex shrink-0 items-center gap-2 lg:hidden">
          <button
            type="button"
            class="inline-flex h-11 w-11 items-center justify-center rounded-xl border border-slate-200 bg-white text-blue-950 hover:text-brand-orange"
            aria-label="Abrir menu"
            data-mobile-toggle
          >
            <svg xmlns="http://www.w3.org/2000/svg" width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><line x1="4" x2="20" y1="12" y2="12" /><line x1="4" x2="20" y1="6" y2="6" /><line x1="4" x2="20" y1="18" y2="18" /></svg>
          </button>
        </div>
      </nav>

      <div id="menu-mobile" class="hidden border-b border-slate-200 bg-white px-4 py-6 shadow-xl lg:hidden" data-mobile-menu>
        <div class="space-y-3">
          <a href="/apartamentos-porto-alegre" class="block py-1 text-sm font-semibold text-slate-700">Porto Alegre</a>
          <a href="/apartamentos-curitiba" class="block py-1 text-sm font-semibold text-slate-700">Curitiba</a>
          <a href="/blog" class="block py-1 text-sm font-semibold text-brand-orange">Blog</a>
          <a href="/anunciar" class="block py-1 text-sm font-semibold text-slate-700">Anunciar</a>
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
              alt="Toca de Aluguel — aluguel de imóveis"
              width="180"
              height="64"
              class="h-12 w-auto object-contain sm:h-14"
              loading="lazy"
              decoding="async"
            />
          </a>
          <p class="mt-4 max-w-sm text-sm leading-relaxed text-slate-400">
            A chave para a sua nova Toca. Imóveis para alugar, comprar e
            anunciar — com atendimento direto e foco em ranqueamento local.
          </p>
        </div>

        <div class="md:col-span-2">
          <p class="text-xs font-semibold uppercase tracking-[0.14em] text-white">Navegação</p>
          <ul class="mt-4 space-y-2.5 text-sm" role="list">
            <li><a href="/apartamentos-porto-alegre" class="transition-colors hover:text-brand-orange">Porto Alegre</a></li>
            <li><a href="/apartamentos-curitiba" class="transition-colors hover:text-brand-orange">Curitiba</a></li>
            <li><a href="/blog" class="transition-colors text-brand-orange font-semibold">Blog</a></li>
            <li><a href="/anunciar" class="transition-colors hover:text-brand-orange">Anunciar</a></li>
          </ul>
        </div>

        <div class="md:col-span-3">
          <p class="text-xs font-semibold uppercase tracking-[0.14em] text-white">Institucional</p>
          <ul class="mt-4 space-y-2.5 text-sm" role="list">
            <li><a href="/sobre-o-autor" class="transition-colors hover:text-brand-orange">Sobre o Autor</a></li>
            <li><a href="/sobre-nos" class="transition-colors hover:text-brand-orange">Sobre Nós</a></li>
            <li><a href="/contato" class="transition-colors hover:text-brand-orange">Contato</a></li>
            <li><a href="/politicas-de-privacidade" class="transition-colors hover:text-brand-orange">Políticas de Privacidade</a></li>
            <li><a href="/termos-de-uso" class="transition-colors hover:text-brand-orange">Termos de Uso</a></li>
          </ul>
        </div>

        <div class="md:col-span-3">
          <p class="text-xs font-semibold uppercase tracking-[0.14em] text-white">Atendimento</p>
          <p class="mt-4 text-sm text-slate-400">
            Dúvidas sobre locação residencial? Fale conosco pelo WhatsApp.
          </p>
          <a
            href="https://wa.me/5589959014753"
            target="_blank"
            rel="noopener noreferrer"
            class="mt-4 inline-flex items-center gap-2 rounded-xl bg-emerald-600 px-4 py-2.5 text-xs font-bold text-white shadow-sm hover:bg-emerald-500 transition-all active:scale-95"
          >
            <svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 24 24" fill="currentColor"><path d="M.057 24l1.687-6.163c-1.041-1.804-1.588-3.849-1.587-5.946.003-6.556 5.338-11.891 11.893-11.891 3.181.001 6.167 1.24 8.413 3.488 2.245 2.248 3.481 5.236 3.48 8.414-.003 6.557-5.338 11.892-11.893 11.892-1.99-.001-3.951-.5-5.688-1.448l-6.305 1.654zm6.597-3.807c1.676.995 3.276 1.591 5.392 1.592 5.448 0 9.886-4.434 9.889-9.885.002-5.462-4.415-9.89-9.881-9.892-5.452 0-9.887 4.434-9.889 9.884-.001 2.225.651 3.891 1.746 5.634l-.999 3.648 3.742-.981z"/></svg>
            Falar no WhatsApp
          </a>
        </div>
      </div>

      <div class="border-t border-slate-800/80 bg-blue-950/90 py-6 text-center text-xs text-slate-500">
        <div class="mx-auto flex max-w-6xl flex-col items-center justify-between gap-2 px-4 sm:flex-row sm:px-6 lg:px-8">
          <p>© 2026 Toca de Aluguel. Todos os direitos reservados.</p>
          <p>Dados demográficos e de mobilidade baseados em fontes oficiais públicas.</p>
        </div>
      </div>
    </footer>

    <div class="fixed inset-x-0 bottom-0 z-40 border-t border-emerald-600/30 bg-white/95 p-3 shadow-lg backdrop-blur-md lg:hidden">
      <a
        href="https://wa.me/5589959014753"
        target="_blank"
        rel="noopener noreferrer"
        class="flex w-full items-center justify-center gap-2 rounded-xl bg-emerald-600 py-3 text-sm font-bold text-white shadow-md active:scale-98"
      >
        <svg xmlns="http://www.w3.org/2000/svg" width="18" height="18" viewBox="0 0 24 24" fill="currentColor"><path d="M.057 24l1.687-6.163c-1.041-1.804-1.588-3.849-1.587-5.946.003-6.556 5.338-11.891 11.893-11.891 3.181.001 6.167 1.24 8.413 3.488 2.245 2.248 3.481 5.236 3.48 8.414-.003 6.557-5.338 11.892-11.893 11.892-1.99-.001-3.951-.5-5.688-1.448l-6.305 1.654zm6.597-3.807c1.676.995 3.276 1.591 5.392 1.592 5.448 0 9.886-4.434 9.889-9.885.002-5.462-4.415-9.89-9.881-9.892-5.452 0-9.887 4.434-9.889 9.884-.001 2.225.651 3.891 1.746 5.634l-.999 3.648 3.742-.981z"/></svg>
        Tirar dúvidas de aluguel no WhatsApp
      </a>
    </div>

    <script src="../assets/menu.js" defer></script>
    <script src="../assets/search.js" defer></script>"""

AUTHOR_BOX_HTML = """        <div class="mt-12 rounded-3xl border border-slate-200 bg-white p-6 shadow-sm sm:p-8">
          <div class="flex flex-col gap-6 sm:flex-row sm:items-center">
            <img
              src="../assets/autor-leonardo-puertas.webp"
              alt="Leonardo Puertas, pesquisador de mercado imobiliário"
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
                Fundador da Toca de Aluguel, especialista em análise estatística do mercado residencial, engenharia reversa de portais e direitos locatícios baseados na Lei 8.245. Conecte-se pelo <a href="https://www.linkedin.com/in/leonardo-puertas-033545444/" target="_blank" rel="noopener noreferrer" class="font-semibold text-brand-orange underline">LinkedIn</a> ou conheça a metodologia em <a href="/sobre-o-autor" class="font-semibold text-brand-orange underline">sobre o autor</a>.
              </p>
            </div>
          </div>
        </div>"""

CTA_BOX_HTML = """      <aside class="mx-auto max-w-4xl px-4 py-8 sm:px-6">
        <div class="rounded-3xl border border-emerald-500/20 bg-emerald-50/60 p-6 sm:p-8 text-center sm:text-left flex flex-col sm:flex-row items-center justify-between gap-6">
          <div class="space-y-2">
            <p class="text-lg font-bold text-emerald-950">Buscando o apartamento ideal para alugar no Sul?</p>
            <p class="text-sm text-slate-600 max-w-xl">
              Conecte-se com corretores parceiros credenciados com CRECI em Porto Alegre e Curitiba para encontrar imóveis com valores justos e análise cadastral ágil.
            </p>
          </div>
          <a
            href="https://wa.me/5589959014753"
            target="_blank"
            rel="noopener noreferrer"
            class="inline-flex shrink-0 items-center gap-2 rounded-xl bg-emerald-600 px-5 py-3 text-sm font-bold text-white shadow-md hover:bg-emerald-500 transition-all active:scale-95"
          >
            <svg xmlns="http://www.w3.org/2000/svg" width="18" height="18" viewBox="0 0 24 24" fill="currentColor"><path d="M.057 24l1.687-6.163c-1.041-1.804-1.588-3.849-1.587-5.946.003-6.556 5.338-11.891 11.893-11.891 3.181.001 6.167 1.24 8.413 3.488 2.245 2.248 3.481 5.236 3.48 8.414-.003 6.557-5.338 11.892-11.893 11.892-1.99-.001-3.951-.5-5.688-1.448l-6.305 1.654zm6.597-3.807c1.676.995 3.276 1.591 5.392 1.592 5.448 0 9.886-4.434 9.889-9.885.002-5.462-4.415-9.89-9.881-9.892-5.452 0-9.887 4.434-9.889 9.884-.001 2.225.651 3.891 1.746 5.634l-.999 3.648 3.742-.981z"/></svg>
            Falar com corretor parceiro
          </a>
        </div>
      </aside>"""

print("Base carregada com sucesso.")
# =====================================================================
# ARTIGO 1: MELHORES BAIRROS PARA MORAR EM PORTO ALEGRE
# =====================================================================
def gerar_artigo_c2_1():
    html = f"""<!DOCTYPE html>
<html lang="pt-BR">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <title>Melhores Bairros para Morar em Porto Alegre: Preços e Perfis | Toca de Aluguel</title>
    <meta
      name="description"
      content="Conheça os melhores bairros para morar em Porto Alegre: Moinhos de Vento, Bela Vista, Petrópolis, Bom Fim e Cidade Baixa. Valores de aluguel mediano e infraestrutura."
    />
    <meta name="robots" content="index, follow, max-image-preview:large" />
    <meta name="theme-color" content="#0B1F3A" />
    <meta property="og:type" content="article" />
    <meta property="og:locale" content="pt_BR" />
    <meta property="og:site_name" content="Toca de Aluguel" />
    <meta
      property="og:title"
      content="Melhores Bairros para Morar em Porto Alegre: Preços e Perfis"
    />
    <meta
      property="og:description"
      content="Guia completo dos melhores bairros de Porto Alegre baseado em amostras reais: valores de aluguel mediano, condomínio, transporte público e estilo de vida."
    />
    <meta
      property="og:image"
      content="https://www.tocadealuguel.com.br/assets/autor-leonardo-puertas.webp"
    />
    <meta property="og:url" content="https://www.tocadealuguel.com.br/blog/melhores-bairros-para-morar-em-porto-alegre" />
    <meta name="twitter:card" content="summary_large_image" />
    <link rel="canonical" href="https://www.tocadealuguel.com.br/blog/melhores-bairros-para-morar-em-porto-alegre" />
    <link rel="icon" href="../assets/logo.png" type="image/png" />
    <link rel="apple-touch-icon" href="../assets/logo.png" />
    <link rel="preconnect" href="https://fonts.googleapis.com" />
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
    <link
      href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap"
      rel="stylesheet"
    />
    <link rel="stylesheet" href="../assets/styles.css" />
    <script type="application/ld+json">
      {{
        "@context": "https://schema.org",
        "@graph": [
          {{
            "@type": "RealEstateAgent",
            "@id": "https://www.tocadealuguel.com.br/#organization",
            "name": "Toca de Aluguel",
            "url": "https://www.tocadealuguel.com.br/",
            "logo": "https://www.tocadealuguel.com.br/assets/logo.png",
            "image": "https://www.tocadealuguel.com.br/assets/logo.png",
            "description": "Portal imobiliário com foco em ranqueamento local e dados reais do mercado de locação nas capitais do Sul.",
            "telephone": "+5589959014753",
            "sameAs": ["https://wa.me/5589959014753"]
          }},
          {{
            "@type": "WebSite",
            "@id": "https://www.tocadealuguel.com.br/#website",
            "url": "https://www.tocadealuguel.com.br/",
            "name": "Toca de Aluguel",
            "publisher": {{
              "@id": "https://www.tocadealuguel.com.br/#organization"
            }}
          }},
          {{
            "@type": "Person",
            "@id": "https://www.tocadealuguel.com.br/#author-leonardo-puertas",
            "name": "Leonardo Puertas",
            "jobTitle": "Fundador e Pesquisador de Mercado",
            "url": "https://www.tocadealuguel.com.br/sobre-o-autor",
            "image": "https://www.tocadealuguel.com.br/assets/autor-leonardo-puertas.webp",
            "sameAs": ["https://www.linkedin.com/in/leonardo-puertas-033545444/"],
            "worksFor": {{
              "@id": "https://www.tocadealuguel.com.br/#organization"
            }}
          }},
          {{
            "@type": "BreadcrumbList",
            "@id": "https://www.tocadealuguel.com.br/blog/melhores-bairros-para-morar-em-porto-alegre#breadcrumb",
            "itemListElement": [
              {{
                "@type": "ListItem",
                "position": 1,
                "name": "Início",
                "item": "https://www.tocadealuguel.com.br/"
              }},
              {{
                "@type": "ListItem",
                "position": 2,
                "name": "Blog",
                "item": "https://www.tocadealuguel.com.br/blog"
              }},
              {{
                "@type": "ListItem",
                "position": 3,
                "name": "Melhores Bairros em Porto Alegre",
                "item": "https://www.tocadealuguel.com.br/blog/melhores-bairros-para-morar-em-porto-alegre"
              }}
            ]
          }},
          {{
            "@type": "Article",
            "@id": "https://www.tocadealuguel.com.br/blog/melhores-bairros-para-morar-em-porto-alegre#article",
            "headline": "Melhores Bairros para Morar em Porto Alegre: Preços, Perfis e Onde Alugar",
            "description": "Análise aprofundada dos melhores bairros de Porto Alegre baseada em dados reais de aluguel mediano, condomínio e infraestrutura urbana.",
            "datePublished": "2026-11-24T10:00:00-03:00",
            "dateModified": "2026-11-24T10:00:00-03:00",
            "mainEntityOfPage": "https://www.tocadealuguel.com.br/blog/melhores-bairros-para-morar-em-porto-alegre",
            "author": {{
              "@id": "https://www.tocadealuguel.com.br/#author-leonardo-puertas"
            }},
            "publisher": {{
              "@id": "https://www.tocadealuguel.com.br/#organization"
            }},
            "citation": [
              "https://cidades.ibge.gov.br/brasil/rs/porto-alegre/panorama",
              "https://www.planalto.gov.br/ccivil_03/leis/l8245.htm"
            ]
          }},
          {{
            "@type": "FAQPage",
            "@id": "https://www.tocadealuguel.com.br/blog/melhores-bairros-para-morar-em-porto-alegre#faq",
            "mainEntity": [
              {{
                "@type": "Question",
                "name": "Qual é o bairro mais nobre para morar em Porto Alegre?",
                "acceptedAnswer": {{
                  "@type": "Answer",
                  "text": "Os bairros Moinhos de Vento, Bela Vista e Três Figueiras concentram o mais alto padrão residencial de Porto Alegre. No Três Figueiras, o aluguel mediano supera R$ 6.500 por mês, atraindo quem busca proximidade com colégios de ponta e condomínios de grande porte."
                }}
              }},
              {{
                "@type": "Question",
                "name": "Quais são os bairros com melhor custo-benefício para alugar em Porto Alegre?",
                "acceptedAnswer": {{
                  "@type": "Answer",
                  "text": "Centro Histórico, Floresta e Cidade Baixa apresentam a maior densidade de opções com aluguel mediano próximo de R$ 1.600 por mês, permitindo viver a pé e com rápido acesso a linhas de ônibus e serviços essenciais."
                }}
              }},
              {{
                "@type": "Question",
                "name": "Qual bairro é ideal para quem gosta de parques e caminhadas em Porto Alegre?",
                "acceptedAnswer": {{
                  "@type": "Answer",
                  "text": "O Bom Fim (ao lado do Parque da Redenção/Farroupilha), o Moinhos de Vento (ao redor do Parcão) e o Menino Deus (vizinho ao Parque Marinha do Brasil e orla do Guaíba) são as referências absolutas de lazer ao ar livre na capital gaúcha."
                }}
              }},
              {{
                "@type": "Question",
                "name": "Qual é o valor do aluguel mediano geral em Porto Alegre?",
                "acceptedAnswer": {{
                  "@type": "Answer",
                  "text": "Conforme levantamento da Toca de Aluguel, o aluguel mediano de um apartamento residencial em Porto Alegre é de R$ 2.500 por mês, com condomínio mediano de R$ 580 e área útil mediana de 50 m²."
                }}
              }}
            ]
          }}
        ]
      }}
    </script>
  </head>
  <body class="min-h-screen bg-brand-sand pb-24 font-sans text-slate-700 antialiased selection:bg-orange-500/20 selection:text-brand-navy lg:pb-0">
    <a href="#conteudo" class="sr-only focus:not-sr-only focus:absolute focus:left-4 focus:top-4 focus:z-[60] focus:rounded-lg focus:bg-brand-orange focus:px-4 focus:py-2 focus:text-sm focus:font-semibold focus:text-white">Ir para o conteúdo</a>
{HEADER_HTML}
    <main id="conteudo" class="pt-28 sm:pt-36">
      <nav class="mx-auto max-w-4xl px-4 py-3 sm:px-6" aria-label="Trilha de navegação">
        <ol class="flex items-center gap-2 text-xs text-slate-500">
          <li><a href="/" class="hover:text-brand-orange transition-colors">Início</a></li>
          <li aria-hidden="true">/</li>
          <li><a href="/blog" class="hover:text-brand-orange transition-colors">Blog</a></li>
          <li aria-hidden="true">/</li>
          <li class="font-semibold text-blue-950 truncate" aria-current="page">Melhores bairros de Porto Alegre</li>
        </ol>
      </nav>

      <article class="mx-auto max-w-4xl px-4 py-6 sm:px-6">
        <header class="space-y-4 border-b border-slate-200/80 pb-8">
          <div class="inline-flex items-center gap-2 rounded-full border border-orange-500/20 bg-orange-50 px-3 py-1 text-xs font-bold uppercase tracking-wider text-brand-orange-hot">
            Guia de Bairros &amp; Onde Morar · Porto Alegre
          </div>
          <h1 class="text-3xl font-extrabold tracking-[-0.03em] text-blue-950 sm:text-4xl lg:text-5xl lg:leading-[1.12]">
            Melhores Bairros para Morar em Porto Alegre: Preços, Perfis e Onde Alugar
          </h1>
          <div class="flex flex-wrap items-center gap-3 text-sm text-slate-500">
            <span class="font-medium text-blue-950">Por Leonardo Puertas</span>
            <span aria-hidden="true">·</span>
            <time datetime="2026-11-24" class="text-slate-600">Atualizado em 24 de novembro de 2026</time>
            <span aria-hidden="true">·</span>
            <span>10 min de leitura</span>
          </div>
        </header>

        <div id="resumo-executivo" class="my-8 rounded-3xl border border-blue-950/10 bg-white/80 p-6 shadow-sm sm:p-8">
          <h2 id="resumo-heading" class="text-xs font-bold uppercase tracking-wider text-brand-orange-hot">Resumo Executivo</h2>
          <ul class="mt-4 space-y-2.5 text-sm leading-relaxed text-slate-700">
            <li class="flex items-start gap-2.5">
              <span class="mt-1 flex h-4 w-4 shrink-0 items-center justify-center rounded-full bg-orange-100 text-[10px] font-bold text-brand-orange-hot">✓</span>
              <span>Na amostra oficial da Toca de Aluguel, o aluguel mediano de um apartamento em Porto Alegre é de <strong>R$ 2.500/mês</strong>, com taxa de condomínio mediana de <strong>R$ 580</strong> e área mediana de 50 m².</span>
            </li>
            <li class="flex items-start gap-2.5">
              <span class="mt-1 flex h-4 w-4 shrink-0 items-center justify-center rounded-full bg-orange-100 text-[10px] font-bold text-brand-orange-hot">✓</span>
              <span>Para quem busca custo-benefício e mobilidade central, bairros como Centro Histórico, Floresta e Cidade Baixa concentram opções com valor mediano em torno de <strong>R$ 1.600</strong>.</span>
            </li>
            <li class="flex items-start gap-2.5">
              <span class="mt-1 flex h-4 w-4 shrink-0 items-center justify-center rounded-full bg-orange-100 text-[10px] font-bold text-brand-orange-hot">✓</span>
              <span>Já bairros nobres e tradicionais como Moinhos de Vento, Bela Vista e Petrópolis combinam praças arborizadas (como o Parcão) e alta gastronomia, enquanto o Três Figueiras ultrapassa <strong>R$ 6.500</strong> de mediana.</span>
            </li>
          </ul>
        </div>

        <nav aria-label="Sumário do artigo" class="my-8 rounded-2xl bg-slate-100/70 p-5">
          <p class="text-xs font-bold uppercase tracking-wider text-slate-500">Neste guia de bairros:</p>
          <ol class="mt-3 grid gap-2 text-sm sm:grid-cols-2">
            <li><a href="#panorama-porto-alegre" class="text-slate-700 hover:text-brand-orange transition-colors">1. Panorama do mercado residencial em Porto Alegre</a></li>
            <li><a href="#tabela-comparativa-bairros" class="text-slate-700 hover:text-brand-orange transition-colors">2. Comparativo de aluguel por bairro (Tabela)</a></li>
            <li><a href="#bairros-tradicionais-nobres" class="text-slate-700 hover:text-brand-orange transition-colors">3. Moinhos de Vento, Bela Vista e Petrópolis</a></li>
            <li><a href="#bairros-centrais-vibrantes" class="text-slate-700 hover:text-brand-orange transition-colors">4. Bom Fim, Cidade Baixa e Centro Histórico</a></li>
            <li><a href="#bairros-jardim-botanico-menino-deus" class="text-slate-700 hover:text-brand-orange transition-colors">5. Menino Deus, Jardim Botânico e Três Figueiras</a></li>
            <li><a href="#mobilidade-e-infraestrutura" class="text-slate-700 hover:text-brand-orange transition-colors">6. Mobilidade urbana e linhas de transporte da EPTC</a></li>
            <li><a href="#perguntas-frequentes" class="text-slate-700 hover:text-brand-orange transition-colors">7. Perguntas frequentes</a></li>
          </ol>
        </nav>

        <div class="prose max-w-none space-y-6 text-base leading-relaxed text-slate-700 sm:text-lg sm:leading-8">
          <h2 id="panorama-porto-alegre" class="text-2xl font-bold tracking-tight text-blue-950 sm:text-3xl">
            1. Panorama do mercado residencial em Porto Alegre
          </h2>
          <p>
            Escolher onde morar na capital gaúcha exige equilibrar estilo de vida, tempo de deslocamento diário e custo mensal total. De acordo com os dados demográficos do <a href="https://cidades.ibge.gov.br/brasil/rs/porto-alegre/panorama" target="_blank" rel="noopener noreferrer" class="font-semibold text-brand-orange underline">IBGE Cidades</a>, Porto Alegre abriga mais de 1,3 milhão de habitantes em uma malha urbana densa, moldada pela orla do Lago Guaíba e por importantes eixos radiais como as avenidas Protásio Alves, Ipiranga e Osvaldo Aranha.
          </p>
          <p>
            Nos levantamentos realizados pela equipe da Toca de Aluguel na página pilar de <a href="/apartamentos-porto-alegre" class="font-semibold text-brand-orange underline">apartamentos para alugar em Porto Alegre</a>, o aluguel mediano consolidado na cidade ficou em <strong>R$ 2.500 por mês</strong>, com taxa de condomínio mediana de <strong>R$ 580</strong> e metragem típica de 50 m². Mais de 90% dos anúncios analisados correspondem a imóveis de 1 ou 2 quartos.
          </p>

          <h2 id="tabela-comparativa-bairros" class="text-2xl font-bold tracking-tight text-blue-950 sm:text-3xl">
            2. Comparativo de aluguel mediano e perfil dos bairros de Porto Alegre
          </h2>
          <p>
            A tabela a seguir cruza os indicadores estatísticos de aluguel e condomínio apurados na amostra da Toca de Aluguel com a infraestrutura urbana e os atrativos de cada região:
          </p>

          <div class="my-6 overflow-x-auto rounded-2xl border border-slate-200 bg-white shadow-sm">
            <table class="w-full min-w-[620px] text-left text-sm text-slate-700">
              <thead class="border-b border-slate-200 bg-slate-50 text-xs font-bold uppercase tracking-wider text-blue-950">
                <tr>
                  <th class="px-4 py-3.5">Bairro</th>
                  <th class="px-4 py-3.5">Aluguel Mediano</th>
                  <th class="px-4 py-3.5">Condomínio Típico</th>
                  <th class="px-4 py-3.5">Perfil de Morador</th>
                  <th class="px-4 py-3.5">Parques e Referências</th>
                </tr>
              </thead>
              <tbody class="divide-y divide-slate-100">
                <tr class="hover:bg-slate-50/60">
                  <td class="px-4 py-3 font-semibold text-blue-950">Centro Histórico</td>
                  <td class="px-4 py-3 font-bold text-slate-900">R$ 1.600/mês</td>
                  <td class="px-4 py-3">R$ 380 a R$ 520</td>
                  <td class="px-4 py-3">Estudantes, jovens profissionais</td>
                  <td class="px-4 py-3">UFRGS Campus Centro, Mercado Público</td>
                </tr>
                <tr class="hover:bg-slate-50/60">
                  <td class="px-4 py-3 font-semibold text-blue-950">Cidade Baixa</td>
                  <td class="px-4 py-3 font-bold text-slate-900">R$ 1.600/mês</td>
                  <td class="px-4 py-3">R$ 420 a R$ 560</td>
                  <td class="px-4 py-3">Vida noturna, estudantes, boemia</td>
                  <td class="px-4 py-3">Parque da Redenção, Rua Lima e Silva</td>
                </tr>
                <tr class="hover:bg-slate-50/60">
                  <td class="px-4 py-3 font-semibold text-blue-950">Bom Fim</td>
                  <td class="px-4 py-3 font-bold text-slate-900">R$ 1.950/mês</td>
                  <td class="px-4 py-3">R$ 480 a R$ 620</td>
                  <td class="px-4 py-3">Cultura, gastronomia, perfil plural</td>
                  <td class="px-4 py-3">Feira Ecológica, Parque Farroupilha</td>
                </tr>
                <tr class="hover:bg-slate-50/60">
                  <td class="px-4 py-3 font-semibold text-blue-950">Menino Deus</td>
                  <td class="px-4 py-3 font-bold text-slate-900">R$ 2.200/mês</td>
                  <td class="px-4 py-3">R$ 520 a R$ 680</td>
                  <td class="px-4 py-3">Famílias, médicos, servidores</td>
                  <td class="px-4 py-3">Parque Marinha, Hospital Mãe de Deus</td>
                </tr>
                <tr class="hover:bg-slate-50/60">
                  <td class="px-4 py-3 font-semibold text-blue-950">Jardim Botânico</td>
                  <td class="px-4 py-3 font-bold text-slate-900">R$ 1.500 a R$ 2.500</td>
                  <td class="px-4 py-3">R$ 460 a R$ 600</td>
                  <td class="px-4 py-3">Universitários da PUCRS e UFRGS</td>
                  <td class="px-4 py-3">Jardim Botânico de POA, Av. Ipiranga</td>
                </tr>
                <tr class="hover:bg-slate-50/60">
                  <td class="px-4 py-3 font-semibold text-blue-950">Petrópolis</td>
                  <td class="px-4 py-3 font-bold text-slate-900">R$ 2.700 a R$ 3.800</td>
                  <td class="px-4 py-3">R$ 600 a R$ 850</td>
                  <td class="px-4 py-3">Famílias consolidadas, executivos</td>
                  <td class="px-4 py-3">Praça da Encol, Grêmio Náutico União</td>
                </tr>
                <tr class="hover:bg-slate-50/60">
                  <td class="px-4 py-3 font-semibold text-blue-950">Moinhos de Vento</td>
                  <td class="px-4 py-3 font-bold text-slate-900">R$ 3.800 a R$ 5.500</td>
                  <td class="px-4 py-3">R$ 800 a R$ 1.400</td>
                  <td class="px-4 py-3">Alto padrão, executivos, médicos</td>
                  <td class="px-4 py-3">Parcão, Rua Padre Chagas, Moinhos Shopping</td>
                </tr>
                <tr class="hover:bg-slate-50/60">
                  <td class="px-4 py-3 font-semibold text-blue-950">Três Figueiras</td>
                  <td class="px-4 py-3 font-bold text-slate-900">> R$ 6.500/mês</td>
                  <td class="px-4 py-3">R$ 1.200 a R$ 2.500</td>
                  <td class="px-4 py-3">Luxo, empresários, famílias</td>
                  <td class="px-4 py-3">Colégio Anchieta, Campus Unisinos POA</td>
                </tr>
              </tbody>
            </table>
          </div>

          <h2 id="bairros-tradicionais-nobres" class="text-2xl font-bold tracking-tight text-blue-950 sm:text-3xl">
            3. Moinhos de Vento, Bela Vista e Petrópolis: sofisticação e arborização
          </h2>
          <p>
            Se o seu objetivo é máxima qualidade de vida, ruas densamente arborizadas e comércio refinado, o eixo formado por Moinhos de Vento, Bela Vista e Petrópolis representa o padrão ouro da capital.
          </p>
          <p>
            No <strong>Moinhos de Vento</strong>, a vida gravita em torno do Parque Moinhos de Vento (Parcão) e dos bistrôs da Rua Padre Chagas. Os edifícios mesclam construções clássicas de metragens amplas com novos empreendimentos de alto padrão equipados com portaria remota e lazer completo.
          </p>
          <p>
            O <strong>Bela Vista</strong> e o <strong>Petrópolis</strong> são escolhas tradicionais de famílias gaúchas. A Praça Carlos Simão Arnt (Praça da Encol) funciona como ponto de encontro nos fins de tarde, e a proximidade com as sedes do Grêmio Náutico União e da Sociedade Germânia confere atmosfera segura e residencial.
          </p>

          <h2 id="bairros-centrais-vibrantes" class="text-2xl font-bold tracking-tight text-blue-950 sm:text-3xl">
            4. Bom Fim, Cidade Baixa e Centro Histórico: vitalidade cultural e economia
          </h2>
          <p>
            Para quem valoriza a conveniência de fazer tudo a pé e gastar menos tempo no trânsito, os bairros centrais são imbatíveis:
          </p>
          <ul class="list-disc space-y-2 pl-6">
            <li><strong>Bom Fim:</strong> É o coração cultural e intelectual de Porto Alegre. Situado ao lado do Parque Farroupilha (Redenção), conta com cafés charmosos, cinemas de rua, a tradicional Feira Ecológica aos sábados e fácil acesso ao Campus Centro da UFRGS.</li>
            <li><strong>Cidade Baixa:</strong> Famosa por seus bares, pubs e restaurantes na Rua Lima e Silva e Rua da República, é a preferida do público jovem e universitário. O aluguel mediano de cerca de R$ 1.600 permite morar perto do Centro com excelente vitalidade urbana.</li>
            <li><strong>Centro Histórico:</strong> Com grande oferta de quitinetes e apartamentos de 1 quarto abaixo de R$ 1.700, oferece o menor custo de moradia central e conexão direta com todas as linhas de ônibus e metrô da Trensurb.</li>
          </ul>

          <h2 id="bairros-jardim-botanico-menino-deus" class="text-2xl font-bold tracking-tight text-blue-950 sm:text-3xl">
            5. Menino Deus, Jardim Botânico e Três Figueiras: conectividade e universidades
          </h2>
          <p>
            O <strong>Menino Deus</strong> é um dos bairros mais completos da Zona Sul/Central: além de plano e excelente para caminhar, tem proximidade imediata com o Parque Marinha do Brasil, o Shopping Praia de Belas e a orla revitalizada do Guaíba.
          </p>
          <p>
            Já o <strong>Jardim Botânico</strong> e o <strong>Partenon</strong> se destacam pela vizinhança com os campi da Pontifícia Universidade Católica do Rio Grande do Sul (PUCRS) e com a Escola de Educação Física (ESEFID/UFRGS), combinando lançamentos imobiliários modernos com valores de aluguel entre R$ 1.500 e R$ 2.500. Saiba mais detalhes em nosso artigo específico sobre <a href="/blog/morar-perto-da-ufrgs-ou-pucrs-bairros-estudantes" class="font-semibold text-brand-orange underline">onde morar perto da UFRGS e PUCRS em Porto Alegre</a>.
          </p>
          <p>
            No topo da pirâmide de valor, o <strong>Três Figueiras</strong> atrai quem busca mansões e condomínios de altíssimo luxo ao lado de instituições de ensino prestigiadas como o Colégio Farroupilha e o Colégio Anchieta.
          </p>

          <h2 id="mobilidade-e-infraestrutura" class="text-2xl font-bold tracking-tight text-blue-950 sm:text-3xl">
            6. Mobilidade urbana e linhas de transporte da EPTC
          </h2>
          <p>
            O transporte coletivo da capital é gerido pela Empresa Pública de Transporte e Circulação (EPTC). As linhas circulares transversais da Carris (T1, T2, T3, T4, T5, T6, T7 e T8) interligam os bairros perimetrais sem que o passageiro precise passar pelo Centro, facilitando muito o trajeto entre a Zona Norte, a Zona Leste e a Zona Sul.
          </p>
          <p>
            Para planejar todos os gastos mensais da mudança para a capital, confira a nossa planilha completa sobre o <a href="/blog/custo-de-vida-em-porto-alegre-aluguel-e-contas" class="font-semibold text-brand-orange underline">custo de vida em Porto Alegre: aluguel e contas básicas</a>. E se você deseja comparar a capital gaúcha com o mercado do Paraná, veja também o guia dos <a href="/blog/melhores-bairros-para-morar-em-curitiba" class="font-semibold text-brand-orange underline">melhores bairros para morar em Curitiba</a> e a página de <a href="/apartamentos-curitiba" class="font-semibold text-brand-orange underline">apartamentos para alugar em Curitiba</a>.
          </p>
          <p>
            Antes de assinar a proposta de locação, verifique também as alternativas de <a href="/blog/alugar-apartamento-sem-fiador-como-funciona" class="font-semibold text-brand-orange underline">como alugar apartamento sem fiador</a> e as estratégias em <a href="/blog/como-economizar-no-aluguel-e-condominio-apartamento" class="font-semibold text-brand-orange underline">como negociar o valor do aluguel e condomínio</a>.
          </p>

          <h2 id="perguntas-frequentes" class="text-2xl font-bold tracking-tight text-blue-950 sm:text-3xl">
            7. Perguntas frequentes sobre os melhores bairros de Porto Alegre
          </h2>
          <div class="space-y-4 pt-2">
            <details class="group rounded-2xl border border-slate-200 bg-white p-5 transition-colors open:border-orange-500/40">
              <summary class="flex cursor-pointer items-center justify-between font-bold text-blue-950">
                <span>Qual é o bairro mais nobre para morar em Porto Alegre?</span>
                <svg xmlns="http://www.w3.org/2000/svg" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="transition-transform group-open:rotate-180 text-slate-400"><path d="m6 9 6 6 6-6" /></svg>
              </summary>
              <p class="mt-3 text-sm leading-relaxed text-slate-600">
                Os bairros Moinhos de Vento, Bela Vista e Três Figueiras concentram o mais alto padrão residencial de Porto Alegre. No Três Figueiras, o aluguel mediano supera R$ 6.500 por mês, atraindo quem busca proximidade com colégios de ponta e condomínios de grande porte.
              </p>
            </details>

            <details class="group rounded-2xl border border-slate-200 bg-white p-5 transition-colors open:border-orange-500/40">
              <summary class="flex cursor-pointer items-center justify-between font-bold text-blue-950">
                <span>Quais são os bairros com melhor custo-benefício para alugar em Porto Alegre?</span>
                <svg xmlns="http://www.w3.org/2000/svg" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="transition-transform group-open:rotate-180 text-slate-400"><path d="m6 9 6 6 6-6" /></svg>
              </summary>
              <p class="mt-3 text-sm leading-relaxed text-slate-600">
                Centro Histórico, Floresta e Cidade Baixa apresentam a maior densidade de opções com aluguel mediano próximo de R$ 1.600 por mês, permitindo viver a pé e com rápido acesso a linhas de ônibus e serviços essenciais.
              </p>
            </details>

            <details class="group rounded-2xl border border-slate-200 bg-white p-5 transition-colors open:border-orange-500/40">
              <summary class="flex cursor-pointer items-center justify-between font-bold text-blue-950">
                <span>Qual bairro é ideal para quem gosta de parques e caminhadas em Porto Alegre?</span>
                <svg xmlns="http://www.w3.org/2000/svg" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="transition-transform group-open:rotate-180 text-slate-400"><path d="m6 9 6 6 6-6" /></svg>
              </summary>
              <p class="mt-3 text-sm leading-relaxed text-slate-600">
                O Bom Fim (ao lado do Parque da Redenção/Farroupilha), o Moinhos de Vento (ao redor do Parcão) e o Menino Deus (vizinho ao Parque Marinha do Brasil e orla do Guaíba) são as referências absolutas de lazer ao ar livre na capital gaúcha.
              </p>
            </details>

            <details class="group rounded-2xl border border-slate-200 bg-white p-5 transition-colors open:border-orange-500/40">
              <summary class="flex cursor-pointer items-center justify-between font-bold text-blue-950">
                <span>Qual é o valor do aluguel mediano geral em Porto Alegre?</span>
                <svg xmlns="http://www.w3.org/2000/svg" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="transition-transform group-open:rotate-180 text-slate-400"><path d="m6 9 6 6 6-6" /></svg>
              </summary>
              <p class="mt-3 text-sm leading-relaxed text-slate-600">
                Conforme levantamento da Toca de Aluguel, o aluguel mediano de um apartamento residencial em Porto Alegre é de R$ 2.500 por mês, com condomínio mediano de R$ 580 e área útil mediana de 50 m².
              </p>
            </details>
          </div>
        </div>

{AUTHOR_BOX_HTML}
      </article>

{CTA_BOX_HTML}
    </main>
{FOOTER_HTML}
  </body>
</html>"""
    (BLOG_DIR / "melhores-bairros-para-morar-em-porto-alegre.html").write_text(html, encoding="utf-8")
    print("Artigo C2-1 gerado com sucesso!")

gerar_artigo_c2_1()
# =====================================================================
# ARTIGO 2: CUSTO DE VIDA EM PORTO ALEGRE
# =====================================================================
def gerar_artigo_c2_2():
    html = f"""<!DOCTYPE html>
<html lang="pt-BR">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <title>Custo de Vida em Porto Alegre: Quanto Custa Morar de Aluguel | Toca de Aluguel</title>
    <meta
      name="description"
      content="Descubra o custo de vida real em Porto Alegre: valores de aluguel mediano, condomínio, IPTU, supermercado, transporte da EPTC e contas de água e luz."
    />
    <meta name="robots" content="index, follow, max-image-preview:large" />
    <meta name="theme-color" content="#0B1F3A" />
    <meta property="og:type" content="article" />
    <meta property="og:locale" content="pt_BR" />
    <meta property="og:site_name" content="Toca de Aluguel" />
    <meta
      property="og:title"
      content="Custo de Vida em Porto Alegre: Quanto Custa Morar de Aluguel"
    />
    <meta
      property="og:description"
      content="Planilha detalhada do custo de vida em Porto Alegre: gastos com moradia, alimentação, tarifas da EPTC e simulações para solteiros, casais e famílias."
    />
    <meta
      property="og:image"
      content="https://www.tocadealuguel.com.br/assets/autor-leonardo-puertas.webp"
    />
    <meta property="og:url" content="https://www.tocadealuguel.com.br/blog/custo-de-vida-em-porto-alegre-aluguel-e-contas" />
    <meta name="twitter:card" content="summary_large_image" />
    <link rel="canonical" href="https://www.tocadealuguel.com.br/blog/custo-de-vida-em-porto-alegre-aluguel-e-contas" />
    <link rel="icon" href="../assets/logo.png" type="image/png" />
    <link rel="apple-touch-icon" href="../assets/logo.png" />
    <link rel="preconnect" href="https://fonts.googleapis.com" />
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
    <link
      href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap"
      rel="stylesheet"
    />
    <link rel="stylesheet" href="../assets/styles.css" />
    <script type="application/ld+json">
      {{
        "@context": "https://schema.org",
        "@graph": [
          {{
            "@type": "RealEstateAgent",
            "@id": "https://www.tocadealuguel.com.br/#organization",
            "name": "Toca de Aluguel",
            "url": "https://www.tocadealuguel.com.br/",
            "logo": "https://www.tocadealuguel.com.br/assets/logo.png",
            "image": "https://www.tocadealuguel.com.br/assets/logo.png",
            "description": "Portal imobiliário focado em dados reais de mercado e custos residenciais no Sul do Brasil.",
            "telephone": "+5589959014753",
            "sameAs": ["https://wa.me/5589959014753"]
          }},
          {{
            "@type": "WebSite",
            "@id": "https://www.tocadealuguel.com.br/#website",
            "url": "https://www.tocadealuguel.com.br/",
            "name": "Toca de Aluguel",
            "publisher": {{
              "@id": "https://www.tocadealuguel.com.br/#organization"
            }}
          }},
          {{
            "@type": "Person",
            "@id": "https://www.tocadealuguel.com.br/#author-leonardo-puertas",
            "name": "Leonardo Puertas",
            "jobTitle": "Fundador e Pesquisador de Mercado",
            "url": "https://www.tocadealuguel.com.br/sobre-o-autor",
            "image": "https://www.tocadealuguel.com.br/assets/autor-leonardo-puertas.webp",
            "sameAs": ["https://www.linkedin.com/in/leonardo-puertas-033545444/"],
            "worksFor": {{
              "@id": "https://www.tocadealuguel.com.br/#organization"
            }}
          }},
          {{
            "@type": "BreadcrumbList",
            "@id": "https://www.tocadealuguel.com.br/blog/custo-de-vida-em-porto-alegre-aluguel-e-contas#breadcrumb",
            "itemListElement": [
              {{
                "@type": "ListItem",
                "position": 1,
                "name": "Início",
                "item": "https://www.tocadealuguel.com.br/"
              }},
              {{
                "@type": "ListItem",
                "position": 2,
                "name": "Blog",
                "item": "https://www.tocadealuguel.com.br/blog"
              }},
              {{
                "@type": "ListItem",
                "position": 3,
                "name": "Custo de Vida em Porto Alegre",
                "item": "https://www.tocadealuguel.com.br/blog/custo-de-vida-em-porto-alegre-aluguel-e-contas"
              }}
            ]
          }},
          {{
            "@type": "Article",
            "@id": "https://www.tocadealuguel.com.br/blog/custo-de-vida-em-porto-alegre-aluguel-e-contas#article",
            "headline": "Custo de Vida em Porto Alegre: Quanto Custa Morar de Aluguel e Contas Básicas",
            "description": "Orçamento mensal detalhado para morar em Porto Alegre: aluguel mediano, condomínio, tarifas públicas e despesas essenciais.",
            "datePublished": "2026-11-24T10:00:00-03:00",
            "dateModified": "2026-11-24T10:00:00-03:00",
            "mainEntityOfPage": "https://www.tocadealuguel.com.br/blog/custo-de-vida-em-porto-alegre-aluguel-e-contas",
            "author": {{
              "@id": "https://www.tocadealuguel.com.br/#author-leonardo-puertas"
            }},
            "publisher": {{
              "@id": "https://www.tocadealuguel.com.br/#organization"
            }},
            "citation": [
              "https://cidades.ibge.gov.br/brasil/rs/porto-alegre/panorama",
              "https://www.planalto.gov.br/ccivil_03/leis/l8245.htm"
            ]
          }},
          {{
            "@type": "FAQPage",
            "@id": "https://www.tocadealuguel.com.br/blog/custo-de-vida-em-porto-alegre-aluguel-e-contas#faq",
            "mainEntity": [
              {{
                "@type": "Question",
                "name": "Quanto uma pessoa gasta para morar sozinha em Porto Alegre?",
                "acceptedAnswer": {{
                  "@type": "Answer",
                  "text": "Em um padrão econômico morando no Centro Histórico ou na Cidade Baixa (aluguel de R$ 1.600 + condomínio de R$ 420), os gastos mensais totais ficam entre R$ 2.900 e R$ 3.500, incluindo contas de consumo (água, luz, internet), transporte e alimentação básica."
                }}
              }},
              {{
                "@type": "Question",
                "name": "Qual é o valor mediano do pacote de moradia em Porto Alegre?",
                "acceptedAnswer": {{
                  "@type": "Answer",
                  "text": "Considerando o aluguel mediano de R$ 2.500 e o condomínio mediano de R$ 580 apurados pela Toca de Aluguel, somados a R$ 160 de IPTU mensal, o pacote típico de moradia gira em torno de R$ 3.240 por mês."
                }}
              }},
              {{
                "@type": "Question",
                "name": "Quanto custa o transporte público em Porto Alegre?",
                "acceptedAnswer": {{
                  "@type": "Answer",
                  "text": "A tarifa básica de ônibus urbano gerida pela EPTC é de R$ 4,80 por passagem. Para quem utiliza transporte coletivo em dias úteis (ida e volta, 22 dias por mês), o gasto mensal estimado fica em cerca de R$ 211,20."
                }}
              }},
              {{
                "@type": "Question",
                "name": "Qual é a renda recomendada para alugar um imóvel em Porto Alegre?",
                "acceptedAnswer": {{
                  "@type": "Answer",
                  "text": "A regra prudencial do mercado imobiliário e das seguradoras recomenda que os custos totais de moradia não superem 30% da renda bruta familiar. Para o aluguel mediano de R$ 2.500 (pacote total próximo de R$ 3.240), a renda bruta recomendada é de pelo menos R$ 9.700 a R$ 10.000."
                }}
              }}
            ]
          }}
        ]
      }}
    </script>
  </head>
  <body class="min-h-screen bg-brand-sand pb-24 font-sans text-slate-700 antialiased selection:bg-orange-500/20 selection:text-brand-navy lg:pb-0">
    <a href="#conteudo" class="sr-only focus:not-sr-only focus:absolute focus:left-4 focus:top-4 focus:z-[60] focus:rounded-lg focus:bg-brand-orange focus:px-4 focus:py-2 focus:text-sm focus:font-semibold focus:text-white">Ir para o conteúdo</a>
{HEADER_HTML}
    <main id="conteudo" class="pt-28 sm:pt-36">
      <nav class="mx-auto max-w-4xl px-4 py-3 sm:px-6" aria-label="Trilha de navegação">
        <ol class="flex items-center gap-2 text-xs text-slate-500">
          <li><a href="/" class="hover:text-brand-orange transition-colors">Início</a></li>
          <li aria-hidden="true">/</li>
          <li><a href="/blog" class="hover:text-brand-orange transition-colors">Blog</a></li>
          <li aria-hidden="true">/</li>
          <li class="font-semibold text-blue-950 truncate" aria-current="page">Custo de vida em Porto Alegre</li>
        </ol>
      </nav>

      <article class="mx-auto max-w-4xl px-4 py-6 sm:px-6">
        <header class="space-y-4 border-b border-slate-200/80 pb-8">
          <div class="inline-flex items-center gap-2 rounded-full border border-orange-500/20 bg-orange-50 px-3 py-1 text-xs font-bold uppercase tracking-wider text-brand-orange-hot">
            Planejamento Financeiro &amp; Custo de Vida
          </div>
          <h1 class="text-3xl font-extrabold tracking-[-0.03em] text-blue-950 sm:text-4xl lg:text-5xl lg:leading-[1.12]">
            Custo de Vida em Porto Alegre: Quanto Custa Morar de Aluguel e Contas Básicas
          </h1>
          <div class="flex flex-wrap items-center gap-3 text-sm text-slate-500">
            <span class="font-medium text-blue-950">Por Leonardo Puertas</span>
            <span aria-hidden="true">·</span>
            <time datetime="2026-11-24" class="text-slate-600">Atualizado em 24 de novembro de 2026</time>
            <span aria-hidden="true">·</span>
            <span>11 min de leitura</span>
          </div>
        </header>

        <div id="resumo-executivo" class="my-8 rounded-3xl border border-blue-950/10 bg-white/80 p-6 shadow-sm sm:p-8">
          <h2 id="resumo-heading" class="text-xs font-bold uppercase tracking-wider text-brand-orange-hot">Resumo Executivo</h2>
          <ul class="mt-4 space-y-2.5 text-sm leading-relaxed text-slate-700">
            <li class="flex items-start gap-2.5">
              <span class="mt-1 flex h-4 w-4 shrink-0 items-center justify-center rounded-full bg-orange-100 text-[10px] font-bold text-brand-orange-hot">✓</span>
              <span><strong>Pacote de Moradia:</strong> O aluguel mediano em Porto Alegre é de <strong>R$ 2.500</strong>, somado a um condomínio mediano de <strong>R$ 580</strong> e IPTU médio de <strong>R$ 160</strong>, totalizando R$ 3.240/mês na média da capital.</span>
            </li>
            <li class="flex items-start gap-2.5">
              <span class="mt-1 flex h-4 w-4 shrink-0 items-center justify-center rounded-full bg-orange-100 text-[10px] font-bold text-brand-orange-hot">✓</span>
              <span><strong>Contas de Consumo:</strong> Energia elétrica (CEEE Equatorial), água/esgoto (DMAE) e internet banda larga somam entre <strong>R$ 380 e R$ 620</strong> mensais para um apartamento padrão.</span>
            </li>
            <li class="flex items-start gap-2.5">
              <span class="mt-1 flex h-4 w-4 shrink-0 items-center justify-center rounded-full bg-orange-100 text-[10px] font-bold text-brand-orange-hot">✓</span>
              <span><strong>Orçamento Total:</strong> Viver sozinho na capital exige entre <strong>R$ 2.900</strong> (perfil econômico no Centro/Cidade Baixa) e <strong>R$ 5.800+</strong> (perfil intermediário em bairros nobres como Petrópolis ou Menino Deus).</span>
            </li>
          </ul>
        </div>

        <nav aria-label="Sumário do artigo" class="my-8 rounded-2xl bg-slate-100/70 p-5">
          <p class="text-xs font-bold uppercase tracking-wider text-slate-500">Neste guia de orçamento:</p>
          <ol class="mt-3 grid gap-2 text-sm sm:grid-cols-2">
            <li><a href="#peso-da-moradia" class="text-slate-700 hover:text-brand-orange transition-colors">1. Quanto pesa a moradia no bolso do porto-alegrense?</a></li>
            <li><a href="#tabela-contas-consumo" class="text-slate-700 hover:text-brand-orange transition-colors">2. Gastos fixos: luz, água, gás e internet (Tabela)</a></li>
            <li><a href="#alimentacao-e-transporte" class="text-slate-700 hover:text-brand-orange transition-colors">3. Alimentação, supermercado e tarifas da EPTC</a></li>
            <li><a href="#simulacao-tres-perfis" class="text-slate-700 hover:text-brand-orange transition-colors">4. Simulação de orçamento por perfil (Solteiro x Família)</a></li>
            <li><a href="#estrategias-economia" class="text-slate-700 hover:text-brand-orange transition-colors">5. Como manter os custos sob controle no aluguel</a></li>
            <li><a href="#perguntas-frequentes" class="text-slate-700 hover:text-brand-orange transition-colors">6. Perguntas frequentes</a></li>
          </ol>
        </nav>

        <div class="prose max-w-none space-y-6 text-base leading-relaxed text-slate-700 sm:text-lg sm:leading-8">
          <h2 id="peso-da-moradia" class="text-2xl font-bold tracking-tight text-blue-950 sm:text-3xl">
            1. Quanto pesa a moradia no custo de vida em Porto Alegre?
          </h2>
          <p>
            O custo de vida em qualquer metrópole brasileira é amplamente ditado pelo valor da moradia. Em Porto Alegre, capital com IDH elevado e mercado de serviços consolidado conforme dados do <a href="https://cidades.ibge.gov.br/brasil/rs/porto-alegre/panorama" target="_blank" rel="noopener noreferrer" class="font-semibold text-brand-orange underline">IBGE Cidades</a>, a locação residencial representa entre 35% e 50% de todo o orçamento mensal das famílias.
          </p>
          <p>
            Com base na amostra de mercado publicada no guia de <a href="/apartamentos-porto-alegre" class="font-semibold text-brand-orange underline">apartamentos para alugar em Porto Alegre</a>, os valores medianos de referência para locação residencial são:
          </p>
          <ul class="list-disc space-y-2 pl-6">
            <li><strong>Aluguel mediano geral:</strong> R$ 2.500 por mês (com metade das ofertas situadas na faixa entre R$ 1.370 e R$ 3.800).</li>
            <li><strong>Taxa de condomínio mediana:</strong> R$ 580 por mês.</li>
            <li><strong>IPTU médio parcelado:</strong> R$ 120 a R$ 220 por mês em apartamentos compactos de 50 m².</li>
          </ul>
          <p>
            Para quem precisa economizar no aluguel, regiões como Centro Histórico, Floresta e Cidade Baixa apresentam valor mediano expressivamente mais baixo, em torno de <strong>R$ 1.600 mensais</strong>. Por outro lado, bairros como Bela Vista, Moinhos de Vento e Três Figueiras elevam a moradia para faixas que ultrapassam R$ 4.000 a R$ 6.500.
          </p>

          <h2 id="tabela-contas-consumo" class="text-2xl font-bold tracking-tight text-blue-950 sm:text-3xl">
            2. Gastos fixos essenciais: energia elétrica, água, gás e internet (Tabela Prática)
          </h2>
          <p>
            Além do aluguel e do condomínio, as contas de consumo variam conforme a estação do ano. No inverno gaúcho, o uso de aquecedores e chuveiros elétricos na potência máxima encarece a fatura de luz; no verão abafado, o ar-condicionado é o principal vilão.
          </p>

          <div class="my-6 overflow-x-auto rounded-2xl border border-slate-200 bg-white shadow-sm">
            <table class="w-full min-w-[580px] text-left text-sm text-slate-700">
              <thead class="border-b border-slate-200 bg-slate-50 text-xs font-bold uppercase tracking-wider text-blue-950">
                <tr>
                  <th class="px-4 py-3.5">Despesa Mensal</th>
                  <th class="px-4 py-3.5">Faixa Estimada</th>
                  <th class="px-4 py-3.5">Concessionária / Referência</th>
                  <th class="px-4 py-3.5">Observações Práticas</th>
                </tr>
              </thead>
              <tbody class="divide-y divide-slate-100">
                <tr class="hover:bg-slate-50/60">
                  <td class="px-4 py-3 font-semibold text-blue-950">Energia Elétrica</td>
                  <td class="px-4 py-3 font-bold text-slate-900">R$ 180 a R$ 350</td>
                  <td class="px-4 py-3">CEEE Equatorial</td>
                  <td class="px-4 py-3">Picos no inverno (aquecedor) e no verão (ar-condicionado tipo split).</td>
                </tr>
                <tr class="hover:bg-slate-50/60">
                  <td class="px-4 py-3 font-semibold text-blue-950">Água e Esgoto</td>
                  <td class="px-4 py-3 font-bold text-slate-900">R$ 80 a R$ 140</td>
                  <td class="px-4 py-3">DMAE Porto Alegre</td>
                  <td class="px-4 py-3">Na maioria dos edifícios, a taxa vem rateada na cota ordinária de condomínio.</td>
                </tr>
                <tr class="hover:bg-slate-50/60">
                  <td class="px-4 py-3 font-semibold text-blue-950">Gás Encanado / Botijão</td>
                  <td class="px-4 py-3 font-bold text-slate-900">R$ 50 a R$ 110</td>
                  <td class="px-4 py-3">Sulgás ou botijão P13</td>
                  <td class="px-4 py-3">Uso para fogão e aquecimento central de água nos chuveiros.</td>
                </tr>
                <tr class="hover:bg-slate-50/60">
                  <td class="px-4 py-3 font-semibold text-blue-950">Internet Banda Larga</td>
                  <td class="px-4 py-3 font-bold text-slate-900">R$ 110 a R$ 160</td>
                  <td class="px-4 py-3">Provedores locais e nacionais</td>
                  <td class="px-4 py-3">Planos de fibra ótica de 300 a 600 Mbps para trabalho remoto.</td>
                </tr>
              </tbody>
            </table>
          </div>

          <h2 id="alimentacao-e-transporte" class="text-2xl font-bold tracking-tight text-blue-950 sm:text-3xl">
            3. Alimentação, supermercado e transporte público da EPTC
          </h2>
          <p>
            Porto Alegre figura tradicionalmente entre as capitais brasileiras com valor de cesta básica mais expressivo, de acordo com as pesquisas do DIEESE e do IBGE. Para compras de supermercado e feira ecológica de uma pessoa solteira com alimentação básica em casa, o custo mensal gira entre <strong>R$ 800 e R$ 1.200</strong>. Para um casal, essa despesa atinge facilmente <strong>R$ 1.600 a R$ 2.300</strong>.
          </p>
          <p>
            No quesito transporte urbano, a tarifa oficial de ônibus regulamentada pela Empresa Pública de Transporte e Circulação (EPTC) custa <strong>R$ 4,80 por viagem</strong>. Uma pessoa que realiza 44 viagens mensais em dias úteis despende cerca de <strong>R$ 211,20</strong>. Já o gasto com combustível e manutenção veicular para quem depende de carro próprio fica entre R$ 500 e R$ 900 mensais.
          </p>

          <h2 id="simulacao-tres-perfis" class="text-2xl font-bold tracking-tight text-blue-950 sm:text-3xl">
            4. Simulação de orçamento completo: 3 perfis de moradores
          </h2>
          <p>
            Para dar clareza orçamentária a quem está se mudando para a cidade, modelamos 3 cenários de despesa mensal total:
          </p>

          <div class="my-6 overflow-x-auto rounded-2xl border border-slate-200 bg-white shadow-sm">
            <table class="w-full min-w-[620px] text-left text-sm text-slate-700">
              <thead class="border-b border-slate-200 bg-slate-50 text-xs font-bold uppercase tracking-wider text-blue-950">
                <tr>
                  <th class="px-4 py-3.5">Categoria de Gasto</th>
                  <th class="px-4 py-3.5">Perfil 1: Econômico (Solteiro)</th>
                  <th class="px-4 py-3.5">Perfil 2: Médio (Casal)</th>
                  <th class="px-4 py-3.5">Perfil 3: Confortável (Família)</th>
                </tr>
              </thead>
              <tbody class="divide-y divide-slate-100">
                <tr class="hover:bg-slate-50/60">
                  <td class="px-4 py-3 font-semibold text-blue-950">Bairro Típico</td>
                  <td class="px-4 py-3">Centro Histórico / Cidade Baixa</td>
                  <td class="px-4 py-3">Bom Fim / Menino Deus</td>
                  <td class="px-4 py-3">Petrópolis / Moinhos de Vento</td>
                </tr>
                <tr class="hover:bg-slate-50/60">
                  <td class="px-4 py-3 font-semibold text-blue-950">Aluguel + Condomínio + IPTU</td>
                  <td class="px-4 py-3 font-bold text-slate-900">R$ 2.150</td>
                  <td class="px-4 py-3 font-bold text-slate-900">R$ 3.240</td>
                  <td class="px-4 py-3 font-bold text-slate-900">R$ 5.500</td>
                </tr>
                <tr class="hover:bg-slate-50/60">
                  <td class="px-4 py-3 font-semibold text-blue-950">Contas (Luz, Água, Gás, Net)</td>
                  <td class="px-4 py-3">R$ 380</td>
                  <td class="px-4 py-3">R$ 540</td>
                  <td class="px-4 py-3">R$ 850</td>
                </tr>
                <tr class="hover:bg-slate-50/60">
                  <td class="px-4 py-3 font-semibold text-blue-950">Supermercado &amp; Feira</td>
                  <td class="px-4 py-3">R$ 850</td>
                  <td class="px-4 py-3">R$ 1.700</td>
                  <td class="px-4 py-3">R$ 2.800</td>
                </tr>
                <tr class="hover:bg-slate-50/60">
                  <td class="px-4 py-3 font-semibold text-blue-950">Transporte (Ônibus / Carro)</td>
                  <td class="px-4 py-3">R$ 215 (EPTC)</td>
                  <td class="px-4 py-3">R$ 550 (ônibus + apps)</td>
                  <td class="px-4 py-3">R$ 1.100 (carro + seguro)</td>
                </tr>
                <tr class="hover:bg-slate-50/60">
                  <td class="px-4 py-3 font-semibold text-blue-950">Lazer, Farmácia e Extras</td>
                  <td class="px-4 py-3">R$ 350</td>
                  <td class="px-4 py-3">R$ 750</td>
                  <td class="px-4 py-3">R$ 1.600</td>
                </tr>
                <tr class="border-t-2 border-slate-300 bg-slate-50 font-bold">
                  <td class="px-4 py-3.5 text-blue-950">Total Estimado / Mês</td>
                  <td class="px-4 py-3.5 text-brand-orange-hot font-extrabold text-base">R$ 3.945</td>
                  <td class="px-4 py-3.5 text-brand-orange-hot font-extrabold text-base">R$ 6.780</td>
                  <td class="px-4 py-3.5 text-brand-orange-hot font-extrabold text-base">R$ 12.850</td>
                </tr>
              </tbody>
            </table>
          </div>

          <h2 id="estrategias-economia" class="text-2xl font-bold tracking-tight text-blue-950 sm:text-3xl">
            5. Estratégias para equilibrar o orçamento na locação
          </h2>
          <p>
            Para manter o custo de vida sob controle ao alugar em Porto Alegre, três práticas de planejamento financeiro são cruciais:
          </p>
          <ul class="list-disc space-y-2 pl-6">
            <li><strong>Conferência rigorosa da cota condominial:</strong> Jamais pague despesas extraordinárias incluídas no boleto de condomínio (como reformas de fachada ou fundo de reserva), que são de obrigação exclusiva do locador segundo os artigos 22 e 23 da Lei do Inquilinato. Veja nosso guia completo sobre <a href="/blog/quem-paga-iptu-e-taxa-extra-condominio-aluguel" class="font-semibold text-brand-orange underline">quem paga IPTU e taxa extra de condomínio no aluguel</a>.</li>
            <li><strong>Economia na garantia locatícia:</strong> Se você dispõe de reserva de capital, a caução em dinheiro de até 3 aluguéis devolvida com juros de poupança poupa até R$ 3.000 anuais em relação ao seguro fiança não reembolsável. Analise os prós e contras em nosso artigo sobre <a href="/blog/seguro-fianca-ou-caucao-qual-vale-mais-a-pena" class="font-semibold text-brand-orange underline">seguro fiança ou caução: qual vale mais a pena</a>.</li>
            <li><strong>Escolha estratégica de bairro:</strong> Morar a até 15 minutos a pé do trabalho ou universidade economiza mais de R$ 200 mensais em passagens da EPTC e elimina horas perdidas no trânsito. Conheça as melhores opções no guia dos <a href="/blog/melhores-bairros-para-morar-em-porto-alegre" class="font-semibold text-brand-orange underline">melhores bairros para morar em Porto Alegre</a>.</li>
          </ul>
          <p>
            Quer comparar o custo de vida gaúcho com a capital vizinha? Explore também o levantamento dos <a href="/blog/melhores-bairros-para-morar-em-curitiba" class="font-semibold text-brand-orange underline">melhores bairros para morar em Curitiba</a> e a oferta de <a href="/apartamentos-curitiba" class="font-semibold text-brand-orange underline">apartamentos para alugar em Curitiba</a>, onde o aluguel mediano é de R$ 2.600 e o condomínio mediano de R$ 710.
          </p>
          <p>
            E para aprender a negociar valores com proprietários e imobiliárias antes de fechar negócio, leia nossas dicas práticas em <a href="/blog/como-economizar-no-aluguel-e-condominio-apartamento" class="font-semibold text-brand-orange underline">como negociar o valor do aluguel e economizar no condomínio</a>.
          </p>

          <h2 id="perguntas-frequentes" class="text-2xl font-bold tracking-tight text-blue-950 sm:text-3xl">
            6. Perguntas frequentes sobre o custo de vida em Porto Alegre
          </h2>
          <div class="space-y-4 pt-2">
            <details class="group rounded-2xl border border-slate-200 bg-white p-5 transition-colors open:border-orange-500/40">
              <summary class="flex cursor-pointer items-center justify-between font-bold text-blue-950">
                <span>Quanto uma pessoa gasta para morar sozinha em Porto Alegre?</span>
                <svg xmlns="http://www.w3.org/2000/svg" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="transition-transform group-open:rotate-180 text-slate-400"><path d="m6 9 6 6 6-6" /></svg>
              </summary>
              <p class="mt-3 text-sm leading-relaxed text-slate-600">
                Em um padrão econômico morando no Centro Histórico ou na Cidade Baixa (aluguel de R$ 1.600 + condomínio de R$ 420), os gastos mensais totais ficam entre R$ 2.900 e R$ 3.500, incluindo contas de consumo (água, luz, internet), transporte e alimentação básica.
              </p>
            </details>

            <details class="group rounded-2xl border border-slate-200 bg-white p-5 transition-colors open:border-orange-500/40">
              <summary class="flex cursor-pointer items-center justify-between font-bold text-blue-950">
                <span>Qual é o valor mediano do pacote de moradia em Porto Alegre?</span>
                <svg xmlns="http://www.w3.org/2000/svg" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="transition-transform group-open:rotate-180 text-slate-400"><path d="m6 9 6 6 6-6" /></svg>
              </summary>
              <p class="mt-3 text-sm leading-relaxed text-slate-600">
                Considerando o aluguel mediano de R$ 2.500 e o condomínio mediano de R$ 580 apurados pela Toca de Aluguel, somados a R$ 160 de IPTU mensal, o pacote típico de moradia gira em torno de R$ 3.240 por mês.
              </p>
            </details>

            <details class="group rounded-2xl border border-slate-200 bg-white p-5 transition-colors open:border-orange-500/40">
              <summary class="flex cursor-pointer items-center justify-between font-bold text-blue-950">
                <span>Quanto custa o transporte público em Porto Alegre?</span>
                <svg xmlns="http://www.w3.org/2000/svg" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="transition-transform group-open:rotate-180 text-slate-400"><path d="m6 9 6 6 6-6" /></svg>
              </summary>
              <p class="mt-3 text-sm leading-relaxed text-slate-600">
                A tarifa básica de ônibus urbano gerida pela EPTC é de R$ 4,80 por passagem. Para quem utiliza transporte coletivo em dias úteis (ida e volta, 22 dias por mês), o gasto mensal estimado fica em cerca de R$ 211,20.
              </p>
            </details>

            <details class="group rounded-2xl border border-slate-200 bg-white p-5 transition-colors open:border-orange-500/40">
              <summary class="flex cursor-pointer items-center justify-between font-bold text-blue-950">
                <span>Qual é a renda recomendada para alugar um imóvel em Porto Alegre?</span>
                <svg xmlns="http://www.w3.org/2000/svg" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="transition-transform group-open:rotate-180 text-slate-400"><path d="m6 9 6 6 6-6" /></svg>
              </summary>
              <p class="mt-3 text-sm leading-relaxed text-slate-600">
                A regra prudencial do mercado imobiliário e das seguradoras recomenda que os custos totais de moradia não superem 30% da renda bruta familiar. Para o aluguel mediano de R$ 2.500 (pacote total próximo de R$ 3.240), a renda bruta recomendada é de pelo menos R$ 9.700 a R$ 10.000.
              </p>
            </details>
          </div>
        </div>

{AUTHOR_BOX_HTML}
      </article>

{CTA_BOX_HTML}
    </main>
{FOOTER_HTML}
  </body>
</html>"""
    (BLOG_DIR / "custo-de-vida-em-porto-alegre-aluguel-e-contas.html").write_text(html, encoding="utf-8")
    print("Artigo C2-2 gerado com sucesso!")

gerar_artigo_c2_2()
# =====================================================================
# ARTIGO 3: MELHORES BAIRROS PARA MORAR EM CURITIBA
# =====================================================================
def gerar_artigo_c2_3():
    html = f"""<!DOCTYPE html>
<html lang="pt-BR">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <title>Melhores Bairros para Morar em Curitiba: Preços e Onde Alugar | Toca de Aluguel</title>
    <meta
      name="description"
      content="Conheça os melhores bairros para morar em Curitiba: Batel, Bigorrilho, Água Verde, Cabral, Centro e Portão. Dados reais de aluguel mediano, condomínio e mobilidade."
    />
    <meta name="robots" content="index, follow, max-image-preview:large" />
    <meta name="theme-color" content="#0B1F3A" />
    <meta property="og:type" content="article" />
    <meta property="og:locale" content="pt_BR" />
    <meta property="og:site_name" content="Toca de Aluguel" />
    <meta
      property="og:title"
      content="Melhores Bairros para Morar em Curitiba: Preços e Onde Alugar"
    />
    <meta
      property="og:description"
      content="Guia completo dos melhores bairros de Curitiba baseado em dados reais de mercado: aluguel mediano, condomínio, eixos de transporte BRT da URBS e parques."
    />
    <meta
      property="og:image"
      content="https://www.tocadealuguel.com.br/assets/autor-leonardo-puertas.webp"
    />
    <meta property="og:url" content="https://www.tocadealuguel.com.br/blog/melhores-bairros-para-morar-em-curitiba" />
    <meta name="twitter:card" content="summary_large_image" />
    <link rel="canonical" href="https://www.tocadealuguel.com.br/blog/melhores-bairros-para-morar-em-curitiba" />
    <link rel="icon" href="../assets/logo.png" type="image/png" />
    <link rel="apple-touch-icon" href="../assets/logo.png" />
    <link rel="preconnect" href="https://fonts.googleapis.com" />
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
    <link
      href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap"
      rel="stylesheet"
    />
    <link rel="stylesheet" href="../assets/styles.css" />
    <script type="application/ld+json">
      {{
        "@context": "https://schema.org",
        "@graph": [
          {{
            "@type": "RealEstateAgent",
            "@id": "https://www.tocadealuguel.com.br/#organization",
            "name": "Toca de Aluguel",
            "url": "https://www.tocadealuguel.com.br/",
            "logo": "https://www.tocadealuguel.com.br/assets/logo.png",
            "image": "https://www.tocadealuguel.com.br/assets/logo.png",
            "description": "Portal imobiliário focado em dados reais de mercado e análises objetivas de locação residencial no Paraná.",
            "telephone": "+5589959014753",
            "sameAs": ["https://wa.me/5589959014753"]
          }},
          {{
            "@type": "WebSite",
            "@id": "https://www.tocadealuguel.com.br/#website",
            "url": "https://www.tocadealuguel.com.br/",
            "name": "Toca de Aluguel",
            "publisher": {{
              "@id": "https://www.tocadealuguel.com.br/#organization"
            }}
          }},
          {{
            "@type": "Person",
            "@id": "https://www.tocadealuguel.com.br/#author-leonardo-puertas",
            "name": "Leonardo Puertas",
            "jobTitle": "Fundador e Pesquisador de Mercado",
            "url": "https://www.tocadealuguel.com.br/sobre-o-autor",
            "image": "https://www.tocadealuguel.com.br/assets/autor-leonardo-puertas.webp",
            "sameAs": ["https://www.linkedin.com/in/leonardo-puertas-033545444/"],
            "worksFor": {{
              "@id": "https://www.tocadealuguel.com.br/#organization"
            }}
          }},
          {{
            "@type": "BreadcrumbList",
            "@id": "https://www.tocadealuguel.com.br/blog/melhores-bairros-para-morar-em-curitiba#breadcrumb",
            "itemListElement": [
              {{
                "@type": "ListItem",
                "position": 1,
                "name": "Início",
                "item": "https://www.tocadealuguel.com.br/"
              }},
              {{
                "@type": "ListItem",
                "position": 2,
                "name": "Blog",
                "item": "https://www.tocadealuguel.com.br/blog"
              }},
              {{
                "@type": "ListItem",
                "position": 3,
                "name": "Melhores Bairros em Curitiba",
                "item": "https://www.tocadealuguel.com.br/blog/melhores-bairros-para-morar-em-curitiba"
              }}
            ]
          }},
          {{
            "@type": "Article",
            "@id": "https://www.tocadealuguel.com.br/blog/melhores-bairros-para-morar-em-curitiba#article",
            "headline": "Melhores Bairros para Morar em Curitiba: Preços, Perfis e Onde Alugar",
            "description": "Guia detalhado com preços medianos e infraestrutura dos bairros mais valorizados e com melhor custo-benefício de Curitiba.",
            "datePublished": "2026-11-24T10:00:00-03:00",
            "dateModified": "2026-11-24T10:00:00-03:00",
            "mainEntityOfPage": "https://www.tocadealuguel.com.br/blog/melhores-bairros-para-morar-em-curitiba",
            "author": {{
              "@id": "https://www.tocadealuguel.com.br/#author-leonardo-puertas"
            }},
            "publisher": {{
              "@id": "https://www.tocadealuguel.com.br/#organization"
            }},
            "citation": [
              "https://cidades.ibge.gov.br/brasil/pr/curitiba/panorama",
              "https://www.planalto.gov.br/ccivil_03/leis/l8245.htm"
            ]
          }},
          {{
            "@type": "FAQPage",
            "@id": "https://www.tocadealuguel.com.br/blog/melhores-bairros-para-morar-em-curitiba#faq",
            "mainEntity": [
              {{
                "@type": "Question",
                "name": "Qual é o bairro mais nobre para morar em Curitiba?",
                "acceptedAnswer": {{
                  "@type": "Answer",
                  "text": "O Batel é a referência máxima de luxo e sofisticação em Curitiba, com aluguel mediano de R$ 5.500 por mês em nossa amostra, concentrando alta gastronomia, shoppings requintados e edifícios de alto padrão."
                }}
              }},
              {{
                "@type": "Question",
                "name": "Qual é o valor mediano do aluguel de apartamento em Curitiba?",
                "acceptedAnswer": {{
                  "@type": "Answer",
                  "text": "Na amostra representativa analisada pela Toca de Aluguel, o aluguel mediano em Curitiba é de R$ 2.600 por mês, com taxa condominial mediana de R$ 710 e metragem útil de 55 m²."
                }}
              }},
              {{
                "@type": "Question",
                "name": "Quais são os bairros com melhor custo-benefício em Curitiba?",
                "acceptedAnswer": {{
                  "@type": "Answer",
                  "text": "O Centro (aluguel mediano de R$ 2.500 com fácil acesso a pé e conexão total a ônibus) e o Portão (mediana de R$ 2.400 na canaleta do biarticulado) destacam-se como os bairros de melhor equilíbrio entre preço e infraestrutura."
                }}
              }},
              {{
                "@type": "Question",
                "name": "Como funciona o transporte coletivo entre os bairros de Curitiba?",
                "acceptedAnswer": {{
                  "@type": "Answer",
                  "text": "O transporte é estruturado pela URBS em canaletas exclusivas para ônibus expressos biarticulados (BRT) e linhas Interbairros, permitindo integração física em terminais de passageiros sem cobrança de nova passagem."
                }}
              }}
            ]
          }}
        ]
      }}
    </script>
  </head>
  <body class="min-h-screen bg-brand-sand pb-24 font-sans text-slate-700 antialiased selection:bg-orange-500/20 selection:text-brand-navy lg:pb-0">
    <a href="#conteudo" class="sr-only focus:not-sr-only focus:absolute focus:left-4 focus:top-4 focus:z-[60] focus:rounded-lg focus:bg-brand-orange focus:px-4 focus:py-2 focus:text-sm focus:font-semibold focus:text-white">Ir para o conteúdo</a>
{HEADER_HTML}
    <main id="conteudo" class="pt-28 sm:pt-36">
      <nav class="mx-auto max-w-4xl px-4 py-3 sm:px-6" aria-label="Trilha de navegação">
        <ol class="flex items-center gap-2 text-xs text-slate-500">
          <li><a href="/" class="hover:text-brand-orange transition-colors">Início</a></li>
          <li aria-hidden="true">/</li>
          <li><a href="/blog" class="hover:text-brand-orange transition-colors">Blog</a></li>
          <li aria-hidden="true">/</li>
          <li class="font-semibold text-blue-950 truncate" aria-current="page">Melhores bairros de Curitiba</li>
        </ol>
      </nav>

      <article class="mx-auto max-w-4xl px-4 py-6 sm:px-6">
        <header class="space-y-4 border-b border-slate-200/80 pb-8">
          <div class="inline-flex items-center gap-2 rounded-full border border-orange-500/20 bg-orange-50 px-3 py-1 text-xs font-bold uppercase tracking-wider text-brand-orange-hot">
            Guia de Bairros &amp; Onde Morar · Curitiba
          </div>
          <h1 class="text-3xl font-extrabold tracking-[-0.03em] text-blue-950 sm:text-4xl lg:text-5xl lg:leading-[1.12]">
            Melhores Bairros para Morar em Curitiba: Preços, Perfis e Onde Alugar
          </h1>
          <div class="flex flex-wrap items-center gap-3 text-sm text-slate-500">
            <span class="font-medium text-blue-950">Por Leonardo Puertas</span>
            <span aria-hidden="true">·</span>
            <time datetime="2026-11-24" class="text-slate-600">Atualizado em 24 de novembro de 2026</time>
            <span aria-hidden="true">·</span>
            <span>11 min de leitura</span>
          </div>
        </header>

        <div id="resumo-executivo" class="my-8 rounded-3xl border border-blue-950/10 bg-white/80 p-6 shadow-sm sm:p-8">
          <h2 id="resumo-heading" class="text-xs font-bold uppercase tracking-wider text-brand-orange-hot">Resumo Executivo</h2>
          <ul class="mt-4 space-y-2.5 text-sm leading-relaxed text-slate-700">
            <li class="flex items-start gap-2.5">
              <span class="mt-1 flex h-4 w-4 shrink-0 items-center justify-center rounded-full bg-orange-100 text-[10px] font-bold text-brand-orange-hot">✓</span>
              <span>Em Curitiba, o aluguel mediano apurado pela Toca de Aluguel é de <strong>R$ 2.600 por mês</strong>, com condomínio mediano de <strong>R$ 710</strong> e 71% da oferta composta por apartamentos de 1 ou 2 quartos (área mediana de 55 m²).</span>
            </li>
            <li class="flex items-start gap-2.5">
              <span class="mt-1 flex h-4 w-4 shrink-0 items-center justify-center rounded-full bg-orange-100 text-[10px] font-bold text-brand-orange-hot">✓</span>
              <span>Bairros icônicos como <strong>Batel</strong> (R$ 5.500/mês) e <strong>Bigorrilho/Champagnat</strong> (R$ 4.075/mês) representam o alto padrão próximo ao Parque Barigui, enquanto o <strong>Água Verde</strong> (R$ 2.850/mês) é a escolha favorita para moradia familiar equilibrada.</span>
            </li>
            <li class="flex items-start gap-2.5">
              <span class="mt-1 flex h-4 w-4 shrink-0 items-center justify-center rounded-full bg-orange-100 text-[10px] font-bold text-brand-orange-hot">✓</span>
              <span>Para quem busca excelente custo-benefício e mobilidade rápida via canaletas de ônibus da URBS, o <strong>Centro</strong> (R$ 2.500/mês) e o <strong>Portão</strong> (R$ 2.400/mês) são as melhores alternativas de locação residencial.</span>
            </li>
          </ul>
        </div>

        <nav aria-label="Sumário do artigo" class="my-8 rounded-2xl bg-slate-100/70 p-5">
          <p class="text-xs font-bold uppercase tracking-wider text-slate-500">Neste guia de Curitiba:</p>
          <ol class="mt-3 grid gap-2 text-sm sm:grid-cols-2">
            <li><a href="#panorama-curitiba" class="text-slate-700 hover:text-brand-orange transition-colors">1. Panorama do mercado residencial em Curitiba</a></li>
            <li><a href="#tabela-comparativa-curitiba" class="text-slate-700 hover:text-brand-orange transition-colors">2. Comparativo de aluguel por bairro (Tabela)</a></li>
            <li><a href="#bairros-alto-padrao-batel" class="text-slate-700 hover:text-brand-orange transition-colors">3. Batel, Bigorrilho e Água Verde</a></li>
            <li><a href="#bairros-cabral-juveve" class="text-slate-700 hover:text-brand-orange transition-colors">4. Cabral, Juvevê e Cristo Rei</a></li>
            <li><a href="#bairros-centro-portao" class="text-slate-700 hover:text-brand-orange transition-colors">5. Centro e Portão: mobilidade e economia</a></li>
            <li><a href="#transporte-urbs-parques" class="text-slate-700 hover:text-brand-orange transition-colors">6. A rede de transporte da URBS e os parques</a></li>
            <li><a href="#perguntas-frequentes" class="text-slate-700 hover:text-brand-orange transition-colors">7. Perguntas frequentes</a></li>
          </ol>
        </nav>

        <div class="prose max-w-none space-y-6 text-base leading-relaxed text-slate-700 sm:text-lg sm:leading-8">
          <h2 id="panorama-curitiba" class="text-2xl font-bold tracking-tight text-blue-950 sm:text-3xl">
            1. Panorama do mercado de locação residencial em Curitiba
          </h2>
          <p>
            Reconhecida internacionalmente por seu planejamento urbano pioneiro, sustentabilidade e ampla cobertura de áreas verdes, Curitiba reúne cerca de 1,8 milhão de habitantes segundo os dados do <a href="https://cidades.ibge.gov.br/brasil/pr/curitiba/panorama" target="_blank" rel="noopener noreferrer" class="font-semibold text-brand-orange underline">IBGE Cidades</a>. A capital paranaense atrai profissionais qualificados, estudantes universitários e famílias que buscam segurança, transporte de ponta e infraestrutura urbana completa.
          </p>
          <p>
            Nos dados estatísticos apurados na página pilar de <a href="/apartamentos-curitiba" class="font-semibold text-brand-orange underline">apartamentos para alugar em Curitiba</a>, o mercado imobiliário local apresenta características muito bem definidas:
          </p>
          <ul class="list-disc space-y-2 pl-6">
            <li><strong>Aluguel mediano consolidado:</strong> R$ 2.600 por mês (com metade dos anúncios entre R$ 2.000 e R$ 3.700).</li>
            <li><strong>Condomínio mediano:</strong> R$ 710 por mês (ligeiramente superior ao de Porto Alegre devido à maior densidade de portarias 24h e estruturas de lazer completas).</li>
            <li><strong>Área mediana:</strong> 55 m², com 71% de toda a oferta concentrada em tipologias compactas e funcionais de 1 ou 2 quartos.</li>
          </ul>

          <h2 id="tabela-comparativa-curitiba" class="text-2xl font-bold tracking-tight text-blue-950 sm:text-3xl">
            2. Comparativo de aluguel mediano e perfil dos bairros de Curitiba
          </h2>
          <p>
            A tabela abaixo sintetiza a distribuição de preços medianos de locação e condomínio, além das referências urbanas e de transporte coletivo gerenciado pela Urbanização de Curitiba S.A. (URBS):
          </p>

          <div class="my-6 overflow-x-auto rounded-2xl border border-slate-200 bg-white shadow-sm">
            <table class="w-full min-w-[620px] text-left text-sm text-slate-700">
              <thead class="border-b border-slate-200 bg-slate-50 text-xs font-bold uppercase tracking-wider text-blue-950">
                <tr>
                  <th class="px-4 py-3.5">Bairro</th>
                  <th class="px-4 py-3.5">Aluguel Mediano</th>
                  <th class="px-4 py-3.5">Condomínio Típico</th>
                  <th class="px-4 py-3.5">Perfil de Morador</th>
                  <th class="px-4 py-3.5">Parques e Vias Principais</th>
                </tr>
              </thead>
              <tbody class="divide-y divide-slate-100">
                <tr class="hover:bg-slate-50/60">
                  <td class="px-4 py-3 font-semibold text-blue-950">Centro</td>
                  <td class="px-4 py-3 font-bold text-slate-900">R$ 2.500/mês</td>
                  <td class="px-4 py-3">R$ 480 a R$ 680</td>
                  <td class="px-4 py-3">Estudantes da UFPR, profissionais</td>
                  <td class="px-4 py-3">Rua XV de Novembro, Praça Santos Andrade</td>
                </tr>
                <tr class="hover:bg-slate-50/60">
                  <td class="px-4 py-3 font-semibold text-blue-950">Batel</td>
                  <td class="px-4 py-3 font-bold text-slate-900">R$ 5.500/mês</td>
                  <td class="px-4 py-3">R$ 1.100 a R$ 2.200</td>
                  <td class="px-4 py-3">Alto padrão, empresários, médicos</td>
                  <td class="px-4 py-3">Pátio Batel, Praça da Espanha, Av. Batel</td>
                </tr>
                <tr class="hover:bg-slate-50/60">
                  <td class="px-4 py-3 font-semibold text-blue-950">Água Verde</td>
                  <td class="px-4 py-3 font-bold text-slate-900">R$ 2.850/mês</td>
                  <td class="px-4 py-3">R$ 620 a R$ 850</td>
                  <td class="px-4 py-3">Famílias, casais, servidores</td>
                  <td class="px-4 py-3">Praça do Japão, Av. República Argentina</td>
                </tr>
                <tr class="hover:bg-slate-50/60">
                  <td class="px-4 py-3 font-semibold text-blue-950">Bigorrilho (Champagnat)</td>
                  <td class="px-4 py-3 font-bold text-slate-900">R$ 4.075/mês</td>
                  <td class="px-4 py-3">R$ 800 a R$ 1.400</td>
                  <td class="px-4 py-3">Executivos, quem busca vida ao ar livre</td>
                  <td class="px-4 py-3">Parque Barigui, Alameda Princesa Izabel</td>
                </tr>
                <tr class="hover:bg-slate-50/60">
                  <td class="px-4 py-3 font-semibold text-blue-950">Cristo Rei / Jardim Botânico</td>
                  <td class="px-4 py-3 font-bold text-slate-900">R$ 3.000/mês</td>
                  <td class="px-4 py-3">R$ 580 a R$ 780</td>
                  <td class="px-4 py-3">Universitários da UFPR/PUCPR, casais</td>
                  <td class="px-4 py-3">Jardim Botânico de Curitiba, Rua Schiller</td>
                </tr>
                <tr class="hover:bg-slate-50/60">
                  <td class="px-4 py-3 font-semibold text-blue-950">Portão</td>
                  <td class="px-4 py-3 font-bold text-slate-900">R$ 2.400/mês</td>
                  <td class="px-4 py-3">R$ 520 a R$ 700</td>
                  <td class="px-4 py-3">Excelente custo-benefício, famílias</td>
                  <td class="px-4 py-3">Terminal Portão, Shopping Palladium</td>
                </tr>
                <tr class="hover:bg-slate-50/60">
                  <td class="px-4 py-3 font-semibold text-blue-950">Cabral / Juvevê</td>
                  <td class="px-4 py-3 font-bold text-slate-900">R$ 3.400/mês</td>
                  <td class="px-4 py-3">R$ 750 a R$ 1.100</td>
                  <td class="px-4 py-3">Gastronomia, tranquilidade residencial</td>
                  <td class="px-4 py-3">Graciosa Country Club, Av. Munhoz da Rocha</td>
                </tr>
                <tr class="hover:bg-slate-50/60">
                  <td class="px-4 py-3 font-semibold text-blue-950">Novo Mundo / Cajuru</td>
                  <td class="px-4 py-3 font-bold text-slate-900">R$ 1.950 a R$ 2.050</td>
                  <td class="px-4 py-3">R$ 380 a R$ 520</td>
                  <td class="px-4 py-3">Primeiro aluguel, jovens casais</td>
                  <td class="px-4 py-3">Terminal Capão Raso, BR-116</td>
                </tr>
              </tbody>
            </table>
          </div>

          <h2 id="bairros-alto-padrao-batel" class="text-2xl font-bold tracking-tight text-blue-950 sm:text-3xl">
            3. Batel, Bigorrilho (Champagnat) e Água Verde: o trio mais desejado
          </h2>
          <p>
            Na Zona Oeste e Centro-Sul de Curitiba, três bairros dominam a preferência de quem procura padrão refinado e vida urbana completa:
          </p>
          <p>
            O <strong>Batel</strong> é sinônimo de sofisticação. Com o aluguel mediano atingindo R$ 5.500 por mês, o bairro concentra restaurantes estrelados, hotéis internacionais, shoppings icônicos como o Pátio Batel e o Shopping Crystal, e a arborizada Praça da Espanha, palco da feira de antiguidades e de bistrôs badalados.
          </p>
          <p>
            O <strong>Bigorrilho (Champagnat)</strong> destaca-se pela impressionante concentração de edifícios residenciais modernos ao longo da canaleta da Rua Padre Anchieta. O grande atrativo do bairro é a proximidade imediata com o Parque Barigui, o refúgio verde mais frequentado da cidade para corridas, caminhadas e contemplação das famosas capivaras curitibanas.
          </p>
          <p>
            O <strong>Água Verde</strong> combina perfeitamente a atmosfera de bairro familiar acolhedor com excelente vida comercial. Ao redor da Praça do Japão, com suas cerejeiras e lago de carpas, encontram-se apartamentos espaçosos de 2 e 3 quartos com condomínios organizados e aluguel mediano perto de R$ 2.850.
          </p>

          <h2 id="bairros-cabral-juveve" class="text-2xl font-bold tracking-tight text-blue-950 sm:text-3xl">
            4. Cabral, Juvevê e Cristo Rei: tranquilidade e pólo gastronômico
          </h2>
          <p>
            Na Zona Norte, o eixo <strong>Cabral / Juvevê</strong> é conhecido pela tranquilidade de suas ruas residenciais e pela alta gastronomia. Com feiras de rua conceituadas, padarias artesanais e proximidade com o Museu Oscar Niemeyer (MON) e o Graciosa Country Club, o bairro atrai médicos, juízes e executivos.
          </p>
          <p>
            A leste do Centro, o <strong>Cristo Rei</strong> e o <strong>Jardim Botânico</strong> oferecem localização estratégica: estão ao lado do Campus Jardim Botânico da UFPR, do Hospital Marcelino Champagnat e da Rodoferroviária de Curitiba. A vista permanente para a icônica estufa de metal do Jardim Botânico valoriza os novos condomínios da região.
          </p>

          <h2 id="bairros-centro-portao" class="text-2xl font-bold tracking-tight text-blue-950 sm:text-3xl">
            5. Centro e Portão: onde alugar com melhor custo-benefício
          </h2>
          <p>
            Nem só de alto padrão vive Curitiba. Quem busca economia sem abrir mão da comodidade urbana encontra no Centro e no Portão as escolhas mais inteligentes:
          </p>
          <ul class="list-disc space-y-2 pl-6">
            <li><strong>Centro de Curitiba:</strong> Com aluguel mediano de R$ 2.500 (e estúdios compactos a partir de R$ 1.600), viver no Centro permite circular a pé pela Rua XV de Novembro (Calçadão das Flores), estudar nos prédios históricos da UFPR na Praça Santos Andrade e acessar todos os ônibus nos terminais da Praça Rui Barbosa e Praça Tiradentes.</li>
            <li><strong>Portão:</strong> Na Zona Sul, cortado pela canaleta da Avenida República Argentina e pela rápida Guilherme Pugsley, o Portão é um polo comercial autossuficiente com os shoppings Palladium e Ventura, hipermercados e aluguel mediano de R$ 2.400 para apartamentos de 2 quartos.</li>
          </ul>

          <h2 id="transporte-urbs-parques" class="text-2xl font-bold tracking-tight text-blue-950 sm:text-3xl">
            6. A rede de transporte da URBS e os parques de Curitiba
          </h2>
          <p>
            O diferencial de morar em Curitiba é a integração metropolitana operada pela URBS. As canaletas exclusivas dos ônibus expressos (vermelhos e biarticulados) garantem deslocamentos rápidos e previsíveis entre os bairros e os terminais de integração. A linha Circular Centro e os ônibus Ligeirinho (prateados) complementam a malha de alta velocidade com poucas paradas.
          </p>
          <p>
            Além disso, os mais de 30 parques e bosques municipais (Barigui, Tingui, Tanguá, São Lourenço e Bosque do Papa) proporcionam aos moradores contato constante com a natureza, contribuindo decisivamente para a alta pontuação de qualidade de vida da capital.
          </p>
          <p>
            Para quem deseja comparar os mercados das capitais sulistas, consulte também nosso guia dos <a href="/blog/melhores-bairros-para-morar-em-porto-alegre" class="font-semibold text-brand-orange underline">melhores bairros para morar em Porto Alegre</a> e o levantamento de <a href="/apartamentos-porto-alegre" class="font-semibold text-brand-orange underline">apartamentos para alugar em Porto Alegre</a>, onde o aluguel mediano é de R$ 2.500.
          </p>
          <p>
            Antes de assinar o contrato no Paraná, entenda as opções de garantias em <a href="/blog/alugar-apartamento-sem-fiador-como-funciona" class="font-semibold text-brand-orange underline">como alugar apartamento sem fiador</a>, o comparativo entre <a href="/blog/seguro-fianca-ou-caucao-qual-vale-mais-a-pena" class="font-semibold text-brand-orange underline">seguro fiança ou caução</a> e as técnicas de <a href="/blog/como-economizar-no-aluguel-e-condominio-apartamento" class="font-semibold text-brand-orange underline">como negociar o valor do aluguel e condomínio</a>.
          </p>

          <h2 id="perguntas-frequentes" class="text-2xl font-bold tracking-tight text-blue-950 sm:text-3xl">
            7. Perguntas frequentes sobre os melhores bairros de Curitiba
          </h2>
          <div class="space-y-4 pt-2">
            <details class="group rounded-2xl border border-slate-200 bg-white p-5 transition-colors open:border-orange-500/40">
              <summary class="flex cursor-pointer items-center justify-between font-bold text-blue-950">
                <span>Qual é o bairro mais nobre para morar em Curitiba?</span>
                <svg xmlns="http://www.w3.org/2000/svg" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="transition-transform group-open:rotate-180 text-slate-400"><path d="m6 9 6 6 6-6" /></svg>
              </summary>
              <p class="mt-3 text-sm leading-relaxed text-slate-600">
                O Batel é a referência máxima de luxo e sofisticação em Curitiba, com aluguel mediano de R$ 5.500 por mês em nossa amostra, concentrando alta gastronomia, shoppings requintados e edifícios de alto padrão.
              </p>
            </details>

            <details class="group rounded-2xl border border-slate-200 bg-white p-5 transition-colors open:border-orange-500/40">
              <summary class="flex cursor-pointer items-center justify-between font-bold text-blue-950">
                <span>Qual é o valor mediano do aluguel de apartamento em Curitiba?</span>
                <svg xmlns="http://www.w3.org/2000/svg" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="transition-transform group-open:rotate-180 text-slate-400"><path d="m6 9 6 6 6-6" /></svg>
              </summary>
              <p class="mt-3 text-sm leading-relaxed text-slate-600">
                Na amostra representativa analisada pela Toca de Aluguel, o aluguel mediano em Curitiba é de R$ 2.600 por mês, com taxa condominial mediana de R$ 710 e metragem útil de 55 m².
              </p>
            </details>

            <details class="group rounded-2xl border border-slate-200 bg-white p-5 transition-colors open:border-orange-500/40">
              <summary class="flex cursor-pointer items-center justify-between font-bold text-blue-950">
                <span>Quais são os bairros com melhor custo-benefício em Curitiba?</span>
                <svg xmlns="http://www.w3.org/2000/svg" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="transition-transform group-open:rotate-180 text-slate-400"><path d="m6 9 6 6 6-6" /></svg>
              </summary>
              <p class="mt-3 text-sm leading-relaxed text-slate-600">
                O Centro (aluguel mediano de R$ 2.500 com fácil acesso a pé e conexão total a ônibus) e o Portão (mediana de R$ 2.400 na canaleta do biarticulado) destacam-se como os bairros de melhor equilíbrio entre preço e infraestrutura.
              </p>
            </details>

            <details class="group rounded-2xl border border-slate-200 bg-white p-5 transition-colors open:border-orange-500/40">
              <summary class="flex cursor-pointer items-center justify-between font-bold text-blue-950">
                <span>Como funciona o transporte coletivo entre os bairros de Curitiba?</span>
                <svg xmlns="http://www.w3.org/2000/svg" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="transition-transform group-open:rotate-180 text-slate-400"><path d="m6 9 6 6 6-6" /></svg>
              </summary>
              <p class="mt-3 text-sm leading-relaxed text-slate-600">
                O transporte é estruturado pela URBS em canaletas exclusivas para ônibus expressos biarticulados (BRT) e linhas Interbairros, permitindo integração física em terminais de passageiros sem cobrança de nova passagem.
              </p>
            </details>
          </div>
        </div>

{AUTHOR_BOX_HTML}
      </article>

{CTA_BOX_HTML}
    </main>
{FOOTER_HTML}
  </body>
</html>"""
    (BLOG_DIR / "melhores-bairros-para-morar-em-curitiba.html").write_text(html, encoding="utf-8")
    print("Artigo C2-3 gerado com sucesso!")

gerar_artigo_c2_3()
# =====================================================================
# ARTIGO 4: ONDE MORAR PERTO DA UFRGS OU PUCRS
# =====================================================================
def gerar_artigo_c2_4():
    html = f"""<!DOCTYPE html>
<html lang="pt-BR">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <title>Onde Morar Perto da UFRGS e PUCRS em Porto Alegre | Toca de Aluguel</title>
    <meta
      name="description"
      content="Guia completo de onde morar perto da UFRGS (Campus Centro e Vale) e PUCRS: melhores bairros para estudantes, valores de aluguel, linhas de ônibus e divisão de apê."
    />
    <meta name="robots" content="index, follow, max-image-preview:large" />
    <meta name="theme-color" content="#0B1F3A" />
    <meta property="og:type" content="article" />
    <meta property="og:locale" content="pt_BR" />
    <meta property="og:site_name" content="Toca de Aluguel" />
    <meta
      property="og:title"
      content="Onde Morar Perto da UFRGS e PUCRS em Porto Alegre"
    />
    <meta
      property="og:description"
      content="Descubra os melhores bairros universitários de Porto Alegre: Centro Histórico, Bom Fim, Cidade Baixa, Jardim Botânico e Partenon. Valores reais de aluguel e rotas."
    />
    <meta
      property="og:image"
      content="https://www.tocadealuguel.com.br/assets/autor-leonardo-puertas.webp"
    />
    <meta property="og:url" content="https://www.tocadealuguel.com.br/blog/morar-perto-da-ufrgs-ou-pucrs-bairros-estudantes" />
    <meta name="twitter:card" content="summary_large_image" />
    <link rel="canonical" href="https://www.tocadealuguel.com.br/blog/morar-perto-da-ufrgs-ou-pucrs-bairros-estudantes" />
    <link rel="icon" href="../assets/logo.png" type="image/png" />
    <link rel="apple-touch-icon" href="../assets/logo.png" />
    <link rel="preconnect" href="https://fonts.googleapis.com" />
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
    <link
      href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap"
      rel="stylesheet"
    />
    <link rel="stylesheet" href="../assets/styles.css" />
    <script type="application/ld+json">
      {{
        "@context": "https://schema.org",
        "@graph": [
          {{
            "@type": "RealEstateAgent",
            "@id": "https://www.tocadealuguel.com.br/#organization",
            "name": "Toca de Aluguel",
            "url": "https://www.tocadealuguel.com.br/",
            "logo": "https://www.tocadealuguel.com.br/assets/logo.png",
            "image": "https://www.tocadealuguel.com.br/assets/logo.png",
            "description": "Portal imobiliário com foco em dados reais do mercado de locação residencial no Sul.",
            "telephone": "+5589959014753",
            "sameAs": ["https://wa.me/5589959014753"]
          }},
          {{
            "@type": "WebSite",
            "@id": "https://www.tocadealuguel.com.br/#website",
            "url": "https://www.tocadealuguel.com.br/",
            "name": "Toca de Aluguel",
            "publisher": {{
              "@id": "https://www.tocadealuguel.com.br/#organization"
            }}
          }},
          {{
            "@type": "Person",
            "@id": "https://www.tocadealuguel.com.br/#author-leonardo-puertas",
            "name": "Leonardo Puertas",
            "jobTitle": "Fundador e Pesquisador de Mercado",
            "url": "https://www.tocadealuguel.com.br/sobre-o-autor",
            "image": "https://www.tocadealuguel.com.br/assets/autor-leonardo-puertas.webp",
            "sameAs": ["https://www.linkedin.com/in/leonardo-puertas-033545444/"],
            "worksFor": {{
              "@id": "https://www.tocadealuguel.com.br/#organization"
            }}
          }},
          {{
            "@type": "BreadcrumbList",
            "@id": "https://www.tocadealuguel.com.br/blog/morar-perto-da-ufrgs-ou-pucrs-bairros-estudantes#breadcrumb",
            "itemListElement": [
              {{
                "@type": "ListItem",
                "position": 1,
                "name": "Início",
                "item": "https://www.tocadealuguel.com.br/"
              }},
              {{
                "@type": "ListItem",
                "position": 2,
                "name": "Blog",
                "item": "https://www.tocadealuguel.com.br/blog"
              }},
              {{
                "@type": "ListItem",
                "position": 3,
                "name": "Onde Morar Perto da UFRGS e PUCRS",
                "item": "https://www.tocadealuguel.com.br/blog/morar-perto-da-ufrgs-ou-pucrs-bairros-estudantes"
              }}
            ]
          }},
          {{
            "@type": "Article",
            "@id": "https://www.tocadealuguel.com.br/blog/morar-perto-da-ufrgs-ou-pucrs-bairros-estudantes#article",
            "headline": "Onde Morar Perto da UFRGS e PUCRS em Porto Alegre: Melhores Bairros para Estudantes",
            "description": "Guia prático para universitários: bairros mais próximos, valores de aluguel mediano, linhas de ônibus da EPTC e dicas para dividir apartamento.",
            "datePublished": "2026-11-24T10:00:00-03:00",
            "dateModified": "2026-11-24T10:00:00-03:00",
            "mainEntityOfPage": "https://www.tocadealuguel.com.br/blog/morar-perto-da-ufrgs-ou-pucrs-bairros-estudantes",
            "author": {{
              "@id": "https://www.tocadealuguel.com.br/#author-leonardo-puertas"
            }},
            "publisher": {{
              "@id": "https://www.tocadealuguel.com.br/#organization"
            }},
            "citation": [
              "https://cidades.ibge.gov.br/brasil/rs/porto-alegre/panorama",
              "https://www.planalto.gov.br/ccivil_03/leis/l8245.htm"
            ]
          }},
          {{
            "@type": "FAQPage",
            "@id": "https://www.tocadealuguel.com.br/blog/morar-perto-da-ufrgs-ou-pucrs-bairros-estudantes#faq",
            "mainEntity": [
              {{
                "@type": "Question",
                "name": "Qual é o melhor bairro para quem estuda na UFRGS Campus Centro?",
                "acceptedAnswer": {{
                  "@type": "Answer",
                  "text": "O Bom Fim, a Cidade Baixa e o Centro Histórico são as opções ideais, situados a poucos minutos de caminhada dos prédios de Direito, Economia, Engenharia e Arquitetura, com aluguel mediano em torno de R$ 1.600 a R$ 1.950."
                }}
              }},
              {{
                "@type": "Question",
                "name": "Onde morar para quem estuda na UFRGS Campus do Vale?",
                "acceptedAnswer": {{
                  "@type": "Answer",
                  "text": "Os bairros Santana, Partenon e Jardim Botânico oferecem a melhor logística de transporte para o Campus do Vale via Avenida Bento Gonçalves e Avenida Ipiranga, onde circulam linhas expressas e diretas da EPTC como o D43 Universitária e o T8."
                }}
              }},
              {{
                "@type": "Question",
                "name": "Qual é o melhor bairro para estudantes da PUCRS?",
                "acceptedAnswer": {{
                  "@type": "Answer",
                  "text": "O Jardim Botânico e o Partenon são os bairros vizinhos imediatos ao campus central da PUCRS na Avenida Ipiranga, com aluguel de apartamentos entre R$ 1.500 e R$ 2.500 e ampla oferta de serviços para estudantes."
                }}
              }},
              {{
                "@type": "Question",
                "name": "É possível alugar apartamento universitário sem fiador em Porto Alegre?",
                "acceptedAnswer": {{
                  "@type": "Answer",
                  "text": "Sim. A maioria das imobiliárias e corretores parceiros aceita caução em dinheiro de até 3 aluguéis ou seguro fiança parcelado mês a mês, sendo também comum a comprovação de renda em conjunto por pais ou cotitulares no contrato de locação."
                }}
              }}
            ]
          }}
        ]
      }}
    </script>
  </head>
  <body class="min-h-screen bg-brand-sand pb-24 font-sans text-slate-700 antialiased selection:bg-orange-500/20 selection:text-brand-navy lg:pb-0">
    <a href="#conteudo" class="sr-only focus:not-sr-only focus:absolute focus:left-4 focus:top-4 focus:z-[60] focus:rounded-lg focus:bg-brand-orange focus:px-4 focus:py-2 focus:text-sm focus:font-semibold focus:text-white">Ir para o conteúdo</a>
{HEADER_HTML}
    <main id="conteudo" class="pt-28 sm:pt-36">
      <nav class="mx-auto max-w-4xl px-4 py-3 sm:px-6" aria-label="Trilha de navegação">
        <ol class="flex items-center gap-2 text-xs text-slate-500">
          <li><a href="/" class="hover:text-brand-orange transition-colors">Início</a></li>
          <li aria-hidden="true">/</li>
          <li><a href="/blog" class="hover:text-brand-orange transition-colors">Blog</a></li>
          <li aria-hidden="true">/</li>
          <li class="font-semibold text-blue-950 truncate" aria-current="page">Onde morar perto da UFRGS e PUCRS</li>
        </ol>
      </nav>

      <article class="mx-auto max-w-4xl px-4 py-6 sm:px-6">
        <header class="space-y-4 border-b border-slate-200/80 pb-8">
          <div class="inline-flex items-center gap-2 rounded-full border border-orange-500/20 bg-orange-50 px-3 py-1 text-xs font-bold uppercase tracking-wider text-brand-orange-hot">
            Moradia Estudantil &amp; Universitária · Porto Alegre
          </div>
          <h1 class="text-3xl font-extrabold tracking-[-0.03em] text-blue-950 sm:text-4xl lg:text-5xl lg:leading-[1.12]">
            Onde Morar Perto da UFRGS e PUCRS em Porto Alegre: Melhores Bairros para Estudantes
          </h1>
          <div class="flex flex-wrap items-center gap-3 text-sm text-slate-500">
            <span class="font-medium text-blue-950">Por Leonardo Puertas</span>
            <span aria-hidden="true">·</span>
            <time datetime="2026-11-24" class="text-slate-600">Atualizado em 24 de novembro de 2026</time>
            <span aria-hidden="true">·</span>
            <span>10 min de leitura</span>
          </div>
        </header>

        <div id="resumo-executivo" class="my-8 rounded-3xl border border-blue-950/10 bg-white/80 p-6 shadow-sm sm:p-8">
          <h2 id="resumo-heading" class="text-xs font-bold uppercase tracking-wider text-brand-orange-hot">Resumo Executivo</h2>
          <ul class="mt-4 space-y-2.5 text-sm leading-relaxed text-slate-700">
            <li class="flex items-start gap-2.5">
              <span class="mt-1 flex h-4 w-4 shrink-0 items-center justify-center rounded-full bg-orange-100 text-[10px] font-bold text-brand-orange-hot">✓</span>
              <span>A localização ideal para o estudante em Porto Alegre depende fundamentalmente do campus: o <strong>Campus Centro da UFRGS</strong> fica encostado no Bom Fim e na Cidade Baixa, enquanto o <strong>Campus do Vale</strong> e a <strong>PUCRS</strong> demandam bairros nos eixos da Ipiranga e Bento Gonçalves.</span>
            </li>
            <li class="flex items-start gap-2.5">
              <span class="mt-1 flex h-4 w-4 shrink-0 items-center justify-center rounded-full bg-orange-100 text-[10px] font-bold text-brand-orange-hot">✓</span>
              <span>Na amostra da Toca de Aluguel, bairros universitários tradicionais como <strong>Centro Histórico</strong> e <strong>Cidade Baixa</strong> têm valor mediano de <strong>R$ 1.600</strong>, e o <strong>Jardim Botânico</strong> varia entre <strong>R$ 1.500 e R$ 2.500</strong>.</span>
            </li>
            <li class="flex items-start gap-2.5">
              <span class="mt-1 flex h-4 w-4 shrink-0 items-center justify-center rounded-full bg-orange-100 text-[10px] font-bold text-brand-orange-hot">✓</span>
              <span>Dividir um apartamento de 2 quartos (aluguel mediano de R$ 2.450 a R$ 2.800) reduz o custo individual para cerca de R$ 1.200 a R$ 1.500 com condomínio incluso.</span>
            </li>
          </ul>
        </div>

        <nav aria-label="Sumário do artigo" class="my-8 rounded-2xl bg-slate-100/70 p-5">
          <p class="text-xs font-bold uppercase tracking-wider text-slate-500">Neste guia universitário:</p>
          <ol class="mt-3 grid gap-2 text-sm sm:grid-cols-2">
            <li><a href="#mapa-dos-campi" class="text-slate-700 hover:text-brand-orange transition-colors">1. O mapa dos campi da UFRGS e PUCRS</a></li>
            <li><a href="#tabela-bairros-estudantes" class="text-slate-700 hover:text-brand-orange transition-colors">2. Comparativo de bairros universitários (Tabela)</a></li>
            <li><a href="#ufrgs-centro-bairros" class="text-slate-700 hover:text-brand-orange transition-colors">3. Onde morar para a UFRGS Campus Centro</a></li>
            <li><a href="#ufrgs-vale-e-pucrs" class="text-slate-700 hover:text-brand-orange transition-colors">4. Onde morar para o Campus do Vale e PUCRS</a></li>
            <li><a href="#dividir-apartamento-dicas" class="text-slate-700 hover:text-brand-orange transition-colors">5. Dicas para dividir apê e garantias de contrato</a></li>
            <li><a href="#perguntas-frequentes" class="text-slate-700 hover:text-brand-orange transition-colors">6. Perguntas frequentes</a></li>
          </ol>
        </nav>

        <div class="prose max-w-none space-y-6 text-base leading-relaxed text-slate-700 sm:text-lg sm:leading-8">
          <h2 id="mapa-dos-campi" class="text-2xl font-bold tracking-tight text-blue-950 sm:text-3xl">
            1. O mapa dos campi universitários de Porto Alegre
          </h2>
          <p>
            Porto Alegre é um dos polos acadêmicos mais prestigiados do Brasil. A Universidade Federal do Rio Grande do Sul (UFRGS) e a Pontifícia Universidade Católica do Rio Grande do Sul (PUCRS) atraem anualmente milhares de novos estudantes de todo o país e do interior gaúcho.
          </p>
          <p>
            Entretanto, o maior erro do calouro é alugar um imóvel sem conhecer a geografia dos campi:
          </p>
          <ul class="list-disc space-y-2 pl-6">
            <li><strong>UFRGS Campus Centro:</strong> Abriga as faculdades de Direito, Engenharia, Economia, Arquitetura e Urbanismo, e Educação. Localizado entre a Avenida Osvaldo Aranha e a Rua Sarmento Leite, ao lado do Parque Farroupilha (Redenção).</li>
            <li><strong>UFRGS Campus Saúde / ESEFID:</strong> Abriga Medicina, Odontologia, Enfermagem e Farmácia (próximos ao Hospital de Clínicas e ao bairro Santana), enquanto a Educação Física fica no Jardim Botânico.</li>
            <li><strong>UFRGS Campus do Vale:</strong> Situado no limite entre Porto Alegre e Viamão (Avenida Bento Gonçalves), abriga os institutos de Informática, Letras, Biociências, Geociências, Agronomia e Química.</li>
            <li><strong>PUCRS Campus Central:</strong> Enorme complexo universitário e tecnológico (Tecnopuc) concentrado na Avenida Ipiranga, no bairro Partenon/Jardim Botânico.</li>
          </ul>

          <h2 id="tabela-bairros-estudantes" class="text-2xl font-bold tracking-tight text-blue-950 sm:text-3xl">
            2. Comparativo de bairros universitários: preços e tempo de deslocamento (Tabela)
          </h2>
          <p>
            A tabela abaixo cruza os bairros mais procurados por estudantes com os preços apurados na amostra da Toca de Aluguel e o tempo médio de viagem até cada campus:
          </p>

          <div class="my-6 overflow-x-auto rounded-2xl border border-slate-200 bg-white shadow-sm">
            <table class="w-full min-w-[620px] text-left text-sm text-slate-700">
              <thead class="border-b border-slate-200 bg-slate-50 text-xs font-bold uppercase tracking-wider text-blue-950">
                <tr>
                  <th class="px-4 py-3.5">Bairro</th>
                  <th class="px-4 py-3.5">Aluguel Kitnet/1Q</th>
                  <th class="px-4 py-3.5">2 Quartos (Dividir)</th>
                  <th class="px-4 py-3.5">Tempo p/ UFRGS Centro</th>
                  <th class="px-4 py-3.5">Tempo p/ Campus Vale / PUCRS</th>
                </tr>
              </thead>
              <tbody class="divide-y divide-slate-100">
                <tr class="hover:bg-slate-50/60">
                  <td class="px-4 py-3 font-semibold text-blue-950">Centro Histórico</td>
                  <td class="px-4 py-3 font-bold text-slate-900">R$ 1.200 a R$ 1.600</td>
                  <td class="px-4 py-3">R$ 2.100 a R$ 2.500</td>
                  <td class="px-4 py-3 text-emerald-700 font-semibold">5 a 15 min a pé</td>
                  <td class="px-4 py-3">35 a 45 min (ônibus direto D43/T8)</td>
                </tr>
                <tr class="hover:bg-slate-50/60">
                  <td class="px-4 py-3 font-semibold text-blue-950">Cidade Baixa</td>
                  <td class="px-4 py-3 font-bold text-slate-900">R$ 1.400 a R$ 1.750</td>
                  <td class="px-4 py-3">R$ 2.200 a R$ 2.700</td>
                  <td class="px-4 py-3 text-emerald-700 font-semibold">10 a 20 min a pé</td>
                  <td class="px-4 py-3">30 a 40 min (EPTC linhas T1/T5)</td>
                </tr>
                <tr class="hover:bg-slate-50/60">
                  <td class="px-4 py-3 font-semibold text-blue-950">Bom Fim</td>
                  <td class="px-4 py-3 font-bold text-slate-900">R$ 1.600 a R$ 2.100</td>
                  <td class="px-4 py-3">R$ 2.600 a R$ 3.200</td>
                  <td class="px-4 py-3 text-emerald-700 font-semibold">5 a 10 min a pé</td>
                  <td class="px-4 py-3">35 a 45 min (T5 / Protásio)</td>
                </tr>
                <tr class="hover:bg-slate-50/60">
                  <td class="px-4 py-3 font-semibold text-blue-950">Santana</td>
                  <td class="px-4 py-3 font-bold text-slate-900">R$ 1.400 a R$ 1.800</td>
                  <td class="px-4 py-3">R$ 2.200 a R$ 2.600</td>
                  <td class="px-4 py-3">15 a 20 min (ônibus/bike)</td>
                  <td class="px-4 py-3 text-emerald-700 font-semibold">20 a 25 min (PUCRS / Vale)</td>
                </tr>
                <tr class="hover:bg-slate-50/60">
                  <td class="px-4 py-3 font-semibold text-blue-950">Jardim Botânico</td>
                  <td class="px-4 py-3 font-bold text-slate-900">R$ 1.500 a R$ 2.200</td>
                  <td class="px-4 py-3">R$ 2.400 a R$ 3.000</td>
                  <td class="px-4 py-3">25 a 30 min (corredor Ipiranga)</td>
                  <td class="px-4 py-3 text-emerald-700 font-semibold">5 a 15 min (a pé p/ PUCRS)</td>
                </tr>
                <tr class="hover:bg-slate-50/60">
                  <td class="px-4 py-3 font-semibold text-blue-950">Partenon</td>
                  <td class="px-4 py-3 font-bold text-slate-900">R$ 1.100 a R$ 1.500</td>
                  <td class="px-4 py-3">R$ 1.800 a R$ 2.300</td>
                  <td class="px-4 py-3">30 a 35 min (Bento Gonçalves)</td>
                  <td class="px-4 py-3 text-emerald-700 font-semibold">10 a 20 min (PUCRS / Vale)</td>
                </tr>
              </tbody>
            </table>
          </div>

          <h2 id="ufrgs-centro-bairros" class="text-2xl font-bold tracking-tight text-blue-950 sm:text-3xl">
            3. Onde morar para estudar na UFRGS Campus Centro
          </h2>
          <p>
            Para os cursos instalados no Centro (como Direito, Engenharia e Economia), o tripé <strong>Bom Fim, Cidade Baixa e Centro Histórico</strong> é a escolha soberana:
          </p>
          <ul class="list-disc space-y-2 pl-6">
            <li><strong>Bom Fim:</strong> É o bairro preferido de estudantes e professores. Arborizado, repleto de livrarias, cafés com mesas na calçada e ao lado do Parque Farroupilha, permite ir às aulas a pé e almoçar no Restaurante Universitário (RU) da UFRGS.</li>
            <li><strong>Cidade Baixa:</strong> Conhecida pela vida cultural intensa e pelo custo acessível de quitinetes com aluguel mediano de cerca de R$ 1.600, atrai estudantes que desejam conciliar estudo e intensa vida social e noturna.</li>
            <li><strong>Centro Histórico:</strong> Proporciona economia máxima no aluguel e elimina custos de transporte. Para conhecer todas as nuances da região, confira o guia dos <a href="/blog/melhores-bairros-para-morar-em-porto-alegre" class="font-semibold text-brand-orange underline">melhores bairros para morar em Porto Alegre</a>.</li>
          </ul>

          <h2 id="ufrgs-vale-e-pucrs" class="text-2xl font-bold tracking-tight text-blue-950 sm:text-3xl">
            4. Onde morar para o Campus do Vale (UFRGS) e PUCRS
          </h2>
          <p>
            Os estudantes da PUCRS ou dos institutos do Campus do Vale enfrentam outro desafio: esses polos estão afastados do Centro tradicional. Viver na Zona Leste é a estratégia mais recomendada:
          </p>
          <p>
            O <strong>Jardim Botânico</strong> e o <strong>Partenon</strong> são perfeitos para quem estuda na PUCRS. É possível ir a pé até os prédios acadêmicos ou ao Tecnopuc pela Avenida Ipiranga, contando com ciclovia e ampla oferta de linhas transversais da EPTC (como T1, T4 e T9). Na amostra da Toca de Aluguel, o aluguel mediano no Jardim Botânico fica entre R$ 1.500 e R$ 2.500.
          </p>
          <p>
            Para quem tem aulas no <strong>Campus do Vale da UFRGS</strong>, o bairro <strong>Santana</strong> e o eixo da Avenida Bento Gonçalves oferecem pontos de parada das linhas semidiretas da EPTC (D43 Universitária, 375 Agronomia e Campus do Vale), permitindo chegar ao campus em cerca de 25 a 35 minutos sem necessidade de baldeação.
          </p>

          <h2 id="dividir-apartamento-dicas" class="text-2xl font-bold tracking-tight text-blue-950 sm:text-3xl">
            5. Dicas para dividir apartamento e aprovar o contrato sem fiador
          </h2>
          <p>
            Dividir apartamento é a melhor saída para manter o orçamento equilibrado. Para uma experiência pacífica e segura, observe as recomendações legais e práticas:
          </p>
          <ol class="list-decimal space-y-2 pl-6">
            <li><strong>Contrato com cotitularidade:</strong> Registre todos os moradores como locatários solidários no contrato de locação, conforme a Lei 8.245, o que permite somar a renda familiar dos estudantes e facilita a aprovação cadastral.</li>
            <li><strong>Garantia locatícia simplificada:</strong> A maioria dos estudantes de fora não tem fiador com imóvel na capital. Conheça as melhores alternativas no artigo sobre <a href="/blog/alugar-apartamento-sem-fiador-como-funciona" class="font-semibold text-brand-orange underline">como alugar apartamento sem fiador: opções e requisitos</a> e no comparativo entre <a href="/blog/seguro-fianca-ou-caucao-qual-vale-mais-a-pena" class="font-semibold text-brand-orange underline">seguro fiança ou caução</a>.</li>
            <li><strong>Vistoria detalhada:</strong> Como repúblicas têm alta rotatividade, elabore um termo de entrada registrando o estado de conservação das portas, pintura e pisos com o nosso <a href="/blog/vistoria-de-imovel-alugado-checklist-completo" class="font-semibold text-brand-orange underline">checklist completo de vistoria de imóvel alugado</a>.</li>
          </ol>
          <p>
            Para calcular o custo total de contas de água, luz, internet e supermercado, confira a nossa planilha em <a href="/blog/custo-de-vida-em-porto-alegre-aluguel-e-contas" class="font-semibold text-brand-orange underline">custo de vida em Porto Alegre: aluguel e contas básicas</a>.
          </p>
          <p>
            Acesse as oportunidades de locação na página oficial de <a href="/apartamentos-porto-alegre" class="font-semibold text-brand-orange underline">apartamentos para alugar em Porto Alegre</a>, veja o mercado de <a href="/apartamentos-curitiba" class="font-semibold text-brand-orange underline">apartamentos para alugar em Curitiba</a> e comece sua busca no portal da <a href="/" class="font-semibold text-brand-orange underline">Toca de Aluguel</a>.
          </p>

          <h2 id="perguntas-frequentes" class="text-2xl font-bold tracking-tight text-blue-950 sm:text-3xl">
            6. Perguntas frequentes sobre moradia universitária em Porto Alegre
          </h2>
          <div class="space-y-4 pt-2">
            <details class="group rounded-2xl border border-slate-200 bg-white p-5 transition-colors open:border-orange-500/40">
              <summary class="flex cursor-pointer items-center justify-between font-bold text-blue-950">
                <span>Qual é o melhor bairro para quem estuda na UFRGS Campus Centro?</span>
                <svg xmlns="http://www.w3.org/2000/svg" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="transition-transform group-open:rotate-180 text-slate-400"><path d="m6 9 6 6 6-6" /></svg>
              </summary>
              <p class="mt-3 text-sm leading-relaxed text-slate-600">
                O Bom Fim, a Cidade Baixa e o Centro Histórico são as opções ideais, situados a poucos minutos de caminhada dos prédios de Direito, Economia, Engenharia e Arquitetura, com aluguel mediano em torno de R$ 1.600 a R$ 1.950.
              </p>
            </details>

            <details class="group rounded-2xl border border-slate-200 bg-white p-5 transition-colors open:border-orange-500/40">
              <summary class="flex cursor-pointer items-center justify-between font-bold text-blue-950">
                <span>Onde morar para quem estuda na UFRGS Campus do Vale?</span>
                <svg xmlns="http://www.w3.org/2000/svg" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="transition-transform group-open:rotate-180 text-slate-400"><path d="m6 9 6 6 6-6" /></svg>
              </summary>
              <p class="mt-3 text-sm leading-relaxed text-slate-600">
                Os bairros Santana, Partenon e Jardim Botânico oferecem a melhor logística de transporte para o Campus do Vale via Avenida Bento Gonçalves e Avenida Ipiranga, onde circulam linhas expressas e diretas da EPTC como o D43 Universitária e o T8.
              </p>
            </details>

            <details class="group rounded-2xl border border-slate-200 bg-white p-5 transition-colors open:border-orange-500/40">
              <summary class="flex cursor-pointer items-center justify-between font-bold text-blue-950">
                <span>Qual é o melhor bairro para estudantes da PUCRS?</span>
                <svg xmlns="http://www.w3.org/2000/svg" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="transition-transform group-open:rotate-180 text-slate-400"><path d="m6 9 6 6 6-6" /></svg>
              </summary>
              <p class="mt-3 text-sm leading-relaxed text-slate-600">
                O Jardim Botânico e o Partenon são os bairros vizinhos imediatos ao campus central da PUCRS na Avenida Ipiranga, com aluguel de apartamentos entre R$ 1.500 e R$ 2.500 e ampla oferta de serviços para estudantes.
              </p>
            </details>

            <details class="group rounded-2xl border border-slate-200 bg-white p-5 transition-colors open:border-orange-500/40">
              <summary class="flex cursor-pointer items-center justify-between font-bold text-blue-950">
                <span>É possível alugar apartamento universitário sem fiador em Porto Alegre?</span>
                <svg xmlns="http://www.w3.org/2000/svg" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="transition-transform group-open:rotate-180 text-slate-400"><path d="m6 9 6 6 6-6" /></svg>
              </summary>
              <p class="mt-3 text-sm leading-relaxed text-slate-600">
                Sim. A maioria das imobiliárias e corretores parceiros aceita caução em dinheiro de até 3 aluguéis ou seguro fiança parcelado mês a mês, sendo também comum a comprovação de renda em conjunto por pais ou cotitulares no contrato de locação.
              </p>
            </details>
          </div>
        </div>

{AUTHOR_BOX_HTML}
      </article>

{CTA_BOX_HTML}
    </main>
{FOOTER_HTML}
  </body>
</html>"""
    (BLOG_DIR / "morar-perto-da-ufrgs-ou-pucrs-bairros-estudantes.html").write_text(html, encoding="utf-8")
    print("Artigo C2-4 gerado com sucesso!")

gerar_artigo_c2_4()
