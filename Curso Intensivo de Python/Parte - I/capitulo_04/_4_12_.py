my_foods = ['pizza', 'falafel', 'carrot cake']
friend_foods = my_foods[:]

pizzas = [my_foods,friend_foods]
messagens = ['My favorite foods are:', "My friend's favorite foods are: "]
for item in range(2):
    print(messagens[item])
    print(pizzas[item])

my_foods.append('cannoli')
friend_foods.append('ice cream')
for item in range(2):
    print(messagens[item])
    print(pizzas[item])

friend_foods = my_foods
my_foods.append('cannoli')
friend_foods.append('ice cream')
for item in range(2):
    print(messagens[item])
    print(pizzas[item])