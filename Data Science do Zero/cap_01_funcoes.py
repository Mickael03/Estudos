def number_of_friends(user):
    """
    Número de amigos de determinado usuário
    Paramêtros
        user (dict): Usuário no formato users[i]
    return:
        float: Número de amigos do usuário
    """
    return len(user["friends"])

def like_user(user, interests):
    """
    Interesses de determinado usuário
    Paramêtros
        user (dict): Usuário no formato users[i]
        interests (list): Lista de interesse e todos os usuários
    return
        list: Lista de interesse de determinado usuário
    """
    return [interesse
            for id, interesse in interests
            if user['id'] == id
            ]

def user_who_like (targer_interest, interests):
    """
    Lista de usuários com determinando interesse em comum
    Paramêtros
        targer_interest (str): Interesse do user
        interests (list): Lista com interesses dos usuários
    return
        list: id's dos usuários com determinado interesse
    """
    return [id for id, targer in interests
            if targer == targer_interest
            ]

def predict_paid_or_unpaid(years_experience):
    """
    Prever se determinado user e unpaid ou pain
    Paramêtro:
        years_experience (float ou int): Tempo de experiência
    return:
        unpaid (str): Não pagante
        paid (str): Pagante
    """
    if 3.0 < years_experience < 8.5:
        return "unpaid"
    else:
        return "paid"
    
# Função para encontrar amigos dos amigos
def friends_of_friend_ids(user, users):
    """
    Conjunto com IDs de amigos dos amigos
    Paramêtros
        user (dict): Usuário no formanto user[i]
        users (list): Lista de todos os usuários
    return
        set: Conjunto com todos os ids de amigos dos meus amigos
    """
    id_friend_of_friend = [id_friend_of_friend
                           for id_friend in user["friends"]                        # para cada amigo
                           for id_friend_of_friend in users[id_friend]["friends"]  # para cada amigo do amigo
                           if id_friend_of_friend != user["id"]                    # exclui o próprio usuário
                            ]

    return set(id_friend_of_friend) # Remove Id's duplicados

def mutual_friend_ids(user, users):
    """
    Conjunto com IDs de amigos em comum (Id, número de amigos em comum)
    Paramêtros:
        user (dict): Usuário no formanto user[i]
        users (list): Lista de todos os usuários
    return:
        set: Conjunto de tuplas no formanto (id, número de amigo em comum)
    """
    my_friends = user["friends"]                                            # IDs dos meus amigos
    mutual_ids = friends_of_friend_ids(user, users)                         # IDs dos amigos dos meus amigos
    
    lista = [(id, len(set(users[id]['friends']) & set(my_friends)))         # Tupla (Id do usuário, Número de amigos em comum)
             for id in mutual_ids                                           # Verifica os ID's dos amigos dos amigos
             if id not in my_friends                                        # Excluir os que já são meus amigos
            ]

    return set(lista)