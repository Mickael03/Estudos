path = 'c:/Users/Mickael/OneDrive/Projects/Curso Intensivo de Python/python_work/capitulo_10/Arquivos_txt/'

filename = path + '_10_5_.txt'

active = True
while active:
    
    print("Para sair aperte: 'q'")
    print('S para (Sim)) ou N para (Não)')
    resposta = input('Você gosta de programação?: ')
    
    if resposta.lower() == 'q' :
        active = False
    else:
        if resposta.lower() == 's':
            with open(filename,'a') as file_object:
                motivo = input('Motivo: ')
                file_object.write('Sim' + ', ' + motivo + '\n')
        else:
            with open(filename,'a') as file_object:
                file_object.write('NaNo' + '\n')