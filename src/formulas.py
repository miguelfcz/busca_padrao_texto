"""Fórmulas fechadas f(n, m) das versões na entrada de pior caso do anexo.

Entrada de pior caso: t = 'a' * n, p = 'a' * (m - 1) + 'b' (com n >= m >= 2).
"""


def f0_estatica(n: int, m: int) -> int:
    """Regra estática da disciplina ('entra sempre no if')."""
    return 10 * n * m + 7 * n + 4


def f0(n: int, m: int) -> int:
    """Primitivas executadas exatamente na entrada de pior caso (com curto-circuito do &&)."""
    return 10 * n * m + 5 * n - (5 * m * m - 7 * m) // 2 + 3


def f1(n: int, m: int) -> int:
    """Primitivas executadas na v1 na entrada de pior caso."""
    L = n - m + 1
    return 7 * L * m + 6 * L + 5


def f2(n: int, m: int) -> int:
    """Primitivas executadas na v2 na entrada de pior caso."""
    L = n - m + 1
    return 7 * L * m + 5 * L + 6


def f3(n: int, m: int) -> int:
    """Primitivas executadas na v3 na entrada de pior caso."""
    L = n - m + 1
    return 7 * L * m + 3 * L + 6


# ---------------------------------------------------------------------------
# Parte 2: fórmulas f4, f5 e f6
# ---------------------------------------------------------------------------

def f4(n: int, m: int) -> int:
    """Primitivas executadas na v4 na entrada de pior caso.

    Cada uma das L posições custa 6m + 3; fora dos laços, 6.
    """
    L = n - m + 1
    return 6 * L * m + 3 * L + 6


def f5(n: int, m: int) -> int:
    """Primitivas executadas na v5 na entrada de pior caso.

    Cada uma das L posições custa 6m - 1; fora dos laços, 8.
    """
    L = n - m + 1
    return 6 * L * m - L + 8


def f6(n: int, m: int) -> int:
    """Primitivas executadas na v6 (KMP) na entrada de pior caso.

    Pré-processamento (lps): 17m - 22.  Busca: 15L + 7m - 2.
    Soma: 15L + 24m - 24 = 15n + 9m - 9  ->  Theta(n + m).
    """
    return 15 * n + 9 * m - 9


FORMULAS = {
    "v0": f0,
    "v1": f1,
    "v2": f2,
    "v3": f3,
    "v4": f4,
    "v5": f5,
    "v6": f6,
}
