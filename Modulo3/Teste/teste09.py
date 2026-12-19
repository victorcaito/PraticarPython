def soma(a, b):
# defini dois valores fixos que sempre serão somados e jogados em somatorio
    somatorio = (a + b)
    print(f'A soma entre esses números é {somatorio}')

soma(3, 1)
soma(8, 2)
soma(5, 4)

# TODO // outra alternativa -----------------------------
print()

def menos(y, z):
    print(f'Y = {y} e Z = {z}')
    subtracao = (y - z)
    print(f'A subtração dos números Y - Z é {subtracao}')

menos(66, 6)
menos(z=78, y=20)
# trocando os valores