def describe_pet(animal_type, pet_name):
    """Exibe informações sobre um animal de estimação."""
    print('\nI have a ' + animal_type + '.')
    print('My ' + animal_type + "'s name is " + pet_name.title() + '.')

describe_pet('hamster', 'harry')
describe_pet('dog', 'willie')
describe_pet('cat', 'felix')
describe_pet('harry', 'hamster')
describe_pet(pet_name='harry', animal_type='hamster')

def describe_pet(pet_name, animal_type='dog'):
    """Exibe informações sobre um animal de estimação."""
    print('\nI have a ' + animal_type + '.')
    print('My ' + animal_type + "'s name is " + pet_name.title() + '.')

describe_pet(pet_name='willie')
describe_pet('willie')

def describe_pet(pet_name, animal_type='dog'):
    """Exibe informações sobre um animal de estimação."""
    print('\nI have a ' + animal_type + '.')
    print('My ' + animal_type + "'s name is " + pet_name.title() + '.')

describe_pet(pet_name='harry', animal_type='hamster')
describe_pet('harry', 'hamster')
describe_pet('willie')
describe_pet(pet_name='willie')
