class Employee():

    def __init__(self,nome,sobrenome,salario):
        self.nome = nome
        self.sobrenome = sobrenome
        self.salario = salario

    def give_raise(self,incremento=5000,exibir=False):
        if exibir:
            self.salario += incremento
            print('Você tever um aumento de ' + str(incremento))
        else:
            self.salario += incremento

eu = Employee('Guto', 'Luto',12000)

'''
print('Meu nome: ' + eu.nome)
print('Meu sobrenome: ' + eu.sobrenome)
print('Recebo anualmente: ' + str(eu.salario))
eu.give_raise(exibir=True)
print('Salário Atual: ' + str(eu.salario))
eu.give_raise(1,exibir=True)
print('Salário Atual: ' + str(eu.salario))
'''