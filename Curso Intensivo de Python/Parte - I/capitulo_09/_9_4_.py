class Restaurant():

    def __init__(self, restaurant_name, cuisine_type, number_served=0):
        self.restaurant_name = restaurant_name
        self.cuisine_type = cuisine_type
        self.number_served = 0

    def describe_restaurant(self):
        print("The restaurant name is " + self.restaurant_name.title() + ".")
        print("The cuisine type is " + self.cuisine_type + ".")

    def open_restaurant(self):
        print("The restaurant is open.")

    def restaurant(self):
        print("The restaurant has served " + str(self.number_served) + " people.")
    
    def set_number_served(self, number_served):
        self.number_served = number_served
    
    def increment_number_served(self, increment):
        if increment >= 0:
            self.number_served += increment
        else:
            print("You can't decrement the number of served people.")

restaurant = Restaurant('the mean queen', 'pizza')
print('\n--------------\n')
print(restaurant.number_served)
restaurant.number_served = 10
print(restaurant.number_served)

print('\n--------------\n')
restaurant.restaurant()
restaurant.increment_number_served(1)
restaurant.restaurant()
restaurant.increment_number_served(10)
restaurant.restaurant()
restaurant.increment_number_served(1)
restaurant.restaurant()