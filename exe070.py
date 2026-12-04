# Exercício 070 - Crie um programa que leia o nome e o preço de vários produtos. 
# O programa deverá perguntar se o usuário vai continuar ou não. No final, mostre:
# A) Qual é o total gasto na compra.
# B) Quantos produtos custam mais de R$1000.
# C) Qual é o nome do produto mais barato.

total = tot1000 = menor = cont = 0
barato = ''
while True:
    produto = str(input('Nome do Produto: '))
    preco = float(input('Preço: R$'))
    cont += 1
    total += preco
    if preco >= 1000:
        tot1000 += 1
    if cont == 1:
        menor = preco
        barato = produto
    else:
        if preco < menor:
            menor = preco
            barato = produto
    resp = ' '
    while resp not in 'SN':
        resp = str(input('Quer continuar? [S/N] ')).strip() .upper()[0]
    if resp == 'N':
        break    
print('{:-^40}'.format('FIM DO PROGRAMA'))
print(f'O total da compra foi {total:.2f}')
print(f'Temos {tot1000} produtos custando mais de R$1.000 reais')
print(f'O produto mais barato foi {barato} que custa R${menor:.2f}')