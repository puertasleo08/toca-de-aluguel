(() => {
  const ROTAS = [
    {
      nome: "Apartamentos em Porto Alegre",
      url: "/apartamentos-porto-alegre",
      detalhe: "Aluguel residencial · RS",
      tags: "poa rs rio grande do sul apartamento apartamentos",
    },
    {
      nome: "Apartamentos em Curitiba",
      url: "/apartamentos-curitiba",
      detalhe: "Aluguel residencial · PR",
      tags: "cwb pr parana apartamento apartamentos",
    },
    {
      nome: "Casas em Ubatuba",
      url: "/casas-ubatuba",
      detalhe: "Temporada e férias · SP",
      tags: "sp litoral norte praia temporada ferias casa casas",
    },
    {
      nome: "Coberturas no Rio de Janeiro",
      url: "/coberturas-rio-de-janeiro",
      detalhe: "Venda e locação de alto padrão · RJ",
      tags: "rj carioca cobertura coberturas luxo alto padrao comprar venda leblon ipanema lagoa barra tijuca recreio",
    },
    {
      nome: "Casas em Alphaville Fortaleza",
      url: "/casas-alphaville-fortaleza",
      detalhe: "Casas de alto padrão · Fortaleza, CE",
      tags: "fortaleza ceara ce eusebio alphaville alpha casa casas condominio luxo alto padrao comprar venda lote",
    },
    {
      nome: "Apartamentos em Santo Amaro",
      url: "/apartamento-santo-amaro",
      detalhe: "Apartamentos à venda · São Paulo, SP",
      tags: "sp sao paulo zona sul santo amaro apartamento apartamentos comprar venda chacara santo antonio alto da boa vista granja julieta borba gato campo belo brooklin largo treze",
    },
    {
      nome: "Anunciar: leads para corretores",
      url: "/anunciar",
      detalhe: "Para corretores e imobiliárias",
      tags: "anunciar corretor corretores imobiliaria leads captacao trafego",
    },
    {
      nome: "Sobre o autor: Leonardo Puertas",
      url: "/sobre-o-autor",
      detalhe: "Metodologia de dados e pesquisa · Toca de Aluguel",
      tags: "autor leonardo puertas metodologia pesquisa dados tudo de melhor fundador",
    },
    {
      nome: "Blog: guias, contratos e direitos do inquilino",
      url: "/blog",
      detalhe: "Central de conhecimento · Toca de Aluguel",
      tags: "blog artigos guias contratos direitos inquilino locador locatario lei inquilinato 8245",
    },
    {
      nome: "Como alugar apartamento sem fiador",
      url: "/blog/alugar-apartamento-sem-fiador-como-funciona",
      detalhe: "Garantias locatícias · Seguro fiança, caução e cartão",
      tags: "como alugar sem fiador fiador caucao seguro fianca fianca digital titulo capitalizacao credito aprovacao renda",
    },
    {
      nome: "Seguro fiança ou caução: qual vale mais a pena",
      url: "/blog/seguro-fianca-ou-caucao-qual-vale-mais-a-pena",
      detalhe: "Comparativo financeiro · Custos, poupança e devolução",
      tags: "seguro fianca ou caucao caucao ou seguro fianca garantia aluguel 3 meses poupanca devolucao sinistro custo",
    },
    {
      nome: "Quem paga IPTU e taxa extra de condomínio no aluguel",
      url: "/blog/quem-paga-iptu-e-taxa-extra-condominio-aluguel",
      detalhe: "Direito imobiliário · Despesas ordinárias e extraordinárias",
      tags: "quem paga iptu no aluguel taxa extra condominio despesas ordinarias extraordinarias fundo de reserva reformas lei inquilinato art 22 23",
    },
    {
      nome: "Checklist de vistoria de imóvel alugado",
      url: "/blog/vistoria-de-imovel-alugado-checklist-completo",
      detalhe: "Vistoria cômodo por cômodo · Elétrica, hidráulica e pintura",
      tags: "checklist vistoria de imovel alugado vistoria entrada saida laudo fotos danos contestacao entrega chaves lei inquilinato",
    },
    {
      nome: "Multa por quebra de contrato de aluguel: como calcular",
      url: "/blog/quebra-de-contrato-de-aluguel-calculo-multa",
      detalhe: "Cálculo rescisório proporcional · Art. 4º da Lei 8.245",
      tags: "multa por quebra de contrato de aluguel calculo rescisao antecipada proporcional meses restantes 3 alugueis aviso previo 30 dias transferencia trabalho",
    },
    {
      nome: "Melhores bairros para morar em Porto Alegre",
      url: "/blog/melhores-bairros-para-morar-em-porto-alegre",
      detalhe: "Guia de bairros · Moinhos, Bela Vista, Petrópolis, Cidade Baixa e Centro",
      tags: "melhores bairros para morar em porto alegre onde morar poa moinhos de vento bela vista petropolis bom fim cidade baixa menino deus centro historico tres figueiras aluguel mediano",
    },
    {
      nome: "Custo de vida em Porto Alegre: aluguel, condomínio e contas",
      url: "/blog/custo-de-vida-em-porto-alegre-aluguel-e-contas",
      detalhe: "Planejamento financeiro · Gastos fixos, IPTU, energia, água e transporte",
      tags: "custo de vida em porto alegre quanto custa morar poa gastos fixos aluguel contas luz agua eptc supermercado orcamento",
    },
    {
      nome: "Melhores bairros para morar em Curitiba",
      url: "/blog/melhores-bairros-para-morar-em-curitiba",
      detalhe: "Guia de bairros · Batel, Água Verde, Bigorrilho, Portão e Centro",
      tags: "melhores bairros para morar em curitiba onde morar cwb batel agua verde bigorrilho champagnat portao cabral juveve centro urbs canaletas parques",
    },
    {
      nome: "Onde morar perto da UFRGS e PUCRS em Porto Alegre",
      url: "/blog/morar-perto-da-ufrgs-ou-pucrs-bairros-estudantes",
      detalhe: "Moradia universitária · Campus Centro, Campus do Vale e PUCRS",
      tags: "onde morar perto da ufrgs porto alegre pucrs estudantes campus centro campus vale partenon jardim botanico cidade baixa bom fim santana petropolis dividir apartamento republica d43",
    },
    {
      nome: "Como negociar o valor do aluguel e economizar no condomínio",
      url: "/blog/como-economizar-no-aluguel-e-condominio-apartamento",
      detalhe: "Estratégias de negociação · Benfeitorias, IPCA vs IGP-M e auditoria de condomínio",
      tags: "como negociar valor do aluguel economizar condominio proposta desconto reajuste ipca igpm benfeitorias art 18 art 35 vistoria",
    },
    {
      nome: "Melhores praias de Ubatuba para ir com crianças e família",
      url: "/blog/melhores-praias-de-ubatuba-para-ir-com-criancas",
      detalhe: "Guia de praias · Mar calmo, quiosques e infraestrutura familiar",
      tags: "melhores praias de ubatuba para familia criancas mar calmo lazaro maranduba domingas dias enseada almada toninhas quiosques casas para alugar",
    },
    {
      nome: "Contrato de aluguel por temporada e como evitar golpes",
      url: "/blog/contrato-de-aluguel-por-temporada-cuidados-golpes",
      detalhe: "Segurança na locação · Arts. 48 a 50 Lei 8.245, CRECI-SP e Pix MED",
      tags: "cuidados ao alugar casa de temporada contrato de temporada evitar golpes estelionato litoral norte pix med creci lei inquilinato vistoria mobilia",
    },
    {
      nome: "Praia da Maranduba ou Praia do Lázaro: qual escolher",
      url: "/blog/praia-da-maranduba-ou-lazaro-qual-escolher-ubatuba",
      detalhe: "Comparativo de praias · Serviços, comércio, lazer e diária média",
      tags: "praia da maranduba ou praia do lazaro qual escolher ubatuba comparativo mar calmo quiosques domingas dias sununga diaria casas temporada",
    },
    {
      nome: "Quanto custa viajar para Ubatuba no fim de semana",
      url: "/blog/quanto-custa-viajar-para-ubatuba-fim-de-semana",
      detalhe: "Orçamento completo · Hospedagem, combustível, pedágio, TPA e refeições",
      tags: "quanto custa viajar para ubatuba fim de semana orcamento custo total hospedagem diaria gasolina pedagio tpa taxa ambiental supermercado quiosque",
    },
    {
      nome: "Casas que aceitam pets em Ubatuba e regras das praias",
      url: "/blog/casas-que-aceitam-pets-em-ubatuba-regras-praias",
      detalhe: "Guia pet friendly · Lei Municipal 1.827, saúde pública e casas com quintal",
      tags: "praias que aceitam cachorro em ubatuba casas que aceitam pets pet friendly lei municipal 1827 proibicao areia bicho geografico calcadao itagua quintal fechado",
    },
    {
      nome: "SAC ou Price no financiamento imobiliário? Compare as parcelas e os juros",
      url: "/blog/sac-ou-price-financiamento-imobiliario",
      detalhe: "Compare SAC e Price em um financiamento de R$ 512 mil. Veja as parcelas, o saldo devedor e os critérios para escolher entre propostas de crédito.",
      tags: "sac price tabela francesa sistema amortizacao constante cet juros saldo devedor parcela financiamento",
    },
    {
      nome: "Quanto preciso de entrada para financiar um imóvel?",
      url: "/blog/quanto-preciso-de-entrada-para-financiar-imovel",
      detalhe: "Calcule a entrada do imóvel quando a avaliação do banco fica abaixo do preço e separe o dinheiro de ITBI, registro e outros custos de compra.",
      tags: "entrada financiamento imovel percentual quota ltv avaliacao bancaria fgts itbi registro credito saldo",
    },
    {
      nome: "Alugar ou financiar um imóvel? Compare o patrimônio em cinco anos",
      url: "/blog/alugar-ou-financiar-imovel-vale-a-pena",
      detalhe: "Simule aluguel e financiamento com o mesmo orçamento e compare o patrimônio após cinco anos, considerando entrada, juros, venda e valorização.",
      tags: "alugar ou financiar comprar imovel custo oportunidade aluguel investimento valorizacao revenda patrimonio",
    },
    {
      nome: "Consórcio imobiliário vale a pena? Entenda taxas, lance e contemplação",
      url: "/blog/consorcio-imobiliario-vale-a-pena",
      detalhe: "Veja o custo nominal de um consórcio imobiliário, como sorteio e lance afetam o prazo e quanto sobra da carta quando você usa lance embutido.",
      tags: "consorcio imobiliario carta credito sorteio contemplação lance embutido taxa administracao fundo reserva reajuste",
    },
    {
      nome: "Amortizar financiamento: vale mais reduzir o prazo ou a parcela?",
      url: "/blog/amortizar-financiamento-reduzir-prazo-ou-parcela",
      detalhe: "Compare o efeito de amortizar R$ 30 mil no financiamento para reduzir prazo ou prestação e veja como pedir a simulação ao banco.",
      tags: "amortizar financiamento reduzir prazo parcela prestacao liquidacao antecipada fgts saldo devedor juros price",
    },
    {
      nome: "O condomínio pode proibir animais de estimação no apartamento?",
      url: "/blog/condominio-pode-proibir-pets-animais-apartamento",
      detalhe: "Entenda quando o condomínio pode restringir pets, quais regras se aplicam às áreas comuns e o que verificar antes de alugar.",
      tags: "animais de estimação cachorro gato pet proibição convenção guia elevador multa",
    },
    {
      nome: "Lei do silêncio em condomínio: qual é o horário e como reclamar?",
      url: "/blog/lei-do-silencio-em-condominio-horarios-e-regras",
      detalhe: "Veja como conferir o horário de silêncio, distinguir barulhos de rotina e formalizar uma reclamação por ruído em condomínio.",
      tags: "lei do silêncio horário sossego barulho vizinho obra reforma música festa perturbação",
    },
    {
      nome: "Vaga de garagem em condomínio: regras de uso, aluguel e sorteio",
      url: "/blog/vaga-de-garagem-em-condominio-regras-aluguel-sorteio",
      detalhe: "Saiba como identificar o tipo de vaga de garagem, conferir se cabe no contrato e entender quando o aluguel a terceiros é permitido.",
      tags: "vaga garagem condomínio privativa autônoma vinculada rotativa sorteio aluguel matrícula pcd",
    },
    {
      nome: "O que está incluso na taxa de condomínio? Como auditar o boleto",
      url: "/blog/o-que-esta-incluso-na-taxa-de-condominio-como-auditar",
      detalhe: "Entenda o que entra no condomínio, como separar despesas ordinárias e extraordinárias e quais documentos pedir para conferir o boleto.",
      tags: "taxa de condomínio boleto despesas ordinárias extraordinárias fundo reserva rateio fração água gás",
    },
    {
      nome: "Apartamento mobiliado ou sem mobília: qual vale mais a pena alugar?",
      url: "/blog/apartamento-mobiliado-ou-sem-mobilia-qual-alugar",
      detalhe: "Compare aluguel mobiliado e sem mobília em 6, 12 e 24 meses, calcule o ponto de equilíbrio e confira o inventário antes da mudança.",
      tags: "aluguel apartamento mobiliado sem mobília semimobiliado móveis eletrodomésticos vistoria mudança",
    },
    {
      nome: "Documentos para comprar apartamento financiado ou à vista",
      url: "/blog/documentos-para-comprar-apartamento-financiado",
      detalhe: "Checklist completo · Matrícula, certidões negativas, renda e FGTS",
      tags: "documentos para comprar apartamento financiado matricula atualizada certidoes negativas onus reais comprovante de renda irpf vendedor comprador cartorio lei 6015",
    },
    {
      nome: "Quanto custa ITBI, escritura e registro de imóvel",
      url: "/blog/quanto-custa-itbi-escritura-e-registro-de-imovel",
      detalhe: "Simulação de custos · Alíquota ITBI 3%, cartório e desconto de 50% no 1º imóvel",
      tags: "quanto custa escritura e registro de imovel itbi emolumentos tabelionato cartorio primeiro imovel desconto 50 sfh santo amaro 640 mil",
    },
    {
      nome: "Apartamento na planta ou pronto para morar: qual escolher",
      url: "/blog/comprar-apartamento-na-planta-ou-pronto-para-morar",
      detalhe: "Comparativo financeiro · INCC na obra, saldo devedor, entrada e vistoria",
      tags: "apartamento na planta ou pronto comprar imovel incc saldo devedor entrega das chaves construtora valorizacao mudanca imediata",
    },
    {
      nome: "Regras para usar o FGTS na compra de imóvel",
      url: "/blog/como-usar-fgts-para-comprar-imovel-regras",
      detalhe: "Manual Caixa e Lei 8.036 · 3 anos de carteira, teto SFH e segundo imóvel",
      tags: "regras para usar fgts na compra de imovel caixa economica tres anos sfh amortizacao saldo devedor entrada primeiro imovel lei 8036",
    },
    {
      nome: "O que avaliar antes de comprar apartamento usado",
      url: "/blog/o-que-avaliar-antes-de-comprar-apartamento-usado",
      detalhe: "Checklist técnico · Elétrica, hidráulica, infiltração, sol e condomínio",
      tags: "o que olhar antes de comprar apartamento usado infiltracao rede eletrica hidraulica orientacao solar condominio fundo de reserva reforma vistoria",
    },
    {
      nome: "Morar em Santo Amaro SP vale a pena: preços e mobilidade",
      url: "/blog/morar-em-santo-amaro-sp-vale-a-pena",
      detalhe: "Guia de bairro SP · Linha 5-Lilás, CPTM, Parque Severo Gomes e R$ 640 mil",
      tags: "morar em santo amaro vale a pena zona sul sp linha 5 lilas cptm linha 9 esmeralda parque severo gomes marginal pinheiros largo treze berrini",
    },
    {
      nome: "Chácara Santo Antônio ou Alto da Boa Vista: onde morar",
      url: "/blog/chacara-santo-antonio-ou-alto-da-boa-vista-onde-morar",
      detalhe: "Comparativo de bairros SP · R$ 900 mil (64 m²) vs R$ 1,34 mi (120 m²)",
      tags: "chacara santo antonio ou alto da boa vista onde morar santo amaro shopping morumbi granja julieta metro linha 5 lilas parque severo gomes",
    },
    {
      nome: "Vale a pena investir em studio para alugar na Zona Sul SP",
      url: "/blog/investir-em-studio-para-alugar-zona-sul-sp",
      detalhe: "Investimento e yield · Compacto de R$ 390 mil (36 m²), condomínio e liquidez",
      tags: "vale a pena investir em studio para alugar zona sul sp santo amaro compacto 36m2 390 mil rentabilidade yield vacancia metro berrini",
    },
    {
      nome: "Diferença entre cobertura duplex e linear: como avaliar",
      url: "/blog/como-avaliar-cobertura-duplex-ou-linear-antes-de-comprar",
      detalhe: "Alto padrão · Planta, acessibilidade, impermeabilização e Código Civil",
      tags: "diferenca cobertura duplex e linear terraco convencao condominial codigo civil rio de janeiro leblon barra tijuca impermeabilizacao piscina",
    },
    {
      nome: "Vantagens de morar em condomínio fechado de alto padrão",
      url: "/blog/vantagens-de-morar-em-condominio-fechado-alphaville",
      detalhe: "Casas e lotes · Segurança 24h, clube privado e Alphaville Fortaleza",
      tags: "vantagens de morar em condominio fechado alphaville fortaleza eusebio lote ou casa pronta seguranca 24 horas clube privado taxa associativa",
    },
  ];

  const IGNORAR = new Set(["de", "da", "do", "das", "dos", "em", "no", "na", "para", "pra", "a", "o", "e", "alugar", "aluguel"]);
  const normalizar = (texto) =>
    texto.normalize("NFD").replace(/[\u0300-\u036f]/g, "").toLowerCase().trim();

  const filtrar = (consulta) => {
    const termos = normalizar(consulta).split(/\s+/).filter((t) => t && !IGNORAR.has(t));
    if (!termos.length) return ROTAS;
    return ROTAS.filter((rota) => {
      const alvo = normalizar(`${rota.nome} ${rota.detalhe} ${rota.tags}`);
      return termos.every((t) => alvo.includes(t));
    });
  };

  const icone = () => {
    const ns = "http://www.w3.org/2000/svg";
    const svg = document.createElementNS(ns, "svg");
    svg.setAttribute("viewBox", "0 0 24 24");
    svg.setAttribute("width", "16");
    svg.setAttribute("height", "16");
    svg.setAttribute("fill", "none");
    svg.setAttribute("stroke", "currentColor");
    svg.setAttribute("stroke-width", "2");
    svg.setAttribute("stroke-linecap", "round");
    svg.setAttribute("stroke-linejoin", "round");
    svg.setAttribute("aria-hidden", "true");
    const path = document.createElementNS(ns, "path");
    path.setAttribute("d", "M20 10c0 4.993-5.539 10.193-7.399 11.799a1 1 0 0 1-1.202 0C9.539 20.193 4 14.993 4 10a8 8 0 0 1 16 0");
    const circle = document.createElementNS(ns, "circle");
    circle.setAttribute("cx", "12");
    circle.setAttribute("cy", "10");
    circle.setAttribute("r", "3");
    svg.append(path, circle);
    return svg;
  };

  document.querySelectorAll("[data-search]").forEach((raiz) => {
    const form = raiz.querySelector("form");
    const input = raiz.querySelector("[data-search-input]");
    const lista = raiz.querySelector("[data-search-list]");
    let resultados = [];
    let ativo = -1;

    const fechar = () => {
      lista.hidden = true;
      input.setAttribute("aria-expanded", "false");
      input.removeAttribute("aria-activedescendant");
      ativo = -1;
    };

    const marcar = (indice) => {
      const opcoes = lista.querySelectorAll("[role='option']");
      opcoes.forEach((op, i) => {
        const selecionada = i === indice;
        op.setAttribute("aria-selected", String(selecionada));
        op.firstElementChild.classList.toggle("bg-white", selecionada);
        op.firstElementChild.classList.toggle("ring-1", selecionada);
      });
      ativo = indice;
      if (indice >= 0 && opcoes[indice]) {
        input.setAttribute("aria-activedescendant", opcoes[indice].id);
        opcoes[indice].scrollIntoView({ block: "nearest" });
      } else {
        input.removeAttribute("aria-activedescendant");
      }
    };

    const renderizar = () => {
      resultados = filtrar(input.value);
      lista.replaceChildren();

      if (!resultados.length) {
        const vazio = document.createElement("li");
        vazio.setAttribute("role", "presentation");
        vazio.className = "px-3 py-3 text-sm text-slate-500";
        vazio.textContent = `Nenhuma página para “${input.value.trim()}”. Fale com um corretor pelo WhatsApp.`;
        lista.append(vazio);
      }

      resultados.forEach((rota, i) => {
        const item = document.createElement("li");
        item.id = `${lista.id}-${i}`;
        item.setAttribute("role", "option");
        item.setAttribute("aria-selected", "false");

        const link = document.createElement("a");
        link.href = rota.url;
        link.tabIndex = -1;
        link.className =
          "flex items-center gap-3 rounded-xl px-3 py-2.5 ring-brand-orange/30 transition-colors hover:bg-white/90";

        const badge = document.createElement("span");
        badge.className =
          "inline-flex h-8 w-8 shrink-0 items-center justify-center rounded-lg bg-blue-950 text-brand-orange";
        badge.append(icone());

        const textos = document.createElement("span");
        textos.className = "min-w-0";
        const nome = document.createElement("span");
        nome.className = "block truncate text-sm font-semibold text-blue-950";
        nome.textContent = rota.nome;
        const detalhe = document.createElement("span");
        detalhe.className = "block text-xs text-slate-500";
        detalhe.textContent = rota.detalhe;
        textos.append(nome, detalhe);

        link.append(badge, textos);
        item.append(link);
        lista.append(item);
      });

      lista.hidden = false;
      input.setAttribute("aria-expanded", "true");
      marcar(-1);
    };

    input.addEventListener("input", renderizar);
    input.addEventListener("focus", renderizar);

    input.addEventListener("keydown", (e) => {
      if (e.key === "ArrowDown" || e.key === "ArrowUp") {
        e.preventDefault();
        if (lista.hidden) renderizar();
        if (!resultados.length) return;
        const passo = e.key === "ArrowDown" ? 1 : -1;
        marcar((ativo + passo + resultados.length) % resultados.length);
      } else if (e.key === "Escape") {
        fechar();
      }
    });

    form.addEventListener("submit", (e) => {
      e.preventDefault();
      const destino = resultados[ativo] || filtrar(input.value)[0];
      if (destino) window.location.href = destino.url;
    });

    document.addEventListener("click", (e) => {
      if (!raiz.contains(e.target)) fechar();
    });
  });

  document.querySelectorAll("[data-search-toggle]").forEach((botao) => {
    const painel = document.getElementById(botao.getAttribute("aria-controls"));
    botao.addEventListener("click", () => {
      const abrir = painel.hidden;
      painel.hidden = !abrir;
      botao.setAttribute("aria-expanded", String(abrir));
      if (abrir) painel.querySelector("[data-search-input]").focus();
    });
  });
})();
