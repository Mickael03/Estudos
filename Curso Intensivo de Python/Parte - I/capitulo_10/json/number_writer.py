import json

numbers = [2,3,5,7,11,13,17,18]

with open('number.json', 'w') as f_obj:
    json.dump(numbers,f_obj)
