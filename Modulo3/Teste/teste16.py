
# ! Retornando valores de funções 

def subtrair(a=0, b=0, c=0):
    total = a - b - c
    print(f'A subtração vale {total}')

subtrair(10, 5, 2) # passando os 3 parametros
subtrair(8, 4) # passando apenas 2 parametros, o parametro c
subtrair(5) # passando apenas 1 parametro, os parametros b e c serão 0
subtrair() # passando nenhum parametro, todos os parametros serão 0

# TODO // para ter várias subtrações com resultados diferentes
# TODO //  podemos criar uma função que retorne o valor da subtração e armazenar esse valor em uma variável para ser utilizado depois

def subtrair_retorno(a=0, b=0, c=0):
    total = a - b - c
    return total # retorna o valor da subtração para ser utilizado depois

# para armazenar o valor da subtração em uma variável
resultado1 = subtrair_retorno(10, 5, 2)
resultado2 = subtrair_retorno(8, 4)
resultado3 = subtrair_retorno(5)
print(f'O resultado da subtração 1 é {resultado1}, o resultado da subtração 2 é {resultado2} e o resultado da subtração 3 é {resultado3}', end=' \n ')

print()

# ou pode usar do print também
print(f'O resultado da subtração é {subtrair_retorno(1, 2, 4)}')
print(f'O resultado da subtração é {subtrair_retorno(10, 5)}')
print(f'O resultado da subtração é {subtrair_retorno(9)}')

print()

# TODO // Ou seja -------------------------------------------------

def somar(a=0, b=0, c=0):
    total = a + b + c
    return total

valor1 = somar(10, 5, 2)
valor2 = somar(8, 4)
valor3 = somar(10)
print(f'Os resultados foram {valor1}, {valor2} e {valor3}', end=' \n ')
# colocar o valor da função dentro de um print agora fica mais fácil
# pois a função retorna o valor da soma e podemos utilizar esse valor dentro do print