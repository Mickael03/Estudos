from collections import OrderedDict

favorite_languages = OrderedDict()

favorite_languages['jen'] = 'python'
favorite_languages['sarah'] = 'c'
favorite_languages['edward'] = 'ruby'
favorite_languages['phil'] = 'python'

for name, language in favorite_languages.items():
    print(name.title() + "'s favoritte language is " + language.title() + '.')

print('\n')
comparacao = {}
comparacao['jen'] = 'python'
comparacao['sarah'] = 'c'
comparacao['edward'] = 'ruby'
comparacao['phil'] = 'python'
print(comparacao)
