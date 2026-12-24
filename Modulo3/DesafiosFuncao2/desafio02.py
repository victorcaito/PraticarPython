# 

def fatorial(numero, show=False):
# o show é um parametro opcional que por padrão é False
# mas se for passado como True, ele vai mostrar o processo de cálculo do fatorial
    f = 1
    for contagem in range(numero, 0, -1):
    # vai contar de numero até 1, tirando de 1 em 1, e vai multiplicando o valor de f pelo valor da contagem
        if show:
            print(contagem, end=' ')
            if contagem > 1:
                print('x', end=' ')
            else: 
                print('=', end=' ')
        f *= contagem
    return f

print(fatorial(5, show=True))
# quero que mostre o resultado e processo de calculo
print(fatorial(5, show=False))
# caso coloque false no show, ele não vai mostrar o processo de calculo, somente o resultado