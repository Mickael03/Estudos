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
        active = False
        
print("Ingredientes que deseja na pizza: ")
print(lista_ingredientes)