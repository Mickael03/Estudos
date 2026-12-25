def moda(dados:list[int | float]) -> list[int | float]:
    """
    Determina a moda de uma série de dados
    
    Parâmetros:
        dados (list): Lista de valores numéricos
    
    Return:
        list: Moda da série de dados
    """
    # Erro caso a lista seja inserida vazia
    if not dados:
        raise ValueError("A lista não pode estar vazia.")

    # Frequencia do primeiro elemento da lista
    frequencia = dados.count(dados[0])

    # Lista com o valor da moda, pela possibilidade de assumir mais de um valor numérico
    moda = [dados[0]]

    # Analisa a lista apartir do segundo elemento
    for elemento in range(1, len(dados)):
        frequencia_atual = dados.count(dados[elemento])
        if frequencia_atual > frequencia:
            moda = [dados[elemento]]
            frequencia = frequencia_atual

        if ( frequencia_atual == frequencia ) and ( dados[elemento] not in moda ):
            moda.append(dados[elemento])

    return moda

def mediana(dados:list[int | float]) -> float:
    """
    Determina a mediana de uma série de dados
    
    Parâmetros:
        dados (list) : Lista de dados numéricos
    
    Return
        int|float : Mediana da série de dados
    """

    n = len(dados)
    dados = dados.sort
    
    if n %2 == 0:
        return (dados[(n//2) - 1] + dados[(n//2)])/2
    else:
        return dados[n//2]

def media(dados:list[int|float])->float:
    """
    Calcula a média de uma lista de valores.

    Parametros:
        dados (list): Lista de valores numéricos

    Return
        float: Média dos valores
    """
    if not dados:
        raise ValueError("A lista não pode estar vazia.")

    return sum(dados)/len(dados)

def media_aparada(dados: list[int|float], percentual=0.1)->float:
    """
    Calcula a média aparada de um série de dados numéricos
    
    Parâmetros:
        Dados (list): Lista de valores numéricos.
        percentual (float): 0<=percentual<=0.5, percentual de dados que serão excluidos.
    
    Return:
        float: Média aparada da série de dados
    """
    if not 0 <= percentual < 0.5:
        raise ValueError("O percentual deve estar entre 0 e 0.5")

    dados.sort()
    exclusao = int(percentual*len(dados))
    dados = dados[exclusao:len(dados)-exclusao]

    return media(dados)


def minimo(dados:list[int|float])->float:
    """
    Determina o menor valor de uma série de dados numéricos.
    
    Parâmetros:
        dados(list): Lista de valores numéricos
    Retun:
        int|float: Menor valor das série de dados
        
    """
    if not dados:
        raise ValueError("A lista não pode estar vazia.")

    return min(dados)

def maximo(dados:list[int|float])->float:
    """
    Determina o maior valor de uma série de dados numéricos.
    
    Parâmetros:
        dados (list) : Lista de valores numéricos
    Retun:
        int|float : Maior valor das série de dados
        
    """
    if not dados:
        raise ValueError("A lista não pode estar vazia.")
    
    return max(dados)

def frequencia(dados:list[int | float]) -> dict[int]:
    """
    Frequência dos valores em série de dados
    
    Parâmetros:
        dados (list) : Lista de dados numéricos
    
     Return:
      dict[str, int] : Diciónario Valor numérico (keys) : Frequência do valor numérico (valor) 
    """

    frequencia = {}

    for i in dados:
        if not str(i) in frequencia.keys():
            frequencia[str(i)] = dados.count(i)

    return frequencia

if __name__ == "__main__":

    dados = [1,2,3,4,5,6,8,8,9,0]

    print(mediana(dados))