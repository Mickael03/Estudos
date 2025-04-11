class Restaurant():

    def __init__(self, restaurant_name, cuisine_type):
        self.restaurant_name = restaurant_name
        self.cuisine_type = cuisine_type

    def describe_restaurant(self):
        print("The restaurant name is " + self.restaurant_name.title() + ".")
        print("The cuisine type is " + self.cuisine_type + ".")

    def open_restaurant(self):
        print("The restaurant is open.")

restaurant = Restaurant('the mean queen', 'pizza')
print('--------------')
print('Atributos do Restaurante:')
print('\t' + restaurant.restaurant_name)
print('\t' + restaurant.cuisine_type)

print('\n--------------')
print('\nMetodos do Restaurante:\n')
restaurant.describe_restaurant()
restaurant.open_restaurant()