requested_topping = 'mushrooms'

if requested_topping != 'anchovies':
    print('Hold the anchovies')

requested_topping = ['mushrooms', 'extra cheese']
if 'mushrooms' in requested_topping:
    print('Adding mushrooms')
if 'pepperoni' in requested_topping:
    print('Adding pepperoni')
if 'extra chesse' in requested_topping:
    print('Adding extra cheese')
print('\nFinished making your pizza!')

if 'mushrooms' in requested_topping:
    print('Adding mushrooms')
elif 'pepperoni' in requested_topping:
    print('Adding pepperoni')
elif 'extra chesse' in requested_topping:
    print('Adding extra cheese')
print('\nFinished making your pizza!')