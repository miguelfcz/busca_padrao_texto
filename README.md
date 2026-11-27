# Tema 10 · Busca de Padrão em Texto

Repositório do projeto prático de **Complexidade de Algoritmos (2026.2)** — Prof. Dr. Leonardo Angelo.

Este `README.md` organiza o que já foi feito na **Parte 1** e exatamente o que os outros dois integrantes do trio precisam fazer na **Parte 2** e na **Parte 3**.

---

## Como rodar o que já está pronto

```bash
git clone https://github.com/miguelfcz/busca_padrao_texto.git
cd busca_padrao_texto
python tests/test_equivalencia.py
```

*(Para os gráficos na Parte 3, instale as dependências com `pip install -r requirements.txt`.)*

---

## O que já foi feito (Parte 1 — Miguel / Integrante 1)

- **Estrutura base do repositório** com separação entre funções puras (para medir tempo real sem distorção) e funções instrumentadas (para contar primitivas):
  - `src/versoes_limpas.py` — implementações puras (usadas nos testes e no tempo).
  - `src/versoes_contadas.py` — implementações com contador de primitivas (`cont += 1`).
  - `src/formulas.py` — fórmulas teóricas $f(n, m)$ de pior caso.
- **Versões `v0`, `v1`, `v2` e `v3` implementadas, contadas e validadas:**
  - `v0`: código clássico original do anexo (`i < n`, `j < m`, testa `i + j < n && t[i + j] == p[j]`).
  - `v1`: limita o laço externo em `i <= n - m` e remove o teste redundante `i + j < n`.
  - `v2`: move `n - m` para variável local `limite = n - m` antes do laço.
  - `v3`: adiciona parada antecipada (`break`) ao encontrar `t[i + j] != p[j]`.
- **Suíte automática de testes (Etapa 3) em `tests/test_equivalencia.py`:**
  - Testa cada versão contra a `v0` em **14 casos de borda** + **1.200 entradas aleatórias**.
  - Valida se o contador de primitivas bate **100%** com a fórmula teórica em `src/formulas.py`.
  - Os espaços de `v4`, `v5` e `v6` já estão reservados com a assinatura padrão (`NotImplementedError`).

---

## O que falta fazer (Divisão para os outros 2 integrantes)

### Parte 2 — Integrante 2 (`v4`, `v5` e `v6` + Análise das Refatorações)
> **Regra de ouro:** não mude a assinatura das funções nem o código de `v0..v3`. Apenas preencha `v4`, `v5` e `v6` nos três arquivos de `src/`.

1. **`src/versoes_limpas.py`** (preencher `ocorrencias_v4`, `ocorrencias_v5`, `ocorrencias_v6`):
   - `v4`: eliminar a variável `iguais` (comparar `j == m` após o laço interno).
   - `v5`: guardar `p0 = p[0]` em variável local, testar `t[i] == p0` e iniciar o laço interno em `j = 1`.
   - `v6`: implementar o algoritmo **KMP (Knuth-Morris-Pratt)** usando vetor `lps` ($\Theta(n + m)$), garantindo que continua contando sobreposições.
2. **`src/versoes_contadas.py`** (preencher `ocorrencias_v4_cont`, `ocorrencias_v5_cont`, `ocorrencias_v6_cont`):
   - Espelhar `v4`, `v5` e `v6` usando laços `while` explícitos e somando `+1` a cada primitiva (atribuição, operação aritmética, comparação, acesso a string/lista, `return`).
3. **`src/formulas.py`** (preencher `f4`, `f5`, `f6`):
   - Escrever as fórmulas fechadas para a entrada de pior caso (`t = 'a' * n`, `p = 'a' * (m - 1) + 'b'`).
4. **Validar:** rodar `python tests/test_equivalencia.py` e garantir que **todas as versões (`v0` a `v6`)** passem nos testes de equivalência e na validação dos contadores.
5. **Relatório (Etapa 2):** redigir o antes/depois, justificativa, nova $f(n, m)$ e tabela de evolução de `v4`, `v5` e `v6`.

---

### Parte 3 — Integrante 3 (Experimento, Gráficos, Conclusão e Entrega Final)
> **Quando começar:** assim que a Parte 2 estiver validada e `src/` congelado, rode tudo em **uma única máquina** sem programas pesados abertos.

1. **`experiments/rodar_experimento.py`:**
   - Usar a entrada de pior caso (`t = 'a' * n`, `p = 'a' * (m - 1) + 'b'`), fixando um `m` (ex.: `m = 100`) e variando pelo menos **8 tamanhos de `n`**.
   - Medir o tempo das funções de `src/versoes_limpas.py` com `time.perf_counter()` (geração de strings fora do cronômetro), usando **5 repetições** por tamanho e pegando a **mediana**. *(Se `v0..v5` ficarem muito lentas nos `n` grandes, pare nelas no maior `n` viável e continue `v6`.)*
   - Validar os contadores de `src/versoes_contadas.py` contra `src/formulas.py`.
   - Calcular o **ganho total** (`tempo_v0 / tempo_v6`) no maior `n` em que ambas rodarem.
   - Salvar os resultados em CSV dentro de `experiments/resultados/` e anotar CPU, RAM, SO e versão do Python.
2. **`experiments/gerar_graficos.py`:**
   - Gerar em `experiments/resultados/`:
     - Gráfico Big-$\Theta$ da `v0` ($c_1 \cdot nm$, $f_0(n,m)$, $c_2 \cdot nm$).
     - Gráfico **`tempo × n`** com todas as versões no mesmo plano.
     - Gráfico **`(tempo ÷ f(n, m)) × n`** para verificar a estabilidade da razão.
3. **Relatório PDF final e `README.md` definitivo:**
   - Redigir as **Etapas 4 e 5** (tabelas, gráficos, análise do que rendeu mais e divergências teoria × prática em Python).
   - Juntar as Etapas 1, 2 e 3 feitas pelo trio no PDF final em `docs/relatorio_final.pdf`.
   - Atualizar este `README.md` com as instruções finais de execução para o professor.
