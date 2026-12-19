def contador(inicio, fim, passo): 
    # parametros da função contador
    """
    -> Faz uma contagem e mostra na tela
    :param inicio: início da contagem
    :param fim: fim da contagem
    :param passo: passo da contagem
    """
    contagem = inicio
    while contagem <= fim:
        print(contagem, end='..')
        # adiciona dois pontos após o número
        contagem += passo
    print('FIM!')
help(contador)
# atribuindo valores para a função contador