# Função escreva que vai receber um texto qualquer como parametro e mostra umam mensagem com tamanho adaptavel

def escreva(mensagem):
# o valor dentro da função é equivalente ao texto que digitar no escreva
    tamanho = len(mensagem)
    # o tamanho está recebendo a quantidade de letras de acordo com cada valor do escreva
    print()
    print('-' * tamanho)
    # multiplica o - pela a quantidade de letras
    print(mensagem)
    print('-' * tamanho)
    print()


escreva('Oi')
escreva('Galinha roxa')
escreva('Valor em meados são xícaras')