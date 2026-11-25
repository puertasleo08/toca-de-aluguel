#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Auditor Semântico Local de Conteúdo NLP para o Blog da Toca de Aluguel
Compara o <main> de cada artigo com o corpus dos 8 principais concorrentes orgânicos,
calculando cobertura semântica de n-grams/TF-IDF, densidade de entidades,
profundidade textual, estrutura de tabelas/listas e arquitetura de links.
Exigência mínima de aprovação: >= 85%.
"""

import sys
import re
import json
import math
import unicodedata
from pathlib import Path
from collections import Counter

# Mapeamento oficial dos artigos do Cluster 1
ARTIGOS_CLUSTER_1 = [
    {
        "slug": "alugar-apartamento-sem-fiador-como-funciona",
        "html_file": "blog/alugar-apartamento-sem-fiador-como-funciona.html",
        "corpus_file": "tools/blog_corpus/como-alugar-apartamento-sem-fiador.json",
        "kw_foco": "como alugar apartamento sem fiador",
        "entidades_chave": [
            "sem fiador", "seguro fiança", "caução", "depósito caução", "título de capitalização",
            "fiança digital", "lei do inquilinato", "lei 8.245", "comprovação de renda",
            "análise de crédito", "score", "imobiliária", "proprietário", "locador", "locatário",
            "cartão de crédito", "contrato de locação", "art. 37", "três meses", "devolução"
        ]
    },
    {
        "slug": "seguro-fianca-ou-caucao-qual-vale-mais-a-pena",
        "html_file": "blog/seguro-fianca-ou-caucao-qual-vale-mais-a-pena.html",
        "corpus_file": "tools/blog_corpus/seguro-fianca-ou-caucao.json",
        "kw_foco": "seguro fiança ou caução",
        "entidades_chave": [
            "seguro fiança", "caução", "depósito caução", "lei do inquilinato", "lei 8.245",
            "poupança", "caderneta de poupança", "rendimentos", "três aluguéis", "art. 38",
            "não reembolsável", "restituição", "seguradora", "sinistro", "inadimplência",
            "análise de crédito", "apolice", "custo benefício", "vale a pena", "desembolso"
        ]
    },
    {
        "slug": "quem-paga-iptu-e-taxa-extra-condominio-aluguel",
        "html_file": "blog/quem-paga-iptu-e-taxa-extra-condominio-aluguel.html",
        "corpus_file": "tools/blog_corpus/quem-paga-iptu-no-aluguel.json",
        "kw_foco": "quem paga iptu no aluguel",
        "entidades_chave": [
            "quem paga iptu", "despesas ordinárias", "despesas extraordinárias", "lei do inquilinato",
            "art. 22", "art. 23", "fundo de reserva", "reforma", "pintura da fachada",
            "manutenção", "prefeitura", "carnê", "locador", "locatário", "proprietário",
            "inquilino", "taxa de condomínio", "rateio", "contrato de locação", "assembleia"
        ]
    },
    {
        "slug": "vistoria-de-imovel-alugado-checklist-completo",
        "html_file": "blog/vistoria-de-imovel-alugado-checklist-completo.html",
        "corpus_file": "tools/blog_corpus/checklist-vistoria-de-imovel-alugado.json",
        "kw_foco": "checklist vistoria de imóvel alugado",
        "entidades_chave": [
            "vistoria de imóvel", "checklist", "vistoria inicial", "vistoria de entrada",
            "vistoria final", "vistoria de saída", "laudo de vistoria", "lei do inquilinato",
            "art. 22", "art. 23", "fotos", "danos pré-existentes", "parte elétrica",
            "parte hidráulica", "pintura", "infiltração", "rachadura", "desgaste natural",
            "contestação", "prazo", "chaves", "entrega das chaves"
        ]
    },
    {
        "slug": "quebra-de-contrato-de-aluguel-calculo-multa",
        "html_file": "blog/quebra-de-contrato-de-aluguel-calculo-multa.html",
        "corpus_file": "tools/blog_corpus/multa-por-quebra-de-contrato-de-aluguel.json",
        "kw_foco": "multa por quebra de contrato de aluguel",
        "entidades_chave": [
            "multa rescisória", "quebra de contrato", "rescisão antecipada", "cálculo proporcional",
            "lei do inquilinato", "art. 4º", "código civil", "art. 413", "três meses",
            "aviso prévio", "30 dias", "transferência de trabalho", "empregador", "isenção",
            "desocupação", "prazo determinado", "meses restantes", "fórmula", "entrega das chaves"
        ]
    }
]

# Mapeamento oficial dos artigos do Cluster 2
ARTIGOS_CLUSTER_2 = [
    {
        "slug": "melhores-bairros-para-morar-em-porto-alegre",
        "html_file": "blog/melhores-bairros-para-morar-em-porto-alegre.html",
        "corpus_file": "tools/blog_corpus/melhores-bairros-para-morar-em-porto-alegre.json",
        "kw_foco": "melhores bairros para morar em porto alegre",
        "entidades_chave": [
            "melhores bairros", "porto alegre", "moinhos de vento", "bela vista", "petropolis",
            "cidade baixa", "bom fim", "menino deus", "centro historico", "jardim botanico",
            "tres figueiras", "aluguel mediano", "parque da redencao", "parcao", "qualidade de vida",
            "seguranca", "transporte publico", "apartamento para alugar"
        ]
    },
    {
        "slug": "custo-de-vida-em-porto-alegre-aluguel-e-contas",
        "html_file": "blog/custo-de-vida-em-porto-alegre-aluguel-e-contas.html",
        "corpus_file": "tools/blog_corpus/custo-de-vida-em-porto-alegre.json",
        "kw_foco": "custo de vida em porto alegre",
        "entidades_chave": [
            "custo de vida", "porto alegre", "aluguel mediano", "condominio", "iptu",
            "energia eletrica", "agua e esgoto", "alimentacao", "transporte", "supermercado",
            "orcamento mensal", "gastos fixos", "moradia", "cidade baixa", "centro historico",
            "ibge", "eptc"
        ]
    },
    {
        "slug": "melhores-bairros-para-morar-em-curitiba",
        "html_file": "blog/melhores-bairros-para-morar-em-curitiba.html",
        "corpus_file": "tools/blog_corpus/melhores-bairros-para-morar-em-curitiba.json",
        "kw_foco": "melhores bairros para morar em curitiba",
        "entidades_chave": [
            "melhores bairros", "curitiba", "batel", "agua verde", "bigorrilho",
            "champagnat", "centro", "portao", "cabral", "juveve",
            "jardim botanico", "aluguel mediano", "parque barigui", "praca do japao",
            "qualidade de vida", "transporte publico", "urbs", "apartamento para alugar"
        ]
    },
    {
        "slug": "morar-perto-da-ufrgs-ou-pucrs-bairros-estudantes",
        "html_file": "blog/morar-perto-da-ufrgs-ou-pucrs-bairros-estudantes.html",
        "corpus_file": "tools/blog_corpus/onde-morar-perto-da-ufrgs-porto-alegre.json",
        "kw_foco": "onde morar perto da ufrgs porto alegre",
        "entidades_chave": [
            "ufrgs", "pucrs", "porto alegre", "onde morar", "campus centro",
            "campus do vale", "estudantes", "cidade baixa", "bom fim", "jardim botanico",
            "partenon", "santana", "petropolis", "aluguel", "transporte universitario",
            "onibus", "dividir apartamento", "moradia estudantil"
        ]
    },
    {
        "slug": "como-economizar-no-aluguel-e-condominio-apartamento",
        "html_file": "blog/como-economizar-no-aluguel-e-condominio-apartamento.html",
        "corpus_file": "tools/blog_corpus/como-negociar-valor-do-aluguel.json",
        "kw_foco": "como negociar valor do aluguel",
        "entidades_chave": [
            "negociar aluguel", "economizar", "condominio", "valor do aluguel", "proposta",
            "desconto", "reajuste", "igp-m", "ipca", "benfeitorias",
            "vistoria", "proprietario", "imobiliaria", "contraproposta", "orcamento",
            "lei do inquilinato", "art. 18"
        ]
    }
]

# Mapeamento oficial dos artigos do Cluster 3 (Temporada Ubatuba)
ARTIGOS_CLUSTER_3 = [
    {
        "slug": "melhores-praias-de-ubatuba-para-ir-com-criancas",
        "html_file": "blog/melhores-praias-de-ubatuba-para-ir-com-criancas.html",
        "corpus_file": "tools/blog_corpus/melhores-praias-de-ubatuba-para-familia.json",
        "kw_foco": "melhores praias de ubatuba para família",
        "entidades_chave": [
            "melhores praias", "ubatuba", "praia do lazaro", "maranduba", "domingas dias",
            "enseada", "almada", "tenorio", "mar calmo", "quiosques", "criancas", "familia",
            "casas para alugar", "praia das toninhas", "estacionamento", "infraestrutura"
        ]
    },
    {
        "slug": "contrato-de-aluguel-por-temporada-cuidados-golpes",
        "html_file": "blog/contrato-de-aluguel-por-temporada-cuidados-golpes.html",
        "corpus_file": "tools/blog_corpus/cuidados-ao-alugar-casa-de-temporada.json",
        "kw_foco": "cuidados ao alugar casa de temporada",
        "entidades_chave": [
            "aluguel por temporada", "golpe", "cuidados", "contrato de temporada",
            "lei do inquilinato", "art. 48", "creci", "estelionato", "pix", "google maps",
            "videochamada", "reserva", "vistoria", "imobiliaria", "anuncio falso", "proprietario"
        ]
    },
    {
        "slug": "praia-da-maranduba-ou-lazaro-qual-escolher-ubatuba",
        "html_file": "blog/praia-da-maranduba-ou-lazaro-qual-escolher-ubatuba.html",
        "corpus_file": "tools/blog_corpus/praia-da-maranduba-ou-praia-do-lazaro.json",
        "kw_foco": "praia da maranduba ou praia do lázaro",
        "entidades_chave": [
            "praia da maranduba", "praia do lazaro", "ubatuba", "mar calmo", "quiosques",
            "domingas dias", "sununga", "banana boat", "diaria mediana", "casas para alugar",
            "estacionamento", "comercio", "qual escolher", "familias", "litoral norte"
        ]
    },
    {
        "slug": "quanto-custa-viajar-para-ubatuba-fim-de-semana",
        "html_file": "blog/quanto-custa-viajar-para-ubatuba-fim-de-semana.html",
        "corpus_file": "tools/blog_corpus/quanto-custa-viajar-para-ubatuba.json",
        "kw_foco": "quanto custa viajar para ubatuba",
        "entidades_chave": [
            "quanto custa", "viajar para ubatuba", "fim de semana", "hospedagem", "diaria",
            "combustivel", "pedagio", "alimentacao", "tpa", "taxa ambiental", "quiosque",
            "supermercado", "orcamento", "casas de temporada", "custo total"
        ]
    },
    {
        "slug": "casas-que-aceitam-pets-em-ubatuba-regras-praias",
        "html_file": "blog/casas-que-aceitam-pets-em-ubatuba-regras-praias.html",
        "corpus_file": "tools/blog_corpus/praias-que-aceitam-cachorro-em-ubatuba.json",
        "kw_foco": "praias que aceitam cachorro em ubatuba",
        "entidades_chave": [
            "praias que aceitam cachorro", "ubatuba", "pet friendly", "lei municipal",
            "areia da praia", "proibicao", "multa", "bicho geografico", "casas que aceitam pets",
            "quintal fechado", "calcadao", "itagua", "saude publica", "hospedagem pet"
        ]
    }
]

# Mapeamento oficial dos artigos do Cluster 4 (Compra, Financiamento e Documentação)
ARTIGOS_CLUSTER_4 = [
    {
        "slug": "documentos-para-comprar-apartamento-financiado",
        "html_file": "blog/documentos-para-comprar-apartamento-financiado.html",
        "corpus_file": "tools/blog_corpus/documentos-para-comprar-apartamento.json",
        "kw_foco": "documentos para comprar apartamento",
        "entidades_chave": [
            "documentos para comprar", "apartamento financiado", "matricula atualizada", "certidoes negativas",
            "onus reais", "comprovante de renda", "imposto de renda", "estado civil", "vendedor", "comprador",
            "financiamento imobiliario", "habite-se", "iptu", "condominio", "cartorio", "creci"
        ]
    },
    {
        "slug": "quanto-custa-itbi-escritura-e-registro-de-imovel",
        "html_file": "blog/quanto-custa-itbi-escritura-e-registro-de-imovel.html",
        "corpus_file": "tools/blog_corpus/quanto-custa-escritura-e-registro-de-imovel.json",
        "kw_foco": "quanto custa escritura e registro de imóvel",
        "entidades_chave": [
            "itbi", "escritura publica", "registro de imovel", "emolumentos", "tabelionato de notas",
            "cartorio de registro", "primeiro imovel", "desconto de 50", "aliquota", "valor venal",
            "financiamento", "forca de escritura", "lei 6.015", "custas cartorarias", "prefeitura"
        ]
    },
    {
        "slug": "comprar-apartamento-na-planta-ou-pronto-para-morar",
        "html_file": "blog/comprar-apartamento-na-planta-ou-pronto-para-morar.html",
        "corpus_file": "tools/blog_corpus/apartamento-na-planta-ou-pronto.json",
        "kw_foco": "apartamento na planta ou pronto",
        "entidades_chave": [
            "apartamento na planta", "imovel pronto", "incc", "saldo devedor", "entrega das chaves",
            "valorizacao", "construtora", "personalizacao", "financiamento", "entrada",
            "fluxo de pagamento", "atraso de obra", "memorial descritivo", "vistoria", "mudanca imediata"
        ]
    },
    {
        "slug": "como-usar-fgts-para-comprar-imovel-regras",
        "html_file": "blog/como-usar-fgts-para-comprar-imovel-regras.html",
        "corpus_file": "tools/blog_corpus/regras-para-usar-fgts-na-compra-de-imovel.json",
        "kw_foco": "regras para usar fgts na compra de imóvel",
        "entidades_chave": [
            "fgts", "tres anos", "carteira assinada", "sfh", "caixa economica",
            "teto", "imovel residencial", "amortizacao", "saldo devedor", "primeiro imovel",
            "area urbana", "municipio", "intersticio", "lei 8.036", "extrato do fgts"
        ]
    },
    {
        "slug": "o-que-avaliar-antes-de-comprar-apartamento-usado",
        "html_file": "blog/o-que-avaliar-antes-de-comprar-apartamento-usado.html",
        "corpus_file": "tools/blog_corpus/o-que-olhar-antes-de-comprar-apartamento-usado.json",
        "kw_foco": "o que olhar antes de comprar apartamento usado",
        "entidades_chave": [
            "apartamento usado", "infiltracao", "rede eletrica", "hidraulica", "orientacao solar",
            "condominio", "fundo de reserva", "matricula", "iptu", "barulho",
            "ventilacao", "estrutura", "reforma", "vistoria", "localizacao"
        ]
    }
]

# Mapeamento oficial dos artigos do Cluster 5 (Bairros Zona Sul SP & Alto Padrão)
ARTIGOS_CLUSTER_5 = [
    {
        "slug": "morar-em-santo-amaro-sp-vale-a-pena",
        "html_file": "blog/morar-em-santo-amaro-sp-vale-a-pena.html",
        "corpus_file": "tools/blog_corpus/morar-em-santo-amaro-vale-a-pena.json",
        "kw_foco": "morar em santo amaro vale a pena",
        "entidades_chave": [
            "santo amaro", "zona sul", "linha 5-lilas", "cptm", "linha 9-esmeralda",
            "parque severo gomes", "marginal pinheiros", "largo treze", "berrini",
            "aluguel", "apartamento", "condominio", "infraestrutura", "metro"
        ]
    },
    {
        "slug": "chacara-santo-antonio-ou-alto-da-boa-vista-onde-morar",
        "html_file": "blog/chacara-santo-antonio-ou-alto-da-boa-vista-onde-morar.html",
        "corpus_file": "tools/blog_corpus/chacara-santo-antonio-ou-alto-da-boa-vista.json",
        "kw_foco": "chácara santo antônio ou alto da boa vista",
        "entidades_chave": [
            "chacara santo antonio", "alto da boa vista", "santo amaro", "shopping morumbi",
            "marginal pinheiros", "linha 5-lilas", "parque severo gomes", "arborizado",
            "apartamentos", "metro quadrado", "condominio", "transporte", "perfil"
        ]
    },
    {
        "slug": "investir-em-studio-para-alugar-zona-sul-sp",
        "html_file": "blog/investir-em-studio-para-alugar-zona-sul-sp.html",
        "corpus_file": "tools/blog_corpus/vale-a-pena-investir-em-studio-para-alugar.json",
        "kw_foco": "vale a pena investir em studio para alugar",
        "entidades_chave": [
            "studio", "compacto", "investimento", "aluguel", "rentabilidade",
            "vacancia", "condominio", "iptu", "zona sul", "santo amaro",
            "liquidez", "metro", "localizacao", "retorno"
        ]
    },
    {
        "slug": "como-avaliar-cobertura-duplex-ou-linear-antes-de-comprar",
        "html_file": "blog/como-avaliar-cobertura-duplex-ou-linear-antes-de-comprar.html",
        "corpus_file": "tools/blog_corpus/diferenca-cobertura-duplex-e-linear.json",
        "kw_foco": "diferença cobertura duplex e linear",
        "entidades_chave": [
            "cobertura duplex", "cobertura linear", "terraco", "convencao condominial", "codigo civil",
            "rio de janeiro", "infiltracao", "impermeabilizacao", "area privativa", "escada",
            "acessibilidade", "privacidade", "piscina", "condominio"
        ]
    },
    {
        "slug": "vantagens-de-morar-em-condominio-fechado-alphaville",
        "html_file": "blog/vantagens-de-morar-em-condominio-fechado-alphaville.html",
        "corpus_file": "tools/blog_corpus/vantagens-de-morar-em-condominio-fechado.json",
        "kw_foco": "vantagens de morar em condomínio fechado",
        "entidades_chave": [
            "condominio fechado", "alphaville", "seguranca 24 horas", "portaria", "clube",
            "lazer", "taxa associativa", "lote", "casa pronta", "privacidade",
            "qualidade de vida", "fortaleza", "eusebio", "patrimonio"
        ]
    }
]

TODOS_ARTIGOS = ARTIGOS_CLUSTER_1 + ARTIGOS_CLUSTER_2 + ARTIGOS_CLUSTER_3 + ARTIGOS_CLUSTER_4 + ARTIGOS_CLUSTER_5

STOPWORDS_PT = {
    "a", "ao", "aos", "aquela", "aquelas", "aquele", "aqueles", "aquilo", "as", "ate", "até",
    "com", "como", "da", "das", "de", "dela", "delas", "dele", "deles", "depois", "do", "dos",
    "e", "ela", "elas", "ele", "eles", "em", "entre", "era", "eram", "eramos", "éramos", "essa",
    "essas", "esse", "esses", "esta", "estas", "este", "estes", "estive", "estivemos", "estiveram",
    "estivesse", "estivessem", "estivéssemos", "estou", "eu", "foi", "fomos", "for", "fora",
    "foram", "forem", "formos", "fosse", "fossem", "fôssemos", "fui", "ha", "há", "haja", "hajam",
    "hajamos", "havemos", "havia", "hei", "houve", "houvemos", "houver", "houvera", "houveram",
    "houverei", "houverem", "houveremos", "houveria", "houveriam", "houveriamos", "houvéramos",
    "houvesse", "houvessem", "houvéssemos", "isso", "isto", "ja", "já", "lhe", "lhes", "mais",
    "mas", "me", "mesmo", "meu", "meus", "minha", "minhas", "muito", "na", "nas", "nao", "não",
    "nas", "nem", "no", "nos", "nós", "nossa", "nossas", "nosso", "nossos", "num", "numa", "o",
    "os", "ou", "para", "pela", "pelas", "pelo", "pelos", "por", "qual", "quando", "que", "quem",
    "se", "seja", "sejam", "sejamos", "sem", "serei", "seremos", "seria", "seriam", "seriamos",
    "será", "serão", "seu", "seus", "so", "só", "somos", "sou", "sua", "suas", "tambem", "também",
    "te", "tem", "temos", "tenha", "tenham", "tenhamos", "tenho", "ter", "terei", "teremos",
    "teria", "teriam", "teriamos", "terá", "terão", "teu", "teus", "teve", "tinha", "tinham",
    "tinhamos", "tínhamos", "tive", "tivemos", "tiver", "tivera", "tiveram", "tiverem", "tivermos",
    "tivesse", "tivessem", "tivéssemos", "tu", "tua", "tuas", "têm", "um", "uma", "você", "vocês",
    "vos", "vós", "é", "são", "sobre", "cada", "pode", "podem", "onde", "qualquer", "fazer",
    "outro", "outra", "outros", "outras", "tudo", "todos", "todas", "todo", "toda",
    "https", "http", "www", "com", "org", "net", "html", "htm", "br", "img", "png", "jpg", "jpeg", "webp", "gif", "link", "url"
}

def normalizar_texto(texto: str) -> str:
    """Converte para minúsculas e remove acentos para matching robusto."""
    nfkd = unicodedata.normalize('NFKD', texto.lower())
    sem_acento = "".join([c for c in nfkd if not unicodedata.combining(c)])
    return re.sub(r'[^a-z0-9\s]', ' ', sem_acento)

def extrair_tokens(texto: str):
    """Extrai unigramas sem stopwords."""
    palavras = re.findall(r'\b[a-zA-ZáéíóúâêîôûãõçÁÉÍÓÚÂÊÎÔÛÃÕÇ]{3,}\b', texto.lower())
    return [p for p in palavras if p not in STOPWORDS_PT and normalizar_texto(p) not in STOPWORDS_PT]

def extrair_ngrams(texto: str, n: int):
    """Extrai n-gramas contíguos de palavras significativas."""
    tokens = extrair_tokens(texto)
    ngrams = []
    for i in range(len(tokens) - n + 1):
        ngrams.append(" ".join(tokens[i:i+n]))
    return ngrams

def extrair_termos_corpus_tfidf(corpus_docs, top_k=60):
    """Calcula TF-IDF simplificado sobre o corpus dos concorrentes para achar termos-chave da SERP."""
    doc_freq = Counter()
    doc_tokens = []
    
    for doc in corpus_docs:
        tokens = set(extrair_tokens(doc) + extrair_ngrams(doc, 2))
        doc_tokens.append(tokens)
        for t in tokens:
            doc_freq[t] += 1
            
    num_docs = len(corpus_docs) or 1
    scores = Counter()
    
    for tokens in doc_tokens:
        for t in tokens:
            tf = 1.0  # presença no doc
            idf = math.log((num_docs + 1) / (doc_freq[t] + 1)) + 1
            scores[t] += tf * idf
            
    # Filtra os termos com frequência mínima em pelo menos 2 concorrentes
    termos_filtrados = {t: s for t, s in scores.items() if doc_freq[t] >= 2 and len(t) > 3}
    top_termos = [t for t, _ in sorted(termos_filtrados.items(), key=lambda x: x[1], reverse=True)[:top_k]]
    return top_termos

def auditar_artigo(artigo_info, base_path: Path):
    html_path = base_path / artigo_info["html_file"]
    corpus_path = base_path / artigo_info["corpus_file"]
    
    if not html_path.exists():
        return {
            "status": "ERRO",
            "slug": artigo_info["slug"],
            "msg": f"Arquivo HTML não encontrado: {html_path}"
        }
        
    if not corpus_path.exists():
        return {
            "status": "ERRO",
            "slug": artigo_info["slug"],
            "msg": f"Arquivo de Corpus não encontrado: {corpus_path}"
        }
        
    html_raw = html_path.read_text(encoding="utf-8")
    
    # 1. Extração do conteúdo do <main>
    m_main = re.search(r'<main\b[^>]*>(.*?)</main>', html_raw, re.S)
    if not m_main:
        return {
            "status": "ERRO",
            "slug": artigo_info["slug"],
            "msg": "Tag <main> não encontrada no HTML."
        }
    main_html = m_main.group(1)
    # Remove tags scripts e style
    main_clean = re.sub(r'<(script|style)[^>]*>.*?</\1>', ' ', main_html, flags=re.S)
    # Texto limpo sem tags
    main_text = re.sub(r'<[^>]+>', ' ', main_clean)
    main_text_normalized = normalizar_texto(main_text)
    
    palavras_artigo = len(re.findall(r'\b\w+\b', main_text))
    
    # 2. Leitura do Corpus dos Concorrentes
    with open(corpus_path, "r", encoding="utf-8") as f:
        corpus_data = json.load(f)
        
    web_results = corpus_data.get("data", {}).get("web", [])
    concorrentes_md = [w.get("markdown", "") for w in web_results if len(w.get("markdown", "")) > 100]
    
    palavras_concorrentes = [len(re.findall(r'\b\w+\b', md)) for md in concorrentes_md]
    mediana_palavras = sorted(palavras_concorrentes)[len(palavras_concorrentes)//2] if palavras_concorrentes else 1200
    
    # 3. TF-IDF & N-grams dos Concorrentes
    top_corpus_termos = extrair_termos_corpus_tfidf(concorrentes_md, top_k=50)
    artigo_tokens_set = set(normalizar_texto(t) for t in (extrair_tokens(main_text) + extrair_ngrams(main_text, 2)))
    
    termos_presentes = 0
    termos_faltantes = []
    for termo in top_corpus_termos:
        termo_norm = normalizar_texto(termo)
        if termo_norm in main_text_normalized or termo_norm in artigo_tokens_set:
            termos_presentes += 1
        else:
            termos_faltantes.append(termo)
            
    cobertura_ngrams = (termos_presentes / len(top_corpus_termos)) * 100 if top_corpus_termos else 100.0
    
    # 4. Entidades do Cluster
    entidades = artigo_info["entidades_chave"]
    entidades_presentes = 0
    entidades_faltantes = []
    for ent in entidades:
        ent_norm = normalizar_texto(ent)
        if ent_norm in main_text_normalized:
            entidades_presentes += 1
        else:
            entidades_faltantes.append(ent)
            
    cobertura_entidades = (entidades_presentes / len(entidades)) * 100 if entidades else 100.0
    
    # 5. Profundidade de Palavras
    # Proporção em relação à mediana dos concorrentes (com teto de 100% ao atingir pelo menos 1.400 palavras ou a mediana)
    meta_palavras = min(max(mediana_palavras, 1400), 2000)
    score_palavras = min(100.0, (palavras_artigo / meta_palavras) * 100.0)
    
    # 6. Estrutura Rica (Tabelas e Listas)
    tem_tabela = bool(re.search(r'<table\b', main_html))
    tem_lista = bool(re.search(r'<(ul|ol)\b', main_html))
    score_estrutura = 100.0 if (tem_tabela and tem_lista) else (60.0 if (tem_tabela or tem_lista) else 0.0)
    
    # 7. Links Internos e Grounding
    # Links para páginas pilares (/apartamentos-porto-alegre, /apartamentos-curitiba, /casas-ubatuba, /apartamento-santo-amaro, /coberturas-rio-de-janeiro, /casas-alphaville-fortaleza, /)
    links_pilares = len(re.findall(r'href="(\/|\/apartamentos-porto-alegre|\/apartamentos-curitiba|\/casas-ubatuba|\/apartamento-santo-amaro|\/coberturas-rio-de-janeiro|\/casas-alphaville-fortaleza)"', main_html))
    # Links para artigos irmãos do blog (/blog/...)
    links_irmaos = len(re.findall(r'href="\/blog\/[a-z0-9\-]+"', main_html))
    # Links para fontes oficiais e governamentais (Planalto, IBGE, Prefeituras/Mobilidade, Caixa, COFECI/CRECI)
    fontes_oficiais = [
        "planalto.gov.br", "cidades.ibge.gov.br", "ibge.gov.br",
        "portoalegre.rs.gov.br", "prefeitura.poa.br", "curitiba.pr.gov.br",
        "urbs.curitiba.pr.gov.br", "eptc.com.br", "ubatuba.sp.gov.br",
        "crecisp.gov.br", "cofeci.gov.br", "crecirj.gov.br", "crecice.gov.br",
        "caixa.gov.br", "prefeitura.sp.gov.br", "metro.sp.gov.br", "cptm.sp.gov.br"
    ]
    tem_fonte_oficial = any(f in main_html for f in fontes_oficiais)
    # Ausência de links para concorrentes
    tem_link_concorrente = bool(re.search(r'href="https?://[^"]*(vivareal|quintoandar|zapimoveis|imovelweb|chavesnamao|loft\.com|booking\.com|airbnb\.com)', main_html, re.I))
    
    score_links = 0.0
    if links_pilares >= 2:
        score_links += 35.0
    elif links_pilares >= 1:
        score_links += 20.0
        
    if links_irmaos >= 2:
        score_links += 35.0
    elif links_irmaos >= 1:
        score_links += 20.0
        
    if tem_fonte_oficial:
        score_links += 30.0
        
    if tem_link_concorrente:
        score_links = max(0.0, score_links - 50.0)
        
    score_links = min(100.0, score_links)
    
    # 8. Score Composto Ponderado
    score_final = (
        cobertura_ngrams * 0.35 +
        cobertura_entidades * 0.30 +
        score_palavras * 0.15 +
        score_estrutura * 0.10 +
        score_links * 0.10
    )
    
    aprovado = score_final >= 85.0
    
    return {
        "status": "APROVADO" if aprovado else "REPROVADO",
        "slug": artigo_info["slug"],
        "score_final": round(score_final, 1),
        "cobertura_ngrams": round(cobertura_ngrams, 1),
        "cobertura_entidades": round(cobertura_entidades, 1),
        "palavras_artigo": palavras_artigo,
        "mediana_concorrentes": mediana_palavras,
        "score_palavras": round(score_palavras, 1),
        "tem_tabela": tem_tabela,
        "tem_lista": tem_lista,
        "links_pilares": links_pilares,
        "links_irmaos": links_irmaos,
        "tem_fonte_oficial": tem_fonte_oficial,
        "tem_link_concorrente": tem_link_concorrente,
        "termos_faltantes": termos_faltantes[:6],
        "entidades_faltantes": entidades_faltantes
    }

def main():
    base_path = Path(__file__).resolve().parents[1]
    
    alvo = sys.argv[1] if len(sys.argv) > 1 else None
    
    if alvo == "cluster1":
        artigos_para_auditar = ARTIGOS_CLUSTER_1
    elif alvo == "cluster2":
        artigos_para_auditar = ARTIGOS_CLUSTER_2
    elif alvo == "cluster3":
        artigos_para_auditar = ARTIGOS_CLUSTER_3
    elif alvo == "cluster4":
        artigos_para_auditar = ARTIGOS_CLUSTER_4
    elif alvo == "cluster5":
        artigos_para_auditar = ARTIGOS_CLUSTER_5
    elif alvo:
        artigos_para_auditar = [a for a in TODOS_ARTIGOS if alvo in a["slug"] or alvo in a["html_file"]]
        if not artigos_para_auditar:
            artigos_para_auditar = [{
                "slug": Path(alvo).stem,
                "html_file": alvo,
                "corpus_file": f"tools/blog_corpus/{Path(alvo).stem}.json",
                "kw_foco": Path(alvo).stem.replace("-", " "),
                "entidades_chave": ["lei do inquilinato", "aluguel", "contrato"]
            }]
    else:
        artigos_para_auditar = TODOS_ARTIGOS
            
    print("\n" + "=" * 70)
    print(" AUDITORIA SEMÂNTICA LOCAL DE CONTEÚDO NLP — BLOG TOCA DE ALUGUEL")
    print("=" * 70)
    
    todos_aprovados = True
    resultados = []
    
    for art in artigos_para_auditar:
        res = auditar_artigo(art, base_path)
        resultados.append(res)
        
        if res.get("status") == "ERRO":
            print(f"\n❌ [ERRO] {art['slug']}: {res['msg']}")
            todos_aprovados = False
            continue
            
        emoji = "✅" if res["status"] == "APROVADO" else "❌"
        print(f"\n{emoji} {res['slug'].upper()} — Score Final: {res['score_final']}% [{res['status']}]")
        print(f"   ├─ Cobertura N-Grams/TF-IDF: {res['cobertura_ngrams']}%")
        print(f"   ├─ Cobertura de Entidades:   {res['cobertura_entidades']}%")
        print(f"   ├─ Palavras no <main>:       {res['palavras_artigo']} (Mediana SERP: {res['mediana_concorrentes']})")
        print(f"   ├─ Estrutura rica:           Tabela={'Sim' if res['tem_tabela'] else 'Não'} | Lista={'Sim' if res['tem_lista'] else 'Não'}")
        print(f"   ├─ Links Internos:           {res['links_pilares']} para Pilares | {res['links_irmaos']} para Artigos Irmãos")
        print(f"   ├─ Fonte Oficial (Gov/IBGE): {'Sim' if res.get('tem_fonte_oficial') or res.get('tem_lei') else 'NÃO'}")
        print(f"   └─ Concorrentes linkados:    {'SIM (ERRO)' if res['tem_link_concorrente'] else 'Nenhum (OK)'}")
        
        if res["entidades_faltantes"]:
            print(f"   ⚠️ Entidades ausentes: {', '.join(res['entidades_faltantes'])}")
        if res["termos_faltantes"]:
            print(f"   ⚠️ N-Grams SERP ausentes: {', '.join(res['termos_faltantes'])}")
            
        if res["status"] != "APROVADO":
            todos_aprovados = False
            
    print("\n" + "=" * 70)
    if todos_aprovados:
        print(" 🎉 TODOS OS ARTIGOS AUDITADOS ATINGIRAM A META SEMÂNTICA (>= 85%)!")
    else:
        print(" ⚠️ ALGUNS ARTIGOS NÃO ATINGIRAM A META DE 85% E PRECISAM DE AJUSTES.")
    print("=" * 70 + "\n")
    
    return 0 if todos_aprovados else 1

if __name__ == "__main__":
    sys.exit(main())
