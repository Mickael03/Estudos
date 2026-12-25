# Identificação dos usuários
# Atenção: Users deve estar em ordem crescente de ID

import json
import funcoes as fc

# Caminho absoluto
path = "R:/Livros/Data Science do Zero/arquivos/"

# Abrir os arquivo json
users = json.load(open(path + "users.json", encoding="utf-8"))             # Users
interests = json.load(open(path + "interests.json", encoding="utf-8"))     # Interests
friendships = json.load(open(path + "friendships.json", encoding="utf-8")) # Friendships

# Print das informações dos usuários
print('User information:')
for user in users:
    print(f"ID: {user['id']}, Name: {user['name']}")
print()

# Adiciona uma lista vazia de amigos para cada usuário
for user in users:
    user["friends"] = []

# Preenche a lista de amigos para cada usuário com base nas amizades
for i, j in friendships:
    users[i]["friends"].append(users[j]['id'])  # Adiciona j como amigo de i
    users[j]["friends"].append(users[i]['id'])  # Adiciona i como amigo de j

# Calcula o total de conexões na rede
total_connections = sum(fc.number_of_friends(user) for user in users)
print(f'Total connections: {total_connections}')

# Calcula o número médio de conexões por usuário
num_users = len(users)  # número total de usuários
avg_connections = total_connections / num_users # média de conexões por usuário
print(f'Average connections: {avg_connections}')

# Cria uma lista (user_id, number_of_friends)
num_friends_by_id = [(user["id"], fc.number_of_friends(user)) for user in users]
num_friends_by_id.sort(key=lambda num_friends_by_id: num_friends_by_id[1], reverse=True) # Ordena a lista em ordem decrescente
print(f'Number of friends by ID (user_id, number_of_friends):\n {num_friends_by_id}\n\n')

# Cria um dicionário {'Interesse':[Id's dos usuarios com esse interesse]}
dicionario_interests = {}
for id, interesse in interests:
    if interesse not in dicionario_interests.keys():
        dicionario_interests[interesse] = [id]
    else:
        dicionario_interests[interesse].append(id)

# Inserir o interesse da cada usuário
for user in users:
    user['interesses'] = fc.like_user(user, interests)

# Lista de salário e experiência
salaries_and_tenures = [(83000, 8.7), (88000, 8.1), (48000, 0.7), (76000, 6), (69000, 6.5),
                        (76000, 7.5), (60000, 2.5), (83000, 10), (48000, 1.9), (63000, 4.2)
                        ]

# Gráfico dos salários de acordo com tempo de experiência
from matplotlib.pyplot import scatter, title, ylabel, xlabel, savefig

salarios, tenures = [], []
for salario, tenure in salaries_and_tenures:
    salarios.append(salario)
    tenures.append(tenure)

scatter(tenures, salarios)
title('Experiência Vs Salário')
ylabel('Salários')
xlabel('Experiência')
savefig(path + '/graficos/' + 'Cap_01_Tenures_vs_Salarios.png')

# Salários de acordo com os anos de experiência
dicionario_salarios = {}
for salario, tenure in salaries_and_tenures:
    if str(tenure) not in dicionario_salarios.keys():
        dicionario_salarios[str(tenure)] = [salario]
    else:
        dicionario_salarios[str(tenure)].append(salario)

# Agrupamento dos salários
salarios_agrupados = {"less than two":[],
                      "between two and five":[],
                      "more than five":[]
                      }
for salario, tenure in salaries_and_tenures:
    if tenure < 2:
        salarios_agrupados["less than two"].append(salario)
    elif tenure < 5:
        salarios_agrupados["between two and five"].append(salario)
    else:
        salarios_agrupados["more than five"].append(salario)

# Média dos salários por agrupamento
media_salarios_agrupamento = {chave: sum(valor)/len(valor) for chave, valor in salarios_agrupados.items()}
print("Média salária por Grupo")
for chave, valor in media_salarios_agrupamento.items():
    print(f'\t{chave}: {valor}')

# Lista de interesses
print('\nNúmero de users interessados:')
for interesse, ids in dicionario_interests.items():
    print(f'{interesse}: {len(ids)}')

# Print das informações dos usuários
print('User information:')
for user in users:
    print(f"\tID: {user['id']}, Name: {user['name']}, Friends: {user['friends']}, Interests: {user['interesses']}")
print()

# Salva em arquivo json
with open(path + "users_atual.json", "w", encoding="utf-8") as arquivo:
    json.dump(users, arquivo, ensure_ascii=False, indent=4)
