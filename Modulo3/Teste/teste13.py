
# ! Parametros opcionais em funções

def somarOpcional(a=0, b=0, c=0):
    # o c=0 significa que o parametro c é opcional, caso não seja passado nenhum valor para ele, o valor padrão será 0
    # e não dara erro na execucão da função

    """
    -> Faz uma soma de 3 valores e mostra o resultado na tela
    :param a: primeiro valor (opcional)
    :param b: segundo valor (opcional)
    :param c: terceiro valor (opcional)
    """

    soma = a + b + c
    print(f'A soma vale {soma}')

somarOpcional(4, 5, 2) # passando os 3 parametros
somarOpcional(8, 4) # passando apenas 2 parametros, o parametro c será 0
somarOpcional() # passando nenhum parametro, todos os parametros serão 0