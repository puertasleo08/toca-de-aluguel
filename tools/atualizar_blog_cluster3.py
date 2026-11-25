import re

def main():
    blog_path = "blog.html"
    with open(blog_path, "r", encoding="utf-8") as f:
        html = f.read()

    # 1. Atualizar JSON-LD schema com os 5 artigos do Cluster 3
    schema_cluster3_items = """              {
                "@type": "BlogPosting",
                "headline": "Como Negociar Valor do Aluguel e Economizar no Condomínio: 7 Estratégias",
                "url": "https://www.tocadealuguel.com.br/blog/como-economizar-no-aluguel-e-condominio-apartamento",
                "datePublished": "2026-11-24T10:00:00-03:00",
                "dateModified": "2026-11-24T10:00:00-03:00",
                "author": {
                  "@id": "https://www.tocadealuguel.com.br/#author-leonardo-puertas"
                }
              },
              {
                "@type": "BlogPosting",
                "headline": "Melhores Praias de Ubatuba para Ir com Crianças: Guia Familiar Completo",
                "url": "https://www.tocadealuguel.com.br/blog/melhores-praias-de-ubatuba-para-ir-com-criancas",
                "datePublished": "2026-11-24T10:00:00-03:00",
                "dateModified": "2026-11-24T10:00:00-03:00",
                "author": {
                  "@id": "https://www.tocadealuguel.com.br/#author-leonardo-puertas"
                }
              },
              {
                "@type": "BlogPosting",
                "headline": "Cuidados ao Alugar Casa de Temporada: Como Evitar Golpes e Alugar com Segurança",
                "url": "https://www.tocadealuguel.com.br/blog/contrato-de-aluguel-por-temporada-cuidados-golpes",
                "datePublished": "2026-11-24T10:00:00-03:00",
                "dateModified": "2026-11-24T10:00:00-03:00",
                "author": {
                  "@id": "https://www.tocadealuguel.com.br/#author-leonardo-puertas"
                }
              },
              {
                "@type": "BlogPosting",
                "headline": "Praia da Maranduba ou Praia do Lázaro: Qual Escolher para Ficar em Ubatuba?",
                "url": "https://www.tocadealuguel.com.br/blog/praia-da-maranduba-ou-lazaro-qual-escolher-ubatuba",
                "datePublished": "2026-11-24T10:00:00-03:00",
                "dateModified": "2026-11-24T10:00:00-03:00",
                "author": {
                  "@id": "https://www.tocadealuguel.com.br/#author-leonardo-puertas"
                }
              },
              {
                "@type": "BlogPosting",
                "headline": "Quanto Custa Viajar para Ubatuba no Fim de Semana? Custos Reais e Planilha",
                "url": "https://www.tocadealuguel.com.br/blog/quanto-custa-viajar-para-ubatuba-fim-de-semana",
                "datePublished": "2026-11-24T10:00:00-03:00",
                "dateModified": "2026-11-24T10:00:00-03:00",
                "author": {
                  "@id": "https://www.tocadealuguel.com.br/#author-leonardo-puertas"
                }
              },
              {
                "@type": "BlogPosting",
                "headline": "Praias que Aceitam Cachorro em Ubatuba: Regras Oficiais e Casas Pet Friendly",
                "url": "https://www.tocadealuguel.com.br/blog/casas-que-aceitam-pets-em-ubatuba-regras-praias",
                "datePublished": "2026-11-24T10:00:00-03:00",
                "dateModified": "2026-11-24T10:00:00-03:00",
                "author": {
                  "@id": "https://www.tocadealuguel.com.br/#author-leonardo-puertas"
                }
              }"""

    target_schema = """              {
                "@type": "BlogPosting",
                "headline": "Como Negociar Valor do Aluguel e Economizar no Condomínio: 7 Estratégias",
                "url": "https://www.tocadealuguel.com.br/blog/como-economizar-no-aluguel-e-condominio-apartamento",
                "datePublished": "2026-11-24T10:00:00-03:00",
                "dateModified": "2026-11-24T10:00:00-03:00",
                "author": {
                  "@id": "https://www.tocadealuguel.com.br/#author-leonardo-puertas"
                }
              }"""

    if target_schema in html:
        html = html.replace(target_schema, schema_cluster3_items, 1)
        print("1. JSON-LD schema do blog.html atualizado com 15 artigos.")
    else:
        print("AVISO: target_schema não encontrado no blog.html.")

    # 2. Atualizar abas / contadores de artigos
    target_tabs = """        <!-- Abas / Categorias -->
        <div class="mt-8 flex flex-wrap items-center gap-2 border-b border-slate-200/80 pb-4">
          <span class="rounded-full bg-brand-orange px-4 py-2 text-xs font-bold text-white shadow-sm">
            Todos os Artigos (10)
          </span>
          <a href="#cluster-garantias" class="rounded-full border border-slate-200 bg-white/70 px-4 py-2 text-xs font-semibold text-slate-700 hover:border-brand-orange hover:text-brand-orange transition-colors">
            Garantias, Contratos e Direitos (5)
          </a>
          <a href="#cluster-mercado-sul" class="rounded-full border border-slate-200 bg-white/70 px-4 py-2 text-xs font-semibold text-slate-700 hover:border-brand-orange hover:text-brand-orange transition-colors">
            Custo de Vida e Bairros no Sul (5)
          </a>
        </div>"""

    replacement_tabs = """        <!-- Abas / Categorias -->
        <div class="mt-8 flex flex-wrap items-center gap-2 border-b border-slate-200/80 pb-4">
          <span class="rounded-full bg-brand-orange px-4 py-2 text-xs font-bold text-white shadow-sm">
            Todos os Artigos (15)
          </span>
          <a href="#cluster-garantias" class="rounded-full border border-slate-200 bg-white/70 px-4 py-2 text-xs font-semibold text-slate-700 hover:border-brand-orange hover:text-brand-orange transition-colors">
            Garantias, Contratos e Direitos (5)
          </a>
          <a href="#cluster-mercado-sul" class="rounded-full border border-slate-200 bg-white/70 px-4 py-2 text-xs font-semibold text-slate-700 hover:border-brand-orange hover:text-brand-orange transition-colors">
            Custo de Vida e Bairros no Sul (5)
          </a>
          <a href="#cluster-temporada-ubatuba" class="rounded-full border border-slate-200 bg-white/70 px-4 py-2 text-xs font-semibold text-slate-700 hover:border-brand-orange hover:text-brand-orange transition-colors">
            Aluguel de Temporada e Praias (5)
          </a>
        </div>"""

    if target_tabs in html:
        html = html.replace(target_tabs, replacement_tabs, 1)
        print("2. Abas de categoria atualizadas com Cluster 3.")
    else:
        print("AVISO: target_tabs não encontrado no blog.html.")

    # 3. Adicionar seção do Cluster 3 antes do Banner de Interligação
    secao_cluster3 = """      <!-- Seção Cluster 3: Aluguel de Temporada, Praias e Planejamento -->
      <section id="cluster-temporada-ubatuba" class="mx-auto max-w-6xl px-4 py-8 sm:px-6 lg:px-8" aria-label="Artigos de Aluguel de Temporada e Praias">
        <div class="mb-6 flex items-center justify-between border-b border-slate-200/80 pb-3">
          <div>
            <h2 class="text-xl font-bold tracking-tight text-blue-950 sm:text-2xl">Aluguel de Temporada e Praias</h2>
            <p class="text-xs text-slate-500 sm:text-sm">Planejamento de viagem, melhores praias familiares, regras para pets e prevenção contra golpes no Litoral Norte</p>
          </div>
          <span class="rounded-full bg-emerald-100 px-3 py-1 text-xs font-bold text-emerald-800">5 Artigos</span>
        </div>
        <div class="grid gap-8 md:grid-cols-2 lg:grid-cols-3">
          <article class="group flex flex-col justify-between overflow-hidden rounded-3xl border border-white/80 bg-white/90 p-6 shadow-[0_12px_32px_-12px_rgba(11,31,58,0.08)] backdrop-blur-sm transition-all duration-300 hover:-translate-y-1 hover:border-orange-500/30 hover:shadow-[0_20px_40px_-16px_rgba(249,115,22,0.15)]">
            <div class="space-y-4">
              <div class="flex items-center justify-between gap-2 text-xs">
                <span class="rounded-full bg-blue-100 px-3 py-1 font-bold text-blue-950">Família &amp; Praias</span>
                <span class="text-slate-400">8 min de leitura</span>
              </div>
              <h2 class="text-xl font-bold leading-snug tracking-tight text-blue-950 transition-colors group-hover:text-brand-orange">
                <a href="/blog/melhores-praias-de-ubatuba-para-ir-com-criancas" class="focus-visible:outline-none">
                  Melhores Praias de Ubatuba para Ir com Crianças: Guia Familiar Completo
                </a>
              </h2>
              <p class="text-sm leading-relaxed text-slate-600 line-clamp-3">
                Descubra as praias de mar calmo em Ubatuba: Praia do Lázaro, Maranduba, Domingas Dias, Enseada, Almada e Toninhas. Infraestrutura familiar, quiosques com ducha e facilidade de aluguel.
              </p>
            </div>
            <div class="mt-6 flex items-center justify-between border-t border-slate-100 pt-4 text-xs text-slate-500">
              <span>Por Leonardo Puertas</span>
              <time datetime="2026-11-24">24 nov 2026</time>
            </div>
          </article>

          <article class="group flex flex-col justify-between overflow-hidden rounded-3xl border border-white/80 bg-white/90 p-6 shadow-[0_12px_32px_-12px_rgba(11,31,58,0.08)] backdrop-blur-sm transition-all duration-300 hover:-translate-y-1 hover:border-orange-500/30 hover:shadow-[0_20px_40px_-16px_rgba(249,115,22,0.15)]">
            <div class="space-y-4">
              <div class="flex items-center justify-between gap-2 text-xs">
                <span class="rounded-full bg-rose-100 px-3 py-1 font-bold text-rose-800">Segurança &amp; Lei 8.245</span>
                <span class="text-slate-400">9 min de leitura</span>
              </div>
              <h2 class="text-xl font-bold leading-snug tracking-tight text-blue-950 transition-colors group-hover:text-brand-orange">
                <a href="/blog/contrato-de-aluguel-por-temporada-cuidados-golpes" class="focus-visible:outline-none">
                  Cuidados ao Alugar Casa de Temporada: Como Evitar Golpes e Alugar com Segurança
                </a>
              </h2>
              <p class="text-sm leading-relaxed text-slate-600 line-clamp-3">
                Aprenda a se proteger contra o golpe do falso anúncio de temporada. Direitos previstos nos Arts. 48 a 50 da Lei do Inquilinato, checagem no CRECI-SP, laudo de vistoria e o que fazer em caso de fraude.
              </p>
            </div>
            <div class="mt-6 flex items-center justify-between border-t border-slate-100 pt-4 text-xs text-slate-500">
              <span>Por Leonardo Puertas</span>
              <time datetime="2026-11-24">24 nov 2026</time>
            </div>
          </article>

          <article class="group flex flex-col justify-between overflow-hidden rounded-3xl border border-white/80 bg-white/90 p-6 shadow-[0_12px_32px_-12px_rgba(11,31,58,0.08)] backdrop-blur-sm transition-all duration-300 hover:-translate-y-1 hover:border-orange-500/30 hover:shadow-[0_20px_40px_-16px_rgba(249,115,22,0.15)]">
            <div class="space-y-4">
              <div class="flex items-center justify-between gap-2 text-xs">
                <span class="rounded-full bg-blue-100 px-3 py-1 font-bold text-blue-950">Comparativo de Praias</span>
                <span class="text-slate-400">7 min de leitura</span>
              </div>
              <h2 class="text-xl font-bold leading-snug tracking-tight text-blue-950 transition-colors group-hover:text-brand-orange">
                <a href="/blog/praia-da-maranduba-ou-lazaro-qual-escolher-ubatuba" class="focus-visible:outline-none">
                  Praia da Maranduba ou Praia do Lázaro: Qual Escolher para Ficar em Ubatuba?
                </a>
              </h2>
              <p class="text-sm leading-relaxed text-slate-600 line-clamp-3">
                Maranduba ou Lázaro? Comparativo direto entre comércio completo e animação vs calma residencial e acesso a pé à Domingas Dias e Sununga. Dados reais de diárias para acertar na hospedagem.
              </p>
            </div>
            <div class="mt-6 flex items-center justify-between border-t border-slate-100 pt-4 text-xs text-slate-500">
              <span>Por Leonardo Puertas</span>
              <time datetime="2026-11-24">24 nov 2026</time>
            </div>
          </article>

          <article class="group flex flex-col justify-between overflow-hidden rounded-3xl border border-white/80 bg-white/90 p-6 shadow-[0_12px_32px_-12px_rgba(11,31,58,0.08)] backdrop-blur-sm transition-all duration-300 hover:-translate-y-1 hover:border-orange-500/30 hover:shadow-[0_20px_40px_-16px_rgba(249,115,22,0.15)]">
            <div class="space-y-4">
              <div class="flex items-center justify-between gap-2 text-xs">
                <span class="rounded-full bg-emerald-100 px-3 py-1 font-bold text-emerald-800">Orçamento de Viagem</span>
                <span class="text-slate-400">8 min de leitura</span>
              </div>
              <h2 class="text-xl font-bold leading-snug tracking-tight text-blue-950 transition-colors group-hover:text-brand-orange">
                <a href="/blog/quanto-custa-viajar-para-ubatuba-fim-de-semana" class="focus-visible:outline-none">
                  Quanto Custa Viajar para Ubatuba no Fim de Semana? Custos Reais e Planilha
                </a>
              </h2>
              <p class="text-sm leading-relaxed text-slate-600 line-clamp-3">
                Planilha completa de gastos para um fim de semana em Ubatuba: hospedagem (mediana R$ 940 para 4 pessoas), combustível, pedágio, TPA e quiosques. Dicas comprovadas para economizar.
              </p>
            </div>
            <div class="mt-6 flex items-center justify-between border-t border-slate-100 pt-4 text-xs text-slate-500">
              <span>Por Leonardo Puertas</span>
              <time datetime="2026-11-24">24 nov 2026</time>
            </div>
          </article>

          <article class="group flex flex-col justify-between overflow-hidden rounded-3xl border border-white/80 bg-white/90 p-6 shadow-[0_12px_32px_-12px_rgba(11,31,58,0.08)] backdrop-blur-sm transition-all duration-300 hover:-translate-y-1 hover:border-orange-500/30 hover:shadow-[0_20px_40px_-16px_rgba(249,115,22,0.15)]">
            <div class="space-y-4">
              <div class="flex items-center justify-between gap-2 text-xs">
                <span class="rounded-full bg-amber-100 px-3 py-1 font-bold text-amber-900">Guia Pet Friendly</span>
                <span class="text-slate-400">7 min de leitura</span>
              </div>
              <h2 class="text-xl font-bold leading-snug tracking-tight text-blue-950 transition-colors group-hover:text-brand-orange">
                <a href="/blog/casas-que-aceitam-pets-em-ubatuba-regras-praias" class="focus-visible:outline-none">
                  Praias que Aceitam Cachorro em Ubatuba: Regras Oficiais e Casas Pet Friendly
                </a>
              </h2>
              <p class="text-sm leading-relaxed text-slate-600 line-clamp-3">
                Conheça a verdade jurídica sobre animais nas praias de Ubatuba: Lei Municipal 1.827/1999, proibição na areia e riscos sanitários. Onde passear com segurança e como alugar as 63% das casas com quintal.
              </p>
            </div>
            <div class="mt-6 flex items-center justify-between border-t border-slate-100 pt-4 text-xs text-slate-500">
              <span>Por Leonardo Puertas</span>
              <time datetime="2026-11-24">24 nov 2026</time>
            </div>
          </article>
        </div>
      </section>

      <!-- Banner de Interligação com Cidades -->"""

    target_banner_sep = "      <!-- Banner de Interligação com Cidades -->"
    if target_banner_sep in html:
        html = html.replace(target_banner_sep, secao_cluster3, 1)
        print("3. Seção do Cluster 3 inserida no blog.html.")
    else:
        print("AVISO: Banner de interligação não encontrado no blog.html.")

    # 4. Atualizar os botões do banner para incluir Ubatuba
    target_banner_buttons = """              <a
                href="/apartamentos-curitiba"
                class="inline-flex items-center gap-2 rounded-xl bg-white/10 px-5 py-2.5 text-sm font-bold text-white backdrop-blur-sm transition-all hover:bg-white/20 active:scale-95"
              >
                Apartamentos em Curitiba
              </a>"""

    replacement_banner_buttons = """              <a
                href="/apartamentos-curitiba"
                class="inline-flex items-center gap-2 rounded-xl bg-white/10 px-5 py-2.5 text-sm font-bold text-white backdrop-blur-sm transition-all hover:bg-white/20 active:scale-95"
              >
                Apartamentos em Curitiba
              </a>
              <a
                href="/casas-ubatuba"
                class="inline-flex items-center gap-2 rounded-xl bg-emerald-600 px-5 py-2.5 text-sm font-bold text-white shadow-md transition-all hover:bg-emerald-500 active:scale-95"
              >
                Casas em Ubatuba
              </a>"""

    if target_banner_buttons in html:
        html = html.replace(target_banner_buttons, replacement_banner_buttons, 1)
        print("4. Botão de Casas em Ubatuba adicionado ao banner.")
    else:
        print("AVISO: target_banner_buttons não encontrado no blog.html.")

    with open(blog_path, "w", encoding="utf-8") as f:
        f.write(html)
    print("blog.html atualizado e salvo com sucesso!")

if __name__ == "__main__":
    main()
