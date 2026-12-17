# Exercício 073 - Crie uma tupla preenchida com os 20 primeiros colocados da Tabela do Campeonato Brasileiro de Futebol, 
# na ordem de colocação. Depois mostre:
# A) Apenas os 5 primeiros colocados.
# B) Os últimos 4 colocados da tabela.
# C) Uma lista com os times em ordem alfabética.
# D) Em que posição na tabela está o time da Chapecoense.

tabela = ('Flamengo', 'Palmeiras', 'Cruzeiro', 'Fluminense', 'Bahia', 
          'Athletico-PR', 'Santos', 'Bragantino', 'Vasco', 'Atlético-MG', 
          'São Paulo', 'Corinthians', 'Coritiba', 'Vitória', 'Mirassol', 
          'Grêmio', 'Botafogo', 'Internacional', 'Remo', 'Chapecoense')
print(f'LISTA DE TIME DO BRASILEIRÃO 2026')
print(40*'-=')
print(tabela)
print(40*'-=')
print(f'Os 5 primeiros são: {tabela[0:5]}')
print(40*'-=')
print(f'Os 4 últimos são: {tabela[16:20]}')
print(40*'-=')
print(f'Em ordem alfabética: {sorted(tabela)}')
print(40*'-=')
print(f'O Chapecoense está na {tabela.index("Chapecoense")+1}ª posição.')