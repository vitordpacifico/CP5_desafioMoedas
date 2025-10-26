# CP 5 – O Desafio das Moedas
**Disciplina:** Dynamic Programming  
**Curso:** Engenharia de Software

---

## Integrantes do Grupo
**Nome:** Anthony Motobe | **RM:** 558488  
**Nome:** Guilherme Abe | **RM:** 554743  
**Nome:** Gustavo Paulino | **RM:** 554779  
**Nome:** Victor Dias | **RM:** 558017  

---

## 1. O Problema
O Problema da Troca de Moedas (Coin Change Problem) é um clássico de otimização combinatória. O objetivo é determinar a **menor quantidade de moedas** de um conjunto ilimitado `[m1, ..., mn]` para formar um valor total `M`.

Este checkpoint explora a falha da abordagem Gulosa e a eficiência da Programação Dinâmica (Top-Down e Bottom-Up) para encontrar a solução ótima.

---

## 2. Análise das Abordagens

### 2.1 Estratégia Gulosa (Iterativa)
**Função:** `qtddeMoedas(M, moedas)`
* **Conceito:** Seleciona a maior moeda possível a cada passo.
* **Análise:** Falha em sistemas não-canônicos (ex: M=6, moedas=[1,3,4] -> Guloso: 3 | Ótimo: 2).
* **Complexidade de Tempo:** $O(n \log n)$ (dominado pela ordenação)
* **Complexidade de Espaço:** $O(n)$ (para a lista ordenada)

### 2.2 Recursiva Pura (Ingênua)
**Função:** `qtddeMoedasRec(M, moedas)`
* **Conceito:** Força bruta. Testa todas as combinações recursivamente.
* **Análise:** Inviável. Recalcula os mesmos subproblemas milhares de vezes.
* **Complexidade de Tempo:** $O(n^M)$ (exponencial)
* **Complexidade de Espaço:** $O(M)$ (profundidade da pilha de recursão)

### 2.3 Recursiva com Memoização (Top-Down DP)
**Função:** `qtddeMoedasRecMemo(M, moedas)`
* **Conceito:** Recursão otimizada que armazena resultados de subproblemas em um *cache* (dicionário).
* **Análise:** Evita recomputação, transformando a complexidade exponencial em polinomial.
* **Complexidade de Tempo:** $O(M \cdot n)$
* **Complexidade de Espaço:** $O(M)$ (tamanho do cache)

### 2.4 Programação Dinâmica (Bottom-Up DP)
**Função:** `qtddeMoedasPD(M, moedas)`
* **Conceito:** Abordagem iterativa. Constrói a solução em uma tabela `dp[]`, resolvendo de `M=0` até `M`.
* **Análise:** A solução mais estável. Elimina o *overhead* da recursão.
* **Complexidade de Tempo:** $O(M \cdot n)$
* **Complexidade de Espaço:** $O(M)$ (tamanho da tabela)

---

## 3. Comparativo de Complexidades

| Estratégia | Tipo | Complexidade de Tempo | Complexidade de Espaço | Garante Ótimo Global |
| :--- | :--- | :--- | :--- | :--- |
| **Gulosa** | Iterativa | $O(n \log n)$ | $O(n)$ | **Não** |
| **Recursiva Pura** | Top-Down (s/ cache) | $O(n^M)$ | $O(M)$ | Sim, mas inviável |
| **Memoização** | Top-Down (c/ cache) | $O(M \cdot n)$ | $O(M)$ | **Sim** |
| **Dinâmica** | Bottom-Up | $O(M \cdot n)$ | $O(M)$ | **Sim** |

---

## 4. Conclusão
A análise comparativa demonstrou que:

1.  A estratégia **Gulosa** é rápida, porém incorreta para o problema geral.
2.  A **Recursiva Pura** é funcionalmente correta, mas computacionalmente inviável.
3.  A **Memoização (Top-Down)** resolve o problema da recursão pura com eficiência.
4.  O **Bottom-Up (PD)** apresenta o mesmo desempenho assintótico, mas é geralmente preferido por não ter o custo da pilha de recursão.

## **A Programação Dinâmica (seja Top-Down ou Bottom-Up) provou ser a única abordagem que garante a otimalidade com eficiência.**
