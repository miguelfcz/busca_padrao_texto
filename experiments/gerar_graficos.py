"""Gera os gráficos do relatório a partir dos CSVs de experiments/resultados/.

Gráficos:
- grafico_theta_v0.png  -> Etapa 1: c1*n*m | f0(n, m) | c2*n*m
- grafico_tempo_n.png   -> Etapa 4: tempo x n de todas as versões no mesmo plano
- grafico_razao_n.png   -> Etapa 4: tempo / f(n, m) x n (deve ficar mais ou menos parado)
- grafico_tempo_m.png   -> extra: tempo x m com n fixo (mostra o n*m contra o n + m do KMP)

Rodar depois do rodar_experimento.py:
    python experiments/gerar_graficos.py
"""

import csv
import os
import sys

import matplotlib

matplotlib.use("Agg")  # só salva os arquivos, não abre janela
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if RAIZ not in sys.path:
    sys.path.insert(0, RAIZ)

from src.formulas import f0

RESULTADOS = os.path.join(RAIZ, "experiments", "resultados")

VERSOES = ["v0", "v1", "v2", "v3", "v4", "v5", "v6"]
CORES = {
    "v0": "#d62728",
    "v1": "#ff7f0e",
    "v2": "#bcbd22",
    "v3": "#8c564b",
    "v4": "#9467bd",
    "v5": "#1f77b4",
    "v6": "#2ca02c",
}

# Constantes da prova de Theta(n*m) da v0 (valem para m >= 5 e n >= m)
C1, C2 = 7, 11
M_THETA = 100


def ler_csv(nome):
    with open(os.path.join(RESULTADOS, nome), encoding="utf-8") as f:
        return list(csv.DictReader(f))


def por_versao(linhas, eixo):
    """Separa as linhas do CSV por versão: {versao: [(x, tempo, f), ...]}"""
    dados = {v: [] for v in VERSOES}
    for l in linhas:
        dados[l["versao"]].append((int(l[eixo]), float(l["tempo_mediana_s"]), int(l["f_n_m"])))
    return dados


# 200000 -> "200.000" nos eixos (sem a notação 1e6 do matplotlib)
MILHAR = FuncFormatter(lambda x, _: f"{x:,.0f}".replace(",", "."))


def salvar(fig, nome):
    for ax in fig.axes:
        ax.xaxis.set_major_formatter(MILHAR)
        if ax.get_yscale() == "linear" and ax.get_ylim()[1] > 1000:
            ax.yaxis.set_major_formatter(MILHAR)
    fig.tight_layout()
    fig.savefig(os.path.join(RESULTADOS, nome), dpi=150)
    plt.close(fig)
    print(f"salvo: experiments/resultados/{nome}")


def grafico_theta_v0():
    m = M_THETA
    ns = list(range(m, 2001, 10))
    f = [f0(n, m) for n in ns]
    baixo = [C1 * n * m for n in ns]
    cima = [C2 * n * m for n in ns]

    # confere a desigualdade antes de desenhar
    assert all(b <= x <= c for b, x, c in zip(baixo, f, cima)), "c1/c2 não valem nessa faixa"

    fig, ax = plt.subplots(figsize=(9, 5.5))
    ax.plot(ns, cima, "--", color="gray", label=f"c2·n·m  (c2 = {C2})")
    ax.plot(ns, f, color=CORES["v0"], linewidth=2.5, label="f0(n, m)")
    ax.plot(ns, baixo, ":", color="gray", label=f"c1·n·m  (c1 = {C1})")
    ax.set_xlabel(f"n (tamanho do texto), com m = {m}")
    ax.set_ylabel("primitivas")
    ax.set_title("v0 é Θ(n·m): f0 fica entre c1·n·m e c2·n·m")
    ax.legend()
    ax.grid(alpha=0.3)
    salvar(fig, "grafico_theta_v0.png")

    # tabela c1*g | f | c2*g em alguns pontos, pra colocar no relatório
    with open(os.path.join(RESULTADOS, "tabela_theta_v0.csv"), "w", newline="", encoding="utf-8") as arq:
        w = csv.writer(arq)
        w.writerow(["n", "m", "c1_n_m", "f0", "c2_n_m"])
        for n in [100, 200, 500, 1000, 2000, 10_000, 100_000, 1_000_000]:
            w.writerow([n, m, C1 * n * m, f0(n, m), C2 * n * m])
    print("salvo: experiments/resultados/tabela_theta_v0.csv")


def grafico_tempo_n(dados):
    fig, ax = plt.subplots(figsize=(9, 5.5))
    for v in VERSOES:
        xs = [x for x, _, _ in dados[v]]
        ys = [t for _, t, _ in dados[v]]
        ax.plot(xs, ys, marker="o", color=CORES[v], label=v)
    ax.set_xlabel("n (tamanho do texto), com m = 100")
    ax.set_ylabel("tempo (s), mediana de 5")
    ax.set_title("Tempo × n, todas as versões")
    ax.legend()
    ax.grid(alpha=0.3)
    salvar(fig, "grafico_tempo_n.png")

    # mesma coisa em escala log no eixo y, senão a v6 some colada no zero
    fig, ax = plt.subplots(figsize=(9, 5.5))
    for v in VERSOES:
        ax.plot([x for x, _, _ in dados[v]], [t for _, t, _ in dados[v]], marker="o", color=CORES[v], label=v)
    ax.set_yscale("log")
    ax.set_xlabel("n (tamanho do texto), com m = 100")
    ax.set_ylabel("tempo (s), escala log")
    ax.set_title("Tempo × n (eixo y em escala log)")
    ax.legend()
    ax.grid(alpha=0.3, which="both")
    salvar(fig, "grafico_tempo_n_log.png")


def grafico_razao_n(dados):
    fig, ax = plt.subplots(figsize=(9, 5.5))
    for v in VERSOES:
        xs = [x for x, _, _ in dados[v]]
        # tempo por primitiva em nanossegundos
        ys = [t / f * 1e9 for _, t, f in dados[v]]
        ax.plot(xs, ys, marker="o", color=CORES[v], label=v)
    ax.set_xlabel("n (tamanho do texto), com m = 100")
    ax.set_ylabel("tempo / f(n, m)  (ns por primitiva)")
    ax.set_title("Razão tempo ÷ f(n, m): se a análise está certa, fica quase parada")
    ax.set_ylim(bottom=0)
    ax.legend()
    ax.grid(alpha=0.3)
    salvar(fig, "grafico_razao_n.png")


def grafico_tempo_m(dados):
    fig, ax = plt.subplots(figsize=(9, 5.5))
    for v in VERSOES:
        ax.plot([x for x, _, _ in dados[v]], [t for _, t, _ in dados[v]], marker="o", color=CORES[v], label=v)
    ax.set_xlabel("m (tamanho do padrão), com n = 100.000")
    ax.set_ylabel("tempo (s), mediana de 5")
    ax.set_title("Tempo × m: v0..v5 crescem com m, o KMP (v6) quase não muda")
    ax.legend()
    ax.grid(alpha=0.3)
    salvar(fig, "grafico_tempo_m.png")


def main():
    grafico_theta_v0()
    dados_n = por_versao(ler_csv("tabela_tempos.csv"), "n")
    grafico_tempo_n(dados_n)
    grafico_razao_n(dados_n)
    grafico_tempo_m(por_versao(ler_csv("tabela_tempos_m.csv"), "m"))


if __name__ == "__main__":
    main()
