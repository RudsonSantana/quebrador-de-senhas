import string
from forca_bruta import forca_bruta
from verificar_hash import verificar_sha256

print("🔒 Bem vindo ao quebrador de senhas 🔓")
print("\nQuais os símbolos a serem usados na busca da senha:")
print("\na. somente letras\nb. letras e números\nc. letras, números e símbolos")

escolha_validada = False
tamanho_max_validado = False
hash_validado = False

while True:
    try:
        if escolha_validada == False:
            escolha = input("\nResposta: ").strip().upper()

        escolha_valida = ["A", "B", "C"]

        if escolha in escolha_valida:
            escolha_validada = True
            
            if tamanho_max_validado == False:
                tamanho_max = int(input("\nInforme o tamanho máximo da senha: "))
                if isinstance(tamanho_max, int): 
                    tamanho_max_validado = True
                       
            while hash_validado == False:
                alvo = input("\nInforme o hash: ").strip()
                hash_validado = verificar_sha256(alvo)
                if hash_validado == False:
                    print("\nErro: Hash inválido!")
            
            if escolha == "A":
                letras = string.ascii_letters
                print("Descobrindo a senha...\nAguarde um pouco!")
                senha_encontrada = forca_bruta(alvo, letras, tamanho_max)
                if senha_encontrada == None: print("Senha não encontrada!")
                print("\nSua senha é", senha_encontrada)
                break
            
            
            elif escolha == "B":
                letras_numero = string.ascii_letters + string.digits
                print("Descobrindo a senha...\nAguarde um pouco!")
                senha_encontrada = forca_bruta(alvo, letras_numero, tamanho_max)
                if senha_encontrada == None: print("Senha não encontrada!")
                print("\nSua senha é", senha_encontrada)
                break
            
            elif escolha == "C":
                letras_numero_caracteres = string.ascii_letters + string.digits + string.punctuation
                print("\nDescobrindo a senha...")
                senha_encontrada = forca_bruta(alvo, letras_numero_caracteres, tamanho_max)
                if senha_encontrada == None: print("\nSenha não encontrada!")
                print("\nSua senha é", senha_encontrada)
                break
            
            else:
                print("\nSenha não encontrada!")
                break
        
        else:
            print("\nEscolha uma resposta válida!")

    except TypeError:
        print("\nErro: Tipo inválido!")
    except ValueError:
        print("\nErro: Valor inválido!") 