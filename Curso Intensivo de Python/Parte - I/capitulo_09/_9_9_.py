class Car():
    def __init__(self,make,model,year):
        self.make = make
        self.model = model
        self.year = year
        self.odometer_reading = 0

    def get_descriptive_name(self):
        long_name = str(self.year) + ' ' + self.make + ' ' + self.model
        return long_name.title()
    
    def read_odometer(self):
        print("This car has " + str(self.odometer_reading) + " miles on it.")

    def update_odometer(self,mileage):
        if mileage >= self.odometer_reading:
            self.odometer_reading = mileage
        else:
            print("You can't roll back an odometer!")
    
    def increment_odometer(self,miles):
        if miles >= 0:
            self.odometer_reading += miles
        else:
            print("You can't roll back an odometer!")

class EletricCar(Car):

    def __init__(self, make, model, year):
        super().__init__(make, model, year)
        self.battery = Battery()

    def fill_gas_tank(self):
        print('This car does not need a gas tank!')

class Battery():

    def __init__(self, battery_size=70):
        self.battery_size = battery_size
    
    def describe_battery(self):
        return 'this car has a ' + str(self.battery_size) + '-kwh battery.'

    def get_range(self):
        if self.battery_size == 70:
            range = 240
        elif self.battery_size == 85:
            range = 270
        
        messagen = 'This car can go approximately ' + str(range)
        messagen += ' miles on a full charge'
        return messagen

    def upgrade_battery(self):
        if self.battery_size != 85:
            self.battery_size = 85
            return 'Battery to 85-kwh.'
        else:
            return 'Bateria padrão.'
    
my_tesla = EletricCar('tesla', 'Model S', 2016)
print('Modelo do carro:')
print('\t' + my_tesla.get_descriptive_name())
print('\tBateria do carro: ' + my_tesla.battery.describe_battery())

print('\nInformações sobre bateria')
print('\t' + my_tesla.battery.describe_battery())
print('\t' + my_tesla.battery.get_range())

print('\nAtualizando bateria:')
print('\t' + my_tesla.battery.upgrade_battery())
print('\t' + my_tesla.battery.describe_battery())
print('\t' + my_tesla.battery.get_range())