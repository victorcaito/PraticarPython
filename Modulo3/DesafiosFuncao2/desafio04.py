# Verificar número e mostrar só se realmente for número

def LeiaInt(mensagem):
# função que vai ler texto
    valor = 0
    # valor começa com zero pra padronizar e não dar erro
    while True:
    # enquanto verdadeiro
        numero = str(input(mensagem))
        # numero vai receber a mensagem inserida
        if numero.isnumeric():
        # se a mensagem (agora numero) for númerico, então passa
            valor = int(numero)
            # a variavel valor passa a receber o número já verificado 
        else:
            print('\033[0;31mErrado, preciso de um número válido.\033[m')
            # mensagem em vermelho de erro

        return valor
        # fecha função e retorna o valor verificado
        

numero = LeiaInt('Insira um número: ')
# parte que recebe a mensagem
print(f'Voce acabou de inserir o número {numero}')