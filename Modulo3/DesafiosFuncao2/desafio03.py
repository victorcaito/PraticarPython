# Programa que mostra dados e se não tiver mostra dados pré colocados 

def ficha(nome='<Desconhecido>', gols=0):
# parametros opcionais, caso não tiver valor inserido
    print (f'O jogador {nome}, fez {gols} gol(s) na partida.')

nome1 = str(input('Insira o nome do Jogador: '))
gols1 = str(input('Quantos gols o jogador fez: '))

if gols1.isnumeric():
# se a quantidade de gols é numerico
    gols1 = int(gols1)
    # quantidade de gols recebe a quantidade como inteiro
else:
    gols1 = 0
    # caso não for numérico recebe o número zero
if nome1.strip() == '':
# se dentro do nome digitado for igual vazio (enter)
    ficha(gols=gols1) 
    # o parametro opcional passa a ser o valor inserido
else:
    ficha(nome1, gols1)
    # mostra os valores inseridos


