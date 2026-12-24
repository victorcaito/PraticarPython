# Programa que receba varias notas e retorna um dicionario com 
# quantidade de notas
# a maior nota
# a menor nota
# a média da turma
# a situação (Repetiu, Concluinte) 
# docstrings

diarioNotas = {}
def Notas(pontos):
    contagem = 0
    quantidade = 0
    while True:
        notaAluno = input('Insira a nota do aluno: ')
        pontos = notaAluno
        if pontos.isnumeric():
            numero = int(pontos)
            contagem += numero
            quantidade = sum(contagem)
        resposta = str(input('Quer adicionais mais? [S ou N]')).upper()
        if resposta == 'N':
            break

        
        
        
        return numero

