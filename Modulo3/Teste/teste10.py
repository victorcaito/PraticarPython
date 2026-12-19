
# ! Agrupar valores (tupla sem alterar)

def contador(* num):
    for valor in num:
        print(f'{valor} ', end='')
    print('FIM')

    print()

    tamanho = len(num)
    print(f'Recebi os valores {num} e são ao todo {tamanho}')

contador(3, 1, 5)
contador(9, 5, 4, 2)
contador(0, 1)

# ! Em listas (pode alterar) ---------------------

def dobra(lista):
    posicao = 0
    while posicao < len(lista):
        lista[posicao]*= 2
        posicao += 1

valores = [3, 5, 7, 8, 5, 0, 1, 4, 2]
dobra(valores)
print(f'os valores dobrados são: {valores}')