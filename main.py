from hashlib import sha256
import string
from forca_bruta import forca_bruta

alvo = input("Informe o hash: ")

escolha = input('''
Quais os símbolos a serem usados na busca da senha:  
a. somente letras  
b. letras e números 
c. letras, números e símbolos 

Resposta: ''')

tamanho_max = int(input("\nInforme o tamanho máximo da senha: "))

if escolha == "a":
    letras = string.ascii_letters
    senha_encontrada = forca_bruta(alvo, letras, tamanho_max)
    print("Sua senha é", senha_encontrada)


elif escolha == "b":
    letras_numero = string.ascii_letters + string.digits
    senha_encontrada = forca_bruta(alvo, letras_numero, tamanho_max)
    print("Sua senha é", senha_encontrada)

elif escolha == "c":
    letras_numero_caracteres = string.ascii_letters + string.digits + string.punctuation
    senha_encontrada = forca_bruta(alvo, letras_numero_caracteres, tamanho_max)
    print("Sua senha é", senha_encontrada)

else:
    print("Senha não encontrada!")