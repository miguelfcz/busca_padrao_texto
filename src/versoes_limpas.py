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
# Parte 2: versões v4, v5 e v6
# ---------------------------------------------------------------------------

def ocorrencias_v4(t: str, n: int, p: str, m: int) -> int:
    """Versão 4: elimina a variável contadora 'iguais' usando j == m."""
    total = 0
    limite = n - m
    i = 0
    while i <= limite:
        j = 0
        while j < m:
            if t[i + j] != p[j]:
                break
            j += 1
        # Se o laço interno não parou no break, j chegou a m: casou tudo.
        if j == m:
            total += 1
        i += 1
    return total


def ocorrencias_v5(t: str, n: int, p: str, m: int) -> int:
    """Versão 5: guarda p0 = p[0] em variável local e inicia laço interno em j = 1."""
    total = 0
    limite = n - m
    p0 = p[0]
    i = 0
    while i <= limite:
        # Filtro barato: só entra no laço interno se o 1º caractere casar.
        if t[i] == p0:
            j = 1
            while j < m:
                if t[i + j] != p[j]:
                    break
                j += 1
            if j == m:
                total += 1
        i += 1
    return total


def ocorrencias_v6(t: str, n: int, p: str, m: int) -> int:
    """Versão 6: troca de estratégia para o algoritmo KMP (Theta(n + m)).

    lps[q] = tamanho da maior borda de p[0..q], ou seja, do maior prefixo
    de p[0..q] que também é sufixo dele (sem ser o trecho inteiro).
    Exemplo: p = "abab" -> lps = [0, 0, 1, 2].
    """
    # 1) Pré-processamento: monta lps olhando só para o padrão.
    lps = [0] * m
    borda = 0  # tamanho da borda de p[0..q-1]
    q = 1
    while q < m:
        if p[q] == p[borda]:
            borda += 1  # a borda cresce um caractere
            lps[q] = borda
            q += 1
        elif borda > 0:
            borda = lps[borda - 1]  # tenta a próxima borda menor
        else:
            q += 1  # não há borda: lps[q] continua 0

    # 2) Busca: i nunca volta; j = quantos caracteres de p já casaram.
    total = 0
    i = 0
    j = 0
    while i < n:
        if t[i] == p[j]:
            i += 1
            j += 1
            if j == m:
                total += 1
                j = lps[j - 1]  # reaproveita a borda: acha ocorrências sobrepostas
        elif j > 0:
            j = lps[j - 1]  # falhou depois de casar j caracteres: recua só o j
        else:
            i += 1  # falhou já no 1º caractere: avança no texto
    return total


VERSOES_LIMPAS = {
    "v0": ocorrencias_v0,
    "v1": ocorrencias_v1,
    "v2": ocorrencias_v2,
    "v3": ocorrencias_v3,
    "v4": ocorrencias_v4,
    "v5": ocorrencias_v5,
    "v6": ocorrencias_v6,
}
