# Com números predefinidos, pega o maior entre eles
from time import sleep

def maior(* valores):
    print('-' *20)
    print(f'Entre os números {valores} \n o maior número é: {max(valores)}', flush=True)
    sleep(0.3)
    print('-' *20)

maior(9, 3, 2, 10, 32, 1)
maior(2, 0, 100, 22, 82, 43, 5)
maior(70, 1)
maior(320)
