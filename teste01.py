from hashlib import sha256
import random, string


senha  = input ("digite sua senha\n")

hash_senha = sha256 (senha.encode())
senha_armazenada = hash_senha.hexdigest()

teste = input ("digite uma senha\n") 
hash_teste = sha256 (teste.encode())
teste_armazenado =  hash_teste.hexdigest()

while teste_armazenado != senha_armazenada:
    print ( "senha incorreta")
    teste = input ("digite uma senha\n") 
    hash_teste = sha256 (teste.encode())
    teste_armazenado =  hash_teste.hexdigest()
   
print("senha correta")