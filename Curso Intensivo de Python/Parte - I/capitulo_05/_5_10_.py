current_users  = ['Carlos', 'Eduarda', 'Mickael', 'Rai', 'Gu']
new_users = ['Terra', 'Rai', 'Mar', 'Pedro', 'Gu']

for new_user in new_users:
    if new_user.lower() in current_users:
        print('Forneçar outro nome. Nome atual em Jízo')
    else:
        print('Nome disponível para uso')