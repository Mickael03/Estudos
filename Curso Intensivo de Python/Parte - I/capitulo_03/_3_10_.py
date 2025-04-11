local_1 = "Machu Picchu"
local_2 = "Muralha da China"
local_3 = "Taj Mahal"
local_4 = "Torre Eiffel"
local_5 = "Parque Nacional de Yellowstone"

locais = [local_5,local_4,local_3]
print(locais)

print(locais[0])
print(locais[1].title())
print(locais[-1])

locais[2] = local_2
locais.append(local_1)
print(locais)

locais.insert(0,local_2)
print(locais)

del locais[3]
print(locais)

locais.pop()
print(locais)

locais.pop(2)
print(locais)

locais.remove(local_2)
print(locais)

locais.append(local_1)
locais.append(local_2)
locais.append(local_3)
locais.append(local_4)

print(sorted(locais))
print(locais)

locais.sort()
print(locais)

locais.reverse()
print(locais)

print('Tamanho da lista: ' + str(len(locais)))