# Busca de Padrão em Texto (Tema 10)

Trabalho de Complexidade de Algoritmos (2026.2) - Prof. Leonardo Angelo.

## Como rodar os testes agora

```bash
git clone https://github.com/miguelfcz/busca_padrao_texto.git
cd busca_padrao_texto
python tests/test_equivalencia.py
```

Quando for gerar os gráficos na Parte 3:

```bash
pip install -r requirements.txt
```

---

## O que eu já fiz (Parte 1)

- Criei a estrutura do projeto separando as funções puras das funções com contador (para o contador de primitivas não atrapalhar a medição de tempo):
  - `src/versoes_limpas.py`: código puro (usado nos testes e no cronômetro).
  - `src/versoes_contadas.py`: mesmo código, mas somando `+1` a cada primitiva.
  - `src/formulas.py`: fórmulas `f(n, m)` no pior caso.
- Implementei e validei `v0`, `v1`, `v2` e `v3`:
  - `v0`: código original do PDF.
  - `v1`: limita `i <= n - m` e tira o `i + j < n`.
  - `v2`: guarda `limite = n - m` antes do laço.
  - `v3`: coloca `break` quando acha o primeiro caractere diferente.
- Montei o `tests/test_equivalencia.py`, que testa tudo contra a `v0` em 14 casos de borda + 1.200 entradas aleatórias e confere se o contador bate com as fórmulas.
- Deixei `v4`, `v5` e `v6` já declaradas nos arquivos de `src/` esperando implementação.

---

## Parte 2 (feita)

- `v4`, `v5` e `v6` implementadas em `src/versoes_limpas.py` e `src/versoes_contadas.py`, sem mexer em `v0..v3`:
  - `v4`: tira a variável `iguais` e testa `j == m` depois do laço interno.
  - `v5`: guarda `p0 = p[0]`, testa `t[i] == p0` e começa `j` em `1`.
  - `v6`: KMP com vetor `lps`, contando sobreposições.
- Fórmulas no pior caso em `src/formulas.py` (`L = n - m + 1`):
  - `f4 = 6Lm + 3L + 6`
  - `f5 = 6Lm - L + 8`
  - `f6 = 15n + 9m - 9`, que é Θ(n + m).
- `python tests/test_equivalencia.py` passa de `v0` até `v6` (equivalência e contadores).

---

## Parte 3 (feita): experimento e gráficos

Rodei tudo no mesmo PC, sem nada pesado aberto:

- Intel Core i5-13420H (12 threads), 14,6 GB de RAM, Linux, Python 3.14.4

### Como reproduzir

```bash
pip install -r requirements.txt
python experiments/rodar_experimento.py   # uns 10 a 15 minutos
python experiments/gerar_graficos.py
```

O `rodar_experimento.py`:

- usa o pior caso do anexo (`t = 'a' * n`, `p = 'a' * (m - 1) + 'b'`);
- confere o contador de todas as versões contra `src/formulas.py` nos mesmos `n` do experimento;
- mede o tempo com `time.perf_counter()` (5 repetições, mediana), com a geração das strings fora do cronômetro;
- faz duas curvas: `m = 100` com 8 valores de `n` (10.000 até 1.000.000) e `n = 100.000` com `m` de 5 até 1.000.

Como o Python deu conta, deu pra rodar todas as versões até `n = 1.000.000`, então não precisou parar a v0 antes.

### Resultados (em `experiments/resultados/`)

- `tabela_primitivas.csv`: contador x fórmula. Bateu nos 8 tamanhos, nas 7 versões (diferença 0).
- `tabela_tempos.csv` e `tabela_tempos_m.csv`: medianas de tempo.
- `tabela_theta_v0.csv` e `grafico_theta_v0.png`: `c1 = 7` e `c2 = 11` (valem pra `m >= 5` e `n >= m`).
- `grafico_tempo_n.png` (e a versão em escala log), `grafico_razao_n.png` e `grafico_tempo_m.png`.
- `maquina.txt`: dados do PC.

Resumo do que saiu:

- Ganho total em `n = 1.000.000`, `m = 100`: v0 levou 4,34 s e a v6 0,062 s, ou seja, a v6 foi **70x mais rápida**.
- A razão tempo / f(n, m) ficou praticamente parada (entre 4,1 e 4,6 ns por primitiva) em todas as versões, que era o esperado.
- Variando o `m`, v0 até v5 crescem junto com ele e a v6 (KMP) fica parada em uns 6 ms.

## O que falta

- Juntar os textos das Etapas 1 a 5 no `docs/relatorio_final.pdf`.
