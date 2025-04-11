admin = ['Carlos', 'Eduarda', 'Mickael', 'Rai', 'Gu', 'Admin']

if admin:
    for usar in admin:
        if usar == 'admin':
            print('Olá ' + usar + ', gostaria de ver um relatório de status')
        else:
            print('Olá ' + usar)
else:
    print('Precisamos encontrar alguns usuários')