# Definir os valores para inicio, fim e o passo  

from time import sleep

def contador(inicio, fim, passo):
    print(f'Contagem de {inicio} até {fim} de {passo} em {passo} é')
    sleep(2.5)

    if inicio < fim:
        # contagem crescente: inicio menor que fim
        contagem = inicio
        while contagem <= fim:
            print(f'{contagem}', end=' ', flush=True)
            sleep(0.5)
            contagem += passo
            # como está indo do MENOR para o MAIOR então é mais
        print('FIM')
        print()
    else:
        # contagem decrescente: inicio maior ou igual ao fim
        contagem = inicio
        while contagem >= fim:
            print(f'{contagem}', end=' ', flush=True)
            sleep(0.5)
            contagem -= passo
            # como está indo do MAIOR para o MENOR é menos
        print('FIM')
        print()

# dados predefinidos
contador(1, 10, 1)
contador(10, 0, 2)

# contagem personalizada fora da função
print('-' * 30)
print('Agora é sua vez de colocar os valores para a contagem!')
print('-' * 30)
i = int(input('Número de inicio: '))
f = int(input('Número do final: '))
p = int(input('Número de passo em passo: '))
contador(i, f, p)  
# reutiliza a função contador já pronta, sem precisar criar outra lógica