
# ! Praticando funções com retorno ---------------------

def fatorial(numero=1):
    fatoral = 1
    for valor in range(numero, 0, -1):
        # começar pelo numero ir até 0 e diminuir de 1 em 1
        # ex: o fatorial de 5 é 5 * 4 * 3 * 2 * 1
        fatoral *= valor
    return fatoral

numero = int(input('Digite um número para calcular o fatorial: '))
print(f'O fatorial de {numero} é {fatorial(numero)}')