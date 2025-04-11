from User import User

from Admin import Admin

user = User('Mickael','Guto',1994)

print('Método da classe pai')
user.describe_user()
user.greet_user()


admin = Admin('Caros','Sim',8951)
print('\nMétodo da classe Admin')
admin.privileges.show_privileges()