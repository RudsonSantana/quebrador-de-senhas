import itertools
from hashlib import sha256

def forca_bruta(alvo: str, simbolos: str, tamanho_senha: int) -> str | None:
    for combinacao in itertools.product(simbolos, repeat=tamanho_senha):
        senha = "".join(combinacao)
        hash_senha = sha256(senha.encode()).hexdigest()

        if hash_senha == alvo:
            return senha

    return "Senha não encontrada!"