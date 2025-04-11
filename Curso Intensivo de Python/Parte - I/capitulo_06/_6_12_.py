alien_0 = {'color':'green','point':5}
alien_1 = {'color':'yellow','point':10}
alien_2 = {'color':'red','point':15}

aliens = []

for alien_number in range(10):
    aliens.append(alien_0)
    aliens.append(alien_1)
    aliens.append(alien_2)

for numero in range(len(aliens)):
    print('Alien: ' + str(numero))
    for key, value in aliens[numero].items():
        print("\t" + key + ": " + str(value))