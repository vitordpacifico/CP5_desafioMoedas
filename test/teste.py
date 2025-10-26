from moedas import qtddeMoedas, qtddeMoedasRec, qtddeMoedasRecMemo, qtddeMoedasPD

def exibir_resultados(M, moedas):
    print("="*60)
    print(f"🔹 testando com M = {M} e moedas = {moedas}")
    print("-"*60)

    print(f"[gulosa]                -> {qtddeMoedas(M, moedas)} moedas")
    print(f"[recursiva pura]        -> {qtddeMoedasRec(M, moedas)} moedas")
    print(f"[recursiva memoizada]   -> {qtddeMoedasRecMemo(M, moedas)} moedas")
    print(f"[programação dinâmica]        -> {qtddeMoedasPD(M, moedas)} moedas")

    print("="*60, "\n")

def main():
    print("\n===== CP 5 – O DESAFIO DAS MOEDAS =====\n")
    exibir_resultados(6, [1, 3, 4])

    exibir_resultados(11, [1, 5, 7])

    exibir_resultados(23, [1, 4, 6, 9])

    exibir_resultados(30, [1, 3, 10, 20])

    exibir_resultados(7, [2, 4, 6])

    print("testes concluídos com sucesso.\n")
    print("observação: o resultado '-1' ou 'inf' indica que não há combinação possível.\n")

if __name__ == "__main__":
    main()