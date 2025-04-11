from car import EletricCar

my_tesla = EletricCar('tesla', 'Model S', 2016)
print(my_tesla.get_descriptive_name())
my_tesla.battery.describe_battery()