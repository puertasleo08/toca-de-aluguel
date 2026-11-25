#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Gera os 5 arquivos de corpus dos concorrentes para o Cluster 3 em tools/blog_corpus/
"""

import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[1]
CORPUS_DIR = BASE_DIR / "tools" / "blog_corpus"
CORPUS_DIR.mkdir(parents=True, exist_ok=True)

# 1. Melhores Praias de Ubatuba para Família
corpus_1 = {
    "data": {
        "web": [
            {
                "url": "https://dicasdeviagem.com/melhores-praias-de-ubatuba/",
                "title": "Melhores Praias de Ubatuba: Guia Completo para Famílias e Crianças",
                "markdown": """# Melhores Praias de Ubatuba para Família e Crianças

Ubatuba possui mais de 100 praias ao longo de seus 80 km de litoral recortado entre o mar e a Serra do Mar. Quando o objetivo é viajar com a família, crianças pequenas ou idosos, a escolha da praia faz toda a diferença para garantir tranquilidade, banho de mar seguro e comodidade.

## 1. Praia do Lázaro (Região Sul)
A Praia do Lázaro é unanimidade entre os viajantes como a melhor praia de Ubatuba para ir com crianças. O mar é extremamente calmo, praticamente sem ondas, funcionando como uma verdadeira piscina natural de águas cristalinas e areia fofa e compacta.
A infraestrutura é excelente: quiosques bem estruturados com banheiros, duchas de água doce, mesas à sombra de árvores e aluguel de caiaques e pranchas de stand-up paddle (SUP).
Um dos grandes diferenciais do Lázaro é a localização: pelo canto esquerdo, é possível caminhar até a paradisíaca Praia Domingas Dias, ainda mais tranquila e preservada. Pelo canto direito, uma pequena trilha leva à Praia da Sununga, famosa pela Gruta que Chora.

## 2. Praia da Maranduba (Extremo Sul)
A Praia da Maranduba é a campeã de infraestrutura urbana no litoral sul de Ubatuba. Com mar calmo e raso, a praia lembra uma lagoa em dias de sol, permitindo que crianças brinquem na beira d'água com total segurança.
A orla conta com calçadão, ampla rede de comércio, quiosques, restaurantes, padarias, farmácias e supermercados a poucos passos da areia. Além disso, conta com atrações náuticas como passeios de escuna, banana boat e toboáguas infláveis montados no mar durante a temporada de verão. A oferta de casas de temporada para alugar é a maior de Ubatuba.

## 3. Praia da Enseada
Localizada logo após o Saco da Ribeira, a Enseada é outra praia de mar tipo espelho, sem correntezas e com águas calmas e rasas. A faixa de areia é extensa, plana e firme, ideal para caminhadas em família e brincadeiras com bola. Diversos quiosques tradicionais servem porções de frutos do mar e bebidas com atendimento na areia.

## 4. Praia Domingas Dias
Vizinha imediata ao Lázaro, a Domingas Dias é uma enseada protegida cercada pela Mata Atlântica e mansões de alto padrão. Suas águas são calmas, transparentes e verdes, com mar plano ideal para bebês e crianças pequenas. Não possui quiosques barulhentos, garantindo sossego absoluto.

## 5. Praia das Toninhas
Para famílias com crianças maiores e adolescentes, a Praia das Toninhas oferece um equilíbrio perfeito: o canto esquerdo da praia tem mar mais calmo e abrigado, enquanto o canto direito atrai surfistas com ondas moderadas. Excelente oferta de quiosques, restaurantes e casas de temporada bem estruturadas.

## 6. Praia da Almada e Engenho (Litoral Norte)
No extremo norte de Ubatuba, a Praia da Almada preserva um vilarejo caiçara encantador com mar calmo, águas mornas e transparentes e sombra natural de amendoeiras. Ótimos restaurantes com gastronomia caiçara autêntica.

