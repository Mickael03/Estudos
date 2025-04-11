requested_toppings = ['mushrooms','green peppers','extra cheese']

for requested_topping in requested_toppings:
    if requested_topping == 'green peppers':
        print('Sorry, we are out of gren peppers right now')
    print('Adding ' + requested_topping + '.')
print('\nFinished making you Pizza!.')

requested_toppings = []
if requested_topping:
    for requested_topping in requested_toppings:
        print('Adding ' + requested_topping + '.')

requested_toppings = ['mushrooms', 'french fries', 'extra cheese']
available_toppings = ['mushrooms', 'green peppers', 'pepperoni', 'pineaple', 'extra cheese']
for requested_topping in requested_toppings:
    if requested_topping in available_toppings:
        print('Adding' + requested_topping + '.')
    else:
        print('Sorry, we do not have ' + requested_topping + '.')
print('\nFinished making your pizza')