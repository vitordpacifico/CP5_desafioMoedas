def qtddeMoedas(M, moedas):
    """

    irá determinar a quantidade mínima de moedas necessárias para formar o montante M,
    utilizando uma estratégia "gulosa" (iterativa).

    parâmetros:
        M (int): valor total a ser alcançado.
        moedas (list[int]): lista dos valores disponíveis de moedas.

    retorno:
        int: quantidade mínima de moedas utilizadas para formar o montante M.
             Caso não seja possível formar o montante exato, retorna -1.

    observações:
        a estratégia gulosa seleciona sempre a maior moeda possível que não ultrapasse
        o valor restante. essa abordagem é eficiente apenas quando o sistema de moedas
        é canônico (ex.: moedas de 1, 5, 10, 25).

    complexidade de tempo: O(n log n), onde n é o número de moedas, dominado pela ordenação.
    complexidade de espaço: O(n), para armazenar a lista 'moedas_ordenadas'.
    """

    moedas_ordenadas = sorted(moedas, reverse=True)
    
    qtd = 0
    for m in moedas_ordenadas:
        if M >= m:
            qtd += M // m
            M = M % m
    return qtd if M == 0 else -1

def qtddeMoedasRec(M, moedas):

    """
    calcula o número mínimo de moedas necessárias para formar o montante M,
    utilizando recursão pura, sem otimizações ou armazenamento de resultados.

    parâmetros:
        M (int): montante alvo.
        moedas (list[int]): lista de valores de moedas disponíveis.

    retorno:
        int: quantidade mínima de moedas necessárias para alcançar o montante M.
             retorna float('inf') se não for possível.

    complexidade de Tempo: O(2^M), devido à recomputação de subproblemas.
    complexidade de espaço: O(M), devido à profundidade máxima da pilha de recursão.
    """
    
    if M == 0:
        return 0
    if M < 0:
        return float('inf')
    
    menor = float('inf')
    for m in moedas:
        resultado = qtddeMoedasRec(M - m, moedas)
        if resultado != float('inf'):
            menor = min(menor, 1 + resultado)
    
    return menor

def qtddeMoedasRecMemo(M, moedas, memo=None):
    
    """
    calcula o número mínimo de moedas necessárias para formar o montante M,
    utilizando recursão com memoização (técnica Top Down).

    parâmetros:
        M (int): montante alvo.
        moedas (list[int]): lista de valores de moedas disponíveis.
        memo (dict): estrutura auxiliar para armazenar resultados já calculados.

    retorno:
        int: quantidade mínima de moedas necessárias para formar o montante M.
             retorna float('inf') se não for possível.

    complexidade de tempo: O(M * n), onde n é o número de moedas, pois cada subproblema é resolvido apenas uma vez.
    complexidade de espaço: O(M), para armazenar o dicionário 'memo' e pela pilha de recursão.
    """

    if memo is None:
        memo = {}
    if M in memo:
        return memo[M]
    if M == 0:
        return 0
    if M < 0:
        return float('inf')

    menor = float('inf')
    for m in moedas:
        resultado = qtddeMoedasRecMemo(M - m, moedas, memo)
        if resultado != float('inf'):
            menor = min(menor, 1 + resultado)
    
    memo[M] = menor
    return menor

def qtddeMoedasPD(M, moedas):
    """

    resolve o problema da Troca de Moedas utilizando Programação Dinâmica
    no paradigma Bottom Up.

    parâmetros:
        M (int): montante alvo.
        moedas (list[int]): lista de valores de moedas disponíveis.

    retorno:
        int: quantidade mínima de moedas necessárias para formar o montante M.
             retorna -1 se o montante não puder ser alcançado.

    complexidade de tempo: O(M * n), onde n é o número de moedas disponíveis.
    complexidade de espaço: O(M), para armazenar o vetor 'dp' de tamanho M+1.
    """
    
    dp = [float('inf')] * (M + 1)
    dp[0] = 0

    for i in range(1, M + 1):
        for m in moedas:
            if i - m >= 0:
                dp[i] = min(dp[i], dp[i - m] + 1)
    
    return dp[M] if dp[M] != float('inf') else -1