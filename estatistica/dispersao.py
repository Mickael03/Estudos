def amplitude(dados:list[int|float])->float:
    """
    Determina a amplitude de uma série de dados númericos
    Parâmetros:
        dados (list): Lista de dados númericos
    
    Return:
        flot: Amplitude da série de dados
        
    """
    if not dados:
        raise ValueError("A lista não pode estar vazia.")

    dados.sort() # Ordenar a serie de dados
    return max(dados) - min(dados)

def variancia_populacional(dados:list[int|float], metodo=2)->float:
    """
    Calcula a variância populacional
    Parâmetros:
        x (list): Lista de dados numéricos
        metodo (int): Definir o tipo de algoritmo utilizando para calcula
            0 -> Definição direta
            1 -> Definição alternativa
            2 -> Algoritmo de Weford
    Retorn:
        float: Variância populacional
    """

    if not dados:
        raise ValueError("A lista não pode estar vazia.")

    if metodo not in (0, 1, 2):
        raise ValueError("Método inválido.")


    # Definição direta
    # Computacionalmente custoso
    # Excelente estabilidade numérica
    if metodo == 0: 
        media_x = media(dados)
        soma = sum((i - media_x)**2 for i in dados)
        return soma/len(dados)

    # Definição alternativa.
    # Computacionalmente eficiente
    # Instável numericamente para valores de grande magnitude.
    elif metodo == 1:
        media_x = media(dados)
        soma = sum(i**2 for i in dados)
        return soma/len(dados) - media_x**2

    # Algoritmo de Welford
    # Computacionalmente eficiente
    # Estável numericamente
    elif metodo == 2 : 
        n, media, m2 = 0, 0, 0 
        for valor in dados:
            n += 1
            delta = valor - media
            media += delta/n
            delta2 = valor - media

            m2 += delta*delta2

        return m2/n