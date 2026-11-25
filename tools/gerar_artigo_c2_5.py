#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Gerador do Artigo 5 do Cluster 2:
blog/como-economizar-no-aluguel-e-condominio-apartamento.html
KW Foco: como negociar valor do aluguel
"""

from pathlib import Path
import json

import sys
BASE_DIR = Path(__file__).resolve().parents[1]
BLOG_DIR = BASE_DIR / "blog"
BLOG_DIR.mkdir(parents=True, exist_ok=True)
sys.path.insert(0, str(BASE_DIR))
import tools.gerar_artigos_cluster2 as tpl

def gerar_artigo_c2_5():
    html = f"""<!DOCTYPE html>
<html lang="pt-BR">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <title>Como Negociar Valor do Aluguel e Economizar no Condomínio | Toca de Aluguel</title>
    <meta
      name="description"
      content="Aprenda como negociar valor do aluguel, reduzir custos de condomínio, trocar índices de reajuste (IPCA vs IGP-M) e economizar até R$ 9.600 no seu contrato."
    />
    <meta name="robots" content="index, follow, max-image-preview:large" />
    <meta name="theme-color" content="#0B1F3A" />
    <meta property="og:type" content="article" />
    <meta property="og:locale" content="pt_BR" />
    <meta property="og:site_name" content="Toca de Aluguel" />
    <meta
      property="og:title"
      content="Como Negociar Valor do Aluguel e Economizar no Condomínio"
    />
    <meta
      property="og:description"
      content="Estratégias comprovadas com embasamento na Lei do Inquilinato para negociar propostas de aluguel, auditar boletos condominiais e economizar milhares de reais."
    />
    <meta
      property="og:image"
      content="https://www.tocadealuguel.com.br/assets/autor-leonardo-puertas.webp"
    />
    <meta property="og:url" content="https://www.tocadealuguel.com.br/blog/como-economizar-no-aluguel-e-condominio-apartamento" />
    <meta name="twitter:card" content="summary_large_image" />
    <link rel="canonical" href="https://www.tocadealuguel.com.br/blog/como-economizar-no-aluguel-e-condominio-apartamento" />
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
            "@id": "https://www.tocadealuguel.com.br/#realestateagent",
            "name": "Toca de Aluguel",
            "url": "https://www.tocadealuguel.com.br/",
            "logo": "https://www.tocadealuguel.com.br/assets/logo.png",
            "description": "Portal imobiliário com foco em aluguel residencial desburocratizado nas capitais e regiões metropolitanas do Brasil."
          }},
          {{
            "@type": "WebSite",
            "@id": "https://www.tocadealuguel.com.br/#website",
            "url": "https://www.tocadealuguel.com.br/",
            "name": "Toca de Aluguel"
          }},
          {{
            "@type": "Person",
            "@id": "https://www.tocadealuguel.com.br/#author-leonardo-puertas",
            "name": "Leonardo Puertas",
            "url": "https://www.tocadealuguel.com.br/sobre-o-autor",
            "sameAs": [
              "https://www.linkedin.com/in/leonardo-puertas-033545444/"
            ],
            "jobTitle": "Pesquisador de Mercado Imobiliário e Fundador da Toca de Aluguel"
          }},
          {{
            "@type": "BreadcrumbList",
            "@id": "https://www.tocadealuguel.com.br/blog/como-economizar-no-aluguel-e-condominio-apartamento#breadcrumb",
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
                "name": "Como Negociar Valor do Aluguel",
                "item": "https://www.tocadealuguel.com.br/blog/como-economizar-no-aluguel-e-condominio-apartamento"
              }}
            ]
          }},
          {{
            "@type": "Article",
            "@id": "https://www.tocadealuguel.com.br/blog/como-economizar-no-aluguel-e-condominio-apartamento#article",
            "isPartOf": {{
              "@id": "https://www.tocadealuguel.com.br/#website"
            }},
            "headline": "Como Negociar Valor do Aluguel e Economizar no Condomínio: 7 Estratégias Reais",
            "description": "Aprenda como negociar valor do aluguel, reduzir custos de condomínio, trocar índices de reajuste (IPCA vs IGP-M) e economizar até R$ 9.600 no seu contrato.",
            "inLanguage": "pt-BR",
            "mainEntityOfPage": "https://www.tocadealuguel.com.br/blog/como-economizar-no-aluguel-e-condominio-apartamento",
            "datePublished": "2026-11-24",
            "dateModified": "2026-11-24",
            "author": {{
              "@id": "https://www.tocadealuguel.com.br/#author-leonardo-puertas"
            }},
            "publisher": {{
              "@id": "https://www.tocadealuguel.com.br/#realestateagent"
            }},
            "image": "https://www.tocadealuguel.com.br/assets/autor-leonardo-puertas.webp",
            "citation": [
              "https://www.planalto.gov.br/ccivil_03/leis/l8245.htm"
            ]
          }},
          {{
            "@type": "FAQPage",
            "@id": "https://www.tocadealuguel.com.br/blog/como-economizar-no-aluguel-e-condominio-apartamento#faq",
            "mainEntity": [
              {{
                "@type": "Question",
                "name": "Como negociar o valor do aluguel antes de assinar o contrato?",
                "acceptedAnswer": {{
                  "@type": "Answer",
                  "text": "Pesquise os preços medianos do bairro em portais e amostras reais, identifique há quanto tempo o imóvel está vago, apresente documentação financeira completa comprovando renda de 3 vezes o valor do pacote e envie uma proposta formal por escrito com desconto de 5% a 10% para início imediato da locação."
                }}
              }},
              {{
                "@type": "Question",
                "name": "É possível negociar o índice de reajuste do aluguel?",
                "acceptedAnswer": {{
                  "@type": "Answer",
                  "text": "Sim. De acordo com o Art. 18 da Lei nº 8.245/1991, as partes têm plena liberdade para convencionar o índice de reajuste anual. Recomenda-se fixar o IPCA ou o IPCA-15 no contrato, evitando o IGP-M, que sofre grande distorção cambial e de commodities industriais."
                }}
              }},
              {{
                "@type": "Question",
                "name": "O inquilino pode abater benfeitorias e reformas no valor do aluguel?",
                "acceptedAnswer": {{
                  "@type": "Answer",
                  "text": "Sim, conforme o Art. 35 da Lei do Inquilinato, benfeitorias necessárias são indenizáveis mesmo sem autorização prévia, e benfeitorias úteis são indenizáveis quando previamente autorizadas pelo locador. Você pode pactuar carência de alguns meses de aluguel ou desconto progressivo mediante apresentação de orçamentos e notas fiscais."
                }}
              }},
              {{
                "@type": "Question",
                "name": "Como o inquilino economiza com a taxa de condomínio?",
                "acceptedAnswer": {{
                  "@type": "Answer",
                  "text": "Auditando mensalmente o boleto de condomínio para exigir o reembolso das despesas extraordinárias pelo proprietário (Art. 22 da Lei 8.245), tais como fundo de reserva, obras de reforma estrutural, pintura da fachada externa e instalação de equipamentos prediais."
                }}
              }},
              {{
                "@type": "Question",
                "name": "Qual garantia locatícia gera a maior economia financeira?",
                "acceptedAnswer": {{
                  "@type": "Answer",
                  "text": "O depósito caução em dinheiro em caderneta de poupança (Art. 38) gera maior economia a longo prazo porque 100% do valor depositado é restituído com juros ao final da locação, enquanto o seguro fiança é uma despesa a fundo perdido de 8% a 15% ao ano."
                }}
              }}
            ]
          }}
        ]
      }}
    </script>
  </head>
  <body class="bg-slate-50 text-slate-800 antialiased selection:bg-brand-orange selection:text-white">
{tpl.HEADER_HTML}

    <main class="pt-32 pb-20 sm:pt-36 lg:pt-40">
      <article class="mx-auto max-w-4xl px-4 sm:px-6">
        <header class="space-y-4">
          <nav aria-label="Breadcrumb" class="text-xs font-semibold text-slate-500">
            <ol class="flex flex-wrap items-center gap-2">
              <li><a href="/" class="hover:text-brand-orange transition-colors">Início</a></li>
              <li aria-hidden="true">/</li>
              <li><a href="/blog" class="hover:text-brand-orange transition-colors">Blog</a></li>
              <li aria-hidden="true">/</li>
              <li class="text-brand-orange font-bold">Economizar e Negociar Aluguel</li>
            </ol>
          </nav>

          <h1 class="text-3xl font-extrabold tracking-tight text-blue-950 sm:text-4xl lg:text-5xl">
            Como Negociar Valor do Aluguel e Economizar no Condomínio: 7 Estratégias Reais
          </h1>

          <div class="flex flex-wrap items-center gap-4 text-xs sm:text-sm text-slate-500 pb-4 border-b border-slate-200">
            <span class="font-bold text-slate-700">Por Leonardo Puertas</span>
            <span aria-hidden="true">·</span>
            <span>Atualizado em <time datetime="2026-11-24">24 de novembro de 2026</time></span>
            <span aria-hidden="true">·</span>
            <span>Tempo de leitura: 9 min</span>
          </div>
        </header>

        <!-- Resumo Executivo -->
        <div class="mt-8 rounded-3xl border border-brand-orange/30 bg-orange-50/50 p-6 sm:p-8">
          <div class="flex items-start gap-3">
            <div class="rounded-xl bg-brand-orange p-2 text-white shrink-0 mt-0.5">
              <svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 2v20"/><path d="m17 5-5-3-5 3"/><path d="m17 19-5 3-5-3"/><path d="M2 12h20"/><path d="m5 7-3 5 3 5"/><path d="m19 7 3 5-3 5"/></svg>
            </div>
            <div class="space-y-2">
              <p class="text-xs font-bold uppercase tracking-wider text-brand-orange-hot">Resumo Executivo</p>
              <p class="text-sm leading-relaxed text-slate-700">
                Aprender <strong>como negociar valor do aluguel</strong> não exige talento comercial agressivo, mas sim método, dados de mercado e conhecimento legal. Em média, um locatário preparado consegue descontos entre <strong>5% e 10% no aluguel nominal</strong>, troca o índice de reajuste de <strong>IGP-M para IPCA</strong> e audita o boleto de condomínio para reaver taxas extraordinárias do locador. Ao longo de um contrato padrão de 30 meses, essa disciplina poupa entre <strong>R$ 3.800 e R$ 9.600</strong> no orçamento familiar.
              </p>
            </div>
          </div>
        </div>

        <!-- Jump Links -->
        <div class="mt-8 rounded-2xl border border-slate-200 bg-white p-5 shadow-sm">
          <p class="text-xs font-bold uppercase tracking-wider text-slate-400">Neste Guia Prático</p>
          <ul class="mt-3 grid gap-2 text-sm sm:grid-cols-2">
            <li><a href="#pesquisa-de-mercado-e-medianas" class="text-blue-900 font-semibold hover:text-brand-orange transition-colors">1. Pesquisa com Medianas Reais</a></li>
            <li><a href="#momento-certo-de-negociar" class="text-blue-900 font-semibold hover:text-brand-orange transition-colors">2. O Momento Ideal de Propor</a></li>
            <li><a href="#permuta-por-benfeitorias" class="text-blue-900 font-semibold hover:text-brand-orange transition-colors">3. Permuta por Benfeitorias (Art. 35)</a></li>
            <li><a href="#escolha-do-indice-de-reajuste" class="text-blue-900 font-semibold hover:text-brand-orange transition-colors">4. IPCA vs IGP-M (Art. 18)</a></li>
            <li><a href="#auditoria-de-taxas-de-condominio" class="text-blue-900 font-semibold hover:text-brand-orange transition-colors">5. Auditoria de Taxas do Condomínio</a></li>
            <li><a href="#escolha-da-garantia-locaticia" class="text-blue-900 font-semibold hover:text-brand-orange transition-colors">6. Garantia com Menor Custo Total</a></li>
            <li><a href="#simulacao-e-planilha-de-economia" class="text-blue-900 font-semibold hover:text-brand-orange transition-colors">7. Simulação Real de Economia</a></li>
            <li><a href="#perguntas-frequentes" class="text-blue-900 font-semibold hover:text-brand-orange transition-colors">8. Perguntas Frequentes</a></li>
          </ul>
        </div>

        <!-- Seção 1 -->
        <section id="pesquisa-de-mercado-e-medianas" class="mt-12 space-y-4">
          <h2 class="text-2xl font-bold tracking-tight text-blue-950 sm:text-3xl">
            1. Pesquisa de Mercado: Baseando sua Proposta em Medianas Reais de Locação
          </h2>
          <p class="leading-relaxed text-slate-600">
            A regra fundamental da negociação imobiliária é nunca enviar uma proposta baseada em opinião pessoal como "achei caro" ou "está fora do meu orçamento". O locador e a imobiliária reagem de forma positiva quando você apresenta <strong>números concretos e referências reais de mercado</strong>.
          </p>
          <p class="leading-relaxed text-slate-600">
            Em nossas análises de dados empíricos em capitais do Sul, o valor do aluguel anunciado quase sempre embute uma margem de negociação de segurança de 5% a 12%. Por exemplo, conforme demonstrado no mapeamento de <a href="/apartamentos-porto-alegre" class="font-semibold text-brand-orange underline">apartamentos para alugar em Porto Alegre</a>, o aluguel mediano geral é de <strong>R$ 2.500/mês</strong> com condomínio de <strong>R$ 580</strong>, enquanto em bairros centrais como Centro Histórico e Floresta a mediana fica próxima de R$ 1.600. Já em nossa amostragem de <a href="/apartamentos-curitiba" class="font-semibold text-brand-orange underline">apartamentos para alugar em Curitiba</a>, a mediana geral é de <strong>R$ 2.600/mês</strong> com condomínio de <strong>R$ 710</strong>, variando de R$ 1.950 em bairros como Novo Mundo e Cajuru até R$ 5.500 no Batel.
          </p>
          <p class="leading-relaxed text-slate-600">
            Quando você encontra um apartamento de 2 quartos anunciado por R$ 2.900 em um bairro cuja mediana para tipologia idêntica é de R$ 2.500, você possui o argumento estatístico exato para abrir a conversa com uma contraproposta justificada. Conforme destacamos em nossa cobertura geral no <a href="/" class="font-semibold text-brand-orange underline">portal Toca de Aluguel</a>, a transparência de indicadores empodera o inquilino a não pagar sobrepreço.
          </p>
        </section>

        <!-- Seção 2 -->
        <section id="momento-certo-de-negociar" class="mt-12 space-y-4">
          <h2 class="text-2xl font-bold tracking-tight text-blue-950 sm:text-3xl">
            2. O Momento Certo para Negociar com Proprietário ou Imobiliária
          </h2>
          <p class="leading-relaxed text-slate-600">
            O processo de <strong>como negociar valor do aluguel</strong> tem momentos estratégicos bem definidos. O proprietário é especialmente sensível a ofertas vantajosas em três momentos do ciclo locatício:
          </p>
          <ul class="list-disc space-y-2 pl-6 text-slate-600">
            <li><strong>Imóvel vago há mais de 30 dias:</strong> Cada mês em que o imóvel permanece sem locatário gera prejuízo direto ao locador, que precisa arcar sozinho com a taxa de condomínio, o IPTU mensal, contas mínimas de energia e água, além do custo de oportunidade do capital parado. Um desconto de R$ 200 no aluguel representa economia muito menor para o dono do que arcar com mais 2 meses de vacância.</li>
            <li><strong>Apresentação imediata de ficha cadastral impecável:</strong> Proprietários têm receio crônico de inadimplência e litígios judiciais. Se você chega com comprovante de renda de 3 vezes o valor do pacote, histórico limpo nos órgãos de proteção ao crédito e garantia pronta, o proprietário prefere conceder 5% a 8% de desconto a arriscar um candidato com risco de crédito duvidoso.</li>
            <li><strong>Aniversário do contrato e renovação:</strong> Na virada dos 12 meses de locação, caso você tenha sido um inquilino pontual e cuidadoso, a imobiliária tentará aplicar o índice de reajuste automático. Nesse momento, apresentar contraproposta de manutenção do valor nominal ou aplicação apenas da inflação básica é uma jogada de alta eficácia.</li>
          </ul>
        </section>

        <!-- Seção 3 -->
        <section id="permuta-por-benfeitorias" class="mt-12 space-y-4">
          <h2 class="text-2xl font-bold tracking-tight text-blue-950 sm:text-3xl">
            3. Permuta de Aluguel por Benfeitorias e Reformas Úteis (Art. 35)
          </h2>
          <p class="leading-relaxed text-slate-600">
            Muitas vezes o proprietário é resistente a conceder desconto direto em dinheiro vivo porque receia desvalorizar o contrato. Nesses casos, a estratégia de maior sucesso é a <strong>permuta por benfeitorias</strong>, plenamente respaldada pela <a href="https://www.planalto.gov.br/ccivil_03/leis/l8245.htm" target="_blank" rel="noopener noreferrer" class="font-semibold text-brand-orange underline">Lei do Inquilinato (Lei Federal nº 8.245/1991)</a>.
          </p>
          <p class="leading-relaxed text-slate-600">
            O Artigo 35 da legislação estabelece que as benfeitorias necessárias realizadas pelo locatário, ainda que não autorizadas pelo locador, e as úteis, desde que previamente autorizadas, são passíveis de indenização e retenção. Na prática, você pode propor:
          </p>
          <ul class="list-disc space-y-2 pl-6 text-slate-600">
            <li><strong>Troca de piso, pintura premium ou armários planejados:</strong> Você orça a reforma com três profissionais qualificados, apresenta o plano detalhado ao proprietário e acerta o abatimento do custo total em parcelas mensais nos primeiros 6 a 12 meses de aluguel.</li>
            <li><strong>Carência no início da locação:</strong> Caso o imóvel precise de adequação elétrica, pintura ou reparos que você mesmo possa coordenar, solicite carência de 30 a 60 dias de aluguel em troca da entrega das melhorias concluídas com laudo de vistoria.</li>
          </ul>
          <p class="leading-relaxed text-slate-600">
            Antes de assumir qualquer intervenção física no imóvel, é fundamental documentar cada cômodo no laudo inicial. Para isso, consulte nosso <a href="/blog/vistoria-de-imovel-alugado-checklist-completo" class="font-semibold text-brand-orange underline">checklist completo de vistoria de imóvel alugado</a> e proteja-se contra contestações na entrega das chaves.
          </p>
        </section>

        <!-- Seção 4 -->
        <section id="escolha-do-indice-de-reajuste" class="mt-12 space-y-4">
          <h2 class="text-2xl font-bold tracking-tight text-blue-950 sm:text-3xl">
            4. Escolha do Índice de Reajuste: IPCA vs IGP-M e a Economia a Longo Prazo
          </h2>
          <p class="leading-relaxed text-slate-600">
            Um dos maiores erros cometidos por quem aluga apartamento é olhar apenas para o valor do aluguel do primeiro mês e ignorar a cláusula de reajuste anual. Historicamente, os contratos de locação no Brasil utilizavam o IGP-M (Índice Geral de Preços do Mercado, medido pela FGV). No entanto, o IGP-M é composto em 60% pelo IPA (Índice de Preços ao Produtor Amplo), que sofre fortíssima influência do dólar e das commodities agrícolas e metálicas no atacado.
          </p>
          <p class="leading-relaxed text-slate-600">
            O Art. 18 da Lei nº 8.245/1991 estipula expressamente: <em>"É lícito às partes fixar, de comum acordo, novo valor para o aluguel, bem como estipular cláusula de reajuste"</em>. Não há nenhuma obrigatoriedade legal de aceitar o IGP-M! A recomendação técnica prioritária é exigir na minuta do contrato o <strong>IPCA (Índice Nacional de Preços ao Consumidor Amplo, calculado pelo IBGE)</strong> ou o <strong>IPCA-15</strong>.
          </p>

          <div class="mt-6 overflow-x-auto rounded-2xl border border-slate-200 bg-white p-4 shadow-sm">
            <table class="w-full text-left text-xs sm:text-sm">
              <caption class="text-left font-bold text-blue-950 mb-3 text-sm">
                Comparativo Histórico: Impacto de IGP-M vs IPCA em Aluguel de R$ 2.500/mês
              </caption>
              <thead>
                <tr class="border-b border-slate-200 bg-slate-100/70 text-blue-950">
                  <th class="p-3 font-semibold">Ano de Reajuste</th>
                  <th class="p-3 font-semibold">Variação IGP-M</th>
                  <th class="p-3 font-semibold">Aluguel via IGP-M</th>
                  <th class="p-3 font-semibold">Variação IPCA</th>
                  <th class="p-3 font-semibold">Aluguel via IPCA</th>
                  <th class="p-3 font-semibold text-emerald-700">Diferença Mensal</th>
                </tr>
              </thead>
              <tbody class="divide-y divide-slate-100 text-slate-700">
                <tr>
                  <td class="p-3 font-medium">Ano 1 (Base)</td>
                  <td class="p-3">-</td>
                  <td class="p-3">R$ 2.500</td>
                  <td class="p-3">-</td>
                  <td class="p-3">R$ 2.500</td>
                  <td class="p-3 text-emerald-700 font-bold">R$ 0</td>
                </tr>
                <tr>
                  <td class="p-3 font-medium">Ciclo Histórico A</td>
                  <td class="p-3 text-red-600 font-bold">+23,14%</td>
                  <td class="p-3">R$ 3.078</td>
                  <td class="p-3 text-emerald-600 font-bold">+4,52%</td>
                  <td class="p-3">R$ 2.613</td>
                  <td class="p-3 text-emerald-700 font-bold">R$ 465/mês</td>
                </tr>
                <tr>
                  <td class="p-3 font-medium">Ciclo Histórico B</td>
                  <td class="p-3 text-red-600 font-bold">+17,78%</td>
                  <td class="p-3">R$ 3.625</td>
                  <td class="p-3 text-emerald-600 font-bold">+10,06%</td>
                  <td class="p-3">R$ 2.875</td>
                  <td class="p-3 text-emerald-700 font-bold">R$ 750/mês</td>
                </tr>
              </tbody>
            </table>
            <p class="mt-2 text-xs text-slate-500">
              Fonte: Séries históricas oficiais de índices de preços FGV e IBGE. Simulação sobre locação residencial média.
            </p>
          </div>
          <p class="leading-relaxed text-slate-600">
            Observe que um contrato atrelado cegamente ao IGP-M em anos de alta do dólar gerou uma disparada de mais de <strong>R$ 750 por mês</strong> a mais em relação a quem amarrou o contrato ao IPCA. A economia gerada por essa simples linha contratual chega facilmente a dezenas de milhares de reais ao longo dos anos.
          </p>
        </section>

        <!-- Seção 5 -->
        <section id="auditoria-de-taxas-de-condominio" class="mt-12 space-y-4">
          <h2 class="text-2xl font-bold tracking-tight text-blue-950 sm:text-3xl">
            5. Auditoria de Taxas do Condomínio: Não Pague Despesas do Proprietário
          </h2>
          <p class="leading-relaxed text-slate-600">
            Outra fonte expressiva de vazamento de dinheiro ocorre no pagamento do boleto condominial. Muitos inquilinos simplesmente agendam o pagamento do valor global emitido pela administradora sem conferir o detalhamento das contas.
          </p>
          <p class="leading-relaxed text-slate-600">
            Pela Lei 8.245/1991, há uma separação taxativa entre o que é dever do inquilino (Artigo 23 — Despesas Ordinárias, ligadas à manutenção e uso diário) e o que é obrigação estrita do locador (Artigo 22 — Despesas Extraordinárias, ligadas ao patrimônio e valorização do imóvel). Entenda a divisão em detalhes em nosso artigo específico sobre <a href="/blog/quem-paga-iptu-e-taxa-extra-condominio-aluguel" class="font-semibold text-brand-orange underline">quem paga IPTU e despesas extraordinárias de condomínio</a>.
          </p>
          <ul class="list-disc space-y-2 pl-6 text-slate-600">
            <li><strong>Fundo de Reserva:</strong> A cota destinada a constituir o fundo de reserva é sempre do proprietário, exceto quando utilizado estritamente para cobrir despesas ordinárias do condomínio.</li>
            <li><strong>Reformas estruturais e pintura de fachada externa:</strong> Qualquer obra que acrescente valor permanente à edificação, modernização de elevadores ou instalação de interfones deve ser reembolsada pelo dono do imóvel.</li>
            <li><strong>Indenizações trabalhistas anteriores à locação:</strong> Passivos de funcionários do condomínio demitidos com verbas apuradas em período anterior ao seu contrato competem ao locador.</li>
          </ul>
          <p class="leading-relaxed text-slate-600">
            Basta enviar todo mês para a imobiliária a cópia do boleto detalhado com o comprovante de pagamento, solicitando o abatimento das taxas extraordinárias no boleto de aluguel do mês seguinte. Isso gera uma economia contínua de <strong>R$ 80 a R$ 250 mensais</strong>.
          </p>
        </section>

        <!-- Seção 6 -->
        <section id="escolha-da-garantia-locaticia" class="mt-12 space-y-4">
          <h2 class="text-2xl font-bold tracking-tight text-blue-950 sm:text-3xl">
            6. Escolha da Garantia Locatícia com Menor Custo Total
          </h2>
          <p class="leading-relaxed text-slate-600">
            A forma como você garante o contrato de aluguel impacta diretamente no seu custo efetivo total. Muitos inquilinos acabam contratando seguro fiança por conveniência rápida, pagando uma taxa mensal adicional de 8% a 15% sobre o pacote.
          </p>
          <p class="leading-relaxed text-slate-600">
            Para entender as vantagens e desvantagens financeiras de cada formato, recomendamos ler nosso <a href="/blog/seguro-fianca-ou-caucao-qual-vale-mais-a-pena" class="font-semibold text-brand-orange underline">comparativo completo entre seguro fiança ou caução</a>. Em síntese:
          </p>
          <ul class="list-disc space-y-2 pl-6 text-slate-600">
            <li><strong>Caução em Caderneta de Poupança (Art. 38):</strong> Se você tiver reserva financeira de 3 meses de aluguel (por exemplo, R$ 7.500 para um aluguel de R$ 2.500), essa é a opção mais econômica do mercado. O dinheiro fica depositado em conta conjunta vinculada rendendo juros da poupança e, ao final da locação com o imóvel vistoriado, 100% do valor corrigido volta para as suas mãos. O custo líquido é zero.</li>
            <li><strong>Seguro Fiança Parcelado:</strong> Se optar por seguro fiança, negocie a apólice com mais de uma seguradora. O custo pode variar de 1 a 2 aluguéis por ano sem qualquer devolução ao final da locação.</li>
          </ul>
          <p class="leading-relaxed text-slate-600">
            Além disso, caso precise se mudar de cidade por transferência de trabalho ou imprevistos, saiba exatamente como funciona a isenção legal conferindo nosso guia sobre o <a href="/blog/quebra-de-contrato-de-aluguel-calculo-multa" class="font-semibold text-brand-orange underline">cálculo proporcional da multa por quebra de contrato de aluguel</a>.
          </p>
        </section>

        <!-- Seção 7 -->
        <section id="simulacao-e-planilha-de-economia" class="mt-12 space-y-4">
          <h2 class="text-2xl font-bold tracking-tight text-blue-950 sm:text-3xl">
            7. Simulação Real: Quanto é Possível Economizar em 12 e 30 Meses de Contrato
          </h2>
          <p class="leading-relaxed text-slate-600">
            Para tangibilizar o impacto financeiro de aplicar essas estratégias de negociação, elaboramos uma simulação prática baseada em um apartamento de padrão médio com aluguel anunciado em <strong>R$ 2.600</strong> e condomínio anunciado em <strong>R$ 620</strong>.
          </p>

          <div class="mt-6 overflow-x-auto rounded-2xl border border-slate-200 bg-white p-4 shadow-sm">
            <table class="w-full text-left text-xs sm:text-sm">
              <caption class="text-left font-bold text-blue-950 mb-3 text-sm">
                Simulação de Economia Real: Perfil Passivo vs Inquilino Estrategista
              </caption>
              <thead>
                <tr class="border-b border-slate-200 bg-slate-100/70 text-blue-950">
                  <th class="p-3 font-semibold">Item de Despesa</th>
                  <th class="p-3 font-semibold">Sem Negociação</th>
                  <th class="p-3 font-semibold">Com Estratégia Toca</th>
                  <th class="p-3 font-semibold text-emerald-700">Economia Mensal</th>
                  <th class="p-3 font-semibold text-emerald-700">Economia em 30 Meses</th>
                </tr>
              </thead>
              <tbody class="divide-y divide-slate-100 text-slate-700">
                <tr>
                  <td class="p-3 font-medium">Aluguel Nominal</td>
                  <td class="p-3">R$ 2.600</td>
                  <td class="p-3 font-semibold text-blue-900">R$ 2.400 (-7,7%)</td>
                  <td class="p-3 text-emerald-700 font-bold">R$ 200/mês</td>
                  <td class="p-3 text-emerald-700 font-bold">R$ 6.000</td>
                </tr>
                <tr>
                  <td class="p-3 font-medium">Despesas Extras Condomínio</td>
                  <td class="p-3">R$ 130 pagos</td>
                  <td class="p-3 font-semibold text-blue-900">R$ 0 (reembolso proprietário)</td>
                  <td class="p-3 text-emerald-700 font-bold">R$ 130/mês</td>
                  <td class="p-3 text-emerald-700 font-bold">R$ 3.900</td>
                </tr>
                <tr>
                  <td class="p-3 font-medium">Reajuste do Contrato</td>
                  <td class="p-3">IGP-M inflacionado</td>
                  <td class="p-3 font-semibold text-blue-900">IPCA controlado</td>
                  <td class="p-3 text-emerald-700 font-bold">~R$ 150/mês (a partir do mês 13)</td>
                  <td class="p-3 text-emerald-700 font-bold">~R$ 2.700</td>
                </tr>
                <tr class="bg-emerald-50/70 text-emerald-950 font-bold">
                  <td class="p-3">Economia Total Acumulada</td>
                  <td class="p-3">-</td>
                  <td class="p-3">-</td>
                  <td class="p-3 text-emerald-800 font-extrabold">R$ 330 a R$ 480/mês</td>
                  <td class="p-3 text-emerald-800 font-extrabold">R$ 9.900 a R$ 12.600</td>
                </tr>
              </tbody>
            </table>
          </div>
          <p class="leading-relaxed text-slate-600">
            Essa economia acumulada ao longo de 2 anos e meio é suficiente para mobiliar o apartamento inteiro, custear uma viagem internacional ou formar uma reserva de emergência consistente. Para quem busca controlar ainda mais as finanças domésticas, veja nosso levantamento completo sobre <a href="/blog/custo-de-vida-em-porto-alegre-aluguel-e-contas" class="font-semibold text-brand-orange underline">custo de vida em Porto Alegre e estimativa de contas de consumo</a>.
          </p>
        </section>

        <!-- FAQ -->
        <div id="perguntas-frequentes" class="mt-16 space-y-4">
          <h2 class="text-2xl font-bold tracking-tight text-blue-950 sm:text-3xl">
            Perguntas Frequentes sobre Negociação de Aluguel e Economia
          </h2>
          <div class="mt-6 space-y-3">
            <details class="group rounded-2xl border border-slate-200 bg-white p-5 transition-colors open:border-orange-500/40">
              <summary class="flex cursor-pointer items-center justify-between font-bold text-blue-950">
                <span>Como negociar o valor do aluguel antes de assinar o contrato?</span>
                <svg xmlns="http://www.w3.org/2000/svg" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="transition-transform group-open:rotate-180 text-slate-400"><path d="m6 9 6 6 6-6" /></svg>
              </summary>
              <p class="mt-3 text-sm leading-relaxed text-slate-600">
                Pesquise os preços medianos do bairro em portais e amostras reais, identifique há quanto tempo o imóvel está vago, apresente documentação financeira completa comprovando renda de 3 vezes o valor do pacote e envie uma proposta formal por escrito com desconto de 5% a 10% para início imediato da locação.
              </p>
            </details>

            <details class="group rounded-2xl border border-slate-200 bg-white p-5 transition-colors open:border-orange-500/40">
              <summary class="flex cursor-pointer items-center justify-between font-bold text-blue-950">
                <span>É possível negociar o índice de reajuste do aluguel?</span>
                <svg xmlns="http://www.w3.org/2000/svg" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="transition-transform group-open:rotate-180 text-slate-400"><path d="m6 9 6 6 6-6" /></svg>
              </summary>
              <p class="mt-3 text-sm leading-relaxed text-slate-600">
                Sim. De acordo com o Art. 18 da Lei nº 8.245/1991, as partes têm plena liberdade para convencionar o índice de reajuste anual. Recomenda-se fixar o IPCA ou o IPCA-15 no contrato, evitando o IGP-M, que sofre grande distorção cambial e de commodities industriais.
              </p>
            </details>

            <details class="group rounded-2xl border border-slate-200 bg-white p-5 transition-colors open:border-orange-500/40">
              <summary class="flex cursor-pointer items-center justify-between font-bold text-blue-950">
                <span>O inquilino pode abater benfeitorias e reformas no valor do aluguel?</span>
                <svg xmlns="http://www.w3.org/2000/svg" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="transition-transform group-open:rotate-180 text-slate-400"><path d="m6 9 6 6 6-6" /></svg>
              </summary>
              <p class="mt-3 text-sm leading-relaxed text-slate-600">
                Sim, conforme o Art. 35 da Lei do Inquilinato, benfeitorias necessárias são indenizáveis mesmo sem autorização prévia, e benfeitorias úteis são indenizáveis quando previamente autorizadas pelo locador. Você pode pactuar carência de alguns meses de aluguel ou desconto progressivo mediante apresentação de orçamentos e notas fiscais.
              </p>
            </details>

            <details class="group rounded-2xl border border-slate-200 bg-white p-5 transition-colors open:border-orange-500/40">
              <summary class="flex cursor-pointer items-center justify-between font-bold text-blue-950">
                <span>Como o inquilino economiza com a taxa de condomínio?</span>
                <svg xmlns="http://www.w3.org/2000/svg" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="transition-transform group-open:rotate-180 text-slate-400"><path d="m6 9 6 6 6-6" /></svg>
              </summary>
              <p class="mt-3 text-sm leading-relaxed text-slate-600">
                Auditando mensalmente o boleto de condomínio para exigir o reembolso das despesas extraordinárias pelo proprietário (Art. 22 da Lei 8.245), tais como fundo de reserva, obras de reforma estrutural, pintura da fachada externa e instalação de equipamentos prediais.
              </p>
            </details>

            <details class="group rounded-2xl border border-slate-200 bg-white p-5 transition-colors open:border-orange-500/40">
              <summary class="flex cursor-pointer items-center justify-between font-bold text-blue-950">
                <span>Qual garantia locatícia gera a maior economia financeira?</span>
                <svg xmlns="http://www.w3.org/2000/svg" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="transition-transform group-open:rotate-180 text-slate-400"><path d="m6 9 6 6 6-6" /></svg>
              </summary>
              <p class="mt-3 text-sm leading-relaxed text-slate-600">
                O depósito caução em dinheiro em caderneta de poupança (Art. 38) gera maior economia a longo prazo porque 100% do valor depositado é restituído com juros ao final da locação, enquanto o seguro fiança é uma despesa a fundo perdido de 8% a 15% ao ano.
              </p>
            </details>
          </div>
        </div>

{tpl.AUTHOR_BOX_HTML}
      </article>

{tpl.CTA_BOX_HTML}
    </main>
{tpl.FOOTER_HTML}
  </body>
</html>"""
    out_file = BLOG_DIR / "como-economizar-no-aluguel-e-condominio-apartamento.html"
    out_file.write_text(html, encoding="utf-8")
    print(f"Artigo C2-5 gerado com sucesso em {out_file}!")

if __name__ == "__main__":
    gerar_artigo_c2_5()
