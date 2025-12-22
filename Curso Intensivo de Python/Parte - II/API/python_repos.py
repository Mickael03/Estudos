import json
import pygal
import requests
from pygal.style import LightColorizedStyle as LCS, LightenStyle as LS

# Caminho do arquivo a ser salvo
path = 'C:/Users/Mickael/OneDrive/Repositorios/Livros/Curso Intensivo de Python/Parte - II/API/'

# Chamando a API do GitHub
url = 'https://api.github.com/search/repositories?q=language:python&sort=stars'

r = requests.get(url) # Resposta da requisição

# Verifica o status da requisição
print(f'Status code: {r.status_code}')

# Converte a resposta em um dicionário Python, a resposta da requisição está em formato JSON
response_dict = r.json()

# Para informações sobre o repositório i, usar response_dict['items'][i]
repos_dicts = response_dict['items']

# Extração de informações sobre os repositórios
name, plot_dicts = [], []
for repos_dict in repos_dicts:
   name.append(repos_dict["name"])
   plot_dict = {'value': repos_dict["stargazers_count"],
                'label': repos_dict["description"], 
                'xlink': repos_dict["html_url"]}
   plot_dicts.append(plot_dict)

# Criação do gráfico
my_style = LS('#333366', base_style=LCS)
chart = pygal.Bar(style=my_style, x_label_rotation=45, show_legend=False)

my_config = pygal.Config()
my_config.x_label_rotation = 45
my_config.show_legend = False
my_config.title_font_size = 24
my_config.label_font_size = 14
my_config.major_label_font_size = 18
my_config.truncate_label = 15
my_config.show_y_guides = False
my_config.width = 1000

chart = pygal.Bar(my_config, style=my_style)
chart.title = 'Repositórios Python mais populares no GitHub'
chart.x_labels = name
chart.add('', plot_dicts)
chart.render_to_file(path + 'plot_dicts.svg')