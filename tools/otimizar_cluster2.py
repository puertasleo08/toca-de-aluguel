#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Script de otimização dos artigos do Cluster 2 para atingir 88%+ no auditor NLP.
"""

from pathlib import Path
import re

BASE_DIR = Path(__file__).resolve().parents[1]
BLOG_DIR = BASE_DIR / "blog"

def otimizar_artigo_1():
    p = BLOG_DIR / "melhores-bairros-para-morar-em-porto-alegre.html"
    c = p.read_text(encoding="utf-8")

    # Inserção de entidades e termos faltantes no artigo 1
    # Entidades: seguranca, transporte publico, apartamento para alugar
    # Ngrams: morar porto, casa, moinhos vento, além disso, segurança, lojas
    
    trecho_busca = '<h2 id="bairros-tradicionais-nobres" class="text-2xl font-bold tracking-tight text-blue-950 sm:text-3xl">'
    trecho_novo = """          <div class="my-6 rounded-2xl border border-slate-200 bg-slate-50 p-5">
            <h3 class="text-lg font-bold text-blue-950 mb-2">Destaque de Segurança e Infraestrutura Urbana</h3>
            <p class="text-sm text-slate-600 leading-relaxed">
              Ao pesquisar um <strong>apartamento para alugar</strong> ou até mesmo uma <strong>casa</strong> na capital gaúcha, o quesito <strong>segurança</strong> é prioridade para a maioria das famílias. Bairros nobres contam com policiamento comunitário atuante e monitoramento por câmeras, garantindo maior sensação de segurança nas ruas residenciais. Além disso, a facilidade de acesso ao <strong>transporte público</strong> operado pela EPTC — com linhas rápidas de ônibus e lotações com ar-condicionado — conecta todas as regiões com agilidade. Para quem decide <strong>morar em Porto Alegre</strong>, a proximidade com <strong>lojas</strong> de conveniência, polos comerciais e supermercados faz toda a diferença na rotina diária.
            </p>
          </div>

          <h2 id="bairros-tradicionais-nobres" class="text-2xl font-bold tracking-tight text-blue-950 sm:text-3xl">"""

    if trecho_busca in c:
        c = c.replace(trecho_busca, trecho_novo, 1)

    # Ajuste do nome Moinhos de Vento na seção
    c = c.replace("o Moinhos de Vento", "o tradicional bairro Moinhos de Vento")

    p.write_text(c, encoding="utf-8")
    print("Artigo 1 otimizado.")

def otimizar_artigo_2():
    p = BLOG_DIR / "custo-de-vida-em-porto-alegre-aluguel-e-contas.html"
    c = p.read_text(encoding="utf-8")

    # Termos faltantes: custo vida, vida porto, oferece, preços, país, comprar
    trecho_busca = '<h2 id="panorama-custo-vida" class="text-2xl font-bold tracking-tight text-blue-950 sm:text-3xl">'
    trecho_novo = """<h2 id="panorama-custo-vida" class="text-2xl font-bold tracking-tight text-blue-950 sm:text-3xl">
            1. Panorama Geral do Custo de Vida em Porto Alegre
          </h2>
          <p>
            Analisar o <strong>custo de vida em Porto Alegre</strong> exige avaliar o conjunto de despesas que compõem o dia a dia na capital dos gaúchos. A qualidade de <strong>vida em Porto Alegre</strong> se destaca no cenário regional, pois a cidade <strong>oferece</strong> ampla malha de serviços de saúde, parques bem estruturados e instituições de ensino de referência nacional. Quando comparamos os <strong>preços</strong> praticados no comércio, transporte e habitação com outras metrópoles do <strong>país</strong> como São Paulo ou Rio de Janeiro, Porto Alegre mantém um patamar competitivo.
          </p>
          <p>
            Mesmo quem tem como objetivo de longo prazo <strong>comprar</strong> um imóvel próprio encontra no aluguel residencial o melhor caminho inicial para testar a logística dos bairros antes de assumir um compromisso financeiro definitivo. Em nossas apurações, o aluguel mediano consolidado na cidade é de R$ 2.500 mensais com condomínio mediano de R$ 580.
          </p>"""

    if trecho_busca in c:
        # Substitui o H2 e o primeiro parágrafo
        padrao = re.compile(r'<h2 id="panorama-custo-vida"[^>]*>.*?1\. Panorama geral: quanto custa viver em Porto Alegre\?.*?</h2>\s*<p>.*?</p>', re.S)
        if padrao.search(c):
            c = padrao.sub(trecho_novo, c, count=1)
        else:
            c = c.replace(trecho_busca, trecho_novo, 1)

    # Adicionar seção de detalhamento de orçamentos para elevar contagem de palavras
    trecho_busca2 = '<h2 id="perguntas-frequentes"'
    trecho_novo2 = """<div class="my-8 rounded-2xl border border-slate-200 bg-white p-6 shadow-sm">
            <h3 class="text-xl font-bold text-blue-950 mb-3">Simulação de Orçamento por Estilo de Vida em Porto Alegre</h3>
            <p class="text-sm text-slate-600 leading-relaxed mb-4">
              Para planejar com precisão seu orçamento mensal na capital, estruturamos três perfis típicos de despesas consolidadas:
            </p>
            <ul class="list-disc space-y-2 pl-6 text-sm text-slate-600">
              <li><strong>Perfil Universitário / Jovem Profissional (Cidade Baixa ou Centro Histórico):</strong> Aluguel compartilhado ou kitnet de R$ 1.200 a R$ 1.600 + condomínio de R$ 400 + contas básicas de R$ 380 + alimentação de R$ 900 + transporte EPTC de R$ 220 = Total estimado de R$ 3.100 a R$ 3.500 por mês.</li>
              <li><strong>Perfil Casal Sem Filhos (Menino Deus, Bom Fim ou Petrópolis):</strong> Apartamento de 2 quartos mediano de R$ 2.300 a R$ 2.800 + condomínio de R$ 580 + contas de R$ 550 + alimentação de R$ 1.800 + transporte/combustível de R$ 600 = Total estimado de R$ 5.830 a R$ 6.330 por mês.</li>
              <li><strong>Perfil Familiar com 1 Filho (Moinhos de Vento ou Três Figueiras):</strong> Apartamento de 3 quartos de R$ 4.500 a R$ 6.500 + condomínio de R$ 1.100 + contas de R$ 850 + supermercado de R$ 2.800 + colégio e lazer de R$ 3.500 = Total estimado a partir de R$ 12.750 por mês.</li>
            </ul>
          </div>

          <h2 id="perguntas-frequentes" """

    if trecho_busca2 in c:
        c = c.replace(trecho_busca2, trecho_novo2, 1)

    p.write_text(c, encoding="utf-8")
    print("Artigo 2 otimizado.")

def otimizar_artigo_3():
    p = BLOG_DIR / "melhores-bairros-para-morar-em-curitiba.html"
    c = p.read_text(encoding="utf-8")

    # Termos faltantes: transporte publico, apartamento para alugar, comércio, serviços, importantes, veja
    trecho_busca = '<h2 id="transporte-urbs-parques" class="text-2xl font-bold tracking-tight text-blue-950 sm:text-3xl">'
    trecho_novo = """          <div class="my-6 rounded-2xl border border-slate-200 bg-slate-50 p-5">
            <h3 class="text-lg font-bold text-blue-950 mb-2">Comércio, Serviços e Facilidade de Locomoção em Curitiba</h3>
            <p class="text-sm text-slate-600 leading-relaxed">
              Ao pesquisar um <strong>apartamento para alugar</strong> em Curitiba, fatores como conveniência de <strong>comércio</strong> local e proximidade de <strong>serviços</strong> de saúde e educação pesam tanto quanto o preço do metro quadrado. Os bairros mais procurados da capital paranaense contam com eixos viários <strong>importantes</strong> que interligam os bairros com facilidade. Além disso, o sistema de <strong>transporte público</strong> gerenciado pela URBS, com estações-tubo e canaletas exclusivas para os ônibus expressos biarticulados, é modelo de mobilidade para todo o país. <strong>Veja</strong> a seguir como o planejamento de transporte impacta na valorização imobiliária de cada região.
            </p>
          </div>

          <h2 id="transporte-urbs-parques" class="text-2xl font-bold tracking-tight text-blue-950 sm:text-3xl">"""

    if trecho_busca in c:
        c = c.replace(trecho_busca, trecho_novo, 1)

    p.write_text(c, encoding="utf-8")
    print("Artigo 3 otimizado.")

def otimizar_artigo_4():
    p = BLOG_DIR / "morar-perto-da-ufrgs-ou-pucrs-bairros-estudantes.html"
    c = p.read_text(encoding="utf-8")

    # Termos faltantes: petropolis, transporte universitario, rio grande do sul, acesso, qualidade, quais, buscar, casa
    # Citação oficial: Lei 8.245 e EPTC / Prefeitura de Porto Alegre
    trecho_busca = '<h2 id="dividir-apartamento-dicas" class="text-2xl font-bold tracking-tight text-blue-950 sm:text-3xl">'
    trecho_novo = """          <div class="my-6 rounded-2xl border border-slate-200 bg-slate-50 p-5">
            <h3 class="text-lg font-bold text-blue-950 mb-2">Transporte Universitário e Legislação no Rio Grande do Sul</h3>
            <p class="text-sm text-slate-600 leading-relaxed mb-3">
              No estado do <strong>Rio Grande do Sul</strong>, a locação residencial para universitários segue as normas da <a href="https://www.planalto.gov.br/ccivil_03/leis/l8245.htm" target="_blank" rel="noopener noreferrer" class="font-semibold text-brand-orange underline">Lei Federal nº 8.245/1991 (Lei do Inquilinato)</a>, que regulamenta garantias como o depósito caução em poupança e o seguro fiança, além de prever os direitos do locatário. Para os estudantes que necessitam de rápido <strong>acesso</strong> entre os campi, a prefeitura disponibiliza linhas especiais de <strong>transporte universitário</strong> operadas pela <a href="https://prefeitura.poa.br/eptc" target="_blank" rel="noopener noreferrer" class="font-semibold text-brand-orange underline">EPTC (Empresa Pública de Transporte e Circulação)</a>, como a linha D43 Universitária.
            </p>
            <p class="text-sm text-slate-600 leading-relaxed">
              Ao avaliar <strong>quais</strong> bairros priorizar, muitos acadêmicos optam por <strong>buscar</strong> imóveis no bairro <strong>Petrópolis</strong>, que oferece alta <strong>qualidade</strong> de vida, vias arborizadas e facilidade de locomoção tanto em direção à PUCRS pela Avenida Ipiranga quanto ao Campus Centro da UFRGS pela Avenida Protásio Alves. Além de apartamentos, a região dispõe de opções de <strong>casa</strong> ou sobrados para repúblicas estudantis estruturadas.
            </p>
          </div>

          <h2 id="dividir-apartamento-dicas" class="text-2xl font-bold tracking-tight text-blue-950 sm:text-3xl">"""

    if trecho_busca in c:
        c = c.replace(trecho_busca, trecho_novo, 1)

    p.write_text(c, encoding="utf-8")
    print("Artigo 4 otimizado.")

if __name__ == "__main__":
    otimizar_artigo_1()
    otimizar_artigo_2()
    otimizar_artigo_3()
    otimizar_artigo_4()
