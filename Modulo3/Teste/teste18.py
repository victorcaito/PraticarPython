def fatorial(numero=1):

    """
    Calcula o fatorial de um número.
    :param numero: número a ser calculado o fatorial
    :return: fatorial do número
    """

    fatorial = 1
    for c in range(numero, 0, -1):
        fatorial *= c
    return fatorial

valor1 = fatorial(5)
valor2 = fatorial(4)
valor3 = fatorial()
# vai receber o valor padrão que é 1
print(f'O fatorial de 5 é {valor1}, o fatorial de 4 é {valor2} e o fatorial de 1 é {valor3}')