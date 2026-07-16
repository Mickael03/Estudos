resposta_enquete = {}

pergunta = 'Se pudesse visitar um lugar do mundo, para onde você iria?: '

active = True
while active:
    nome = input('Qual é o seu nome? ')
    resposta = input(pergunta)

    resposta_enquete[nome] = resposta
    repetir = input('Gostaria de deixar outra resposta? (sim/nao) ')
    if repetir == 'nao':
        active = False

print('\n--- Resultados da enquete ---')
for nome, resposta in resposta_enquete.items():
    print(nome.title() + ' gostaria de visitar: ' + resposta.title() + '.')