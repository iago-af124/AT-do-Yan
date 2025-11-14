import random
print('Adivinhe o numero secreto')
tentativa = 0
numero_aleatorio = random.randint(1,100)
while True:
    usutentativa = int(input('Tente encontrar O numero:'))

    if usutentativa > numero_aleatorio:
        print('é menor')
        tentativa += 1
    elif usutentativa < numero_aleatorio:
        print('é maior')
        tentativa += 1
    elif usutentativa == numero_aleatorio:
        print('Voce acertou')
        print(f'Essa é quantidade em que voce tentou:{tentativa}')
        break
    else:
        print('Adicione um numero')