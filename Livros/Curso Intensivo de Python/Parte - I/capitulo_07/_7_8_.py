sandwich_orders = ['tuna', 'pastrami', 'chicken', 'pastrami', 'beef', 'pastrami']
finished_sandwiches = []

while sandwich_orders:
    
    print('Preparei seu sanduíche de ' + sandwich_orders[0] + '.')
    finished_sandwiches.append(sandwich_orders.pop(0))
    
    if len(sandwich_orders) == 0:
        break

print("\nThese sandwiches are ready:")
print(finished_sandwiches)