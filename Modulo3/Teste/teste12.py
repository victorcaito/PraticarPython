
# ! Usando docstrings para documentar funções

def contador(inicio, fim, passo): 
    # parametros da função contador
    """
    -> Faz uma contagem e mostra na tela
    :param inicio: início da contagem
    :param fim: fim da contagem
    :param passo: passo da contagem
    :return: sem retorno
    """
    contagem = inicio
    while contagem <= fim:
        print(contagem, end='..')
        # adiciona dois pontos após o número
        contagem += passo
    print('FIM!')
help(contador) # help é bom utilizar para saber o que a função faz ou qualquer outra informação que você queira saber sobre a função e parametros
# atribuindo valores para a função contador