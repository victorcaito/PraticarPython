
# ! Escopo de Variaveis (Declarações)

def teste():
    # Escopo ( variavel ) local -> x
    x = 90
    print(f'Na função teste, x vale {x}')
    print(f'Na função teste, valor vale {valor}') 
    # variavel valor é global, então pode ser acessada dentro da função teste
    # variavel local não pode ser acessada fora da função teste

# Escopo ( variavel ) global -> valor
valor = 4
print(f'No programa principal, valor vale {valor}')
teste()
print(f'No programa principal, x vale {x}')
# não vai funcionar fora 

# TODO // outro exemplo de escopo de variavel

def escopo(b):
    b += 20
    c = 5
    print(f'Dentro de A vale {a}')
    print(f'Dentro de B vale {b}')
    print(f'Dentro de C vale {c}')

a = 43
escopo(a)