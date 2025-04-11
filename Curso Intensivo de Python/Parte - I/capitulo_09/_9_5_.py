class User():

    def __init__(self, first_name, last_name, age, login_attempts=0):
        self.first_name = first_name
        self.last_name = last_name
        self.age = age
        self.login_attempts = login_attempts

    def describe_user(self):
        print("First name: " + self.first_name.title())
        print("Last name: " + self.last_name.title())
        print("Age: " + str(self.age))

    def greet_user(self):
        print("Hello, " + self.first_name.title() + " " + self.last_name.title() + "!")

    def increment_login_attempts(self, increment):
        if increment >= 0:
            self.login_attempts += increment
        else:
            print('valor de incremento invalido!')

    def reset_login_attempts(self):
        self.login_attempts = 0


user = User('john', 'doe', 30)
print(user.login_attempts)
print('\n--------------\n')
user.describe_user()
print(user.login_attempts)
user.increment_login_attempts(1)
print(user.login_attempts)
user.increment_login_attempts(1)
print(user.login_attempts)
user.increment_login_attempts(1)
print(user.login_attempts)
user.increment_login_attempts(1)
print(user.login_attempts)
print('\n---------\n')
print('Aplicando o reset de logins')
print(user.login_attempts)
user.reset_login_attempts()
print(user.login_attempts)