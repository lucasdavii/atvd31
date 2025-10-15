# Crie um programa que permita até 3 tentativas de login. 
# Se o usuário errar o nome ou senha três vezes, 
# o acesso deve ser bloqueado e o programa exibirá “Usuário bloqueado por excesso de tentativas.”
nomec = "adm"
senhac =int(12345)

nome =(input("digite o usuario para logar:"))
senha =int(input("digite sua senha para logar:"))
if nome == nomec and senha ==senhac:
    print("Acesso liberado!")
    
else:
    print("senha ou usuario incorretos. duas tentativas restantes")
    nome = input("\nTentativa 2 de 3 - Usuário: ")
    senha =int(input("Tentativa 2 de 3 - Senha: "))
    
    if nome == nomec and senha == senhac:
        print("Acesso liberado!")
        
    else:
        print("senha ou usuario incorretos. 1 tentativa(s) restantes")
        

        usuario = input("\nTentativa 3 de 3 - Usuário: ")
        senha =int(input("Tentativa 3 de 3 - Senha: "))
        if usuario == nomec and senha == senhac:
            print("Acesso liberado!")
            
        else:
            print("senha ou usuario incorretos. 0 tentativa(s) restantes.")
        

    