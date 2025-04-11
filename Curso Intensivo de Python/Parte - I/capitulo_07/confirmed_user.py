unconfirmed_user = ['alice', 'brian', 'candace']
confirmed_users = []

while unconfirmed_user:
    current_user = unconfirmed_user.pop()
    print('Verifying user: ' + current_user.title())
    confirmed_users.append(current_user)

print('\nThe following users have been confirmed:')

for confirmed_user in confirmed_users:
    print(confirmed_user.title())
    