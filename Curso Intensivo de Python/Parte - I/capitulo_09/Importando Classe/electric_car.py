from car import Car

class EletricCar(Car):

    def __init__(self, make, model, year):
        super().__init__(make, model, year)
        self.battery = Battery()

    def describe_battery(self):
        print('this car has a ' + str(self.battery) + '-kwh battery.')

    def fill_gas_tank(self):
        print('This car does not need a gas tank!')

class Battery():

    def __init__(self, battery_size=70):
        self.battery_size = battery_size
    
    def describe_battery(self):
        print('this car has a ' + str(self.battery_size) + '-kwh battery.')

    def get_range(self):
        if self.battery_size == 70:
            range = 240
        elif self.battery_size == 85:
            range = 270
        
        messagen = 'This car can go approximately ' + str(range)
        messagen += ' miles on a full charge'
        print(messagen)