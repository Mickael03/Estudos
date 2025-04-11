messagem = 'Informe um número: '
print(messagem)

numero = input()
numero = int(numero)

if numero % 10 == 0:
    print('O número é múltiplo de 10.')
else:
    print('O número não é múltiplo de 10.')