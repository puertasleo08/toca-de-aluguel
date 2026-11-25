#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Script atualizador com conteúdo aprofundado dos artigos 2, 3, 4 e 5 do Cluster 1.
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

# Layout de rodapé padrão sem h2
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
          <p>Conteúdo baseado na Lei Federal nº 8.245/1991.</p>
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
            <p class="text-lg font-bold text-emerald-950">Buscando o apartamento ideal para alugar?</p>
            <p class="text-sm text-slate-600 max-w-xl">
              Fale com corretores credenciados com CRECI parceiros da Toca de Aluguel e encontre as melhores opções de locação residencial com análise ágil de garantia.
            </p>
          </div>
          <a
            href="https://wa.me/5589959014753"
            target="_blank"
            rel="noopener noreferrer"
            class="inline-flex shrink-0 items-center gap-2 rounded-xl bg-emerald-600 px-5 py-3 text-sm font-bold text-white shadow-md hover:bg-emerald-500 transition-all active:scale-95"
          >
            <svg xmlns="http://www.w3.org/2000/svg" width="18" height="18" viewBox="0 0 24 24" fill="currentColor"><path d="M.057 24l1.687-6.163c-1.041-1.804-1.588-3.849-1.587-5.946.003-6.556 5.338-11.891 11.893-11.891 3.181.001 6.167 1.24 8.413 3.488 2.245 2.248 3.481 5.236 3.48 8.414-.003 6.557-5.338 11.892-11.893 11.892-1.99-.001-3.951-.5-5.688-1.448l-6.305 1.654zm6.597-3.807c1.676.995 3.276 1.591 5.392 1.592 5.448 0 9.886-4.434 9.889-9.885.002-5.462-4.415-9.89-9.881-9.892-5.452 0-9.887 4.434-9.889 9.884-.001 2.225.651 3.891 1.746 5.634l-.999 3.648 3.742-.981z"/></svg>
            Falar com a equipe no WhatsApp
          </a>
        </div>
      </aside>"""

# =====================================================================
# ARTIGO 2: SEGURO FIANÇA OU CAUÇÃO (EXPANDIDO)
# =====================================================================
def gerar_artigo_2_expandido():
    html = f"""<!DOCTYPE html>
