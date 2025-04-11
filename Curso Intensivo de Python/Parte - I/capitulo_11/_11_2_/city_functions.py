def city_country(cidade,pais,populacao=None):
    if populacao:
        localizacao = cidade + ', ' + pais + ' - ' + str(populacao)
    else:
        localizacao = cidade + ', ' + pais

    return localizacao.title()