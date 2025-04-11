# 7.4 com break
# 7.4 já e com active
messagem = 'Ingredientes que deseja na pizza: '

active = True
ingrediente = ''
lista_ingredientes = []

while active == True:
    
    if ingrediente != 'quit':
        ingrediente = input(messagem)
        print('Digite "quit" para sair')
        lista_ingredientes.append(ingrediente)

    else:
        break
        
print("Ingredientes que deseja na pizza: ")
print(lista_ingredientes)

# 7.5 com break
# 7.5 já e com active
active = True

while active:

    messagem = "Qual a sua idade?: "
    print(messagem + "\nDigite 'quit' para sair: ")
    idade = input()

    if idade == 'quit':
        break
    else:
        idade = int(idade)
        
        if idade < 3:
            print('\nSua entrada é gratuita.')
        elif 3 < idade < 12:
            print('\nSua entrada custa $10.')
        else:
            print('\nSua entrada custa $15.')