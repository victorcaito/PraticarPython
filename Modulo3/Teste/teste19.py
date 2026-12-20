def par(numero=0):
    return numero % 2 == 0
# criando uma função que verifica se o número é par ou ímpar
#  caso seja par retorna True, caso seja ímpar retorna False

numero = int(input('Digite um número: '))
if par(numero):
    print(f'O número {numero} é par')
else:
    print(f'O número {numero} é ímpar')