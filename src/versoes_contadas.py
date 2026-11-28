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
# Parte 2: versões v4, v5 e v6
# Mesmo código de versoes_limpas.py. Onde a versão limpa usa "elif",
# aqui vira "else: if" para poder contar a comparação do elif.
# ---------------------------------------------------------------------------

def ocorrencias_v4_cont(t: str, n: int, p: str, m: int) -> tuple[int, int]:
    """Versão 4 instrumentada com contador de primitivas."""
    c = 0
    total = 0; c += 1
    limite = n - m; c += 2  # n - m (1), = (1)
    i = 0; c += 1
    while True:
        c += 1  # i <= limite
        if not (i <= limite):
            break
        j = 0; c += 1
        while True:
            c += 1  # j < m
            if not (j < m):
                break
            c += 4  # i + j (1), t[...] (1), p[j] (1), != (1)
            if t[i + j] != p[j]:
                break
            j += 1; c += 1
        c += 1  # j == m
        if j == m:
            total += 1; c += 1
        i += 1; c += 1
    c += 1  # return total
    return total, c


def ocorrencias_v5_cont(t: str, n: int, p: str, m: int) -> tuple[int, int]:
    """Versão 5 instrumentada com contador de primitivas."""
    c = 0
    total = 0; c += 1
    limite = n - m; c += 2  # n - m (1), = (1)
    p0 = p[0]; c += 2  # p[0] (1), = (1)
    i = 0; c += 1
    while True:
        c += 1  # i <= limite
        if not (i <= limite):
            break
        c += 2  # t[i] (1), == (1)
        if t[i] == p0:
            j = 1; c += 1
            while True:
                c += 1  # j < m
                if not (j < m):
                    break
                c += 4  # i + j (1), t[...] (1), p[j] (1), != (1)
                if t[i + j] != p[j]:
                    break
                j += 1; c += 1
            c += 1  # j == m
            if j == m:
                total += 1; c += 1
        i += 1; c += 1
    c += 1  # return total
    return total, c


def ocorrencias_v6_cont(t: str, n: int, p: str, m: int) -> tuple[int, int]:
    """Versão 6 (KMP) instrumentada com contador de primitivas."""
    c = 0
    # --- 1) Pré-processamento do vetor lps ---
    lps = [0] * m; c += m + 1  # zerar m posições (m), = (1)
    borda = 0; c += 1
    q = 1; c += 1
    while True:
        c += 1  # q < m
        if not (q < m):
            break
        c += 3  # p[q] (1), p[borda] (1), == (1)
        if p[q] == p[borda]:
            borda += 1; c += 1
            lps[q] = borda; c += 2  # lps[q] (1), = (1)
            q += 1; c += 1
        else:  # elif borda > 0
            c += 1  # borda > 0
            if borda > 0:
                borda = lps[borda - 1]; c += 3  # borda - 1 (1), lps[...] (1), = (1)
            else:
                q += 1; c += 1
    # --- 2) Busca ---
    total = 0; c += 1
    i = 0; c += 1
    j = 0; c += 1
    while True:
        c += 1  # i < n
        if not (i < n):
            break
        c += 3  # t[i] (1), p[j] (1), == (1)
        if t[i] == p[j]:
            i += 1; c += 1
            j += 1; c += 1
            c += 1  # j == m
            if j == m:
                total += 1; c += 1
                j = lps[j - 1]; c += 3  # j - 1 (1), lps[...] (1), = (1)
        else:  # elif j > 0
            c += 1  # j > 0
            if j > 0:
                j = lps[j - 1]; c += 3  # j - 1 (1), lps[...] (1), = (1)
            else:
                i += 1; c += 1
    c += 1  # return total
    return total, c


VERSOES_CONTADAS = {
    "v0": ocorrencias_v0_cont,
    "v1": ocorrencias_v1_cont,
    "v2": ocorrencias_v2_cont,
    "v3": ocorrencias_v3_cont,
    "v4": ocorrencias_v4_cont,
    "v5": ocorrencias_v5_cont,
    "v6": ocorrencias_v6_cont,
}
