"""Experimento da Etapa 4.

O que esse script faz:
1. Confere se o contador de primitivas de cada versão bate com a f(n, m) do formulas.py.
2. Mede o tempo das versões limpas (5 repetições por tamanho, usando a mediana).
3. Salva tudo em experiments/resultados/ (CSVs + dados da máquina).

Entrada usada: o pior caso do anexo, t = 'a' * n e p = 'a' * (m - 1) + 'b'.

Rodar a partir da raiz do repositório:
    python experiments/rodar_experimento.py
"""

import csv
import os
import platform
import statistics
import sys
import time

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if RAIZ not in sys.path:
    sys.path.insert(0, RAIZ)

from src.formulas import FORMULAS
from src.versoes_contadas import VERSOES_CONTADAS
from src.versoes_limpas import VERSOES_LIMPAS

PASTA_RESULTADOS = os.path.join(RAIZ, "experiments", "resultados")

# Curva tempo x n: m fixo e 8 tamanhos de n (faixa sugerida no anexo: 10.000 a 1.000.000)
M_FIXO = 100
TAMANHOS_N = [10_000, 25_000, 50_000, 100_000, 200_000, 400_000, 700_000, 1_000_000]

# Curva extra tempo x m: n fixo e m variando (anexo sugere m de 5 a 1.000)
N_FIXO = 100_000
TAMANHOS_M = [5, 10, 25, 50, 100, 250, 500, 1000]

REPETICOES = 5


def milhar(x):
    """10000 -> '10.000' (separador de milhar do jeito brasileiro)"""
    return f"{x:,}".replace(",", ".")


def pior_caso(n, m):
    return "a" * n, "a" * (m - 1) + "b"


def medir(funcao, t, n, p, m):
    """Mediana de REPETICOES execuções. Só a chamada da função fica dentro do cronômetro."""
    tempos = []
    for _ in range(REPETICOES):
        inicio = time.perf_counter()
        funcao(t, n, p, m)
        fim = time.perf_counter()
        tempos.append(fim - inicio)
    return statistics.median(tempos)


def info_maquina():
    cpu = platform.processor()
    # no Linux o platform.processor() costuma vir vazio, então lê direto do /proc
    if os.path.exists("/proc/cpuinfo"):
        with open("/proc/cpuinfo") as f:
            for linha in f:
                if linha.startswith("model name"):
                    cpu = linha.split(":", 1)[1].strip()
                    break
    ram = "não identificada"
    if os.path.exists("/proc/meminfo"):
        with open("/proc/meminfo") as f:
            kb = int(f.readline().split()[1])
            ram = f"{kb / 1024 / 1024:.1f} GB"
    return {
        "processador": cpu or "não identificado",
        "nucleos": os.cpu_count(),
        "memoria": ram,
        "sistema": f"{platform.system()} {platform.release()}",
        "python": platform.python_version(),
    }


def validar_contadores():
    """Roda as versões contadas nos mesmos n do experimento e compara com f(n, m)."""
    print(f"\n== Validando contadores (m = {M_FIXO}) ==")
    linhas = []
    tudo_certo = True
    for n in TAMANHOS_N:
        t, p = pior_caso(n, M_FIXO)
        for versao, funcao in VERSOES_CONTADAS.items():
            _, contado = funcao(t, n, p, M_FIXO)
            esperado = FORMULAS[versao](n, M_FIXO)
            bateu = contado == esperado
            tudo_certo = tudo_certo and bateu
            linhas.append([versao, n, M_FIXO, contado, esperado, contado - esperado])
        print(f"n = {milhar(n):>9}: ok" if all(l[5] == 0 for l in linhas[-7:]) else f"n = {milhar(n):>9}: DIFERENTE")
    return linhas, tudo_certo


def medir_variando_n():
    print(f"\n== Tempo x n (m = {M_FIXO}, mediana de {REPETICOES}) ==")
    linhas = []
    for n in TAMANHOS_N:
        t, p = pior_caso(n, M_FIXO)
        resultado = f"n = {milhar(n):>9}:"
        for versao, funcao in VERSOES_LIMPAS.items():
            seg = medir(funcao, t, n, p, M_FIXO)
            linhas.append([versao, n, M_FIXO, seg, FORMULAS[versao](n, M_FIXO)])
            resultado += f"  {versao} {seg:.4f}s"
        print(resultado)
    return linhas


def medir_variando_m():
    print(f"\n== Tempo x m (n = {milhar(N_FIXO)}, mediana de {REPETICOES}) ==")
    linhas = []
    for m in TAMANHOS_M:
        t, p = pior_caso(N_FIXO, m)
        resultado = f"m = {m:>5}:"
        for versao, funcao in VERSOES_LIMPAS.items():
            seg = medir(funcao, t, N_FIXO, p, m)
            linhas.append([versao, N_FIXO, m, seg, FORMULAS[versao](N_FIXO, m)])
            resultado += f"  {versao} {seg:.4f}s"
        print(resultado)
    return linhas


def salvar_csv(nome, cabecalho, linhas):
    caminho = os.path.join(PASTA_RESULTADOS, nome)
    with open(caminho, "w", newline="", encoding="utf-8") as f:
        escritor = csv.writer(f)
        escritor.writerow(cabecalho)
        escritor.writerows(linhas)
    print(f"salvo: experiments/resultados/{nome}")


def main():
    os.makedirs(PASTA_RESULTADOS, exist_ok=True)

    maquina = info_maquina()
    print("Máquina:")
    for chave, valor in maquina.items():
        print(f"  {chave}: {valor}")

    primitivas, contadores_ok = validar_contadores()
    tempos_n = medir_variando_n()
    tempos_m = medir_variando_m()

    # Ganho total: v0 / v6 no maior n (aqui as duas rodam até o fim)
    maior_n = TAMANHOS_N[-1]
    t_v0 = next(l[3] for l in tempos_n if l[0] == "v0" and l[1] == maior_n)
    t_v6 = next(l[3] for l in tempos_n if l[0] == "v6" and l[1] == maior_n)
    ganho = t_v0 / t_v6

    print(f"\nGanho total no maior n ({milhar(maior_n)}): v0 = {t_v0:.4f}s, v6 = {t_v6:.4f}s -> v6 é {ganho:.1f}x mais rápida")
    print("Contadores:", "todos batem com f(n, m)" if contadores_ok else "ALGUM NÃO BATEU, ver tabela_primitivas.csv")

    print()
    salvar_csv("tabela_primitivas.csv", ["versao", "n", "m", "contador", "formula", "diferenca"], primitivas)
    salvar_csv("tabela_tempos.csv", ["versao", "n", "m", "tempo_mediana_s", "f_n_m"], tempos_n)
    salvar_csv("tabela_tempos_m.csv", ["versao", "n", "m", "tempo_mediana_s", "f_n_m"], tempos_m)

    with open(os.path.join(PASTA_RESULTADOS, "maquina.txt"), "w", encoding="utf-8") as f:
        for chave, valor in maquina.items():
            f.write(f"{chave}: {valor}\n")
        f.write(f"repeticoes por tamanho: {REPETICOES} (mediana)\n")
        f.write(f"ganho total v0/v6 em n = {maior_n}, m = {M_FIXO}: {ganho:.1f}x\n")
    print("salvo: experiments/resultados/maquina.txt")


if __name__ == "__main__":
    main()
