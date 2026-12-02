from hashlib import sha256
import random

def forca_bruta(alvo, simbolos, tamanho_max):
    
    senha_armazenada = ""

    while senha_armazenada != alvo:
        senha = "".join(random.choices(simbolos, k=tamanho_max))
        hash_senha = sha256 (senha.encode())
        senha_armazenada = hash_senha.hexdigest()

    if senha_armazenada == alvo:
        return senha

    return none