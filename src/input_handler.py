def limpar_entrada(texto: str) -> str:
    return texto.strip()

# Alfabeto Permitido pra IP

DIGITOS = set ("1234567890")
SIMBOLOS = {"."}

ESTADO_INICIAL = "q0"
ESTADO_FINAL = {"q1"}
ESTADO_ERRO = "qe"


def classificar(c: str) -> str:
    """classifica cada ctr do IP"""

    if c in DIGITOS:
        return "D"

    if c == ".":
        return "P"

    return "X" 

def delta(estado: str, c: str) -> str:
    
    """função de transição"""

    if estado == ESTADO_ERRO:
        return ESTADO_ERRO

    simbolo = classificar(c)

    if simbolo in {"D", "P"}:
        return "q1"


    return ESTADO_ERRO



def validar_alfabeto_inicial(cadeia: str) -> bool:
    """Valida o alfabeto de pro endereço IP"""

    if not cadeia:
        return False

    estado = ESTADO_INICIAL

    for simbolo in cadeia:
        estado = delta(estado, simbolo)

        if estado == ESTADO_ERRO:
            return False

    return estado in ESTADO_FINAL    
