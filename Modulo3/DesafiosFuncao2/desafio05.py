# Programa que receba varias notas e retorna um dicionario com 
# quantidade de notas
# a maior nota
# a menor nota
# a média da turma
# a situação (Repetiu, Concluinte) 
# docstrings

diarioNotas = {}
notas = []
def Notas(texto):
    contagem = 0
    quantidade = 0
    soma = 0
    while True:
        notaAluno = str(input(texto))
        pontos = notaAluno
        if pontos.isnumeric():
            numero = int(pontos)
            soma += numero
            notas.append(numero)  

        resposta = str(input('Quer adicionar mais? [S ou N]')).upper()
        if resposta == 'S':
            continue
        else:
            print(f'A soma das notas foi de: {soma} ')
            print()
            print(f'A maior nota insirida foi {max(notas)}')
            print()
            print(f'A menor pontuação foi de: {min(notas)}')
            print()
            break

    return numero

notaAluno = Notas('Insira a nota do aluno: ')
print(f'A última nota digitada foi de: {notaAluno}')
print()