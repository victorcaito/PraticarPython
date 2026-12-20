# Programa verifica voto obrigatório, opcional ou não pode votar com return

def voto(ano_nascimento):
    idade = 2026 - ano_nascimento

    if idade >= 18:
        return 'Com: {} Voto obrigatório.'.format(idade)
    elif idade == 16 or idade == 17:
        return 'Com: {} Voto opcional.'.format(idade)
    else:
        return 'Com: {} Não pode votar.'.format(idade)
    # pode usar o return pra mostrar a mensagem resultado também

ano_nascimento = int(input('Digite o ano de nascimento: '))

print(voto(ano_nascimento))

# OU:

def voto2(ano_nascimento2):
    if 2026 - ano_nascimento2 >= 18:
        return True
    else:
        return False
# verificar se a pessoa tem idade suficiente para votar

ano_nascimento2 = int(input('Digite o ano de nascimento: '))
if voto2(ano_nascimento2):
    print(f'Com: {ano_nascimento2} Você tem idade suficiente para votar.')
elif 2026 - ano_nascimento2 == 16 or 2026 - ano_nascimento2 == 17:
    print(f'Com: {ano_nascimento2} Você tem idade suficiente para votar, mas é opcional.')
# não muito indicado fazer esse pois faz dois calculos de idade
#  o ideal é fazer apenas um e armazenar em uma variável
else:
    print(f'Com: {ano_nascimento2} Você não tem idade suficiente para votar.')