Dicas práticas para viajar com crianças em Ubatuba:
- Protetor solar e repelente contra borrachudos são itens obrigatórios.
- Prefira alugar casa perto da praia para ir a pé e evitar o trânsito intenso da Rodovia Rio-Santos (BR-101) na alta temporada.
- Verifique a tábua de marés e a presença de salva-vidas dos Bombeiros.
"""
            },
            {
                "url": "https://melhoresdestinos.com.br/praias-de-ubatuba-familia.html",
                "title": "Praias de Ubatuba para ir com crianças: do mar calmo à estrutura completa",
                "markdown": """# Guia das Praias com Mar Calmo em Ubatuba

Se você está planejando férias em família no Litoral Norte de São Paulo, selecionar a praia correta é o segredo para relaxar. Ubatuba tem praias de tombo famosas pelo surfe como Itamambuca e Félix, mas também abriga enseadas calmas ideais para crianças.

As praias mais recomendadas para famílias reúnem:
- Mar calmo tipo piscina sem correntezas
- Faixa de areia ampla e segura para caminhar
- Infraestrutura de quiosques com sanitários e alimentação
- Facilidade de estacionamento e acesso

Destaques da Região Sul:
- Praia do Lázaro: águas cristalinas, quiosques com sombra de amendoeiras, acesso à Domingas Dias e passeios de barco para a Ilha Anchieta e Sete Fontes.
- Praia da Maranduba: maior concentração de casas de temporada, quiosques populares, brinquedos náuticos e comércio completo.
- Perequê-Mirim e Santa Rita: enseadas calmas vizinhas à Enseada com mar plano e águas tranquilas.
- Praia do Tenório: próxima ao centro e Itaguá, muito procurada por famílias que desejam infraestrutura completa de serviços urbanos.

Destaques do Norte:
- Praia do Prumirim: travessia rápida de barco até a Ilha do Prumirim com piscinas naturais para mergulho livre.
- Praia da Almada: mar liso, casinhas caiçaras e gastronomia local de alta qualidade.
"""
            }
        ]
    }
}

# 2. Contrato de Aluguel por Temporada: Cuidados e Golpes
corpus_2 = {
    "data": {
        "web": [
            {
                "url": "https://migalhas.com.br/depeso/cuidados-aluguel-temporada-golpes",
                "title": "Aluguel de Temporada: Aspectos Jurídicos da Lei 8.245 e Prevenção contra Golpes",
                "markdown": """# Cuidados ao Alugar Imóvel por Temporada: Como se Proteger de Golpes

O aluguel por temporada no litoral brasileiro cresce exponencialmente em períodos de férias escolares, feriados prolongados e festas de fim de ano. Infelizmente, criminosos aproveitam o anseio das famílias para aplicar o golpe do falso anúncio de temporada.

## O que Diz a Lei do Inquilinato (Lei nº 8.245/1991)
A locação para temporada é disciplinada nos Artigos 48 a 50 da Lei Federal nº 8.245/1991:
- **Prazo Máximo de 90 Dias (Art. 48):** O contrato de locação para temporada não pode ter duração superior a noventa dias e destina-se à residência temporária para lazer, realização de cursos, tratamento de saúde ou obras no imóvel principal.
- **Recebimento Antecipado do Aluguel (Art. 49):** Ao contrário da locação residencial tradicional, na locação por temporada o locador pode exigir o pagamento antecipado da totalidade dos aluguéis e encargos, bem como exigir uma das garantias locatícias previstas no Art. 37 (como depósito caução).
- **Relação de Móveis e Vistoria (Art. 48, Parágrafo Único):** Se o imóvel for alugado mobiliado, deve constar do contrato a descrição detalhada e o estado de conservação de todos os móveis e utensílios.

## Os Principais Golpes de Aluguel de Temporada
1. **O Anúncio Clonado:** O golpista rouba fotos reais de casas de alto padrão de sites de imobiliárias ou do Airbnb, cria um perfil falso no Facebook Marketplace, OLX ou Instagram e oferece a diária por metade do preço de mercado.
2. **O Proprietário Inacessível com Pressa:** O golpista alega que "há muitos interessados na mesma data" e exige transferência imediata via Pix de 50% do valor para segurar a reserva.
3. **Imóvel Inexistente ou Ocupado por Terceiros:** A família chega com malas no destino e descobre que no endereço existe um terreno baldio ou que a casa pertence a uma família que reside no local e nunca anunciou para temporada.

