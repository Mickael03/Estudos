import json

def get_stored_username():
    filename = 'username.json'
    try:
        try:
            with open(filename) as f_obj:
                username = json.load(f_obj)
        except json.JSONDecodeError:
            username = []
            with open(filename,'w') as f_obj:
                username = json.dump(username,f_obj)
    except FileNotFoundError:
        print('Arquivo com dados não encontrados.')
        print('Criando um arquivo vazio.')
        username = []
        with open(filename,'w') as f_obj:
            username = json.dump(username,f_obj)
    else:
        return username

def get_new_username():
    filename = 'username.json'
    try:
        with open(filename) as f_obj:
                username = json.load(f_obj)
        new_name = input('Usuário não encontrando, criado novo usuário\n\t Nome?: ')
        username.append(new_name)
        with open(filename, 'w') as f_obj:
            json.dump(username,f_obj)
        return username
    except FileNotFoundError:
        print('Arquivo para registro de usuários não encontrado')

def greet_user():
    username = get_stored_username()
    nome = input('Qual é seu nome?: ')
    if nome in username:
        print('Bem vindo de voltar ' + nome)
    else:
        username = get_new_username()
        print('Usuário registrado: ' + username[-1] + '.')