def contador(inicio, fim, passo):
    print(f'Contagem de {inicio} até {fim} de {passo} em {passo} é')
    # mensagem padrão mostrando os resultados

    if inicio < fim:
    # se inicio for menor do que o fim
        contagem = inicio
        while contagem <= fim:
            # enquanto o contador (inicio) for menor que o fim, vai executar
            print(f'{contagem}' , end=' ')
            contagem += passo
            # como está indo do MENOR para o MAIOR então é mais
        print('FIM')
            # vai contar de acordo com os passos definido
    else:
        contagem = inicio
        while contagem >= fim:
        # caso o inicio for maior que o fim execute
            print(f'{contagem}' , end=' ')
            contagem -= passo
            # como está indo do MAIOR para o MENOR é menos
        print('FIM')

contador(1, 10, 1)
contador(10, 0, 2)