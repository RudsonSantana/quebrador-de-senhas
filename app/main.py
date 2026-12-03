import string
from functions.forca_bruta import forca_bruta
from functions.verificar_hash import verificar_sha256
from functions.dicionario import dicionario
from functions.selecionar_arquivo import selecionar_arquivo

print("🔒 Bem vindo ao quebrador de senhas 🔓")
print("\nQual o método desejado?\n\na. Força Bruta\nb. Dicionario")

while True:
    try:
        metodo = input("\nResposta: ").strip().upper()
    
        metodo_valido = ["A", "B"]
        
        if metodo in metodo_valido:
            
            if metodo == "A":
                
                simbolo_preenchido = False
                alvo_preenchido = False
                tamanho_max_preenchido = False
                    
                print("\nQuais os símbolos a serem usados na busca da senha:")
                print("\na. somente letras\nb. letras e números\nc. letras, números e símbolos")
                
                try:
                    while True:
                        if simbolo_preenchido == False: simbolo = input("\nResposta: ").strip().upper()
                    
                        simbolos_validos = ["A", "B", "C"]
                    
                        if simbolo in simbolos_validos:
                            simbolo_preenchido = True
                                    
                            
                            while tamanho_max_preenchido == False:
                                tamanho_max = int(input("\nInforme o tamanho máximo da senha: "))
                                if isinstance(tamanho_max, int):
                                    tamanho_max_preenchido = True
                                else:
                                    tamanho_max = int(input("\nInforme o tamanho máximo da senha: "))
                                                
                            while True:
                                alvo = input("\nInforme o hash: ").strip()
                                alvo_preenchido = verificar_sha256(alvo)
                                if alvo_preenchido == False: 
                                    print("\nErro: Hash inválido!")
                                else:
                                    break
                                        
                            if simbolo == "A":
                                letras = string.ascii_letters
                                print("\nDescobrindo a senha...")
                                senha_encontrada = forca_bruta(alvo, letras, tamanho_max)
                                if senha_encontrada == None: 
                                    print("Senha não encontrada!")
                                print("\nA senha é: ", senha_encontrada)
                                break
                                            
                                            
                            elif simbolo == "B":
                                letras_numero = string.ascii_letters + string.digits
                                print("\nDescobrindo a senha...")
                                senha_encontrada = forca_bruta(alvo, letras_numero, tamanho_max)
                                if senha_encontrada == None: 
                                    print("Senha não encontrada!")
                                print("\nA senha é: ", senha_encontrada)
                                break
                                            
                            else:
                                letras_numero_caracteres = string.ascii_letters + string.digits + string.punctuation
                                print("\nDescobrindo a senha...")
                                senha_encontrada = forca_bruta(alvo, letras_numero_caracteres, tamanho_max)
                                if senha_encontrada == None: 
                                    print("\nSenha não encontrada!")
                                print("\nA senha é: ", senha_encontrada)
                                break
                                
                        else:
                            print("\nResposta Inválida. Escolha uma reposta válida!")
                except TypeError:
                    print("\nErro: Tipo inválido!")
                except ValueError:
                    print("\nErro: Valor inválido!")
            
            elif metodo == "B":
                try: 
                    hash_preenchido = False
                    
                    while True:
                        hash = input("\nDigite o hash: ").strip().lower()
                        hash_preenchido = verificar_sha256(hash)
                        if hash_preenchido == False: 
                            print("\nErro: Hash inválido!")
                        else:
                            break
                    
                    files = selecionar_arquivo()
                    
                    with open(files, "r", encoding="utf-8") as arquivo:                        
                        palavras = arquivo.readlines()
                    
                    senha = dicionario(hash, "", palavras)
                    
                   
                    print("\nA senha é:", senha)
                  
                    break
                
                except FileNotFoundError:   
                    print("\nArquivo não encontrado!")
                except TypeError:   
                    print("\nErro: Tipo inválido!")
                except ValueError:  
                    print("\nErro: Valor inválido!")
                    
            else:
                print("\nResposta Inválida. Escolha uma reposta válida!")
        else:
            print("\nResposta Inválida. Escolha uma reposta válida!")
                
    except TypeError:
        print("\nErro: Tipo inválido!")
    except ValueError:
        print("\nErro: Valor inválido!")