magicians = ['alice', 'david', 'carolina']

for magician in magicians:
    print(magician)

for magician in magicians:
    print(magician.title() + ', that was a great trick!')
    print("I can't wait to see your next trick, " + magician.title() + '\n.')

print('Thank you, everyone. That was a greet magic show')

#Erro de indentação
'''
for magician in magicians:
print(magician)
'''

for magician in magicians:
    print(magician.title() + ', that was a great trick!')
print("I can't wait to see your next trick, " + magician.title() + '\n.')

#Erro de indentação
'''
message = 'Hello Python World'

    print(message)
'''

for magician in magicians:
    print(magician.title() + ', that was a great trick!')
    print("I can't wait to see your next trick, " + magician.title() + '\n.')
    print('Thank you, everyone. That was a greet magic show')

#Esquecendo os dois pontos do for
'''
for magician in magicians
    print(magician.title() + ', that was a great trick!')
    print("I can't wait to see your next trick, " + magician.title() + '\n.')
'''