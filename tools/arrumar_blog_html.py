#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Reorganiza blog.html com exatamente os 10 artigos distintos dos Clusters 1 e 2.
"""

from pathlib import Path
import re

p = Path("blog.html")
c = p.read_text(encoding="utf-8")

# Extrai todos os blocos de <article>
arts = re.findall(r'<article\b[^>]*>.*?</article>', c, re.S)

# Mapeia por slug
slug_map = {}
for a in arts:
    m = re.search(r'href=[\'"]/blog/([a-z0-9\-]+)[\'"]', a)
    if m:
        slug = m.group(1)
        if slug not in slug_map:
            slug_map[slug] = a

ordem_c1 = [
    "alugar-apartamento-sem-fiador-como-funciona",
    "seguro-fianca-ou-caucao-qual-vale-mais-a-pena",
    "quem-paga-iptu-e-taxa-extra-condominio-aluguel",
    "vistoria-de-imovel-alugado-checklist-completo",
    "quebra-de-contrato-de-aluguel-calculo-multa"
]

ordem_c2 = [
    "melhores-bairros-para-morar-em-porto-alegre",
    "custo-de-vida-em-porto-alegre-aluguel-e-contas",
    "melhores-bairros-para-morar-em-curitiba",
    "morar-perto-da-ufrgs-ou-pucrs-bairros-estudantes",
    "como-economizar-no-aluguel-e-condominio-apartamento"
]

grid_c1_html = "\n\n".join([slug_map[s] for s in ordem_c1 if s in slug_map])
grid_c2_html = "\n\n".join([slug_map[s] for s in ordem_c2 if s in slug_map])

novo_conteudo_secoes = f"""      <!-- Seção Cluster 1: Garantias, Contratos e Direitos -->
      <section id="cluster-garantias" class="mx-auto max-w-6xl px-4 py-8 sm:px-6 lg:px-8" aria-label="Artigos de Garantias, Contratos e Direitos">
        <div class="mb-6 flex items-center justify-between border-b border-slate-200/80 pb-3">
          <div>
            <h2 class="text-xl font-bold tracking-tight text-blue-950 sm:text-2xl">Garantias, Contratos e Direitos</h2>
            <p class="text-xs text-slate-500 sm:text-sm">Orientações jurídicas e financeiras baseadas na Lei do Inquilinato (Lei nº 8.245/1991)</p>
          </div>
          <span class="rounded-full bg-orange-100 px-3 py-1 text-xs font-bold text-brand-orange-hot">5 Artigos</span>
        </div>
        <div class="grid gap-8 md:grid-cols-2 lg:grid-cols-3">
{grid_c1_html}
        </div>
      </section>

      <!-- Seção Cluster 2: Custo de Vida e Onde Morar no Sul -->
      <section id="cluster-mercado-sul" class="mx-auto max-w-6xl px-4 py-8 sm:px-6 lg:px-8" aria-label="Artigos de Custo de Vida e Onde Morar no Sul">
        <div class="mb-6 flex items-center justify-between border-b border-slate-200/80 pb-3">
          <div>
            <h2 class="text-xl font-bold tracking-tight text-blue-950 sm:text-2xl">Custo de Vida e Onde Morar nas Capitais do Sul</h2>
            <p class="text-xs text-slate-500 sm:text-sm">Mapeamento objetivo de bairros, custos reais de aluguel e estratégias de negociação em Porto Alegre e Curitiba</p>
          </div>
          <span class="rounded-full bg-blue-100 px-3 py-1 text-xs font-bold text-blue-950">5 Artigos</span>
        </div>
        <div class="grid gap-8 md:grid-cols-2 lg:grid-cols-3">
{grid_c2_html}
        </div>
      </section>"""

# Substitui a seção inteira do grid antiga
c_nova = re.sub(
    r'<!-- Grid de Artigos do Cluster 1 -->.*?<!-- Banner de Interligação com Cidades -->',
    f'{novo_conteudo_secoes}\n\n      <!-- Banner de Interligação com Cidades -->',
    c,
    flags=re.S
)

p.write_text(c_nova, encoding="utf-8")
print("blog.html reorganizado com sucesso!")
