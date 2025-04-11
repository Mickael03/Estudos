class Dog():
    """A simple attempt to model a dog."""

    def __init__(self, name, age):
        """Initialize name and age attributes."""
        self.name = name
        self.age = age

    def sit(self):
        """Simulate a dog sitting in response to a command."""
        print(f"{self.name} is now sitting.")

    def roll_over(self):
        """Simulate rolling over in response to a command."""
        print(f"{self.name} rolled over!")

my_dog=Dog('Willie',6)

print('My dog is ' + my_dog.name.title() + '.')
print('My dog is ' + str(my_dog.age) + ' years old.')

my_dog.sit()
my_dog.roll_over()

print('------------')
my_dog=Dog('Willie',6)
your_dog=Dog('Lucy',3)

print('\nYour dog is ' + my_dog.name.title() + '.')
print('My dog is ' + str(my_dog.age) + ' years old.')
my_dog.sit()

print('\nYour dog is ' + your_dog.name.title() + '.')
print('My dog is ' + str(your_dog.age) + ' years old.')
your_dog.sit()