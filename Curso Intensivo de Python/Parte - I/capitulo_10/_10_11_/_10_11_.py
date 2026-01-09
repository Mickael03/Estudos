import json
import writer
import read

active = True

while active:
    numero = input('Para sair aperter (q): ')
    
    if numero.lower() == 'q':
        active = False
    else:
        writer.writer()

print('Seu número favorito é : ' + read.read())