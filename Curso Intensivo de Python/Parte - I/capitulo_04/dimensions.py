dimensions = (200,50)

print(dimensions[0])
print(dimensions[1])

'''vai dar erro porque tuplas são imutaveis
dimensions[0] = 50
'''
for dimension in dimensions:
    print(dimension)

print('Original dimensions:')
for dimension in dimensions:
    print(dimension)

dimensions = (400,100)

print('\nModified dimensions:')
for dimension in dimensions:
    print(dimension)