def soma(* valores):
# o * pega vários valores
    somar = 0
    for numero in valores:
        somar += numero
    print(f'Somando os valores {valores} temos {somar}')

soma(9, 4)
soma(6, 1)
