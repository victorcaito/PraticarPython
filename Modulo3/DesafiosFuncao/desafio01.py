# Programa que tenha função de área e receba as dimensões de um terreno retangular, ao fim mostre a área calculada

def area(larg, compr):
    # valores únicos para a função
    calcularArea = (larg * compr)
    print(f'A área deste deste terreno {l}x{c} é de: {calcularArea}')
    # retorna os valores inseridos e o resultado

l = float(input('Coloque a largura do terreno: '))
c = float(input('Agora o comprimento do terreno: '))
area(l, c)
# conecta os valores pedidos no input na função e faz o cálculo