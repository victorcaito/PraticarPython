# Sortear valores e somar apenas os pares

import random

numerosPares = []

listaNumeros = [random.randint(0, 9999) for _ in range(20)]  
# o _ é uma variavel descartavel que nunca vai ser usada
# randint() sorteia um inteiro entre 0 e 9999, vai pegar apenas 20 números dentre os sorteados
numerosSorteados = random.sample(listaNumeros, k=5)  
# usar o k= deixa mais legivel, porem só o 5 já funciona
# sample() seleciona 5 itens sem repetir posições da lista original

for numero in numerosSorteados:
    if numero % 2 == 0:
        numerosPares.append(numero)

resultadoSoma = sum(numerosPares)

print('Números da lista:', listaNumeros)  
print('5 números sorteados:', numerosSorteados)
print()  
print(f'Dentro os números anteriores os pares são: {numerosPares}')
print(f'A soma entre eles é de: {resultadoSoma}')

# ou com função (def)

import random

def somarPares(numeros):
    pares = [num for num in numeros if num % 2 == 0]
    return pares, sum(pares)
    # usar o return agiliza o processo pois encerra a função e devolve o valor para somar

listaNumeros = [random.randint(0, 9999) for _ in range(20)]
numerosSorteados = random.sample(listaNumeros, k=5)

numerosPares, resultadoSoma = somarPares(numerosSorteados)
# Separa os pares sorteados e calcula a soma deles.

print('Números da lista:', listaNumeros)
print('5 números sorteados:', numerosSorteados)
print()
print(f'Dentro os números anteriores os pares são: {numerosPares}')
print(f'A soma entre eles é de: {resultadoSoma}')