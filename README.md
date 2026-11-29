# Busca de Padrão em Texto (Tema 10)

Projeto prático de **Complexidade de Algoritmos (2026.2)** — Prof. Dr. Leonardo Angelo.

O objetivo do trabalho é analisar a versão clássica (`v0`) da busca de padrão em texto (contando sobreposições), aplicar 6 refatorações cumulativas (`v1` a `v6`), provar que todas mantêm a mesma saída, validar a contagem de primitivas e medir o ganho real de tempo no computador.

---

## Estrutura do repositório

- `src/versoes_limpas.py` — implementações puras de `v0` a `v6` (usadas nos testes e na medição de tempo).
- `src/versoes_contadas.py` — mesmas versões com contador de primitivas (`c += 1`).
- `src/formulas.py` — fórmulas teóricas `f(n, m)` no pior caso.
- `tests/test_equivalencia.py` — testa `v1` a `v6` contra `v0` em 14 casos de borda e 1.200 entradas aleatórias, além de conferir os contadores.
- `experiments/rodar_experimento.py` — valida os contadores e mede os tempos (mediana de 5 repetições com `time.perf_counter()`).
- `experiments/gerar_graficos.py` — gera os gráficos em `experiments/resultados/`.
- `docs/relatorio_final.pdf` — relatório completo com as 5 etapas.

---

## Como rodar

### 1. Instalar dependências (para os gráficos)

```bash
pip install -r requirements.txt
```

### 2. Rodar os testes de correção e validação dos contadores

```bash
python tests/test_equivalencia.py
```

### 3. Reproduzir o experimento e gerar os gráficos

```bash
python experiments/rodar_experimento.py
python experiments/gerar_graficos.py
```

Os arquivos CSV e as imagens geradas ficam salvos em `experiments/resultados/`.

---

## Resumo das versões

- `v0`: código original do anexo (`i < n`, `j < m`, testa `i + j < n and t[i + j] == p[j]`).
- `v1`: limita `i <= n - m` e remove o teste redundante `i + j < n`.
- `v2`: guarda `limite = n - m` em variável local antes do laço.
- `v3`: para o laço interno com `break` ao achar o primeiro caractere diferente.
- `v4`: remove a variável `iguais` e verifica `j == m` ao final do laço interno.
- `v5`: guarda `p0 = p[0]`, testa `t[i] == p0` e inicia `j` em `1`.
- `v6`: troca de estratégia para o algoritmo **KMP (Knuth-Morris-Pratt)** usando vetor `lps` (Θ(n + m)).

No maior tamanho medido (`n = 1.000.000` e `m = 100`), a `v0` levou `4,3416 s` e a `v6` levou `0,0621 s` (ganho de **70,0x**).