<html lang="pt-BR">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <title>Seguro Fiança ou Caução: Qual Vale Mais a Pena no Aluguel? | Toca de Aluguel</title>
    <meta
      name="description"
      content="Comparativo financeiro entre seguro fiança e caução de aluguel: desembolso inicial, devolução com juros de poupança, taxas e qual modalidade escolher."
    />
    <meta name="robots" content="index, follow, max-image-preview:large" />
    <meta name="theme-color" content="#0B1F3A" />
    <meta property="og:type" content="article" />
    <meta property="og:locale" content="pt_BR" />
    <meta property="og:site_name" content="Toca de Aluguel" />
    <meta
      property="og:title"
      content="Seguro Fiança ou Caução: Qual Vale Mais a Pena no Aluguel?"
    />
    <meta
      property="og:description"
      content="Veja a simulação real de custos entre caução em dinheiro e seguro fiança locatícia. Regras da Lei 8.245 e vantagens para cada perfil."
    />
    <meta
      property="og:image"
      content="https://www.tocadealuguel.com.br/assets/autor-leonardo-puertas.webp"
    />
    <meta property="og:url" content="https://www.tocadealuguel.com.br/blog/seguro-fianca-ou-caucao-qual-vale-mais-a-pena" />
    <meta name="twitter:card" content="summary_large_image" />
    <link rel="canonical" href="https://www.tocadealuguel.com.br/blog/seguro-fianca-ou-caucao-qual-vale-mais-a-pena" />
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
            "description": "Portal imobiliário focado em análise estatística e dados transparentes para locação residencial no Brasil.",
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
            "@id": "https://www.tocadealuguel.com.br/blog/seguro-fianca-ou-caucao-qual-vale-mais-a-pena#breadcrumb",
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
                "name": "Seguro Fiança ou Caução",
                "item": "https://www.tocadealuguel.com.br/blog/seguro-fianca-ou-caucao-qual-vale-mais-a-pena"
              }}
            ]
          }},
          {{
            "@type": "Article",
            "@id": "https://www.tocadealuguel.com.br/blog/seguro-fianca-ou-caucao-qual-vale-mais-a-pena#article",
            "headline": "Seguro Fiança ou Caução: Qual Vale Mais a Pena no Aluguel?",
            "description": "Comparativo financeiro e jurídico entre a caução e o seguro fiança locatícia em contratos residenciais.",
            "datePublished": "2026-11-22T10:00:00-03:00",
            "dateModified": "2026-11-22T10:00:00-03:00",
            "mainEntityOfPage": "https://www.tocadealuguel.com.br/blog/seguro-fianca-ou-caucao-qual-vale-mais-a-pena",
            "author": {{
              "@id": "https://www.tocadealuguel.com.br/#author-leonardo-puertas"
            }},
            "publisher": {{
              "@id": "https://www.tocadealuguel.com.br/#organization"
            }},
            "citation": [
              "https://www.planalto.gov.br/ccivil_03/leis/l8245.htm"
            ]
          }},
          {{
            "@type": "FAQPage",
            "@id": "https://www.tocadealuguel.com.br/blog/seguro-fianca-ou-caucao-qual-vale-mais-a-pena#faq",
            "mainEntity": [
              {{
                "@type": "Question",
                "name": "O valor pago pelo seguro fiança é devolvido ao inquilino no fim do contrato?",
                "acceptedAnswer": {{
                  "@type": "Answer",
                  "text": "Não. O seguro fiança é uma apólice de serviço contratada junto a uma seguradora. O valor pago corresponde ao prêmio de proteção contra inadimplência e não é reembolsável, funcionando a fundo perdido mesmo que o inquilino nunca atrase pagamentos."
                }}
              }},
              {{
                "@type": "Question",
                "name": "Qual é o valor máximo que o proprietário pode cobrar de caução?",
                "acceptedAnswer": {{
                  "@type": "Answer",
                  "text": "Conforme o Art. 38, § 2º, da Lei do Inquilinato (Lei nº 8.245/1991), a caução em dinheiro não pode exceder o equivalente a 3 (três) meses de aluguel e deve obrigatoriamente ser depositada em caderneta de poupança vinculada."
                }}
              }},
              {{
                "@type": "Question",
                "name": "A caução rende juros durante o período de locação?",
                "acceptedAnswer": {{
                  "@type": "Answer",
                  "text": "Sim. A lei determina que todas as vantagens e rendimentos da caderneta de poupança pertençam ao locatário e devam ser repassadas integralmente na devolução do montante ao término do contrato de locação."
                }}
              }},
              {{
                "@type": "Question",
                "name": "Por que muitos proprietários preferem seguro fiança à caução?",
                "acceptedAnswer": {{
                  "@type": "Answer",
                  "text": "Porque o seguro fiança costuma oferecer cobertura mais ampla, garantindo até 30 meses de aluguel atrasado, condomínio, IPTU e danos ao imóvel, enquanto a caução em dinheiro fica estritamente limitada aos 3 meses depositados."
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
          <li class="font-semibold text-blue-950 truncate" aria-current="page">Seguro fiança ou caução</li>
        </ol>
      </nav>

      <article class="mx-auto max-w-4xl px-4 py-6 sm:px-6">
        <header class="space-y-4 border-b border-slate-200/80 pb-8">
          <div class="inline-flex items-center gap-2 rounded-full border border-orange-500/20 bg-orange-50 px-3 py-1 text-xs font-bold uppercase tracking-wider text-brand-orange-hot">
            Garantias Locatícias &amp; Finanças
          </div>
          <h1 class="text-3xl font-extrabold tracking-[-0.03em] text-blue-950 sm:text-4xl lg:text-5xl lg:leading-[1.12]">
            Seguro Fiança ou Caução: Qual Vale Mais a Pena no Aluguel?
          </h1>
          <div class="flex flex-wrap items-center gap-3 text-sm text-slate-500">
            <span class="font-medium text-blue-950">Por Leonardo Puertas</span>
            <span aria-hidden="true">·</span>
            <time datetime="2026-11-22" class="text-slate-600">Atualizado em 22 de novembro de 2026</time>
            <span aria-hidden="true">·</span>
            <span>8 min de leitura</span>
          </div>
        </header>

        <div id="resumo-executivo" class="my-8 rounded-3xl border border-blue-950/10 bg-white/80 p-6 shadow-sm sm:p-8">
          <h2 id="resumo-heading" class="text-xs font-bold uppercase tracking-wider text-brand-orange-hot">Resumo Executivo</h2>
          <ul class="mt-4 space-y-2.5 text-sm leading-relaxed text-slate-700">
            <li class="flex items-start gap-2.5">
              <span class="mt-1 flex h-4 w-4 shrink-0 items-center justify-center rounded-full bg-orange-100 text-[10px] font-bold text-brand-orange-hot">✓</span>
              <span>A caução em dinheiro tem custo benefício financeiro superior e retorno integral com rendimentos de caderneta de poupança, mas exige desembolso imediato de até três aluguéis à vista.</span>
            </li>
            <li class="flex items-start gap-2.5">
              <span class="mt-1 flex h-4 w-4 shrink-0 items-center justify-center rounded-full bg-orange-100 text-[10px] font-bold text-brand-orange-hot">✓</span>
              <span>O seguro fiança elimina a imobilização de capital na entrada, mas submete o inquilino a uma criteriosa análise de crédito e representa um gasto a fundo perdido não reembolsável.</span>
            </li>
            <li class="flex items-start gap-2.5">
              <span class="mt-1 flex h-4 w-4 shrink-0 items-center justify-center rounded-full bg-orange-100 text-[10px] font-bold text-brand-orange-hot">✓</span>
              <span>Ambas são reguladas pela <a href="https://www.planalto.gov.br/ccivil_03/leis/l8245.htm" target="_blank" rel="noopener noreferrer" class="font-semibold text-brand-orange underline">Lei do Inquilinato (Lei nº 8.245/1991)</a>, nos artigos 38 e 41, sendo vedada a cobrança cumulativa das duas opções em um mesmo contrato de locação.</span>
            </li>
          </ul>
        </div>

        <nav aria-label="Sumário do artigo" class="my-8 rounded-2xl bg-slate-100/70 p-5">
          <p class="text-xs font-bold uppercase tracking-wider text-slate-500">Neste comparativo:</p>
          <ol class="mt-3 grid gap-2 text-sm sm:grid-cols-2">
            <li><a href="#como-funciona-caucao" class="text-slate-700 hover:text-brand-orange transition-colors">1. Como funciona a caução em dinheiro</a></li>
            <li><a href="#como-funciona-seguro" class="text-slate-700 hover:text-brand-orange transition-colors">2. Como funciona o seguro fiança locatícia</a></li>
            <li><a href="#analise-credito-processo" class="text-slate-700 hover:text-brand-orange transition-colors">3. Análise de crédito e processo de aprovação</a></li>
            <li><a href="#simulacao-financeira" class="text-slate-700 hover:text-brand-orange transition-colors">4. Simulação financeira: 30 meses de locação</a></li>
            <li><a href="#vantagens-desvantagens" class="text-slate-700 hover:text-brand-orange transition-colors">5. Qual vale a pena para o seu perfil?</a></li>
            <li><a href="#perguntas-frequentes" class="text-slate-700 hover:text-brand-orange transition-colors">6. Perguntas frequentes</a></li>
          </ol>
        </nav>

        <div class="prose max-w-none space-y-6 text-base leading-relaxed text-slate-700 sm:text-lg sm:leading-8">
          <h2 id="como-funciona-caucao" class="text-2xl font-bold tracking-tight text-blue-950 sm:text-3xl">
            1. Como funciona a caução em dinheiro segundo a Lei do Inquilinato
          </h2>
          <p>
            O depósito caução é uma das modalidades mais tradicionais de garantia locatícia no direito imobiliário brasileiro. Regulamentado pelo <a href="https://www.planalto.gov.br/ccivil_03/leis/l8245.htm" target="_blank" rel="noopener noreferrer" class="font-semibold text-brand-orange underline">Artigo 38 da Lei nº 8.245/1991</a>, ele consiste na entrega prévia de um montante financeiro pelo locatário ao locador ou à imobiliária gestora.
          </p>
          <p>
            O § 2º do Art. 38 impõe limites jurídicos inegociáveis que protegem o inquilino:
          </p>
          <ul class="list-disc space-y-2 pl-6">
            <li><strong>Limite legal de até três aluguéis:</strong> A caução em dinheiro não pode exceder o valor equivalente a 3 meses de aluguel. Cobranças superiores configuram infração penal prevista na própria lei.</li>
            <li><strong>Depósito obrigatório em caderneta de poupança:</strong> A quantia deve ser depositada em conta poupança conjunta ou vinculada aberta especificamente para a locação.</li>
            <li><strong>Restituição integral com rendimentos:</strong> Todas as vantagens, juros e correção monetária apurados durante o período da locação revertem em favor do locatário quando o imóvel for devolvido em ordem.</li>
          </ul>

          <h2 id="como-funciona-seguro" class="text-2xl font-bold tracking-tight text-blue-950 sm:text-3xl">
            2. Como funciona o seguro de fiança locatícia
          </h2>
          <p>
            O seguro fiança, disciplinado pelo Artigo 41 da Lei 8.245, é uma apólice formal emitida por uma seguradora autorizada pela Superintendência de Seguros Privados (SUSEP). Nesta modalidade, a seguradora atua como fiadora contratual do inquilino perante o locador.
          </p>
          <p>
            Em caso de inadimplência no pagamento do aluguel ou dos encargos contratuais (como condomínio e IPTU), a seguradora indeniza o proprietário de imediato e, subsequentemente, cobra o valor devido diretamente do locatário em ação de regresso.
          </p>
          <p>
            O aspecto financeiro primordial que todo inquilino deve compreender é que o seguro fiança é uma despesa a fundo perdido. Ao contrário da caução, o valor desembolsado pelo prêmio da apólice é a remuneração pelo serviço prestado e não gera qualquer direito de devolução, mesmo após 30 meses de pagamentos rigorosamente em dia.
          </p>

          <h2 id="analise-credito-processo" class="text-2xl font-bold tracking-tight text-blue-950 sm:text-3xl">
            3. Análise de crédito, processo de contratação e coberturas da apólice
          </h2>
          <p>
            Uma diferença substancial entre as duas modalidades reside na burocracia do processo de aprovação cadastral:
          </p>
          <p>
            Na <strong>caução em dinheiro</strong>, a aprovação do contrato de locação costuma ser direta: basta comprovar capacidade de renda e depositar os três aluguéis na conta indicada. Não há taxas de emissão nem prêmio recorrente.
          </p>
          <p>
            No <strong>seguro fiança</strong>, a seguradora executa uma rigorosa análise de crédito. O proponente precisa demonstrar renda líquida de três a quatro vezes o valor do pacote locatício, histórico positivo de crédito (score alto em birôs de proteção) e ausência de restrições cadastrais. A seguradora pode recusar a emissão da apólice sem necessidade de justificativa detalhada.
          </p>
          <p>
            Por outro lado, a apólice do seguro fiança oferece um leque muito mais amplo de coberturas que atrai os proprietários: cobertura de até 30 meses de aluguel por sinistro, ressarcimento de condomínio e IPTU atrasados, assistência 24 horas residencial para encanador e eletricista, além de coberturas adicionais para eventuais danos físicos e pintura interna do imóvel.
          </p>

          <h2 id="simulacao-financeira" class="text-2xl font-bold tracking-tight text-blue-950 sm:text-3xl">
            4. Simulação financeira: comparativo real em 30 meses
          </h2>
          <p>
            Para avaliar qual modalidade vale mais a pena sob o ponto de vista do custo benefício, analisamos uma locação residencial padrão no Brasil com aluguel mensal de R$ 2.500 durante o prazo típico de 30 meses:
          </p>

          <div class="my-6 overflow-x-auto rounded-2xl border border-slate-200 bg-white shadow-sm">
            <table class="w-full min-w-[560px] text-left text-sm text-slate-700">
              <thead class="border-b border-slate-200 bg-slate-50 text-xs font-bold uppercase tracking-wider text-blue-950">
                <tr>
                  <th class="px-4 py-3.5">Critério de Análise</th>
                  <th class="px-4 py-3.5">Depósito Caução (3 meses)</th>
                  <th class="px-4 py-3.5">Seguro Fiança (10% ao mês)</th>
                </tr>
              </thead>
              <tbody class="divide-y divide-slate-100">
                <tr class="hover:bg-slate-50/60">
                  <td class="px-4 py-3 font-semibold text-blue-950">Desembolso Inicial (Entrada)</td>
                  <td class="px-4 py-3 text-slate-900 font-bold">R$ 7.500 (à vista)</td>
                  <td class="px-4 py-3 text-slate-900 font-bold">R$ 250 (1ª parcela)</td>
                </tr>
                <tr class="hover:bg-slate-50/60">
                  <td class="px-4 py-3 font-semibold text-blue-950">Acréscimo no Boleto Mensal</td>
                  <td class="px-4 py-3">R$ 0</td>
                  <td class="px-4 py-3">R$ 250 / mês (totalizando R$ 2.750)</td>
                </tr>
                <tr class="hover:bg-slate-50/60">
                  <td class="px-4 py-3 font-semibold text-blue-950">Custo Total em 30 Meses</td>
                  <td class="px-4 py-3">R$ 0 (sem despesa líquida)</td>
                  <td class="px-4 py-3 text-rose-700 font-bold">R$ 7.500 (a fundo perdido)</td>
                </tr>
                <tr class="hover:bg-slate-50/60">
                  <td class="px-4 py-3 font-semibold text-blue-950">Valor Devolvido na Rescisão</td>
                  <td class="px-4 py-3 text-emerald-700 font-bold">R$ 7.500 + rendimentos poupança (~R$ 8.900)</td>
                  <td class="px-4 py-3 text-slate-500 font-semibold">R$ 0</td>
                </tr>
                <tr class="hover:bg-slate-50/60">
                  <td class="px-4 py-3 font-semibold text-blue-950">Resultado Financeiro Líquido</td>
                  <td class="px-4 py-3 text-emerald-700 font-bold">+ R$ 1.400 (ganho financeiro)</td>
                  <td class="px-4 py-3 text-rose-700 font-bold">- R$ 7.500 (custo puro)</td>
                </tr>
              </tbody>
            </table>
          </div>

          <p>
            Como demonstra a tabela acima, a caução apresenta um custo benefício imbatível sob a ótica da economia financeira pura: ao término de 30 meses, o inquilino recupera sua reserva com rendimento, enquanto no seguro fiança ele despende o equivalente a três aluguéis inteiros sem direito a restituição.
          </p>

          <h2 id="vantagens-desvantagens" class="text-2xl font-bold tracking-tight text-blue-950 sm:text-3xl">
            5. Qual modalidade vale mais a pena para o seu perfil?
          </h2>
          <p>
            Apesar da desvantagem financeira do custo a fundo perdido, o seguro fiança é frequentemente a única opção viável para famílias que não possuem R$ 7.500 a R$ 15.000 de liquidez livre imediata para travar em uma conta de caução.
          </p>
          <ul class="list-disc space-y-2 pl-6">
            <li><strong>A Caução vale mais a pena se:</strong> Você possui reserva financeira guardada que rende pouco ou deseja economizar o valor dos encargos mensais. Também é ideal quando o proprietário negocia diretamente e não faz questão de coberturas estendidas de seguro.</li>
            <li><strong>O Seguro Fiança vale mais a pena se:</strong> Você precisa de aprovação imediata sem descapitalizar suas economias de mudança, compra de móveis ou reformas leves. Além disso, muitos proprietários aceitam apenas seguro fiança porque a seguradora cobre sinistros de danos e pintura.</li>
          </ul>
          <p>
            Se você está ponderando outras alternativas de garantia locatícia além dessas duas, recomendamos conferir o nosso guia completo sobre <a href="/blog/alugar-apartamento-sem-fiador-como-funciona" class="font-semibold text-brand-orange underline">como alugar apartamento sem fiador: opções reais e requisitos</a>.
          </p>
          <p>
            Primeiro, garanta a realização de uma vistoria inicial minuciosa. Na caução, muitos locadores tentam reter o valor depositado sob alegações genéricas de danos ao final do contrato. Para impedir retenções arbitrárias, siga nosso <a href="/blog/vistoria-de-imovel-alugado-checklist-completo" class="font-semibold text-brand-orange underline">checklist completo de vistoria de imóvel alugado</a>.
          </p>
          <p>
            Segundo, confira a discriminação das contas de condomínio e impostos para não pagar taxas indevidas no artigo sobre <a href="/blog/quem-paga-iptu-e-taxa-extra-condominio-aluguel" class="font-semibold text-brand-orange underline">quem paga IPTU e taxa extra de condomínio no aluguel</a>, e entenda como funciona a <a href="/blog/quebra-de-contrato-de-aluguel-calculo-multa" class="font-semibold text-brand-orange underline">multa por quebra de contrato de aluguel</a> caso precise se mudar antes dos 30 meses.
          </p>
          <p>
            Para encontrar imóveis residenciais avaliados por amostras reais de preço, explore nosso levantamento de <a href="/apartamentos-porto-alegre" class="font-semibold text-brand-orange underline">apartamentos para alugar em Porto Alegre</a>, as ofertas de <a href="/apartamentos-curitiba" class="font-semibold text-brand-orange underline">apartamentos para alugar em Curitiba</a> ou conheça as oportunidades na página inicial da <a href="/" class="font-semibold text-brand-orange underline">Toca de Aluguel</a>.
          </p>

          <h2 id="perguntas-frequentes" class="text-2xl font-bold tracking-tight text-blue-950 sm:text-3xl">
            6. Perguntas frequentes sobre seguro fiança e caução
          </h2>
          <div class="space-y-4 pt-2">
            <details class="group rounded-2xl border border-slate-200 bg-white p-5 transition-colors open:border-orange-500/40">
              <summary class="flex cursor-pointer items-center justify-between font-bold text-blue-950">
                <span>O valor pago pelo seguro fiança é devolvido ao inquilino no fim do contrato?</span>
                <svg xmlns="http://www.w3.org/2000/svg" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="transition-transform group-open:rotate-180 text-slate-400"><path d="m6 9 6 6 6-6" /></svg>
              </summary>
              <p class="mt-3 text-sm leading-relaxed text-slate-600">
                Não. O seguro fiança é uma apólice de serviço contratada junto a uma seguradora. O valor pago corresponde ao prêmio de proteção contra inadimplência e não é reembolsável, funcionando a fundo perdido mesmo que o inquilino nunca atrase pagamentos.
              </p>
            </details>

            <details class="group rounded-2xl border border-slate-200 bg-white p-5 transition-colors open:border-orange-500/40">
              <summary class="flex cursor-pointer items-center justify-between font-bold text-blue-950">
                <span>Qual é o valor máximo que o proprietário pode cobrar de caução?</span>
                <svg xmlns="http://www.w3.org/2000/svg" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="transition-transform group-open:rotate-180 text-slate-400"><path d="m6 9 6 6 6-6" /></svg>
              </summary>
              <p class="mt-3 text-sm leading-relaxed text-slate-600">
                Conforme o Art. 38, § 2º, da Lei do Inquilinato (Lei nº 8.245/1991), a caução em dinheiro não pode exceder o equivalente a 3 (três) meses de aluguel e deve obrigatoriamente ser depositada em caderneta de poupança vinculada.
              </p>
            </details>

            <details class="group rounded-2xl border border-slate-200 bg-white p-5 transition-colors open:border-orange-500/40">
              <summary class="flex cursor-pointer items-center justify-between font-bold text-blue-950">
                <span>A caução rende juros durante o período de locação?</span>
                <svg xmlns="http://www.w3.org/2000/svg" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="transition-transform group-open:rotate-180 text-slate-400"><path d="m6 9 6 6 6-6" /></svg>
              </summary>
              <p class="mt-3 text-sm leading-relaxed text-slate-600">
                Sim. A lei determina que todas as vantagens e rendimentos da caderneta de poupança pertençam ao locatário e devam ser repassadas integralmente na devolução do montante ao término do contrato de locação.
              </p>
            </details>

            <details class="group rounded-2xl border border-slate-200 bg-white p-5 transition-colors open:border-orange-500/40">
              <summary class="flex cursor-pointer items-center justify-between font-bold text-blue-950">
                <span>Por que muitos proprietários preferem seguro fiança à caução?</span>
                <svg xmlns="http://www.w3.org/2000/svg" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="transition-transform group-open:rotate-180 text-slate-400"><path d="m6 9 6 6 6-6" /></svg>
              </summary>
              <p class="mt-3 text-sm leading-relaxed text-slate-600">
                Porque o seguro fiança costuma oferecer cobertura mais ampla, garantindo até 30 meses de aluguel atrasado, condomínio, IPTU e danos ao imóvel, enquanto a caução em dinheiro fica estritamente limitada aos 3 meses depositados.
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
    (BLOG_DIR / "seguro-fianca-ou-caucao-qual-vale-mais-a-pena.html").write_text(html, encoding="utf-8")
    print("Artigo 2 expandido!")

gerar_artigo_2_expandido()
# =====================================================================
# ARTIGO 4: CHECKLIST DE VISTORIA (EXPANDIDO)
# =====================================================================
def gerar_artigo_4_expandido():
    html = f"""<!DOCTYPE html>
<html lang="pt-BR">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <title>Checklist de Vistoria de Imóvel Alugado: Cômodo por Cômodo | Toca de Aluguel</title>
    <meta
      name="description"
      content="Checklist completo para vistoria de imóvel alugado de entrada e saída. Saiba o que testar na parte elétrica, hidráulica, esquadrias e pintura segundo a Lei 8.245."
    />
    <meta name="robots" content="index, follow, max-image-preview:large" />
    <meta name="theme-color" content="#0B1F3A" />
    <meta property="og:type" content="article" />
    <meta property="og:locale" content="pt_BR" />
    <meta property="og:site_name" content="Toca de Aluguel" />
    <meta
      property="og:title"
      content="Checklist de Vistoria de Imóvel Alugado: Cômodo por Cômodo"
    />
    <meta
      property="og:description"
      content="Guia prático para a vistoria de entrada e saída do imóvel alugado. Itens indispensáveis para inspecionar, prazos de contestação e prevenção de cobranças."
    />
    <meta
      property="og:image"
      content="https://www.tocadealuguel.com.br/assets/autor-leonardo-puertas.webp"
    />
    <meta property="og:url" content="https://www.tocadealuguel.com.br/blog/vistoria-de-imovel-alugado-checklist-completo" />
    <meta name="twitter:card" content="summary_large_image" />
    <link rel="canonical" href="https://www.tocadealuguel.com.br/blog/vistoria-de-imovel-alugado-checklist-completo" />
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
            "description": "Portal imobiliário focado em análise estatística e dados transparentes para locação residencial no Brasil.",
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
            "@id": "https://www.tocadealuguel.com.br/blog/vistoria-de-imovel-alugado-checklist-completo#breadcrumb",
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
                "name": "Checklist de Vistoria de Imóvel Alugado",
                "item": "https://www.tocadealuguel.com.br/blog/vistoria-de-imovel-alugado-checklist-completo"
              }}
            ]
          }},
          {{
            "@type": "Article",
            "@id": "https://www.tocadealuguel.com.br/blog/vistoria-de-imovel-alugado-checklist-completo#article",
            "headline": "Checklist de Vistoria de Imóvel Alugado: O que Olhar Cômodo por Cômodo",
            "description": "Roteiro técnico e prático para vistoria de entrada e saída de imóvel alugado conforme os artigos 22 e 23 da Lei do Inquilinato.",
            "datePublished": "2026-11-22T10:00:00-03:00",
            "dateModified": "2026-11-22T10:00:00-03:00",
            "mainEntityOfPage": "https://www.tocadealuguel.com.br/blog/vistoria-de-imovel-alugado-checklist-completo",
            "author": {{
              "@id": "https://www.tocadealuguel.com.br/#author-leonardo-puertas"
            }},
            "publisher": {{
              "@id": "https://www.tocadealuguel.com.br/#organization"
            }},
            "citation": [
              "https://www.planalto.gov.br/ccivil_03/leis/l8245.htm"
            ]
          }},
          {{
            "@type": "FAQPage",
            "@id": "https://www.tocadealuguel.com.br/blog/vistoria-de-imovel-alugado-checklist-completo#faq",
            "mainEntity": [
              {{
                "@type": "Question",
                "name": "O que acontece se eu não contestar a vistoria inicial no prazo?",
                "acceptedAnswer": {{
                  "@type": "Answer",
                  "text": "Se o locatário não enviar contestação formal por escrito dentro do prazo estipulado no contrato (geralmente entre 48 horas e 7 dias úteis após a entrega das chaves), presume-se que o imóvel foi recebido exatamente nas condições descritas no laudo da imobiliária, o que impede contestações futuras no momento da desocupação."
                }}
              }},
              {{
                "@type": "Question",
                "name": "O inquilino é obrigado a pintar o imóvel na entrega das chaves?",
                "acceptedAnswer": {{
                  "@type": "Answer",
                  "text": "Depende do que constar no laudo de vistoria inicial e no contrato. O Art. 23, inciso III, da Lei do Inquilinato estabelece que o locatário deve restituir o imóvel no estado em que o recebeu, salvo as deteriorações decorrentes do uso normal. Se o laudo comprovar pintura 100% nova e o contrato estipular a mesma condição na saída, a repintura nas mesmas tintas e cores é exigível."
                }}
              }},
              {{
                "@type": "Question",
                "name": "Como comprovar danos pré-existentes na vistoria de entrada?",
                "acceptedAnswer": {{
                  "@type": "Answer",
                  "text": "Tire fotos de alta resolução com indicação de data e hora, grave vídeos contínuos demonstrando o funcionamento de torneiras, descargas e disjuntores, e encaminhe tudo anexado a um e-mail ou protocolo formal à imobiliária e ao locador para integrar o laudo de vistoria."
                }}
              }},
              {{
                "@type": "Question",
                "name": "O que são deteriorações decorrentes do uso normal do imóvel?",
                "acceptedAnswer": {{
                  "@type": "Answer",
                  "text": "São desgastes naturais inevitáveis causados pela ação do tempo e pela ocupação residencial padrão, tais como leve desbotamento de pintura exposta ao sol, marcas sutis em pisos de madeira ou vedação ressecada em torneiras antigas, pelos quais a lei veda expressamente a cobrança de indenização."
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
          <li class="font-semibold text-blue-950 truncate" aria-current="page">Checklist de vistoria</li>
        </ol>
      </nav>

      <article class="mx-auto max-w-4xl px-4 py-6 sm:px-6">
        <header class="space-y-4 border-b border-slate-200/80 pb-8">
          <div class="inline-flex items-center gap-2 rounded-full border border-orange-500/20 bg-orange-50 px-3 py-1 text-xs font-bold uppercase tracking-wider text-brand-orange-hot">
            Vistorias &amp; Proteção Contratual
          </div>
          <h1 class="text-3xl font-extrabold tracking-[-0.03em] text-blue-950 sm:text-4xl lg:text-5xl lg:leading-[1.12]">
            Checklist de Vistoria de Imóvel Alugado: O que Olhar Cômodo por Cômodo
          </h1>
          <div class="flex flex-wrap items-center gap-3 text-sm text-slate-500">
            <span class="font-medium text-blue-950">Por Leonardo Puertas</span>
            <span aria-hidden="true">·</span>
            <time datetime="2026-11-22" class="text-slate-600">Atualizado em 22 de novembro de 2026</time>
            <span aria-hidden="true">·</span>
            <span>11 min de leitura</span>
          </div>
        </header>

        <div id="resumo-executivo" class="my-8 rounded-3xl border border-blue-950/10 bg-white/80 p-6 shadow-sm sm:p-8">
          <h2 id="resumo-heading" class="text-xs font-bold uppercase tracking-wider text-brand-orange-hot">Resumo Executivo</h2>
          <ul class="mt-4 space-y-2.5 text-sm leading-relaxed text-slate-700">
            <li class="flex items-start gap-2.5">
              <span class="mt-1 flex h-4 w-4 shrink-0 items-center justify-center rounded-full bg-orange-100 text-[10px] font-bold text-brand-orange-hot">✓</span>
              <span>O laudo de vistoria inicial é o documento probatório que protege locador e locatário, respaldado pelo <a href="https://www.planalto.gov.br/ccivil_03/leis/l8245.htm" target="_blank" rel="noopener noreferrer" class="font-semibold text-brand-orange underline">Artigo 22, V, e Artigo 23, III e IX, da Lei nº 8.245/1991</a>.</span>
            </li>
            <li class="flex items-start gap-2.5">
              <span class="mt-1 flex h-4 w-4 shrink-0 items-center justify-center rounded-full bg-orange-100 text-[10px] font-bold text-brand-orange-hot">✓</span>
              <span>Todo defeito, risco, mancha ou falha pré-existente deve ser fotografado e formalmente contestado por escrito no prazo contratual (geralmente de 48 horas a 7 dias úteis).</span>
            </li>
            <li class="flex items-start gap-2.5">
              <span class="mt-1 flex h-4 w-4 shrink-0 items-center justify-center rounded-full bg-orange-100 text-[10px] font-bold text-brand-orange-hot">✓</span>
              <span>A lei distingue expressamente danos causados por culpa do inquilino de deteriorações decorrentes do uso normal e da ação do tempo, pelas quais o inquilino não deve pagar.</span>
            </li>
          </ul>
        </div>

        <nav aria-label="Sumário do artigo" class="my-8 rounded-2xl bg-slate-100/70 p-5">
          <p class="text-xs font-bold uppercase tracking-wider text-slate-500">Neste checklist:</p>
          <ol class="mt-3 grid gap-2 text-sm sm:grid-cols-2">
            <li><a href="#importancia-vistoria" class="text-slate-700 hover:text-brand-orange transition-colors">1. A importância jurídica do laudo de vistoria</a></li>
            <li><a href="#tabela-checklist" class="text-slate-700 hover:text-brand-orange transition-colors">2. Checklist estrutural cômodo por cômodo (Tabela)</a></li>
            <li><a href="#eletrica-hidraulica-profunda" class="text-slate-700 hover:text-brand-orange transition-colors">3. Testes na parte elétrica e parte hidráulica</a></li>
            <li><a href="#como-contestar" class="text-slate-700 hover:text-brand-orange transition-colors">4. Prazos e modelo para formalizar contestação</a></li>
            <li><a href="#desgaste-natural" class="text-slate-700 hover:text-brand-orange transition-colors">5. Desgaste natural x Dano indenizável</a></li>
            <li><a href="#vistoria-saida" class="text-slate-700 hover:text-brand-orange transition-colors">6. Como preparar a vistoria de saída</a></li>
            <li><a href="#perguntas-frequentes" class="text-slate-700 hover:text-brand-orange transition-colors">7. Perguntas frequentes</a></li>
          </ol>
        </nav>

        <div class="prose max-w-none space-y-6 text-base leading-relaxed text-slate-700 sm:text-lg sm:leading-8">
          <h2 id="importancia-vistoria" class="text-2xl font-bold tracking-tight text-blue-950 sm:text-3xl">
            1. A importância jurídica do laudo de vistoria de entrada
          </h2>
          <p>
            A vistoria de imóvel alugado é o momento técnico mais determinante de todo o contrato de locação. Ela estabelece a fotografia exata do estado de conservação do imóvel na data em que as chaves são entregues ao novo inquilino, protegendo ambas as partes de cobranças indevidas no futuro.
          </p>
          <p>
            O regime jurídico da vistoria decorre diretamente da <a href="https://www.planalto.gov.br/ccivil_03/leis/l8245.htm" target="_blank" rel="noopener noreferrer" class="font-semibold text-brand-orange underline">Lei do Inquilinato (Lei nº 8.245/1991)</a>:
          </p>
          <ul class="list-disc space-y-2 pl-6">
            <li><strong>Art. 22, inciso V:</strong> É dever indeclinável do locador fornecer ao locatário, caso este solicite, descrição minuciosa do estado do imóvel quando da sua entrega, com expressa referência aos eventuais defeitos pré-existentes.</li>
            <li><strong>Art. 23, inciso III:</strong> É obrigação do locatário restituir o imóvel, finda a locação, no estado em que o recebeu, salvo as deteriorações decorrentes do seu uso normal.</li>
            <li><strong>Art. 23, inciso IX:</strong> O locatário é obrigado a permitir a vistoria do imóvel pelo locador ou seu mandatário, mediante prévia combinação de dia e hora.</li>
          </ul>

          <h2 id="tabela-checklist" class="text-2xl font-bold tracking-tight text-blue-950 sm:text-3xl">
            2. Checklist técnico de vistoria cômodo por cômodo (Tabela Prática)
          </h2>
          <p>
            Durante a visita de vistoria, o locatário não deve se limitar a um olhar superficial. Cada detalhe das redes elétrica, hidráulica, pintura e esquadrias deve ser ativamente testado antes de assinar o termo de recebimento.
          </p>

          <div class="my-6 overflow-x-auto rounded-2xl border border-slate-200 bg-white shadow-sm">
            <table class="w-full min-w-[580px] text-left text-sm text-slate-700">
              <thead class="border-b border-slate-200 bg-slate-50 text-xs font-bold uppercase tracking-wider text-blue-950">
                <tr>
                  <th class="px-4 py-3.5">Área / Sistema</th>
                  <th class="px-4 py-3.5">O que Testar com Atenção</th>
                  <th class="px-4 py-3.5">Defeitos Críticos Frequentes</th>
                  <th class="px-4 py-3.5">Ação Recomendada</th>
                </tr>
              </thead>
              <tbody class="divide-y divide-slate-100">
                <tr class="hover:bg-slate-50/60">
                  <td class="px-4 py-3 font-semibold text-blue-950">Rede Elétrica</td>
                  <td class="px-4 py-3">Teste todas as tomadas com carregador ou multímetro, acenda todos os interruptores, identifique disjuntores no quadro e confira a voltagem (110V ou 220V).</td>
                  <td class="px-4 py-3">Tomadas sem espelho, curto-circuito, chuveiro desarmando o disjuntor geral, fiação exposta.</td>
                  <td class="px-4 py-3 font-semibold text-rose-700">Fotografar quadro e exigir reparo elétrico pelo proprietário antes da mudança.</td>
                </tr>
                <tr class="hover:bg-slate-50/60">
                  <td class="px-4 py-3 font-semibold text-blue-950">Rede Hidráulica</td>
                  <td class="px-4 py-3">Abra todas as torneiras simultaneamente para medir pressão, acione descargas de vasos sanitários e observe vazamentos em sifões de pias.</td>
                  <td class="px-4 py-3">Goteiras contínuas, caixa acoplada vazando para o vaso, ralo entupido, água com coloração ferruginosa.</td>
                  <td class="px-4 py-3 font-semibold text-rose-700">Gravar vídeo do vazamento e solicitar troca de vedação no laudo.</td>
                </tr>
                <tr class="hover:bg-slate-50/60">
                  <td class="px-4 py-3 font-semibold text-blue-950">Pintura e Paredes</td>
                  <td class="px-4 py-3">Examine cantos de paredes, teto de banheiros e paredes de divisa com janelas em busca de manchas escuras ou bolhas.</td>
                  <td class="px-4 py-3">Infiltração de chuva pela fachada, mofo em forros de gesso, trincas estruturais, qualquer rachadura profunda ou furos de buchas.</td>
                  <td class="px-4 py-3 font-semibold text-blue-950">Fotografar com luz natural indicando as coordenadas exatas da parede afetada.</td>
                </tr>
                <tr class="hover:bg-slate-50/60">
                  <td class="px-4 py-3 font-semibold text-blue-950">Esquadrias e Vidros</td>
                  <td class="px-4 py-3">Abra e feche janelas, portas de correr, trincos e fechaduras. Verifique a existência de todas as chaves correspondentes.</td>
                  <td class="px-4 py-3">Trilhos emperrados, vidros trincados ou lascados, fechaduras com miolo frouxo, portas raspando no piso.</td>
                  <td class="px-4 py-3 font-semibold text-blue-950">Anotar marca e estado dos vidros para evitar cobrança de substituição.</td>
                </tr>
                <tr class="hover:bg-slate-50/60">
                  <td class="px-4 py-3 font-semibold text-blue-950">Pisos e Revestimentos</td>
                  <td class="px-4 py-3">Caminhe por todos os cômodos observando cerâmicas trincadas, peças ocas e riscos profundos em tacos, vinílico ou laminado.</td>
                  <td class="px-4 py-3">Piso estufado por umidade prévia, azulejos trincados em banheiros, rejuntes faltando em áreas molhadas.</td>
                  <td class="px-4 py-3 font-semibold text-blue-950">Registrar em foto aproximada com uma moeda ao lado para escala de tamanho.</td>
                </tr>
              </tbody>
            </table>
          </div>

          <h2 id="eletrica-hidraulica-profunda" class="text-2xl font-bold tracking-tight text-blue-950 sm:text-3xl">
            3. Roteiro detalhado para inspecionar a parte elétrica e parte hidráulica
          </h2>
          <p>
            As falhas ocultas costumam se manifestar justamente nas instalações embutidas. Por isso, a verificação da parte elétrica e da parte hidráulica exige métodos práticos logo no primeiro dia de posse:
          </p>
          <ul class="list-disc space-y-2 pl-6">
            <li><strong>Inspeção da parte elétrica:</strong> Ligue um secador de cabelo ou aquecedor portátil em cada tomada para checar aquecimento indevido dos fios. Acione o chuveiro elétrico na potência máxima simultaneamente com as luzes acesas para averiguar se o disjuntor principal suporta a carga. Verifique se o quadro possui dispositivo DR (Diferencial Residual) para proteção contra choques.</li>
            <li><strong>Inspeção da parte hidráulica:</strong> Feche todas as torneiras e saídas de água do imóvel e verifique se o ponteiro do hidrômetro continua girando (sinal claro de vazamento subterrâneo ou na válvula de descarga). Despeje baldes de água nos ralos dos banheiros e sacadas para certificar o escoamento rápido e checar se não há entupimento de esgoto acumulado.</li>
            <li><strong>Verificação de rachadura e trincas:</strong> Diferencie fissuras superficiais na massa corrida de uma verdadeira rachadura estrutural que ultrapasse a alvenaria. Qualquer rachadura inclinada a 45 graus ou que atravesse tijolos deve ser reportada de imediato à imobiliária, pois denota recalque de fundação ou acomodação de solo, sendo responsabilidade exclusiva do proprietário sanar.</li>
          </ul>

          <h2 id="como-contestar" class="text-2xl font-bold tracking-tight text-blue-950 sm:text-3xl">
            4. Prazos e modelo para formalizar a contestação da vistoria
          </h2>
          <p>
            Recebeu o laudo da imobiliária e encontrou inconsistências? O inquilino deve agir com agilidade. O prazo contratual padrão para contestação é de 48 horas a 7 dias úteis a contar do recebimento formal das chaves.
          </p>
          <p>
            Não envie mensagens informais ou áudios que possam se perder. Estruture uma contestação formal com as seguintes etapas:
          </p>
          <ol class="list-decimal space-y-2 pl-6">
            <li><strong>Elabore documento escrito em PDF:</strong> Liste cada item com numeração, descrevendo exatamente o cômodo, a peça e a desconformidade em relação ao laudo original.</li>
            <li><strong>Anexe fotos em alta resolução:</strong> Cada foto deve ter número de referência vinculado ao texto e datação visível nos metadados do arquivo.</li>
            <li><strong>Protocolo por e-mail oficial:</strong> Envie o material para o e-mail de atendimento da imobiliária e do proprietário com confirmação de leitura ou protocolo assinado.</li>
          </ol>

          <h2 id="desgaste-natural" class="text-2xl font-bold tracking-tight text-blue-950 sm:text-3xl">
            5. Desgaste natural pelo tempo x Dano indenizável
          </h2>
          <p>
            Ao final da locação, o maior ponto de atrito entre proprietários e inquilinos é a interpretação do Art. 23, III da Lei 8.245, que isenta o inquilino de indenizar <em>"as deteriorações decorrentes do seu uso normal"</em>.
          </p>
          <p>
            São considerados <strong>desgastes normais</strong>: leve alteração na tonalidade da pintura decorrente de exposição à luz solar, marcas superficiais de circulação em pisos após anos de moradia, e o afrouxamento natural de dobradiças ou guarnições.
          </p>
          <p>
            Por outro lado, são <strong>danos indenizáveis</strong> que o locatário deve reparar: azulejos perfurados sem autorização expressa, portas quebradas, torneiras danificadas por impacto, vidros rachados e paredes com manchas graves de gordura ou mofo provocado por falta de ventilação.
          </p>

          <h2 id="vistoria-saida" class="text-2xl font-bold tracking-tight text-blue-950 sm:text-3xl">
            6. Como preparar o imóvel para a vistoria de saída e entrega de chaves
          </h2>
          <p>
            Para garantir a liberação rápida da caução ou a baixa da apólice do seguro fiança sem custos adicionais, o inquilino deve preparar o imóvel antes do agendamento da vistoria final:
          </p>
          <ul class="list-disc space-y-2 pl-6">
            <li>Consulte o laudo inicial para conferir a cor, a marca e o acabamento exato da tinta utilizada na entrega inicial.</li>
            <li>Retire todos os pertences pessoais, móveis e lixo, deixando os cômodos limpos e arejados para o vistor.</li>
            <li>Substitua lâmpadas queimadas e limpe cuidadosamente espelhos de tomada e rodapés.</li>
          </ul>
          <p>
            Para esclarecer dúvidas sobre retenção de garantias e custos, veja o comparativo entre <a href="/blog/seguro-fianca-ou-caucao-qual-vale-mais-a-pena" class="font-semibold text-brand-orange underline">seguro fiança ou caução: qual vale mais a pena</a> e conheça as opções de <a href="/blog/alugar-apartamento-sem-fiador-como-funciona" class="font-semibold text-brand-orange underline">como alugar apartamento sem fiador</a>.
          </p>
          <p>
            Em caso de encerramento prematuro do contrato, veja como aplicar a regra legal da <a href="/blog/quebra-de-contrato-de-aluguel-calculo-multa" class="font-semibold text-brand-orange underline">multa por quebra de contrato de aluguel</a> e confira também nosso guia sobre <a href="/blog/quem-paga-iptu-e-taxa-extra-condominio-aluguel" class="font-semibold text-brand-orange underline">quem paga IPTU e taxa extra de condomínio no aluguel</a>.
          </p>
          <p>
            Buscando apartamentos avaliados com metodologia profissional? Conheça as opções de <a href="/apartamentos-porto-alegre" class="font-semibold text-brand-orange underline">apartamentos para alugar em Porto Alegre</a>, a oferta de <a href="/apartamentos-curitiba" class="font-semibold text-brand-orange underline">apartamentos para alugar em Curitiba</a> e explore a <a href="/" class="font-semibold text-brand-orange underline">Toca de Aluguel</a>.
          </p>

          <h2 id="perguntas-frequentes" class="text-2xl font-bold tracking-tight text-blue-950 sm:text-3xl">
            7. Perguntas frequentes sobre vistoria de imóvel alugado
          </h2>
          <div class="space-y-4 pt-2">
            <details class="group rounded-2xl border border-slate-200 bg-white p-5 transition-colors open:border-orange-500/40">
              <summary class="flex cursor-pointer items-center justify-between font-bold text-blue-950">
                <span>O que acontece se eu não contestar a vistoria inicial no prazo?</span>
                <svg xmlns="http://www.w3.org/2000/svg" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="transition-transform group-open:rotate-180 text-slate-400"><path d="m6 9 6 6 6-6" /></svg>
              </summary>
              <p class="mt-3 text-sm leading-relaxed text-slate-600">
                Se o locatário não enviar contestação formal por escrito dentro do prazo estipulado no contrato (geralmente entre 48 horas e 7 dias úteis após a entrega das chaves), presume-se que o imóvel foi recebido exatamente nas condições descritas no laudo da imobiliária, o que impede contestações futuras no momento da desocupação.
              </p>
            </details>

            <details class="group rounded-2xl border border-slate-200 bg-white p-5 transition-colors open:border-orange-500/40">
              <summary class="flex cursor-pointer items-center justify-between font-bold text-blue-950">
                <span>O inquilino é obrigado a pintar o imóvel na entrega das chaves?</span>
                <svg xmlns="http://www.w3.org/2000/svg" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="transition-transform group-open:rotate-180 text-slate-400"><path d="m6 9 6 6 6-6" /></svg>
              </summary>
              <p class="mt-3 text-sm leading-relaxed text-slate-600">
                Depende do que constar no laudo de vistoria inicial e no contrato. O Art. 23, inciso III, da Lei do Inquilinato estabelece que o locatário deve restituir o imóvel no estado em que o recebeu, salvo as deteriorações decorrentes do uso normal. Se o laudo comprovar pintura 100% nova e o contrato estipular a mesma condição na saída, a repintura nas mesmas tintas e cores é exigível.
              </p>
            </details>

            <details class="group rounded-2xl border border-slate-200 bg-white p-5 transition-colors open:border-orange-500/40">
              <summary class="flex cursor-pointer items-center justify-between font-bold text-blue-950">
                <span>Como comprovar danos pré-existentes na vistoria de entrada?</span>
                <svg xmlns="http://www.w3.org/2000/svg" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="transition-transform group-open:rotate-180 text-slate-400"><path d="m6 9 6 6 6-6" /></svg>
              </summary>
              <p class="mt-3 text-sm leading-relaxed text-slate-600">
                Tire fotos de alta resolução com indicação de data e hora, grave vídeos contínuos demonstrando o funcionamento de torneiras, descargas e disjuntores, e encaminhe tudo anexado a um e-mail ou protocolo formal à imobiliária e ao locador para integrar o laudo de vistoria.
              </p>
            </details>

            <details class="group rounded-2xl border border-slate-200 bg-white p-5 transition-colors open:border-orange-500/40">
              <summary class="flex cursor-pointer items-center justify-between font-bold text-blue-950">
                <span>O que são deteriorações decorrentes do uso normal do imóvel?</span>
                <svg xmlns="http://www.w3.org/2000/svg" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="transition-transform group-open:rotate-180 text-slate-400"><path d="m6 9 6 6 6-6" /></svg>
              </summary>
              <p class="mt-3 text-sm leading-relaxed text-slate-600">
                São desgastes naturais inevitáveis causados pela ação do tempo e pela ocupação residencial padrão, tais como leve desbotamento de pintura exposta ao sol, marcas sutis em pisos de madeira ou vedação ressecada em torneiras antigas, pelos quais a lei veda expressamente a cobrança de indenização.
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
    (BLOG_DIR / "vistoria-de-imovel-alugado-checklist-completo.html").write_text(html, encoding="utf-8")
    print("Artigo 4 expandido!")

gerar_artigo_4_expandido()
# =====================================================================
# ARTIGO 5: QUEBRA DE CONTRATO E CÁLCULO DE MULTA (EXPANDIDO)
# =====================================================================
def gerar_artigo_5_expandido():
    html = f"""<!DOCTYPE html>
<html lang="pt-BR">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <title>Multa por Quebra de Contrato de Aluguel: Como Calcular Passo a Passo | Toca de Aluguel</title>
    <meta
      name="description"
      content="Aprenda a calcular a multa proporcional por quebra de contrato de aluguel segundo o Art. 4º da Lei do Inquilinato. Fórmulas, exemplos reais e isenções."
    />
    <meta name="robots" content="index, follow, max-image-preview:large" />
    <meta name="theme-color" content="#0B1F3A" />
    <meta property="og:type" content="article" />
    <meta property="og:locale" content="pt_BR" />
    <meta property="og:site_name" content="Toca de Aluguel" />
    <meta
      property="og:title"
      content="Multa por Quebra de Contrato de Aluguel: Como Calcular Passo a Passo"
    />
    <meta
      property="og:description"
      content="Guia completo com fórmula e simulações reais para o cálculo da multa rescisória proporcional em contratos de locação residencial."
    />
    <meta
      property="og:image"
      content="https://www.tocadealuguel.com.br/assets/autor-leonardo-puertas.webp"
    />
    <meta property="og:url" content="https://www.tocadealuguel.com.br/blog/quebra-de-contrato-de-aluguel-calculo-multa" />
    <meta name="twitter:card" content="summary_large_image" />
    <link rel="canonical" href="https://www.tocadealuguel.com.br/blog/quebra-de-contrato-de-aluguel-calculo-multa" />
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
            "description": "Portal imobiliário focado em análise estatística e dados transparentes para locação residencial no Brasil.",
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
            "@id": "https://www.tocadealuguel.com.br/blog/quebra-de-contrato-de-aluguel-calculo-multa#breadcrumb",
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
                "name": "Multa por Quebra de Contrato de Aluguel",
                "item": "https://www.tocadealuguel.com.br/blog/quebra-de-contrato-de-aluguel-calculo-multa"
              }}
            ]
          }},
          {{
            "@type": "Article",
            "@id": "https://www.tocadealuguel.com.br/blog/quebra-de-contrato-de-aluguel-calculo-multa#article",
            "headline": "Multa por Quebra de Contrato de Aluguel: Como Calcular Passo a Passo",
            "description": "Fórmula matemática e regras jurídicas da rescisão proporcional do contrato de aluguel segundo o Art. 4º da Lei do Inquilinato.",
            "datePublished": "2026-11-22T10:00:00-03:00",
            "dateModified": "2026-11-22T10:00:00-03:00",
            "mainEntityOfPage": "https://www.tocadealuguel.com.br/blog/quebra-de-contrato-de-aluguel-calculo-multa",
            "author": {{
              "@id": "https://www.tocadealuguel.com.br/#author-leonardo-puertas"
            }},
            "publisher": {{
              "@id": "https://www.tocadealuguel.com.br/#organization"
            }},
            "citation": [
              "https://www.planalto.gov.br/ccivil_03/leis/l8245.htm"
            ]
          }},
          {{
            "@type": "FAQPage",
            "@id": "https://www.tocadealuguel.com.br/blog/quebra-de-contrato-de-aluguel-calculo-multa#faq",
            "mainEntity": [
              {{
                "@type": "Question",
                "name": "A multa de quebra de contrato de aluguel pode ser cobrada de forma integral?",
                "acceptedAnswer": {{
                  "@type": "Answer",
                  "text": "Não. É expressamente proibida a cobrança integral da multa compensatória quando parte do contrato foi cumprida. O Art. 4º da Lei nº 8.245/1991 e o Art. 413 do Código Civil determinam que a multa rescisória deve ser estritamente proporcional aos meses restantes para o término do prazo determinado."
                }}
              }},
              {{
                "@type": "Question",
                "name": "Em qual situação o inquilino fica totalmente isento da multa rescisória?",
                "acceptedAnswer": {{
                  "@type": "Answer",
                  "text": "O inquilino fica isento de qualquer multa rescisória caso a desocupação decorra de transferência de seu local de trabalho determinada por seu empregador, seja em regime público ou privado, desde que notifique o locador por escrito com antecedência mínima de 30 (trinta) dias, conforme o Art. 4º, parágrafo único, da Lei do Inquilinato."
                }}
              }},
              {{
                "@type": "Question",
                "name": "Com quantos dias de antecedência o inquilino deve avisar que vai entregar o imóvel?",
                "acceptedAnswer": {{
                  "@type": "Answer",
                  "text": "O locatário deve notificar o locador ou a imobiliária por escrito com aviso prévio de no mínimo 30 (trinta) dias de antecedência. Na ausência de aviso prévio, o locador poderá exigir o pagamento de um mês adicional de aluguel e encargos."
                }}
              }},
              {{
                "@type": "Question",
                "name": "O proprietário pode rescindir o contrato antes do prazo determinado?",
                "acceptedAnswer": {{
                  "@type": "Answer",
                  "text": "Não. Durante o prazo estipulado para a duração do contrato de locação, o locador não pode reaver o imóvel alugado, mesmo pagando multa (salvo nas hipóteses específicas de falta de pagamento, infração legal ou contratação de obras urgentes pelo poder público, previstas no Art. 9º)."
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
          <li class="font-semibold text-blue-950 truncate" aria-current="page">Multa por quebra de contrato</li>
        </ol>
      </nav>

      <article class="mx-auto max-w-4xl px-4 py-6 sm:px-6">
        <header class="space-y-4 border-b border-slate-200/80 pb-8">
          <div class="inline-flex items-center gap-2 rounded-full border border-orange-500/20 bg-orange-50 px-3 py-1 text-xs font-bold uppercase tracking-wider text-brand-orange-hot">
            Rescisão Contratual &amp; Legislação
          </div>
          <h1 class="text-3xl font-extrabold tracking-[-0.03em] text-blue-950 sm:text-4xl lg:text-5xl lg:leading-[1.12]">
            Multa por Quebra de Contrato de Aluguel: Como Calcular Passo a Passo
          </h1>
          <div class="flex flex-wrap items-center gap-3 text-sm text-slate-500">
            <span class="font-medium text-blue-950">Por Leonardo Puertas</span>
            <span aria-hidden="true">·</span>
            <time datetime="2026-11-22" class="text-slate-600">Atualizado em 22 de novembro de 2026</time>
            <span aria-hidden="true">·</span>
            <span>9 min de leitura</span>
          </div>
        </header>

        <div id="resumo-executivo" class="my-8 rounded-3xl border border-blue-950/10 bg-white/80 p-6 shadow-sm sm:p-8">
          <h2 id="resumo-heading" class="text-xs font-bold uppercase tracking-wider text-brand-orange-hot">Resumo Executivo</h2>
          <ul class="mt-4 space-y-2.5 text-sm leading-relaxed text-slate-700">
            <li class="flex items-start gap-2.5">
              <span class="mt-1 flex h-4 w-4 shrink-0 items-center justify-center rounded-full bg-orange-100 text-[10px] font-bold text-brand-orange-hot">✓</span>
              <span>A multa por quebra de contrato de aluguel nunca pode ser cobrada pelo valor integral se parte do período foi cumprida. O <a href="https://www.planalto.gov.br/ccivil_03/leis/l8245.htm" target="_blank" rel="noopener noreferrer" class="font-semibold text-brand-orange underline">Artigo 4º da Lei do Inquilinato (Lei nº 8.245/1991)</a> impõe cálculo estritamente proporcional aos meses restantes.</span>
            </li>
            <li class="flex items-start gap-2.5">
              <span class="mt-1 flex h-4 w-4 shrink-0 items-center justify-center rounded-full bg-orange-100 text-[10px] font-bold text-brand-orange-hot">✓</span>
              <span><strong>Fórmula Oficial:</strong> Divide-se a multa total estipulada em contrato (geralmente equivalente a três meses de aluguel) pelo prazo total em meses e multiplica-se pelos meses faltantes.</span>
            </li>
            <li class="flex items-start gap-2.5">
              <span class="mt-1 flex h-4 w-4 shrink-0 items-center justify-center rounded-full bg-orange-100 text-[10px] font-bold text-brand-orange-hot">✓</span>
              <span><strong>Isenção Legal:</strong> O inquilino não paga nenhum centavo de multa rescisória caso a desocupação decorra de transferência de trabalho determinada pelo empregador, com notificação formal e aviso prévio de 30 dias.</span>
            </li>
          </ul>
        </div>

        <nav aria-label="Sumário do artigo" class="my-8 rounded-2xl bg-slate-100/70 p-5">
          <p class="text-xs font-bold uppercase tracking-wider text-slate-500">Neste guia de cálculo:</p>
          <ol class="mt-3 grid gap-2 text-sm sm:grid-cols-2">
            <li><a href="#base-legal-artigo-4" class="text-slate-700 hover:text-brand-orange transition-colors">1. A regra de proporcionalidade da Lei 8.245</a></li>
            <li><a href="#formula-matematica" class="text-slate-700 hover:text-brand-orange transition-colors">2. A fórmula matemática do cálculo proporcional</a></li>
            <li><a href="#tabela-simulacoes" class="text-slate-700 hover:text-brand-orange transition-colors">3. Simulações práticas com valores reais (Tabela)</a></li>
            <li><a href="#aviso-previo-e-isencao" class="text-slate-700 hover:text-brand-orange transition-colors">4. Aviso prévio de 30 dias e isenção por transferência</a></li>
            <li><a href="#clausula-12-meses" class="text-slate-700 hover:text-brand-orange transition-colors">5. Cláusula de isenção após 12 meses</a></li>
            <li><a href="#etapas-desocupacao" class="text-slate-700 hover:text-brand-orange transition-colors">6. Passo a passo para desocupação sem pendências</a></li>
            <li><a href="#perguntas-frequentes" class="text-slate-700 hover:text-brand-orange transition-colors">7. Perguntas frequentes</a></li>
          </ol>
        </nav>

        <div class="prose max-w-none space-y-6 text-base leading-relaxed text-slate-700 sm:text-lg sm:leading-8">
          <h2 id="base-legal-artigo-4" class="text-2xl font-bold tracking-tight text-blue-950 sm:text-3xl">
            1. A proporcionalidade obrigatória: o que diz o Artigo 4º da Lei do Inquilinato
          </h2>
          <p>
            Muitos proprietários e administradoras ainda tentam cobrar a penalidade compensatória cheia de três meses de aluguel quando o locatário precisa desocupar o imóvel antes do encerramento do prazo contratado. Essa prática é frontalmente ilegal e nula de pleno direito.
          </p>
          <p>
            O <a href="https://www.planalto.gov.br/ccivil_03/leis/l8245.htm" target="_blank" rel="noopener noreferrer" class="font-semibold text-brand-orange underline">Artigo 4º da Lei Federal nº 8.245/1991 (Lei do Inquilinato)</a> estabelece com clareza a proteção ao locatário:
          </p>
          <blockquote class="my-4 border-l-4 border-brand-orange bg-orange-50/60 p-4 rounded-r-2xl italic text-slate-800">
            "Durante o prazo estipulado para a duração do contrato, não poderá o locador reaver o imóvel alugado. O locatário, todavia, poderá devolvê-lo, pagando a multa pactuada, proporcional ao período de cumprimento do contrato, ou, na sua falta, a que for judicialmente estipulada."
          </blockquote>
          <p>
            Esse princípio de proporcionalidade é reforçado pelo Artigo 413 do Código Civil brasileiro, que obriga a redução equitativa da penalidade se a obrigação principal tiver sido cumprida em parte no contrato de locação.
          </p>

          <h2 id="formula-matematica" class="text-2xl font-bold tracking-tight text-blue-950 sm:text-3xl">
            2. A fórmula matemática da multa rescisória proporcional
          </h2>
          <p>
            Para calcular a quantia exata que você deve pagar na rescisão antecipada, aplica-se uma fórmula simples de três fatores sobre os meses restantes:
          </p>
          <div class="my-6 rounded-2xl bg-blue-950 p-6 text-white shadow-md">
            <p class="text-xs font-bold uppercase tracking-wider text-orange-400">Fórmula Legal da Multa Proporcional</p>
            <p class="mt-2 text-lg sm:text-xl font-mono font-bold">
              Multa a Pagar = (Multa Contratual Total / Prazo Total em Meses) × Meses Restantes
            </p>
            <p class="mt-3 text-xs leading-relaxed text-slate-300">
              Onde "Meses Restantes" corresponde ao período que faltava para atingir a data final do contrato de prazo determinado. Se a multa rescisória for de três meses de aluguel em um contrato de 30 meses, cada mês de contrato cumprido reduz a multa em 1/30.
            </p>
          </div>

          <h2 id="tabela-simulacoes" class="text-2xl font-bold tracking-tight text-blue-950 sm:text-3xl">
            3. Simulações práticas com valores e contratos reais (Tabela)
          </h2>
          <p>
            Vejamos exemplos práticos para um apartamento residencial com aluguel de R$ 2.400 por mês, sob contrato típico de 30 meses e cláusula penal padrão estipulada em três meses de aluguel (totalizando R$ 7.200 de multa base):
          </p>

          <div class="my-6 overflow-x-auto rounded-2xl border border-slate-200 bg-white shadow-sm">
            <table class="w-full min-w-[580px] text-left text-sm text-slate-700">
              <thead class="border-b border-slate-200 bg-slate-50 text-xs font-bold uppercase tracking-wider text-blue-950">
                <tr>
                  <th class="px-4 py-3.5">Mês da Desocupação</th>
                  <th class="px-4 py-3.5">Meses Cumpridos</th>
                  <th class="px-4 py-3.5">Meses Restantes</th>
                  <th class="px-4 py-3.5">Cálculo Proporcional</th>
                  <th class="px-4 py-3.5">Multa Final a Pagar</th>
                </tr>
              </thead>
              <tbody class="divide-y divide-slate-100">
                <tr class="hover:bg-slate-50/60">
                  <td class="px-4 py-3 font-semibold text-blue-950">6º mês</td>
                  <td class="px-4 py-3">6 meses</td>
                  <td class="px-4 py-3">24 meses</td>
                  <td class="px-4 py-3 font-mono text-xs">(R$ 7.200 / 30) × 24</td>
                  <td class="px-4 py-3 font-bold text-slate-900">R$ 5.760,00</td>
                </tr>
                <tr class="hover:bg-slate-50/60">
                  <td class="px-4 py-3 font-semibold text-blue-950">12º mês</td>
                  <td class="px-4 py-3">12 meses</td>
                  <td class="px-4 py-3">18 meses</td>
                  <td class="px-4 py-3 font-mono text-xs">(R$ 7.200 / 30) × 18</td>
                  <td class="px-4 py-3 font-bold text-slate-900">R$ 4.320,00</td>
                </tr>
                <tr class="hover:bg-slate-50/60">
                  <td class="px-4 py-3 font-semibold text-blue-950">18º mês</td>
                  <td class="px-4 py-3">18 meses</td>
                  <td class="px-4 py-3">12 meses</td>
                  <td class="px-4 py-3 font-mono text-xs">(R$ 7.200 / 30) × 12</td>
                  <td class="px-4 py-3 font-bold text-slate-900">R$ 2.880,00</td>
                </tr>
                <tr class="hover:bg-slate-50/60">
                  <td class="px-4 py-3 font-semibold text-blue-950">24º mês</td>
                  <td class="px-4 py-3">24 meses</td>
                  <td class="px-4 py-3">6 meses</td>
                  <td class="px-4 py-3 font-mono text-xs">(R$ 7.200 / 30) × 6</td>
                  <td class="px-4 py-3 font-bold text-slate-900">R$ 1.440,00</td>
                </tr>
                <tr class="hover:bg-slate-50/60">
                  <td class="px-4 py-3 font-semibold text-blue-950">30º mês (Término)</td>
                  <td class="px-4 py-3">30 meses</td>
                  <td class="px-4 py-3">0 meses</td>
                  <td class="px-4 py-3 font-mono text-xs">(R$ 7.200 / 30) × 0</td>
                  <td class="px-4 py-3 font-bold text-emerald-700">R$ 0,00 (Isento)</td>
                </tr>
              </tbody>
            </table>
          </div>

          <h2 id="aviso-previo-e-isencao" class="text-2xl font-bold tracking-tight text-blue-950 sm:text-3xl">
            4. O aviso prévio de 30 dias e a isenção por transferência de trabalho
          </h2>
          <p>
            Além da multa proporcional, o inquilino deve observar duas regras fundamentais da legislação imobiliária:
          </p>
          <ul class="list-disc space-y-2 pl-6">
            <li><strong>Aviso Prévio Obrigatório de 30 dias (Art. 6º):</strong> O locatário deve comunicar a intenção de desocupar o imóvel com antecedência mínima de 30 dias por escrito. Caso entregue as chaves de forma imediata sem aviso prévio, o locador poderá cobrar o aluguel correspondente ao período do aviso.</li>
            <li><strong>Isenção Total por Transferência de Trabalho (Art. 4º, Parágrafo Único):</strong> Se a rescisão decorrer de transferência de trabalho determinada pelo empregador (seja empresa privada ou órgão público), o inquilino fica 100% dispensado de pagar a multa rescisória. Para garantir esse direito, é indispensável apresentar carta formal da empresa comprovando a transferência e notificar o proprietário com 30 dias de antecedência.</li>
          </ul>

          <h2 id="clausula-12-meses" class="text-2xl font-bold tracking-tight text-blue-950 sm:text-3xl">
            5. Cláusula de desocupação sem multa após 12 meses
          </h2>
          <p>
            Uma praxe muito comum em grandes capitais é a inclusão de uma cláusula especial no contrato de locação de 30 meses permitindo que, após o cumprimento dos primeiros 12 meses, o locatário possa rescindir o vínculo sem qualquer incidência de multa rescisória.
          </p>
          <p>
            Essa cláusula traz enorme flexibilidade para o locatário, mas exige atenção redobrada: mesmo com a isenção de multa pactuada após 12 meses, a exigência do aviso prévio por escrito com 30 dias de antecedência continua plenamente em vigor. Se você sair no 13º mês sem avisar com 30 dias antes, terá que pagar o mês de aluguel substitutivo do aviso.
          </p>

          <h2 id="etapas-desocupacao" class="text-2xl font-bold tracking-tight text-blue-950 sm:text-3xl">
            6. Passo a passo para rescindir o contrato sem disputas
          </h2>
          <p>
            Para realizar a entrega pacífica das chaves e garantir o encerramento sem pendências, o locatário deve proceder com rigor técnico:
          </p>
          <ol class="list-decimal space-y-2 pl-6">
            <li><strong>Notificação Formal:</strong> Envie comunicado por e-mail ou carta registrada com AR informando a data prevista de desocupação (respeitando os 30 dias de aviso prévio).</li>
            <li><strong>Quitação dos Encargos:</strong> Solicite as faturas de consumo final de luz, água e gás, e confira os pagamentos de condomínio e IPTU, conforme orientado em nosso guia sobre <a href="/blog/quem-paga-iptu-e-taxa-extra-condominio-aluguel" class="font-semibold text-brand-orange underline">quem paga IPTU e taxa extra de condomínio no aluguel</a>.</li>
            <li><strong>Vistoria Final de Saída:</strong> Realize a conferência do imóvel em conjunto com o vistor da imobiliária, baseando-se no laudo original e seguindo nosso <a href="/blog/vistoria-de-imovel-alugado-checklist-completo" class="font-semibold text-brand-orange underline">checklist completo de vistoria de imóvel alugado</a>.</li>
            <li><strong>Liberação da Garantia:</strong> Após a assinatura do termo de entrega das chaves e quitação da multa proporcional calculada, exija a devolução imediata da caução com juros de poupança ou a baixa da apólice no caso de <a href="/blog/seguro-fianca-ou-caucao-qual-vale-mais-a-pena" class="font-semibold text-brand-orange underline">seguro fiança ou caução</a>.</li>
          </ol>
          <p>
            Planejando seu próximo aluguel? Veja como alugar com agilidade e sem fiador em nosso guia de <a href="/blog/alugar-apartamento-sem-fiador-como-funciona" class="font-semibold text-brand-orange underline">como alugar apartamento sem fiador: opções reais e requisitos</a>.
          </p>
          <p>
            Explore o mercado residencial com base em amostras reais de preço nos guias de <a href="/apartamentos-porto-alegre" class="font-semibold text-brand-orange underline">apartamentos para alugar em Porto Alegre</a>, nas opções de <a href="/apartamentos-curitiba" class="font-semibold text-brand-orange underline">apartamentos para alugar em Curitiba</a> ou busque na página principal da <a href="/" class="font-semibold text-brand-orange underline">Toca de Aluguel</a>.
          </p>

          <h2 id="perguntas-frequentes" class="text-2xl font-bold tracking-tight text-blue-950 sm:text-3xl">
            7. Perguntas frequentes sobre multa por quebra de contrato
          </h2>
          <div class="space-y-4 pt-2">
            <details class="group rounded-2xl border border-slate-200 bg-white p-5 transition-colors open:border-orange-500/40">
              <summary class="flex cursor-pointer items-center justify-between font-bold text-blue-950">
                <span>A multa de quebra de contrato de aluguel pode ser cobrada de forma integral?</span>
                <svg xmlns="http://www.w3.org/2000/svg" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="transition-transform group-open:rotate-180 text-slate-400"><path d="m6 9 6 6 6-6" /></svg>
              </summary>
              <p class="mt-3 text-sm leading-relaxed text-slate-600">
                Não. É expressamente proibida a cobrança integral da multa compensatória quando parte do contrato foi cumprida. O Art. 4º da Lei nº 8.245/1991 e o Art. 413 do Código Civil determinam que a multa rescisória deve ser estritamente proporcional aos meses restantes para o término do prazo determinado.
              </p>
            </details>

            <details class="group rounded-2xl border border-slate-200 bg-white p-5 transition-colors open:border-orange-500/40">
              <summary class="flex cursor-pointer items-center justify-between font-bold text-blue-950">
                <span>Em qual situação o inquilino fica totalmente isento da multa rescisória?</span>
                <svg xmlns="http://www.w3.org/2000/svg" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="transition-transform group-open:rotate-180 text-slate-400"><path d="m6 9 6 6 6-6" /></svg>
              </summary>
              <p class="mt-3 text-sm leading-relaxed text-slate-600">
                O inquilino fica isento de qualquer multa rescisória caso a desocupação decorra de transferência de seu local de trabalho determinada por seu empregador, seja em regime público ou privado, desde que notifique o locador por escrito com antecedência mínima de 30 (trinta) dias, conforme o Art. 4º, parágrafo único, da Lei do Inquilinato.
              </p>
            </details>

            <details class="group rounded-2xl border border-slate-200 bg-white p-5 transition-colors open:border-orange-500/40">
              <summary class="flex cursor-pointer items-center justify-between font-bold text-blue-950">
                <span>Com quantos dias de antecedência o inquilino deve avisar que vai entregar o imóvel?</span>
                <svg xmlns="http://www.w3.org/2000/svg" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="transition-transform group-open:rotate-180 text-slate-400"><path d="m6 9 6 6 6-6" /></svg>
              </summary>
              <p class="mt-3 text-sm leading-relaxed text-slate-600">
                O locatário deve notificar o locador ou a imobiliária por escrito com aviso prévio de no mínimo 30 (trinta) dias de antecedência. Na ausência de aviso prévio, o locador poderá exigir o pagamento de um mês adicional de aluguel e encargos.
              </p>
            </details>

            <details class="group rounded-2xl border border-slate-200 bg-white p-5 transition-colors open:border-orange-500/40">
              <summary class="flex cursor-pointer items-center justify-between font-bold text-blue-950">
                <span>O proprietário pode rescindir o contrato antes do prazo determinado?</span>
                <svg xmlns="http://www.w3.org/2000/svg" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="transition-transform group-open:rotate-180 text-slate-400"><path d="m6 9 6 6 6-6" /></svg>
              </summary>
              <p class="mt-3 text-sm leading-relaxed text-slate-600">
                Não. Durante o prazo estipulado para a duração do contrato de locação, o locador não pode reaver o imóvel alugado, mesmo pagando multa (salvo nas hipóteses específicas de falta de pagamento, infração legal ou contratação de obras urgentes pelo poder público, previstas no Art. 9º).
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
    (BLOG_DIR / "quebra-de-contrato-de-aluguel-calculo-multa.html").write_text(html, encoding="utf-8")
    print("Artigo 5 expandido!")

gerar_artigo_5_expandido()