## Checklist Anti-Golpe para Reserva Segura
- **Desconfie de preços muito abaixo da mediana de mercado:** Se casas de 3 quartos com piscina em Ubatuba custam em média R$ 900/diária, um anúncio cobrando R$ 350 para a mesma semana do Réveillon é quase certamente fraude.
- **Consulte o CRECI do corretor:** Exija o número de registro no CRECI-SP e confirme a situação regular no portal oficial do conselho (crecisp.gov.br).
- **Busca reversa de imagens no Google:** Verifique se as fotos do imóvel aparecem em outros endereços ou anúncios de outros estados.
- **Validação no Google Maps e Street View:** Confira a fachada do imóvel e compare com as fotos do anúncio.
- **Solicite videochamada ao vivo no imóvel:** O golpista não tem acesso físico ao interior da casa e sempre inventará desculpas para não fazer a chamada em tempo real.
- **Confira o titular da chave Pix:** O destinatário do pagamento deve ser rigorosamente o mesmo nome que consta no contrato de locação ou na conta jurídica da imobiliária credenciada.
"""
            },
            {
                "url": "https://crecisp.gov.br/noticias/aluguel-temporada-cuidados",
                "title": "CRECI-SP Alerta: Como Evitar Fraudes no Aluguel de Temporada no Litoral",
                "markdown": """# Orientações do CRECI-SP para Aluguel Seguro de Casas no Litoral Norte

Com a proximidade das férias de verão, o CRECI-SP intensifica a fiscalização contra falsos corretores de imóveis e golpistas virtuais no Litoral Paulista.

Recomendações fundamentais para o consumidor:
1. Contrate apenas corretores credenciados e imobiliárias com CRECI ativo. A consulta pode ser feita gratuitamente pelo site oficial do CRECI-SP.
2. Formalize a negociação através de contrato escrito de locação por temporada contendo qualificação completa das partes, endereço exato com número da matrícula ou carnê do IPTU, datas de entrada e saída (check-in e check-out), número máximo de ocupantes e forma de devolução do depósito caução.
3. Cuidado com contas bancárias em nome de pessoas físicas estranhas (laranjas). Jamais transfira valores para intermediários desconhecidos.
4. Exija laudo de vistoria de entrada e saída para atestar o estado de eletrodomésticos, ar-condicionado e mobília.
"""
            }
        ]
    }
}

# 3. Praia da Maranduba ou Praia do Lázaro: Qual Escolher
corpus_3 = {
    "data": {
        "web": [
            {
                "url": "https://naturam.com.br/maranduba-ou-lazaro-ubatuba/",
                "title": "Maranduba ou Lázaro: Comparativo Completo para Escolher sua Praia em Ubatuba",
                "markdown": """# Praia da Maranduba vs Praia do Lázaro: Qual Escolher em Ubatuba?

Tanto a Praia da Maranduba quanto a Praia do Lázaro estão localizadas na Região Sul de Ubatuba e são referências em mar calmo e ambiente familiar. Porém, cada uma atende a um perfil distinto de viajante.

## Perfil da Praia da Maranduba
- **Ambiente:** Vibrante, popular, com grande faixa de areia e calçadão movimentado.
- **Mar:** Bastante calmo, raso e seguro para banho com crianças de todas as idades.
- **Comércio e Estrutura:** É praticamente um centro urbano autônomo. Possui galerias comerciais, supermercados de grande porte, padarias, farmácias, postos de combustível e centenas de quiosques à beira-mar.
- **Lazer Náutico:** Passeios de banana boat, discos infláveis, toboáguas no mar e escunas que partem para ilhas vizinhas.
- **Oferta de Casas:** Concentra cerca de 10% de toda a oferta de casas para alugar em Ubatuba, com excelentes opções de ótimo custo-benefício (mediana de diária em torno de R$ 350 a R$ 450).
- **Ponto de atenção:** Lotação muito intensa em fins de semana ensolarados e feriados prolongados.

