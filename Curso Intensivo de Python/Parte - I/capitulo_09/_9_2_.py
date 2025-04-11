class Restaurant():

    def __init__(self, restaurant_name, cuisine_type):
        self.restaurant_name = restaurant_name
        self.cuisine_type = cuisine_type

    def describe_restaurant(self):
        print("The restaurant name is " + self.restaurant_name.title() + ".")
        print("The cuisine type is " + self.cuisine_type + ".")

    def open_restaurant(self):
        print("The restaurant is open.")

restaurant_01 = Restaurant('the mean queen', 'pizza')
restaurant_02 = Restaurant('Casa', 'Comida Caseira')
restaurant_03 = Restaurant('Japones', 'Sushi')
print('--------------')
print('Atributos do Restaurante:')
print('\t' + restaurant_01.restaurant_name)
print('\t' + restaurant_01.cuisine_type)
print('\t' + restaurant_02.restaurant_name)
print('\t' + restaurant_02.cuisine_type)
print('\t' + restaurant_03.restaurant_name)
print('\t' + restaurant_03.cuisine_type)

print('\n--------------')
print('\nMetodos do Restaurante:\n')
restaurant_01.describe_restaurant()
restaurant_01.open_restaurant()
restaurant_02.describe_restaurant()
restaurant_02.open_restaurant()
restaurant_03.describe_restaurant()
restaurant_03.open_restaurant()