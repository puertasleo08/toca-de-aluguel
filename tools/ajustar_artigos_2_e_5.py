from pathlib import Path

# Artigo 2
path2 = Path('blog/seguro-fianca-ou-caucao-qual-vale-mais-a-pena.html')
content2 = path2.read_text(encoding='utf-8')

extra_sec2 = """
          <h2 id="inadimplencia-e-acordo" class="text-2xl font-bold tracking-tight text-blue-950 sm:text-3xl">
            5. O que ocorre em caso de inadimplência no contrato de locação?
          </h2>
          <p>
            A dinâmica jurídica da cobrança difere profundamente em caso de inadimplência do locatário. Compreender esse fluxo é essencial para medir o risco assumido por ambas as partes no contrato de locação:
          </p>
          <p>
            Na <strong>caução em dinheiro de até três meses</strong>, o locador pode utilizar o montante depositado para abater aluguéis em atraso ou encargos não quitados ao término do vínculo, desde que preste contas detalhadas. Se a dívida superar o total de três meses, o proprietário precisará ajuizar ação de execução de título executivo extrajudicial ou despejo por falta de pagamento. Por outro lado, caso haja desocupação antecipada por mútuo acordo entre as partes, o saldo remanescente com a correção da caderneta de poupança deve ser devolvido sem atraso.
          </p>
          <p>
            No <strong>seguro fiança</strong>, o processo perante o proprietário é muito mais veloz: constatado o atraso do aluguel, o locador avisa a seguradora, que efetua o pagamento imediato das parcelas mensais devidas. Em contrapartida, a seguradora abre processo administrativo e judicial contra o inquilino devedor para reaver todo o dinheiro pago em ação de regresso, acrescido de juros de mora, correção e honorários advocatícios previstos na apólice.
          </p>
"""

if "id=\"inadimplencia-e-acordo\"" not in content2:
    content2 = content2.replace('<h2 id="vantagens-desvantagens"', extra_sec2 + '          <h2 id="vantagens-desvantagens"')
    path2.write_text(content2, encoding='utf-8')
    print("Artigo 2 enriquecido com sucesso!")

# Artigo 5
path5 = Path('blog/quebra-de-contrato-de-aluguel-calculo-multa.html')
content5 = path5.read_text(encoding='utf-8')

extra_sec5 = """
          <h2 id="quebra-pelo-proprietario" class="text-2xl font-bold tracking-tight text-blue-950 sm:text-3xl">
            5. O proprietário pode quebrar o contrato de aluguel antes do prazo?
          </h2>
          <p>
            Uma dúvida recorrente entre inquilinos é saber se o locador também pode pedir o imóvel de volta antes do término do prazo determinado pagando a multa por quebra de contrato.
          </p>
          <p>
            A resposta da Lei do Inquilinato é categórica: <strong>não</strong>. O caput do Artigo 4º veda expressamente a rescisão imotivada pelo proprietário durante o prazo de vigência estipulado no contrato de aluguel. O locador não pode simplesmente pagar a multa por quebra de contrato e exigir a desocupação para uso próprio ou venda antes do encerramento do prazo fixado.
          </p>
          <p>
            A única exceção que autoriza o proprietário a rescindir o contrato de aluguel antes do prazo decorre de infrações graves do locatário previstas no Artigo 9º da Lei 8.245: falta de pagamento de aluguel e encargos, infração contratual, realização de reparações urgentes determinadas pelo poder público que não possam ser executadas com o inquilino no local, ou em caso de desapropriação.
          </p>
          <p>
            Portanto, nos imóveis residenciais com contrato de locação por prazo determinado, a quebra de contrato com pagamento de multa proporcional é um direito exclusivo concedido pela lei ao locatário para possibilitar a sua mudança quando necessário.
          </p>
"""

if "id=\"quebra-pelo-proprietario\"" not in content5:
    content5 = content5.replace('<h2 id="clausula-12-meses"', extra_sec5 + '          <h2 id="clausula-12-meses"')
    path5.write_text(content5, encoding='utf-8')
    print("Artigo 5 enriquecido com sucesso!")
