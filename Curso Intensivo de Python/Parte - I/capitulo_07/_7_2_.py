messagem = 'Quantas pessoas estão no seu grupo: '
print(messagem)

numeros = input()
numeros = int(numeros)

if numeros > 8:
    print('Vocês terão que esperar uma mesa.')
else:
    print('Sua mesa está pronta.')
