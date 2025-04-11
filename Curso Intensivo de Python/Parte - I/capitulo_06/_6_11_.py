cities = {
    "São Paulo": {
        "country": "Brazil",
        "population": 12300000,
        "fact": "São Paulo is the largest city in Brazil."
    },
    "Tokyo": {
        "country": "Japan",
        "population": 13929286,
        "fact": "Tokyo is the most populous metropolitan area in the world."
    },
    "New York": {
        "country": "United States",
        "population": 8419600,
        "fact": "New York City is known as the 'Big Apple'."
    }
}

for Key, Value in cities.items():
    print('Cidade:' + Key)
    for Key2, Value2 in Value.items():
        print(f"\t{Key2}: {Value2}")