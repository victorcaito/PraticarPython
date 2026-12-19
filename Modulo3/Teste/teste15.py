
# ! Funções com variáveis locais e globais

# o programa vai criar duas variaveis A porque uma é global e a outra é local

def variaveis(b):
    a_local = 10
    # local, então não vai alterar o valor de a que é 4
    b += 5
    c = 2
    print(f'Dentro da função A vale {a_local}')
    print(f'Dentro da função B vale {b}')
    print(f'Dentro da função C vale {c}')

a_global = 4
# global
variaveis(a_global)
print(f'Fora da função A vale {a_global}')