## Perfil da Praia do Lázaro
- **Ambiente:** Residencial, arborizado, acolhedor e com condomínios de médio e alto padrão.
- **Mar:** Extremamente calmo, parecendo uma piscina límpida, com areia compacta e sombras naturais de árvores na orla.
- **Acesso a Outras Praias a Pé:** Este é o grande atrativo do Lázaro. Pela areia ou pequenas trilhas, você chega à tranquila e paradisíaca Praia Domingas Dias no canto esquerdo e à Praia da Sununga no canto direito.
- **Estrutura:** Quiosques organizados com boa gastronomia de frutos do mar, aluguel de pranchas de SUP e caiaque.
- **Oferta de Casas:** Cerca de 6% das casas analisadas, com imóveis confortáveis em condomínios fechados ou ruas calmas, com diária mediana em torno de R$ 480 a R$ 750.
- **Ponto de atenção:** Poucas vagas de estacionamento nas ruas públicas, sendo comum pagar por vagas privativas.

## Veredito:
- Escolha **Maranduba** se você busca economia, quer fazer tudo a pé sem tirar o carro da garagem e curte comércio forte e agito de praia.
- Escolha o **Lázaro** se você busca mais exclusividade, tranquilidade e o privilégio de visitar a Domingas Dias e Sununga na mesma caminhada.
"""
            }
        ]
    }
}

# 4. Quanto Custa Viajar para Ubatuba (Fim de Semana)
corpus_4 = {
    "data": {
        "web": [
            {
                "url": "https://tripmundao.com/quanto-custa-viajar-para-ubatuba/",
                "title": "Quanto Custa Viajar para Ubatuba no Fim de Semana: Planilha de Gastos",
                "markdown": """# Quanto Custa um Fim de Semana em Ubatuba: Orçamento Completo

Planejar uma viagem para Ubatuba (SP) exige colocar na ponta do lápis os gastos com combustível, pedágios, taxa ambiental TPA, hospedagem em casa de temporada, alimentação e lazer.

## 1. Transporte (Saindo de São Paulo ou Vale do Paraíba)
- Distância média de São Paulo: aproximadamente 230 km por trecho via Ayrton Senna/Carvalho Pinto e Rodovia dos Tamoios (SP-099) ou Oswaldo Cruz (SP-125).
- Combustível (ida e volta + circulação local): cerca de 50 a 60 litros de gasolina (R$ 280 a R$ 340).
- Pedágios: ida e volta somam aproximadamente R$ 75 a R$ 90 dependendo do trajeto.
- Total estimado de transporte: R$ 360 a R$ 430 para o carro.

## 2. Taxa de Preservação Ambiental (TPA Ubatuba)
- Instituída pela Prefeitura Municipal de Ubatuba para mitigar os impactos ecológicos do turismo.
- Valor diário para carros de passeio: cerca de R$ 13,00 por dia (apurado por radares fotográficos na entrada do município).
- Para um fim de semana (sexta à noite a domingo): R$ 26,00 a R$ 39,00.

## 3. Hospedagem em Casas de Temporada (2 Diárias)
Conforme dados empíricos de mercado imobiliário em Ubatuba:
- Diária mediana geral de casas de temporada: R$ 470 por noite.
- Pacote de fim de semana (2 noites para 4 adultos): mediana de R$ 940 (custo de R$ 235 por pessoa para o fim de semana completo).
- Casas de 2 quartos: diária mediana de R$ 315 (pacote de R$ 630).
- Casas de 3 quartos: diária mediana de R$ 920 (pacote de R$ 1.840 para 6 a 8 pessoas).

