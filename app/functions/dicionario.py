import hashlib

def dicionario(alvo: str, str, palavras: str) -> str | None:

    for palavra in palavras:

        senha = palavra.strip()

        resultado = hashlib.sha256(senha.encode("utf-8")).hexdigest()

        if resultado == alvo:
            return senha

    return "Senha não encontrada!"