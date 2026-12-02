from hashlib import sha256
import random, string

def forca_bruta(alvo, simbolos, tamanho_max):
    return none

def gerador_de_senha(simbolo, tamanho):
    senha_aleatoria = "".join(random.choices(letras, k=tamanho))
    hash_senha = sha256 (senha_aleatoria.encode())
    senha_armazenada = hash_senha.hexdigest()
    return senha_armazenada


letras = string.ascii_letters
letras_numero = string.ascii_letters + string.digits
letras_numero_caracteres = string.ascii_letters + string.digits + string.punctuation

escolha = input('''Símbolos a serem usados busca da senha:  
a. somente letras  
b. letras e números 
c. letras, números e símbolos 

Resposta: ''')

tamanho_max = int(input("\nTamanho máximo da senha: "))

if escolha == "a":
    # senha_aleatoria = "".join(random.choices(letras, k=tamanho))
    # hash_senha = sha256 (senha_aleatoria.encode())
    # senha_armazenada = hash_senha.hexdigest()
    senha = gerador_de_senha(letras, tamanho_max)
    # print("\n", senha_aleatoria)
    print("\n", senha)

    
    # while alvo != senha:
    #     print ( "\nsenha incorreta!")
    #     senha = input ("\ndigite uma senha:") 
    #     hash_senha = sha256 (senha.encode())
    #     senha_armazenado =  hash_senha.hexdigest()
    # return print("Senha encontrada!")

# hash_senha = sha256 (senha_aleatoria.encode())
# senha_armazenada = hash_senha.hexdigest()

# teste = input ("\ndigite uma senha: ") 
# hash_teste = sha256 (teste.encode())
# teste_armazenado =  hash_teste.hexdigest()

# while teste_armazenado != senha_armazenada:
#     print ( "\nsenha incorreta")
#     teste = input ("\ndigite uma senha:") 
#     hash_teste = sha256 (teste.encode())
#     teste_armazenado =  hash_teste.hexdigest()
   
# print("\nsenha correta!")