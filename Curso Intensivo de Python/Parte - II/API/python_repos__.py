import requests
import json

# Caminho do arquivo a ser salvo
path = 'C:/Users/Mickael/OneDrive/Repositorios/Livros/Curso Intensivo de Python/Parte - II/API/'

# Chamando a API do GitHub
url = 'https://api.github.com/search/repositories?q=language:python&sort=stars'

r = requests.get(url) # Resposta da requisição

# Verifica o status da requisição
print(f'Status code: {r.status_code}')

# Converte a resposta em um dicionário Python, a resposta da requisição está em formato JSON
response_dict = r.json()

print(type(response_dict))

# Primeiras informações sobre os repositórios
print(f'\nTotal de repositórios encontrados: {response_dict["total_count"]}')
print(f'Repositórios retornados na primeira página: {len(response_dict["items"])}\n')

# Para informações sobre o repositorio i, usar response_dict['items'][i]
repos_dict = response_dict['items'][0] # Análise do repositorio zero

print(f'Número de chaves do primeiro repositório: {len(repos_dict.keys())}')
print('Chaves do primeiro repositório:')
for key in repos_dict.keys():
    print(f'Chave: {key}')

print('\nInformações sobre os primeiros repositórios:')
for i, repos_dict in enumerate(response_dict["items"]):
   print(f'Repositório Número: {i}')
   print(f'Id: {repos_dict["id"]}')
   print(f'Nome: {repos_dict["name"]}')
   print(f'URL: {repos_dict["html_url"]}')
   print(f'Data de criação: {repos_dict["created_at"]}')
   print(f'Data da última atualização: {repos_dict["updated_at"]}')
   print(f'Descrição: {repos_dict["description"]}\n')

# Salvando os dados em um arquivo JSON
with open(path + 'response_dict.json', 'w', encoding='utf-8') as arquivo:
    json.dump(response_dict, arquivo, indent=4)

# Informações sobre limites de uso da API
url_limite = 'https://api.github.com/rate_limit'