"""Versões instrumentadas com contador de primitivas (Etapa 4).

Cada função retorna uma tupla (total_ocorrencias, primitivas_executadas),
seguindo rigorosamente as regras de contagem da Seção 4 do projeto.
"""


def ocorrencias_v0_cont(t: str, n: int, p: str, m: int) -> tuple[int, int]:
    """Versão 0 instrumentada com contador de primitivas."""
    c = 0
    total = 0; c += 1
    i = 0; c += 1
    while True:
        c += 1  # i < n
        if not (i < n):
            break
        iguais = 0; c += 1
        j = 0; c += 1
        while True:
            c += 1  # j < m
            if not (j < m):
                break
            c += 3  # i + j (1), < n (1), && (1)
            cond1 = i + j < n
            cond2 = False
            if cond1:
                c += 4  # i + j (1), t[...] (1), p[j] (1), == (1)
                cond2 = t[i + j] == p[j]
            if cond1 and cond2:
                iguais += 1; c += 1
            j += 1; c += 1
        c += 1  # iguais == m
        if iguais == m:
            total += 1; c += 1
        i += 1; c += 1
    c += 1  # return total
    return total, c


def ocorrencias_v1_cont(t: str, n: int, p: str, m: int) -> tuple[int, int]:
    """Versão 1 instrumentada com contador de primitivas."""
    c = 0
    total = 0; c += 1
    i = 0; c += 1
    while True:
        c += 2  # n - m (1), <= (1)
        if not (i <= n - m):
            break
        iguais = 0; c += 1
        j = 0; c += 1
        while True:
            c += 1  # j < m
            if not (j < m):
                break
            c += 4  # i + j (1), t[...] (1), p[j] (1), == (1)
            if t[i + j] == p[j]:
                iguais += 1; c += 1
            j += 1; c += 1
        c += 1  # iguais == m
        if iguais == m:
            total += 1; c += 1
        i += 1; c += 1
    c += 1  # return total
    return total, c


def ocorrencias_v2_cont(t: str, n: int, p: str, m: int) -> tuple[int, int]:
    """Versão 2 instrumentada com contador de primitivas."""
    c = 0
    total = 0; c += 1
    limite = n - m; c += 2  # n - m (1), = (1)
    i = 0; c += 1
    while True:
        c += 1  # i <= limite
        if not (i <= limite):
            break
        iguais = 0; c += 1
        j = 0; c += 1
        while True:
            c += 1  # j < m
            if not (j < m):
                break
            c += 4  # i + j (1), t[...] (1), p[j] (1), == (1)
            if t[i + j] == p[j]:
                iguais += 1; c += 1
            j += 1; c += 1
        c += 1  # iguais == m
        if iguais == m:
            total += 1; c += 1
        i += 1; c += 1
    c += 1  # return total
    return total, c


def ocorrencias_v3_cont(t: str, n: int, p: str, m: int) -> tuple[int, int]:
    """Versão 3 instrumentada com contador de primitivas."""
    c = 0
    total = 0; c += 1
    limite = n - m; c += 2  # n - m (1), = (1)
    i = 0; c += 1
    while True:
        c += 1  # i <= limite
        if not (i <= limite):
            break
        iguais = 0; c += 1
        j = 0; c += 1
        while True:
            c += 1  # j < m
            if not (j < m):
                break
            c += 4  # i + j (1), t[...] (1), p[j] (1), != (1)
            if t[i + j] != p[j]:
                break
            iguais += 1; c += 1
            j += 1; c += 1
        c += 1  # iguais == m
        if iguais == m:
            total += 1; c += 1
        i += 1; c += 1
    c += 1  # return total
    return total, c


# ---------------------------------------------------------------------------
# Contrato reservado para o Integrante 2 (v4, v5 e v6)
# ---------------------------------------------------------------------------

def ocorrencias_v4_cont(t: str, n: int, p: str, m: int) -> tuple[int, int]:
    """Versão 4 instrumentada com contador de primitivas."""
    raise NotImplementedError("Pendente: implementação do Integrante 2 (v4).")


def ocorrencias_v5_cont(t: str, n: int, p: str, m: int) -> tuple[int, int]:
    """Versão 5 instrumentada com contador de primitivas."""
    raise NotImplementedError("Pendente: implementação do Integrante 2 (v5).")


def ocorrencias_v6_cont(t: str, n: int, p: str, m: int) -> tuple[int, int]:
    """Versão 6 (KMP) instrumentada com contador de primitivas."""
    raise NotImplementedError("Pendente: implementação do Integrante 2 (v6).")


VERSOES_CONTADAS = {
    "v0": ocorrencias_v0_cont,
    "v1": ocorrencias_v1_cont,
    "v2": ocorrencias_v2_cont,
    "v3": ocorrencias_v3_cont,
    "v4": ocorrencias_v4_cont,
    "v5": ocorrencias_v5_cont,
    "v6": ocorrencias_v6_cont,
}
