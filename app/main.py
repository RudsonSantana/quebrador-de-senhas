import string
from functions.forca_bruta import forca_bruta
from functions.verificar_hash import verificar_sha256
from functions.dicionario import dicionario
from functions.selecionar_arquivo import selecionar_arquivo
from pathlib import Path

print("🔒 Bem vindo ao quebrador de senhas 🔓")
print("\nQual o método desejado?\n\na. Força Bruta\nb. Dicionario")

while True:
    try:
        metodos_validos = ["A", "B"]
        metodo = input("\nEscolha o método: ").strip().upper()
        
        if metodo in metodos_validos:
            if metodo == "A":               
                print("\nQuais os símbolos a serem usados na busca da senha:")
                print("\na. somente letras\nb. letras e números\nc. letras, números e símbolos")
                                   
                simbolos_validos = ["A", "B", "C"]
                simbolo = input("\nEscolha os símbolos: ").strip().upper()
                while simbolo not in simbolos_validos:
                    print("\nResposta Inválida. Escolha uma opção válida!")
                    simbolo = input("\nEscolha os símbolos: ").strip().upper()
                    
                tamanho_max = None
                while True: 
                    try: tamanho_max = int(input("\nInforme o tamanho máximo da senha: "))
                    except ValueError: print("\nValor inválido! Escolha um tamanho válido!")
                    if isinstance(tamanho_max, int):
                        break
                        
                while True:
                    alvo = input("\nInforme o hash: ").strip()
                    hash_valido = verificar_sha256(alvo)
                    if hash_valido == False:
                        print("\nHash inválido. Coloque um Hash válido!")
                    else:
                        break
                    
                if simbolo in simbolos_validos:
                    if simbolo == "A":
                        letras = string.ascii_letters
                        print("\nDescobrindo a senha...")
                        senha_encontrada = forca_bruta(alvo, letras, tamanho_max)
                        print("\nA senha é: ", senha_encontrada)
                        break
                    
                    elif simbolo == "B":
                        letras_numero = string.ascii_letters + string.digits
                        print("\nDescobrindo a senha...")
                        senha_encontrada = forca_bruta(alvo, letras_numero, tamanho_max)
                        print("\nA senha é: ", senha_encontrada)
                        break
                    
                    else:
                        letras_numero_caracteres = string.ascii_letters + string.digits + string.punctuation
                        print("\nDescobrindo a senha...")
                        senha_encontrada = forca_bruta(alvo, letras_numero_caracteres, tamanho_max)
                        print("\nA senha é: ", senha_encontrada)
                        break

            
            else:
                while True:
                    alvo = input("\nInforme o hash: ").strip()
                    hash_valido = verificar_sha256(alvo)
                    if hash_valido == False:
                        print("\nHash inválido. Coloque um Hash válido!")
                    else:
                        break
                
                files = None
                while True:
                    try: files = selecionar_arquivo()
                    except FileNotFoundError: print("Arquivo não encontrado!")
                    if isinstance(files, Path):
                        break
                
                with open(files, "r", encoding="utf-8") as arquivo:                        
                    palavras = arquivo.readlines()
                    
                senha = dicionario(alvo, "", palavras)
                
                print("\nA senha é:", senha)
                break   
        else:
            print("\nResposta Inválida. Escolha uma opção válida!")
              
    except TypeError:
        print("\nTipo inválido! Vamos reiniciar...")
    except ValueError:
        print("\nValor inválido! Vamos reiniciar...")
    except FileNotFoundError:   
        print("\nArquivo não encontrado! Vamos reiniciar...")
