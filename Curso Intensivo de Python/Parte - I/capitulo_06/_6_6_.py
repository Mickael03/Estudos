pessoas = ['jen', 'sarah','biu', 'edward','phil', 'Tulio']

favorite_languages = {'jen':'python', 'sarah':'c', 'edward':'ruby','phil':'python'}
for pessoa in pessoas:
    if pessoa in favorite_languages.keys():
        print(f"{pessoa.title()}, obrigado por participar da enquete.\n")
    else:
        print(f"{pessoa.title()}, por favor, participe da enquete.\n")
