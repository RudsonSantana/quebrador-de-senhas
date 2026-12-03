import hashlib


# Função para testar as palavras do dicionário
def dicionario(alvo, str, palavras):

    for palavra in palavras:

        senha = palavra.strip()

        resultado = hashlib.sha256(senha.encode("utf-8")).hexdigest()

        if resultado == alvo:
            return senha

    return "Senha não encontrada"


# Programa principal

hash = input("Digite o hash SHA256: ").strip().lower()

try:

    with open("dicionario.txt", "r", encoding="utf-8") as arquivo:

        palavras = arquivo.readlines()

    senha = dicionario(hash, "", palavras)

    print("\nResultado:", senha)

except FileNotFoundError:

    print("Arquivo dicionario.txt não encontrado!")