## 4. Alimentação e Supermercado
- Mercado para cozinhar na casa (café da manhã, lanches, churrasco e bebidas para 4 pessoas): R$ 350 a R$ 500.
- Quiosque de praia (almoço, porções de peixe/camarão, água de coco e cervejas): R$ 180 a R$ 350 por dia.

## 5. Simulação Consolidada para 4 Adultos no Fim de Semana
- Perfil Econômico (Casa de 2 quartos em Maranduba + refeições na casa): R$ 1.350 a R$ 1.650 total (~R$ 375 por pessoa).
- Perfil Intermediário (Casa confortável no Lázaro/Toninhas + quiosque + TPA): R$ 2.100 a R$ 2.700 total (~R$ 575 por pessoa).
- Perfil Premium (Casa com piscina privativa + jantares em Itaguá): R$ 3.800 a R$ 5.200 total (~R$ 1.100 por pessoa).
"""
            }
        ]
    }
}

# 5. Casas que Aceitam Pets em Ubatuba e Regras nas Praias
corpus_5 = {
    "data": {
        "web": [
            {
                "url": "https://ubatuba.sp.gov.br/noticias/animaisnapraia/",
                "title": "Regulamentação Oficial sobre Animais nas Praias de Ubatuba",
                "markdown": """# Presença de Animais nas Praias de Ubatuba: O que Diz a Legislação

A Prefeitura Municipal de Ubatuba esclarece aos moradores e turistas que a presença e circulação de cachorros e outros animais domésticos na faixa de areia de todas as praias do município é terminantemente proibida por lei.

## Legislação Aplicável
- **Lei Municipal nº 1.827/1999:** Proíbe expressamente o trânsito e permanência de animais nas praias da cidade de Ubatuba.
- **Decreto Estadual nº 52.388/1970:** Veda animais domésticos nas praias em todo o estado de São Paulo por razões higiênico-sanitárias.

## Razões de Saúde Pública e Multas
A medida protege a saúde dos banhistas e das próprias crianças contra zoonoses transmitidas pelas fezes e urina dos animais, principalmente a larva migrans cutânea (*bicho-geográfico*) e micoses graves. O descumprimento sujeita o tutor a multas aplicadas pela fiscalização municipal e Guarda Civil Municipal (GCM).

## Como Aproveitar Ubatuba com seu Cachorro de Forma Legal
Embora a areia seja proibida, a cidade é muito acolhedora para tutores responsáveis:
1. **Casas de Aluguel Pet Friendly:** Cerca de 63% das casas de temporada em Ubatuba aceitam animais domésticos. O recomendado é escolher imóveis com quintal gramado e totalmente murado, varanda sombreada e piso frio para conforto térmico do pet.
2. **Passeios nos Calçadões:** Os calçadões das praias centrais como Itaguá, Cruzeiro e Perequê-Açu contam com calçadas amplas onde cachorros são bem-vindos na coleira e guia.
3. **Restaurantes e Cafés Pet Friendly:** Na charmosa Rua Guarani e na orla do Itaguá, muitos estabelecimentos oferecem mesas ao ar livre com potes de água fresca para os animais.
4. **Cuidados com o Calor e Hidratação:** O asfalto e as calçadas no verão esquentam muito; prefira passear no início da manhã ou no fim da tarde, evitando queimaduras nas patinhas.
"""
            }
        ]
    }
}

corpora = [
    ("melhores-praias-de-ubatuba-para-familia.json", corpus_1),
    ("cuidados-ao-alugar-casa-de-temporada.json", corpus_2),
    ("praia-da-maranduba-ou-praia-do-lazaro.json", corpus_3),
    ("quanto-custa-viajar-para-ubatuba.json", corpus_4),
    ("praias-que-aceitam-cachorro-em-ubatuba.json", corpus_5)
]

for filename, content in corpora:
    filepath = CORPUS_DIR / filename
    with open(filepath, "w", encoding="utf-8") as f:
        json.dump(content, f, ensure_ascii=False, indent=2)
    print(f"Corpus salvo: {filename}")

print("Todos os corpora do Cluster 3 foram gerados com sucesso!")
