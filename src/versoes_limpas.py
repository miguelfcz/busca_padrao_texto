"""Implementações limpas (sem contador de primitivas) de v0 a v6.

Estas funções são usadas nos testes de equivalência (Etapa 3)
e na medição de tempo de execução (Etapa 4).
"""


def ocorrencias_v0(t: str, n: int, p: str, m: int) -> int:
    """Versão 0: código clássico de partida (força bruta sem otimizações)."""
    total = 0
    i = 0
    while i < n:
        iguais = 0
        j = 0
        while j < m:
            if i + j < n and t[i + j] == p[j]:
                iguais += 1
            j += 1
        if iguais == m:
            total += 1
        i += 1
    return total


def ocorrencias_v1(t: str, n: int, p: str, m: int) -> int:
    """Versão 1: limita i <= n - m e remove o teste redundante i + j < n."""
    total = 0
    i = 0
    while i <= n - m:
        iguais = 0
        j = 0
        while j < m:
            if t[i + j] == p[j]:
                iguais += 1
            j += 1
        if iguais == m:
            total += 1
        i += 1
    return total


def ocorrencias_v2(t: str, n: int, p: str, m: int) -> int:
    """Versão 2: pré-calcula limite = n - m em variável local antes do laço."""
    total = 0
    limite = n - m
    i = 0
    while i <= limite:
        iguais = 0
        j = 0
        while j < m:
            if t[i + j] == p[j]:
                iguais += 1
            j += 1
        if iguais == m:
            total += 1
        i += 1
    return total


def ocorrencias_v3(t: str, n: int, p: str, m: int) -> int:
    """Versão 3: parada antecipada (break) no primeiro caractere diferente."""
    total = 0
    limite = n - m
    i = 0
    while i <= limite:
        iguais = 0
        j = 0
        while j < m:
            if t[i + j] != p[j]:
                break
            iguais += 1
            j += 1
        if iguais == m:
            total += 1
        i += 1
    return total


# ---------------------------------------------------------------------------
# Contrato reservado para o Integrante 2 (v4, v5 e v6)
# ---------------------------------------------------------------------------

def ocorrencias_v4(t: str, n: int, p: str, m: int) -> int:
    """Versão 4: elimina a variável contadora 'iguais' usando j == m."""
    raise NotImplementedError("Pendente: implementação do Integrante 2 (v4).")


def ocorrencias_v5(t: str, n: int, p: str, m: int) -> int:
    """Versão 5: guarda p0 = p[0] em variável local e inicia laço interno em j = 1."""
    raise NotImplementedError("Pendente: implementação do Integrante 2 (v5).")


def ocorrencias_v6(t: str, n: int, p: str, m: int) -> int:
    """Versão 6: troca de estratégia para o algoritmo KMP (Theta(n + m))."""
    raise NotImplementedError("Pendente: implementação do Integrante 2 (v6).")


VERSOES_LIMPAS = {
    "v0": ocorrencias_v0,
    "v1": ocorrencias_v1,
    "v2": ocorrencias_v2,
    "v3": ocorrencias_v3,
    "v4": ocorrencias_v4,
    "v5": ocorrencias_v5,
    "v6": ocorrencias_v6,
}
