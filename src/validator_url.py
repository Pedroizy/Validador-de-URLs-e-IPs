
# Automato Finito Deterministico (AFD) para validacao sintatica de URLs.
#
# Linguagem reconhecida:
#   [http:// | https://] dominio.extensao
#
# Exemplos:
#   google.com
#   www.google.com
#   google.com.br
#   https://google.com
#   https://www.ufal.edu.br
#   http://meu-site.com.br

LETRAS = set("abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ")
DIGITOS = set("0123456789")
ALFANUMERICOS = LETRAS | DIGITOS

ESTADO_INICIAL = "q0"
ESTADOS_FINAIS = {"q12"}
ESTADO_ERRO = "qe"

# Estados:
# q0  = inicio do dominio
# q9  = rotulo em andamento, terminando em letra ou digito
# q10 = apos um ponto
# q11 = uma letra apos o ponto
# q12 = duas ou mais letras apos o ponto (estado final)
# q13 = hifen dentro de um rotulo
# qe  = estado de erro

TRANSICOES = {}

# Inicio do dominio
for simbolo in ALFANUMERICOS:
    TRANSICOES[("q0", simbolo)] = "q9"

# Rotulo em andamento
for simbolo in ALFANUMERICOS:
    TRANSICOES[("q9", simbolo)] = "q9"

TRANSICOES[("q9", "-")] = "q13"
TRANSICOES[("q9", ".")] = "q10"

# Hifen dentro do rotulo
for simbolo in ALFANUMERICOS:
    TRANSICOES[("q13", simbolo)] = "q9"

# Inicio de um novo rotulo apos o ponto
for simbolo in LETRAS:
    TRANSICOES[("q10", simbolo)] = "q11"

for simbolo in DIGITOS:
    TRANSICOES[("q10", simbolo)] = "q9"

# Uma letra apos o ponto
for simbolo in LETRAS:
    TRANSICOES[("q11", simbolo)] = "q12"

for simbolo in DIGITOS:
    TRANSICOES[("q11", simbolo)] = "q9"

# Permite um rotulo intermediario de uma letra
TRANSICOES[("q11", ".")] = "q10"

# Duas ou mais letras: extensao valida
for simbolo in LETRAS:
    TRANSICOES[("q12", simbolo)] = "q12"

for simbolo in DIGITOS:
    TRANSICOES[("q12", simbolo)] = "q9"

TRANSICOES[("q12", "-")] = "q13"
TRANSICOES[("q12", ".")] = "q10"


def delta(estado: str, simbolo: str) -> str:
    """Funcao de transicao do AFD."""

    if estado == ESTADO_ERRO:
        return ESTADO_ERRO

    return TRANSICOES.get((estado, simbolo), ESTADO_ERRO)


def validar_url(cadeia: str, verbose: bool = False) -> bool:
    """Valida uma URL utilizando um AFD."""

    cadeia = cadeia.strip()

    # Reconhecimento opcional do protocolo
    if cadeia.startswith("https://"):
        cadeia = cadeia[8:]

    elif cadeia.startswith("http://"):
        cadeia = cadeia[7:]

    # O protocolo, quando presente, deve ser exatamente o permitido
    if "://" in cadeia:
        return False

    estado = ESTADO_INICIAL

    if verbose:
        print(estado, end="")

    for simbolo in cadeia:
        estado = delta(estado, simbolo)

        if verbose:
            print(f" --{simbolo}--> {estado}", end="")

        if estado == ESTADO_ERRO:
            break

    if verbose:
        print()

    return estado in ESTADOS_FINAIS


if __name__ == "__main__":

    exemplos = [
        "google.com",
        "www.google.com",
        "google.com.br",
        "https://google.com",
        "https://www.ufal.edu.br",
        "http://meu-site.com.br",
        "google",
        "http://.com",
        "google.c",
        "google.123",
        "google-.com",
        "https://"
    ]

    for url in exemplos:
        resultado = "VALIDA" if validar_url(url, verbose=True) else "INVALIDA"
        print(f"  {url!r}: {resultado}\n")
