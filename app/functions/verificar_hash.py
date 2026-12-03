import re

def verificar_sha256(texto: str) -> bool:
    return bool(re.fullmatch(r"[a-f0-9]{64}", texto.strip()))