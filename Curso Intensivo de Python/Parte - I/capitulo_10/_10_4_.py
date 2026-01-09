path = 'R:/Livros/Curso Intensivo de Python/Parte - I/capitulo_10/Arquivos_txt/'

active = True
while active:
    
    print("Para sair aperte: 'q'")
    nome = input('Insirar seu nome: ')
    
    if nome.lower() == 'q' :
        active = False
    else:
        with open(path + 'guest_book.txt','a') as file_object:
            file_object.write(nome + '\n')