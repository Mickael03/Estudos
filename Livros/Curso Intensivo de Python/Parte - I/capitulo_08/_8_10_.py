magicos = ['Higo','justo','Miguel','Luis','Jorge','Ricardo','Javier','Hugo','Jorge','Ricardo']

def show_magicians(magicos):
    for magico in magicos:
        print(magico)

def make_great(magicos):
    return ['El Gran ' + magico for magico in magicos]


show_magicians(make_great(magicos[:]))
