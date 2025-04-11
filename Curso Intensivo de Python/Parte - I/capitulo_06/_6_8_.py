animal_0 = {'tipo':'gato','nome':'guto'}
animal_1 = {'tipo':'cachorro','nome':'rex'}
animal_3 = {'tipo':'elefante','nome':'dumbo'}

pets = [animal_0,animal_1,animal_3]
for pet in pets:
    for key, value in pet.items():
        print(key + ': ' + value)
    print('\n')