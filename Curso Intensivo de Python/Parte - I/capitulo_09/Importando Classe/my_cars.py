'''#Importando várias classes de um módulo

from car import Car, EletricCar

my_beetle = Car('volkswagen', 'beetle', 2016)
print(my_beetle.get_descriptive_name())

my_tesla = EletricCar('Tesla','roadster',2016)
print(my_tesla.get_descriptive_name())
'''


'''#Importando um módulo completo

import car

my_beetle = car.Car('volkswagen','beetle',2016)
print(my_beetle.get_descriptive_name())

my_tesla = car.EletricCar('Tesla','roadster',2016)
print(my_tesla.get_descriptive_name())
'''


'''#Importando todas as classes de um módulo

from car import *
'''


#Importando um módulo em um módulo
from car import Car
from electric_car import EletricCar

my_beetle = Car('volkswagen', 'beetle', 2016)
print(my_beetle.get_descriptive_name())

my_tesla = EletricCar('Tesla','roadster',2016)
print(my_tesla.get_descriptive_name())

