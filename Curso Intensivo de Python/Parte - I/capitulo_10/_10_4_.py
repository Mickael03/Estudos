path = 'c:/Users/Mickael/OneDrive/Projects/Curso Intensivo de Python/python_work/capitulo_10/Arquivos_txt/'

filename = path + 'guest_book.txt'

active = True
while active:
    
    print("Para sair aperte: 'q'")
    nome = input('Insirar seu nome: ')
    
    if nome.lower() == 'q' :
        active = False
    else:
        with open(filename,'a') as file_object:
            file_object.write(nome + '\n')