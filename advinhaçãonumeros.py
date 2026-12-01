import random

numero = random.randint(1, 100)

tentativas = 0

palpite = 0

while palpite != numero:

    palpite = int(input('Digite um número inteiro? '))

    tentativas += 1

    if palpite == numero:
        print(f'Parabens, vc acertou! E com {tentativas} tentativas.')
    elif palpite < numero:
        print('O número é maior que esse.')
    elif palpite > numero:
        print('O número é menor que esse.')
