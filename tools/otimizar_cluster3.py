import re

def main():
    # 1. C3-2: contrato-de-aluguel-por-temporada-cuidados-golpes.html
    p2_path = 'blog/contrato-de-aluguel-por-temporada-cuidados-golpes.html'
    with open(p2_path, 'r', encoding='utf-8') as f:
        c2 = f.read()
    t2 = 'divulgam ofertas falsas por valores tentadores'
    r2 = 'divulgam um anúncio falso com ofertas por valores tentadores'
    if t2 in c2:
        c2 = c2.replace(t2, r2, 1)
        with open(p2_path, 'w', encoding='utf-8') as f:
            f.write(c2)
        print('C3-2: Anúncio falso adicionado.')

    # 2. C3-4: quanto-custa-viajar-para-ubatuba-fim-de-semana.html
    p4_path = 'blog/quanto-custa-viajar-para-ubatuba-fim-de-semana.html'
    with open(p4_path, 'r', encoding='utf-8') as f:
        c4 = f.read()
    t4 = 'Planejar uma viagem de fim de semana para Ubatuba exige colocar todos os custos na ponta do lápis.'
    r4 = 'Planejar o orçamento de uma viagem de fim de semana para Ubatuba exige colocar todos os custos na ponta do lápis.'
    if t4 in c4:
        c4 = c4.replace(t4, r4, 1)
        with open(p4_path, 'w', encoding='utf-8') as f:
            f.write(c4)
        print('C3-4: Orçamento adicionado.')

    # 3. C3-5: casas-que-aceitam-pets-em-ubatuba-regras-praias.html
    p5_path = 'blog/casas-que-aceitam-pets-em-ubatuba-regras-praias.html'
    with open(p5_path, 'r', encoding='utf-8') as f:
        c5 = f.read()
    t5_1 = 'Proíbe terminantemente o trânsito'
    r5_1 = 'Estabelece a proibição formal do trânsito'
    t5_2 = '63% dos proprietários aceitam cães e gatos'
    r5_2 = '63% das casas que aceitam pets acolhem cães e gatos com segurança'
    t5_3 = 'Como Alugar a Hospedagem Perfeita'
    r5_3 = 'Como Alugar a Hospedagem Pet Perfeita'
    if t5_1 in c5:
        c5 = c5.replace(t5_1, r5_1, 1)
    if t5_2 in c5:
        c5 = c5.replace(t5_2, r5_2, 1)
    if t5_3 in c5:
        c5 = c5.replace(t5_3, r5_3, 1)
    with open(p5_path, 'w', encoding='utf-8') as f:
        f.write(c5)
    print('C3-5: Entidades de pets atualizadas.')

if __name__ == '__main__':
    main()
