import tendencia_central

def amplitude(dados:list[int|float])->int|float:
    """
    Amplitude de uma série de dados
    
    Parâmetros:
        Dados (list) : Lista de valores numéricos.
        
    Return:
        int|float : Amplitude da série da dados
    """
    maximo = tendencia_central.maximo(dados)
    minino = tendencia_central.minimo(dados)

    return maximo - minino

def desvio_medio(dados:list[int|float])->int|float:
    """
    Cálcula o desvio médio da séria de dados númericos

    Parêmetros:
        dados (list): Lista de valores númericos

    Return:
        float : Desvio médio
    """
    media = tendencia_central.media(dados)
    soma = sum( abs(i - media) for i in dados )

    return soma/len(dados)