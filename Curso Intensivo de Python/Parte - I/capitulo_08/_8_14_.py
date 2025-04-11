def car_info(manufacturer, model, **car_info):
    car_info['manufacturer'] = manufacturer
    car_info['model'] = model
    for key, value in car_info.items():
        car_info[key] = value
    return car_info

car = car_info('subaru', 'outback', color='blue', tow_package=True)
print(car)
car = car_info('toyota', 'camry', color='red', tow_package=False)
print(car)
car = car_info('honda', 'accord', color='black', tow_package=True)
print(car)