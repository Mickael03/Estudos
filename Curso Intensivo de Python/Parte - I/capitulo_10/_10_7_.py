active = True

while active:
    print('Calculadora de somas:')
    sair = input('Se deseja sair aperter (q): ').strip()
    if sair.lower() == 'q':
        active = False
    else:
        try:
            numero_1 = float(input('\nInsira o primeiro número: '))
            numero_2 = float(input('\nInsira o segundo número: '))
            soma = numero_1 + numero_2
            print('A soma de ' + str(numero_1) + ' + ' + str(numero_2) + ' é: ' + str(soma))
        except ValueError:
            print('Ops! Parece que você inseriu texto em vez de um número. Por favor, tente novamente.')