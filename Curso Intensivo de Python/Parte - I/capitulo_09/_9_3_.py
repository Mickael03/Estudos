class User():

    def __init__(self, first_name, last_name, age):
        self.first_name = first_name
        self.last_name = last_name
        self.age = age

    def describe_user(self):
        print("First name: " + self.first_name.title())
        print("Last name: " + self.last_name.title())
        print("Age: " + str(self.age))

    def greet_user(self):
        print("Hello, " + self.first_name.title() + " " + self.last_name.title() + "!")

user_01 = User('john', 'doe', 30)
user_02 = User('jane', 'doe', 25)
user_03 = User('alice', 'doe', 20)

print('Atributos do Usuario:')
user_01.describe_user()
user_01.greet_user()

print('\n--------------\n')
print('Atributos do Usuario:')
user_02.describe_user()
user_02.greet_user()

print('\n--------------\n')
print('Atributos do Usuario:')
user_03.describe_user()
user_03.greet_user()