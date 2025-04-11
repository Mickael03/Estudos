class Restaurant():

    def __init__(self, restaurant_name, cuisine_type):
        self.restaurant_name = restaurant_name
        self.cuisine_type = cuisine_type

    def describe_restaurant(self):
        print("The restaurant name is " + self.restaurant_name.title() + ".")
        print("The cuisine type is " + self.cuisine_type + ".")

    def open_restaurant(self):
        print("The restaurant is open.")

class IceCreamStand(Restaurant):

    def __init__(self, restaurant_name, cuisine_type):
        super().__init__(restaurant_name, cuisine_type)
        self.flavors = ['chocolate', 'vanilla', 'strawberry']

    def show_flavors(self):
        print('Flavors:')
        for flavor in self.flavors:
            print('\t' + flavor)


sorveteria = IceCreamStand('Esquina', 'Sorvete')
print('--------------')
print('Atributos da sorveteria:')
print('\t' + sorveteria.restaurant_name)
print('\t' + sorveteria.cuisine_type)

print('\n--------------')
print('\nMetodos do Restaurante:\n')
sorveteria.describe_restaurant()
sorveteria.open_restaurant()

print('\n--------------')
print('\nMetodo flavors:\n')
sorveteria.show_flavors()