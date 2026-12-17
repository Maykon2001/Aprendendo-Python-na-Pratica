# Exercício 075 - Desenvolva um programa que leia quatro valores pelo teclado e guarde-os em uma tupla. No final, mostre:
# A) Quantas vezes apareceu o valor 9.
# B) Em que posição foi digitado o primeiro valor 3.
# C) Quais foram os números pares.

lista = (int(input('Digite um número: ')), 
         int(input('Digite outro número: ')), 
         int(input('Digite mais um número: ')), 
         int(input('Digite o ultimo número: ')))
print(f'Voçê digitou os valores {lista}')
print(f'O valor 9 apareceu {lista.count(9)} vezes')
if 3 in lista:
    print(f'O valor 3 apareceu na {lista.index(3)+1}ª posição')
else:
    print('O valor 3 não foi digitado em nenhuma posição')
print('Os valores pares digitados foram ', end='')
for l in lista:
    if l % 2 == 0:
        print(l, end='')