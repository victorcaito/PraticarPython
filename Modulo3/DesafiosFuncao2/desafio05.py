# Programa que receba varias notas e retorna um dicionario com 
# quantidade de notas
# a maior nota
# a menor nota
# a média da turma
# a situação (Repetiu, Concluinte) 
# docstrings

diarioNotas = {}

def Notas(texto):
    notas = []
    media = 0
    quantidade = 0
    soma = 0
    situacao = 0
    while True:
        notaAluno = str(input(texto))
        pontos = notaAluno
        if pontos.isnumeric():
            numero = int(pontos)
            soma += numero
            notas.append(numero)  
            quantidade = len(notas)
            media = soma / quantidade  
            if media >= 7:
                situacao = 'Sala aprovada!'
            elif media >= 5:
                situacao = 'Sala de recuperação!'
            else:
                situacao = 'Sala reprovada!'
            diarioNotas['media'] = media
            diarioNotas['quantidade'] = quantidade
            diarioNotas['total'] = soma
            diarioNotas['maior'] = {max(notas)}
            diarioNotas['menor'] = {min(notas)}
            diarioNotas['situação'] = situacao

        resposta = str(input('Quer adicionar mais? [S ou N]')).upper()
        if resposta == 'S':
            continue
        else:
            break

    return diarioNotas

notaAluno = Notas('Insira a nota do aluno: ')
print(notaAluno)
print()