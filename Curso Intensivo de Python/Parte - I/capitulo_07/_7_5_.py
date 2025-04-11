active = True

while active:

    messagem = "Qual a sua idade?: "
    print(messagem + "\nDigite 'quit' para sair: ")
    idade = input()

    if idade == 'quit':
        active = False    
    else:
        idade = int(idade)
        
        if idade < 3:
            print('\nSua entrada é gratuita.')
        elif 3 < idade < 12:
            print('\nSua entrada custa $10.')
        else:
            print('\nSua entrada custa $15.')