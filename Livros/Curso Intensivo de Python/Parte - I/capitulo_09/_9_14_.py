from random import randint

class Die():
    
    def __init__(self,sides=6):
        self.sides=sides

    def roll_die(self,x):
        return randint(1,x)

dado = Die(6)

def contagem(lista):
    frequencia = {}
    for numero in lista:
        if str(numero) in  frequencia.keys():
            frequencia[str(numero)] = frequencia[str(numero)] + 1
        else:
            frequencia[str(numero)] = 1

    return frequencia

print('Dado de 6 lados lançados 10 vezes')
print(contagem([dado.roll_die(6) for i in range(10)]))

print('Dado de 10 lados lançados 10 vezes')
print(contagem([dado.roll_die(10) for i in range(10)]))

print('Dado de 20 lados lançados 10 vezes')
print(contagem([dado.roll_die(10) for i in range(10)]))