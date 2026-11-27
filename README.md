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

## O que falta fazer (para vocês dois)

### Parte 2 (v4, v5 e v6 + análise delas)

Só preencher as funções de `v4`, `v5` e `v6` nos 3 arquivos de `src/`, mantendo a assinatura igual e sem mexer em `v0..v3`:

1. Em `src/versoes_limpas.py` e `src/versoes_contadas.py`:
   - `v4`: tirar a variável `iguais` e checar `j == m` no final do laço interno.
   - `v5`: salvar `p0 = p[0]` antes do laço, testar `t[i] == p0` e começar `j` em `1`.
   - `v6`: implementar o KMP (com vetor `lps`), mantendo a contagem de sobreposições.
   - Nas versões `_cont`, usar `while` explícito e somar `c += 1` em cada primitiva.
2. Em `src/formulas.py`:
   - Escrever `f4`, `f5` e `f6` para a entrada de pior caso (`t = 'a' * n`, `p = 'a' * (m - 1) + 'b'`).
3. Rodar `python tests/test_equivalencia.py` e confirmar que `v0` até `v6` passam em tudo.
4. Escrever a parte de `v4..v6` (antes/depois, justificativa e `f(n, m)`) e a tabela de evolução para o relatório.

### Parte 3 (experimento, gráficos e relatório final)

Fazer depois que a Parte 2 estiver pronta e testada (rodar tudo no mesmo PC):

1. Criar `experiments/rodar_experimento.py`:
   - Usar o pior caso (`t = 'a' * n`, `p = 'a' * (m - 1) + 'b'`), fixar um `m` (ex.: `100`) e testar pelo menos 8 tamanhos de `n`.
   - Medir o tempo das funções de `src/versoes_limpas.py` com `time.perf_counter()` (5 repetições por tamanho, pegando a mediana). Se `v0..v5` demorarem muito nos `n` maiores, parar nelas no maior `n` viável e continuar só a `v6`.
   - Conferir os contadores (`src/versoes_contadas.py`) contra `src/formulas.py`.
   - Calcular quantas vezes `v6` foi mais rápida que `v0` no maior `n` em que as duas rodaram.
   - Salvar os resultados em `experiments/resultados/` e anotar CPU, RAM, SO e versão do Python.
2. Criar `experiments/gerar_graficos.py`:
   - Gerar o gráfico Big-Theta da `v0`, o gráfico `tempo x n` (todas juntas) e o gráfico `(tempo / f(n, m)) x n`.
3. Juntar todas as etapas no PDF final (`docs/relatorio_final.pdf`) com as conclusões e atualizar este README para a entrega.
