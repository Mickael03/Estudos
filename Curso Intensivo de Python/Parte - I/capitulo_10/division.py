print("Give me two numbers, and I'all divide them.")
print("Enter 'q' to quit.")


#Código não apresenta resposta para o da divisão por zero, o código a seguir trata esse caso
'''
while True:
    
    first_number = input('\nFirst number: ')
    if first_number == 'q':
        break
    
    second_number = input('Second number: ')
    if second_number == 'q':
        break
    
    print(answer)
'''

while True:
    first_number = input('\nFirst number: ')
    
    if first_number == 'q':
        break

    second_number = input('Second number: ')
    try:
        answer = int(first_number)/int(second_number)
    except ZeroDivisionError:
        print('You can not divide by 0!')
    else:
        print(answer)