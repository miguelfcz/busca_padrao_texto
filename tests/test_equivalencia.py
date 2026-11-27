"""Testes automáticos de equivalência e validação dos contadores (Etapa 3).

Compara todas as versões implementadas (v1..v6) com a versão 0 (v0) em:
- Casos de borda específicos para busca de padrão em texto (com sobreposições).
- Pelo menos 1.000 entradas aleatórias.
- Validação do contador de primitivas contra as fórmulas teóricas f(n, m).
"""

import os
import random
import sys

ROOT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT_DIR not in sys.path:
    sys.path.insert(0, ROOT_DIR)

from src.formulas import FORMULAS
from src.versoes_contadas import VERSOES_CONTADAS
from src.versoes_limpas import VERSOES_LIMPAS, ocorrencias_v0


def gerar_casos_de_borda() -> list[tuple[str, str, str]]:
    """Retorna lista de (descricao, texto, padrao)."""
    return [
        ("texto_menor_que_padrao", "abc", "abcd"),
        ("texto_e_padrao_iguais_match", "abcdef", "abcdef"),
        ("texto_e_padrao_iguais_mismatch", "abcdef", "abcdeg"),
        ("padrao_1_char_presente", "abacaxi", "a"),
        ("padrao_1_char_ausente", "abacaxi", "z"),
        ("texto_1_char_match", "a", "a"),
        ("texto_1_char_mismatch", "a", "b"),
        ("todos_iguais_sobreposicao_total", "aaaaaaaaaa", "aaa"),
        ("sobreposicao_parcial_kmp", "ababababa", "aba"),
        ("padrao_no_inicio", "xyzabcdef", "xyz"),
        ("padrao_no_fim", "abcdefxyz", "xyz"),
        ("pior_caso_anexo", "a" * 50, "a" * 9 + "b"),
        ("padrao_repetitivo_com_borda", "ababaababaababa", "ababa"),
        ("sem_nenhuma_ocorrencia", "abcdefghij" * 5, "klm"),
    ]


def gerar_casos_aleatorios(qtd: int = 1200, seed: int = 42) -> list[tuple[str, str]]:
    """Gera entradas aleatórias variando alfabeto (pequeno e médio), n e m."""
    rng = random.Random(seed)
    casos = []
    for idx in range(qtd):
        # Alterna entre alfabeto pequeno (gera muitas sobreposições) e maior
        alfabeto = "ab" if idx % 2 == 0 else "abcd"
        n = rng.randint(1, 120)
        # Inclui casos onde m > n (~5%) e m <= n (~95%)
        m = rng.randint(1, min(n, 25)) if idx % 20 != 0 else rng.randint(n + 1, n + 10)
        t = "".join(rng.choice(alfabeto) for _ in range(n))
        p = "".join(rng.choice(alfabeto) for _ in range(m))
        casos.append((t, p))
    return casos


def rodar_testes_equivalencia() -> None:
    bordas = gerar_casos_de_borda()
    aleatorios = gerar_casos_aleatorios(qtd=1200, seed=42)

    print("=== ETAPA 3: TESTES DE EQUIVALÊNCIA (vs v0) ===")
    pendentes = []

    for nome, func in VERSOES_LIMPAS.items():
        if nome == "v0":
            continue

        # Verifica se a versão já foi implementada
        try:
            func("a", 1, "a", 1)
        except NotImplementedError:
            pendentes.append(nome)
            print(f"[PENDENTE] {nome}: aguardando implementação.")
            continue

        # 1. Casos de borda
        for desc, t, p in bordas:
            esperado = ocorrencias_v0(t, len(t), p, len(p))
            obtido = func(t, len(t), p, len(p))
            assert obtido == esperado, (
                f"Falha na borda '{desc}' em {nome}: esperado={esperado}, obtido={obtido}"
            )

        # 2. Entradas aleatórias (1.200 casos)
        for idx, (t, p) in enumerate(aleatorios):
            esperado = ocorrencias_v0(t, len(t), p, len(p))
            obtido = func(t, len(t), p, len(p))
            assert obtido == esperado, (
                f"Falha no caso aleatório #{idx} em {nome} (n={len(t)}, m={len(p)}): "
                f"esperado={esperado}, obtido={obtido}"
            )

        print(
            f"[OK] {nome}: passou em {len(bordas)} casos de borda + "
            f"{len(aleatorios)} entradas aleatórias."
        )

    print("\n=== VALIDAÇÃO DOS CONTADORES DE PRIMITIVAS (Pior Caso) ===")
    pares_teste = [(20, 5), (50, 5), (100, 10), (200, 15), (500, 20)]
    for nome, func_cont in VERSOES_CONTADAS.items():
        formula = FORMULAS[nome]
        try:
            func_cont("aa", 2, "ab", 2)
            formula(2, 2)
        except NotImplementedError:
            print(f"[PENDENTE] {nome}_cont: aguardando implementação.")
            continue

        for n, m in pares_teste:
            t = "a" * n
            p = "a" * (m - 1) + "b"
            esperado_res = ocorrencias_v0(t, n, p, m)
            res_cont, prim_real = func_cont(t, n, p, m)
            prim_teorico = formula(n, m)
            assert res_cont == esperado_res, (
                f"Resultado divergente em {nome}_cont (n={n}, m={m})"
            )
            assert prim_real == prim_teorico, (
                f"Contador divergente em {nome} (n={n}, m={m}): "
                f"real={prim_real}, formula={prim_teorico}"
            )
        print(f"[OK] {nome}_cont: contador bateu 100% com f(n, m) em todos os tamanhos.")

    if pendentes:
        print(f"\nResumo: versões já validadas; pendentes para Parte 2: {', '.join(pendentes)}")
    else:
        print("\nResumo: TODAS as versões (v0 a v6) validadas com 100% de sucesso!")


if __name__ == "__main__":
    rodar_testes_equivalencia()
