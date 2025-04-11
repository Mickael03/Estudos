import Admin

admin = Admin.Admin('Mickael', 'José', 1994)

print('Métodos da Classe Pai:')
admin.describe_user()
admin.greet_user()

print('\n-------------')
print('Métodos da classe filho')
admin.privileges.show_privileges()

